<p align="center">
<picture>
  <source media="(max-width: 760px)" srcset="assets/hero-compact.svg">
  <img src="assets/hero.svg" width="100%" alt="@Jhihhe · 独立开发者 · Android 模块、影像工具与桌面自动化">
</picture>
</p>

<p align="center">
  <a href="https://github.com/jhihhe?tab=followers"><img src="https://img.shields.io/github/followers/jhihhe?style=flat-square&logo=github&color=19708c&labelColor=102236" alt="查看关注我的用户"></a>
  <a href="https://github.com/jhihhe?tab=repositories"><img src="https://img.shields.io/github/stars/jhihhe?affiliations=OWNER&style=flat-square&color=19708c&labelColor=102236" alt="查看我的仓库及获星情况"></a>
  <img src="https://komarev.com/ghpvc/?username=jhihhe&style=flat-square&color=19708c&label=Views" alt="个人主页访问次数" />
</p>

我维护抖音模块 **[Doula](https://github.com/jhihhe/Doula-Douyin-LSPosed)**。它通过 LSPosed 扩展播放和手势控制，用 Rust 识别媒体格式、编码 GIF 帧。

我也为房产摄影写工具。[房勘助手](https://github.com/jhihhe/House-Survey-Workflow-Assistant)按房源归档照片和全景素材，[ExifGeek](https://github.com/jhihhe/ExifToolGeek) 把原片的拍摄信息批量写回修好的照片。

[下载 Doula](https://github.com/jhihhe/Doula-Douyin-LSPosed/releases/latest) · [功能清单](https://github.com/jhihhe/Doula-Douyin-LSPosed/blob/main/FEATURES.md) · [反馈指南](https://github.com/jhihhe/Doula-Douyin-LSPosed/blob/main/BUG-REPORT.md) · [爱发电](https://ifdian.net/a/Jhihhe/plan)

## 代表项目 · Projects

<p align="center">
  <a href="https://github.com/jhihhe/Doula-Douyin-LSPosed"><img width="386" src="assets/Doula-Douyin-LSPosed.svg" alt="Doula · 按视频时长调节倍速，给屏幕四个区域分配手势 · Android / LSPosed / Rust"></a>
  <a href="https://github.com/jhihhe/Masaiki"><img width="386" src="assets/Masaiki.svg" alt="Masaiki · 在设备上检测人脸，支持手动补选和局部模糊 · macOS / iOS / Android"></a><br>
  <a href="https://github.com/jhihhe/House-Survey-Workflow-Assistant"><img width="386" src="assets/House-Survey-Workflow-Assistant.svg" alt="房勘工作流助手 · 按房源归档照片与全景素材，生成 Excel 日报 · Electron / TypeScript / Python"></a>
  <a href="https://github.com/jhihhe/ExifToolGeek"><img width="386" src="assets/ExifToolGeek.svg" alt="ExifGeek · 从原片读取 EXIF，批量写回修图后的照片 · macOS / PyQt6 / ExifTool"></a><br>
  <a href="https://github.com/jhihhe/FEVM-FN60G-Hackintosh"><img width="386" src="assets/FEVM-FN60G-Hackintosh.svg" alt="FEVM FN60G · 从 EFI 加载声卡和无线网卡驱动，保留独显输出 · OpenCore / i5-13600T / RX 6600M"></a>
  <a href="https://github.com/jhihhe/Jhih-FilmLab"><img width="386" src="assets/Jhih-FilmLab.svg" alt="Jhih FilmLab · 为适马 fp 整理 82 款色彩配方，待实机校色 · Sigma fp / fpSup / 实验项目"></a>
</p>

## 工程笔记 · Notes

**Masaiki 怎样对齐人脸框？**

[ML Kit](https://github.com/jhihhe/Masaiki/blob/08e958737f97f66fabd82cced1ebe5e0e19bc058/android/app/src/main/kotlin/com/example/masaiki/service/FaceDetector.kt#L28-L36) 返回以左上角为原点的像素坐标，[Vision](https://github.com/jhihhe/Masaiki/blob/08e958737f97f66fabd82cced1ebe5e0e19bc058/Sources/MasaikiCore/Services/FaceDetectionService.swift#L20-L28) 返回以左下角为原点的归一化坐标。转换时要从框的上边缘 `y + height` 算起。只翻转 `y`，打码区域就会向下偏移一个框高。

<p align="center">
<picture>
  <source media="(max-width: 760px)" srcset="assets/coordinates-compact.svg">
  <img width="100%" src="assets/terminal.svg" alt="Vision 检测框转成左上角像素坐标时，横坐标为 minX 乘图宽，纵坐标为 1 减 maxY 后乘图高。">
</picture>
</p>

**两张卡都叫 Untitled，怎么区分？**

房勘助手优先显示卷名。存储卡没有命名时，它会从照片的 EXIF 中[读取相机型号](https://github.com/jhihhe/House-Survey-Workflow-Assistant/blob/7446cd9b434a3b0fc683455869daf48854adc098/electron-app/electron/services/file-service.ts#L28-L100)。遇到重名照片，它会[给新文件追加序号](https://github.com/jhihhe/House-Survey-Workflow-Assistant/blob/7446cd9b434a3b0fc683455869daf48854adc098/electron-app/electron/services/file-service.ts#L148-L162)，保留已有文件。

**发布 EFI 前要检查什么？**

FN60G 的 [Python 校验脚本](https://github.com/jhihhe/FEVM-FN60G-Hackintosh/blob/031a0aed4c82b865516c94c402b1b912c2017c3c/tools/verify_efi.py#L12-L44) 会检查启用的驱动文件是否齐全、内核扩展的标识是否重复。对同一个序列号字段，公开模板要求留空，本机配置则必须填写。

<p align="center">
  <img src="https://skillicons.dev/icons?i=rust,swift,kotlin,py,ts,react,electron,git,githubactions&theme=dark" alt="Rust、Swift、Kotlin、Python、TypeScript、React、Electron、Git、GitHub Actions">
</p>

## 开发动态 · Activity

<p align="center">
  <img width="486" src="https://github-readme-stats-fast.vercel.app/api?username=jhihhe&show_icons=true&include_all_commits=true&hide=contribs,issues&rank_icon=percentile&disable_animations=true&bg_color=090f20&title_color=7dd3fc&icon_color=a855f7&text_color=cbd5e1&border_color=1e293b&border_radius=14" alt="GitHub 提交、拉取请求与获星统计" />
  <img width="284" src="https://github-readme-stats-fast.vercel.app/api/top-langs/?username=jhihhe&layout=compact&langs_count=6&hide=html,css&disable_animations=true&bg_color=090f20&title_color=7dd3fc&text_color=cbd5e1&border_color=1e293b&border_radius=14" alt="仓库中使用最多的六种编程语言" /><br>
  <img src="https://github-readme-stats-fast.vercel.app/api/streak?username=jhihhe&theme=tokyonight&background=090f20&ring=38bdf8&fire=a855f7&currStreakLabel=7dd3fc&sideLabels=94a3b8&currStreakNum=f8fafc&sideNums=f8fafc&dates=64748b&stroke=1e293b&border=1e293b&border_radius=14&date_format=M%20j%5B%2C%20Y%5D" alt="GitHub 总贡献次数、当前和最长连续贡献天数" /><br>
  <img src="https://trophygithubreadmelang.cybee.dpdns.org/?username=jhihhe&theme=tokyonight&no-frame=true&no-bg=true&margin-w=12&margin-h=12&column=4&rank=SSS,SS,S,AAA,AA,A" alt="GitHub Trophies" />
</p>

<img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=jhihhe&bg_color=090f20&color=9bdcff&line=8b9aff&point=65f0ce&hide_border=true&hide_title=true&area=true" alt="GitHub 近期贡献趋势">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jhihhe/jhihhe/refs/heads/output/dark.svg">
  <img width="100%" alt="GitHub 贡献贪吃蛇" src="https://raw.githubusercontent.com/jhihhe/jhihhe/refs/heads/output/light.svg">
</picture>

## 发电月榜 · Sponsors

<a href="https://ifdian.net/a/Jhihhe?tab=sponsor"><img width="100%" src="https://raw.githubusercontent.com/jhihhe/jhihhe/refs/heads/sponsors/sponsors.svg" alt="本月公开发电榜 · 点击查看爱发电原榜"></a>

<p align="center">谢谢每一位支持 Doula 的朋友。</p>

<p align="center"><a href="https://ifdian.net/a/Jhihhe/plan"><img src="assets/afdian.svg" width="224" alt="在爱发电为我发电"></a></p>

遇到问题，欢迎在[对应仓库](https://github.com/jhihhe?tab=repositories)提交 Issue，附上系统版本、工具版本和复现步骤。反馈 Doula 时，请一并注明抖音的下载渠道和版本码。

<img src="assets/footer.svg" width="100%" alt="@Jhihhe">
