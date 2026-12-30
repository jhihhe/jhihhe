"""Render the public Afdian monthly list for @Jhihhe."""
import base64
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import traceback
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen


def sponsors(uid, token):
    users = {}
    for page in range(1, 101):
        params = json.dumps({"page": page}, separators=(",", ":"))
        ts = int(time.time())
        message = f"{token}params{params}ts{ts}user_id{uid}"
        payload = dict(user_id=uid, params=params, ts=ts,
                       sign=hashlib.md5(message.encode()).hexdigest())
        request = Request("https://afdian.com/api/open/query-sponsor",
                          json.dumps(payload).encode(), {"Content-Type": "application/json"})
        with urlopen(request, timeout=25) as response:
            result = json.load(response)
        if result["ec"] != 200:
            raise ValueError("API rejected request")
        data = result["data"]
        for row in data["list"]:
            user = row["user"]
            if any(obj.get(flag) not in (None, 0, "0", False, "")
                   for obj in (row, user)
                   for flag in ("anonymous", "is_anonymous", "is_hidden", "is_hide")):
                continue
            if user["user_id"] != uid and user["name"] and "匿名" not in user["name"]:
                users[user["user_id"]] = (user["name"], (user.get("avatar") or "").split("?")[0])
        if page >= int(data["total_page"]):
            return users
    raise RuntimeError("Pagination limit")


class Board(HTMLParser):
    def __init__(self):
        super().__init__()
        self.people = {}
        self.uid = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            href = attrs.get("href", "")
            self.uid = href[3:] if href.startswith("/u/") else None
        if tag == "img" and self.uid and "avatar-img" in attrs.get("class", "").split():
            self.people[self.uid] = (attrs.get("alt"), attrs.get("src"))

    def handle_endtag(self, tag):
        if tag == "a":
            self.uid = None


def public_board():
    chrome = shutil.which("google-chrome") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    for host in ("ifdian.net", "afdian.com"):
        with tempfile.TemporaryDirectory() as tmp:
            command = [chrome, "--headless", "--disable-gpu", "--no-first-run", "--lang=zh-CN",
                       "--accept-lang=zh-CN", "--user-data-dir=" + tmp,
                       "--virtual-time-budget=45000", "--dump-dom",
                       f"https://{host}/a/Jhihhe?tab=sponsor"]
            page = subprocess.check_output(command, timeout=85, stderr=subprocess.DEVNULL).decode()
        parser = Board()
        parser.feed(page)
        print(host, "page bytes", len(page), "public avatars", len(parser.people),
              "creator", "Jhihhe" in page, "month", "月排行" in page, flush=True)
        if "Jhihhe" in page and (parser.people or "月排行" in page):
            return parser.people
    raise ValueError("Monthly board unavailable")


cache = {}


def download(url):
    if not re.fullmatch(r"https://(?:pic\d+|static\d+)\.afdiancdn\.com/[^\s]+", url):
        raise ValueError("Unexpected avatar host")
    for options in ([], ["--http1.1", "--tls-max", "1.2"]):
        result = subprocess.run(["curl", "-fsS", "--max-time", "12", "--max-filesize", "250000",
                                 *options, url], capture_output=True)
        if result.returncode == 0:
            raw = result.stdout
            break
        print("CDN failed", result.returncode, flush=True)
    else:
        raise ValueError("Unable to download avatar")
    if raw.startswith(b"RIFF") and raw[8:12] == b"WEBP":
        kind = "image/webp"
    elif raw.startswith(b"\xff\xd8\xff"):
        kind = "image/jpeg"
    elif raw.startswith(b"\x89PNG\r\n\x1a\n"):
        kind = "image/png"
    elif raw.startswith((b"GIF87a", b"GIF89a")):
        kind = "image/gif"
    else:
        raise ValueError("Invalid avatar")
    return f"data:{kind};base64," + base64.b64encode(raw).decode()


def avatar(url, name, probe=False):
    key = hashlib.sha256(url.split("?")[0].encode()).hexdigest()
    data = cache.get(key)
    if not data or probe:
        try:
            data = download(url)
            print("Downloaded fresh avatar")
        except (OSError, ValueError):
            if not data:
                print("::warning::Avatar pending, retrying on next refresh")
                return f'<circle r="42" fill="#364378"/><text y="12" font-size="34">{html.escape(name[:1])}</text>'
    return (f'<image id="img-{key}" xlink:href="{data}" x="-42" y="-42" width="84" height="84" '
            'clip-path="url(#circle)" preserveAspectRatio="xMidYMid slice"/>')


def render(entries):
    height = 36 + 154 * max(1, (len(entries) + 4) // 5)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1000" height="{height}" viewBox="0 0 1000 {height}">',
             '<defs><linearGradient id="bg"><stop stop-color="#091022"/><stop offset="1" stop-color="#192547"/></linearGradient><clipPath id="circle"><circle r="42"/></clipPath></defs>',
             '<rect width="100%" height="100%" rx="20" fill="url(#bg)"/>',
             '<g font-family="Arial, PingFang SC, sans-serif" fill="#edf5ff" font-size="20" text-anchor="middle">']
    if not entries:
        parts.append('<text x="500" y="101">本月暂无公开上榜的赞助者</text>')
    for i, (name, url) in enumerate(entries):
        n = min(5, len(entries) - i // 5 * 5)
        x = 500 + (i % 5 - (n - 1) / 2) * 196
        name = "".join(c for c in name if c.isprintable())
        size = min(20, 300 / max(1, sum(1 if c.isascii() else 2 for c in name)))
        parts.append(f'<g transform="translate({x} {76+i//5*154})"><circle r="46" fill="none" stroke="#96bafd" stroke-width="2"/>'
                     + avatar(url, name, i == 0 and os.getenv("GITHUB_EVENT_NAME") == "workflow_dispatch")
                     + f'<text y="80" font-size="{size:.1f}">{html.escape(name)}</text></g>')
    return "\n".join(parts + ["</g></svg>"])


def main():
    uid, token = os.environ.pop("AFDIAN_USER_ID"), os.environ.pop("AFDIAN_TOKEN")
    users = sponsors(uid, token)
    print("Sponsor API OK", flush=True)
    board = public_board()
    entries = []
    for key, (name, url) in board.items():
        if not name or not url or "匿名" in name:
            continue
        # Some API profiles use a different identifier from the public page.
        same_profile = (name, url.split("?")[0]) in users.values()
        if users.get(key, (None,))[0] == name or same_profile:
            entries.append((name, url))
    print("Public profiles:", len(board), "matched:", len(entries), flush=True)
    if board and not entries:
        raise ValueError("Profile matching failed")
    previous = "https://raw.githubusercontent.com/jhihhe/jhihhe/refs/heads/sponsors/sponsors.svg"
    try:
        with urlopen(previous, timeout=15) as response:
            cache.update(re.findall(r'id="img-([a-f0-9]{64})" xlink:href="(data:image/[a-z]+;base64,[A-Za-z0-9+/=]+)"', response.read().decode()))
    except OSError:
        raise RuntimeError("Previous board unavailable") from None
    Path("sponsors.svg").write_text(render(entries))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        frames = traceback.extract_tb(error.__traceback__)
        line = [f.lineno for f in frames if f.filename == __file__][-1]
        raise SystemExit(f"Board refresh failed: {type(error).__name__} at line {line}") from None
