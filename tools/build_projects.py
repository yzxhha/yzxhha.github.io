#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 yzxhha.github.io/projects 子站。

用法：python3 tools/build_projects.py
输出：projects/index.html 与 projects/<slug>/index.html
内容（版本号、许可、下载地址）取自各仓库的 README 与 Releases，改动后重跑即可。
"""
import datetime
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
YEAR = datetime.date.today().year
SITE = "https://yzxhha.dpdns.org"
GH = "https://github.com/yzxhha"

# ---------------------------------------------------------------- 项目数据
PROJECTS = [
    {
        "slug": "douya-html-studio",
        "name": "Douya HTML Studio",
        "sub": "豆芽HTML编辑器",
        "mono": "HS",
        "tone": "blue",
        "version": "v6.0.0",
        "license": "MIT",
        "platform_zh": "Windows 10/11 · Android 7.0+",
        "platform_en": "Windows 10/11 · Android 7.0+",
        "lang_zh": "中文版 / 英文版（两个独立程序）",
        "lang_en": "Chinese & English editions (two separate apps)",
        "updated": "2027-01-01",
        "tagline_zh": "拖拽式可视化 HTML 编辑器：34 种模块、能做成整站、画布上能拉参考线，导出零依赖的单页或整站 ZIP。",
        "tagline_en": "A drag-and-drop visual HTML builder: 34 modules, whole multi-page sites, rulers and guides — exporting zero-dependency pages or a zipped site.",
        "overview_zh": [
            "面向不写代码的人。左边是 34 种模块，右边是画布：拖上去、双击改字、挑样式和入场动画，点「导出页面」就得到一个文件 —— 内联 CSS、几行 JS、不请求任何外部资源；要整站就导出 ZIP，页面之间的链接已经接好。",
            "画布带标尺与参考线，可以多选对齐、等距分布、成组复制，草稿最多存 10 个命名快照随时回滚；10 套模板起手，改完的配色能存成「我的主题」并在另一台机器导入。编辑器自带本地回环 HTTP 服务器，草稿自动存进 localStorage：不联网、不上传、没有账号，也没有遥测。",
        ],
        "overview_en": [
            "Built for people who don't write code. Thirty-four module types on the left, a canvas on the right: drag it in, double-click to type, pick a style and an entrance animation, hit Export — and you get one file with inline CSS, a few lines of JS and zero external requests. Building a site? Export a ZIP with the page links already wired.",
            "The canvas has rulers and guides, multi-select with six-way alignment and even distribution, grouping and grouped copy, plus up to ten named snapshots you can roll back to. Ten templates to start from, and a restyled palette can be saved as your own theme and imported on another machine. The editor ships a loopback HTTP server and autosaves drafts to localStorage: no network, no upload, no account, no telemetry.",
        ],
        "features": [
            (
                "34 种模块 + 搜索框：新增图表（SVG 自绘）、价格表、选项卡、折叠面板、倒计时、评价卡、团队、步骤条、表单、二维码（浏览器内算真矩阵）、时间线、页脚、回到顶部、图标库、代码块",
                "34 module types plus a search box, including charts drawn as inline SVG, pricing tables, tabs, accordions, countdowns, testimonials, team, steps, forms, a real Version-3 QR matrix computed in the browser, timelines, footers, back-to-top, an icon library and code blocks",
            ),
            (
                "多选与排版：Shift 点选或空白处框选，六向对齐、等距分布、Ctrl+G 成组、整组复制粘贴；图层列表可拖行改层级",
                "Multi-select and layout: shift-click or marquee-select, six-way alignment, even distribution, Ctrl+G grouping, grouped copy and paste, and drag-to-restack rows in the layers panel",
            ),
            (
                "标尺、参考线与快照：从标尺拖出参考线并吸附，双击删除；草稿最多存 10 个命名快照，随时回滚",
                "Rulers, guides and snapshots: drag a guide out of the ruler and snap to it, double-click to delete it, and keep up to ten named snapshots to roll back to",
            ),
            (
                "看得见的历史：历史面板按名字列出最近操作（「添加图表」「移动按钮」），状态栏显示还能撤销几步，更多菜单里有快捷键说明",
                "Visible history: a panel lists recent steps by name (\"Added chart\", \"Moved button\"), the status bar shows how many undos remain, and a shortcuts sheet lives in the More menu",
            ),
            (
                "12 种入场动画：淡入、上下左右滑动、缩放、旋转、翻转、模糊等，可调时长、延时、缓动、循环，按加载或滚动触发，画布内可直接试播",
                "12 entrance animations: fade, slide, zoom, rotate, flip, blur and more — duration, delay, easing and loop, triggered on load or on scroll, previewable on the canvas",
            ),
            (
                "我的主题与 10 套模板：空白、产品落地页、个人主页、活动报名、作品集、博客、数据看板、新品发布、定价、关于我们；改完的配色可存成自己的主题并导出 / 导入 JSON",
                "My themes and ten templates: blank, product landing, profile, event signup, portfolio, blog, dashboard, launch, pricing and about — restyle a preset, save it under your own name, export or import the set as JSON",
            ),
            (
                "多页面站点：新增 / 复制 / 改名 / 删除页面，每页独立画布，可加一页 390 宽手机版，导出整站 ZIP（index.html、page-2.html …）且链接已接好",
                "Multi-page sites: add, duplicate, rename and delete pages, each with its own canvas; add a 390 px phone page and export the whole site as a ZIP with the links already wired",
            ),
            (
                "导出更稳：导出前自检（空文本、图片没选文件、元素跑出画布、页面标题空着），确认页可切深色底看对比度，可选压缩导出（小 10~20%），附部署说明",
                "Tighter export: a pre-flight self-check for empty text, images with no file or URL, elements hanging off the canvas and blank page titles; a dark switch in the confirm screen to check contrast; an optional compressed export 10–20 % smaller",
            ),
        ],
        "steps": [
            ("安装：Windows 走安装程序（逐用户安装，不需要管理员），安卓直接装 APK；从 v1.0.x 升上来的安卓用户要先卸载再装，其余直接覆盖，草稿与项目都保留。", "Install: run the Windows setup (per-user, no admin rights) or the APK. Android users coming from 1.0.x must uninstall first; everyone else can install over the top and keep drafts and projects."),
            ("选起点：应用打开时画布上已有演示页，套一套模板，或从左侧拖模块、双击改字；要整站就新建页面，或加一页 390 宽的手机版。", "Pick a starting point: apply a template, or drag modules in and double-click any text. For a site, add pages — including a dedicated 390 px phone page."),
            ("导出：点「导出页面」先过一遍自检，单页落到 Windows 的下载目录或安卓的 Download/Douya HTML Studio，整站则导出 ZIP。", "Export: hit Export page, clear the self-check, and the file lands in Downloads (Windows) or Download/Douya HTML Studio (Android); a whole site exports as a ZIP."),
        ],
        "code": "cd desktop\npy launcher\\launcher.py                  # 不打包直接跑编辑器\npy -m pip install --upgrade pyinstaller\npwsh -File .\\build.ps1                    # 构建 Windows 安装程序",
        "downloads": [
            ("Windows 安装程序（中文，35.2 MB）", "Windows setup (Chinese, 35.2 MB)", "https://github.com/yzxhha/douya-html-studio/releases/download/v6.0.0/douya-html-studio-6.0.0-windows-setup.exe"),
            ("Windows 安装程序（英文，35.2 MB）", "Windows setup (English, 35.2 MB)", "https://github.com/yzxhha/douya-html-studio/releases/download/v6.0.0/douya-html-studio-6.0.0-en-windows-setup.exe"),
            ("Android APK（中文，0.3 MB）", "Android APK (Chinese, 0.3 MB)", "https://github.com/yzxhha/douya-html-studio/releases/download/v6.0.0/douya-html-studio-6.0.0-android.apk"),
            ("Android APK（英文，0.2 MB）", "Android APK (English, 0.2 MB)", "https://github.com/yzxhha/douya-html-studio/releases/download/v6.0.0/douya-html-studio-6.0.0-en-android.apk"),
        ],
        "shots": [
            ("../assets/shots/en-desktop-editor.jpg", "Windows 编辑器主界面", "Windows editor", ""),
            ("../assets/shots/en-desktop-panel.jpg", "右侧属性面板", "Properties inspector", ""),
            ("../assets/shots/en-desktop-dark.jpg", "深色编辑器主题（画布保持白色）", "Dark editor theme, canvas stays white", ""),
            ("../assets/shots/en-android-editor.jpg", "安卓版：手机上的拖拽与导出", "Android build: edit and export on a phone", "phone"),
        ],
        "limits": [
            ("画布按 1200px 桌面宽度设计、导出时整体缩放；「每个元素单独设断点」没有做 —— 想要真正的手机版排版，请加一页 390 宽页面。", "The canvas is designed at 1200 px and scales as a whole on export; per-element breakpoints are not implemented — add a dedicated 390 px page for a hand-tuned mobile layout."),
            ("Windows 版依赖本机已安装的 Edge 或 Chrome，不自带浏览器内核。", "The Windows build relies on an installed Edge or Chrome; it does not bundle a browser engine."),
            ("APK 自签名、未上架任何应用商店，部分设备需要打开「允许安装未知应用」。", "The APK is self-signed and on no store; some devices need the install-unknown-apps permission."),
            ("v1.0.x 的安卓包用了另一套签名密钥，从那个版本升级需要先卸载（项目文件请先导出）。", "The 1.0.x APK was signed with a different key, so upgrading from it requires an uninstall first — export your projects before you do."),
        ],
    },
    {
        "slug": "douya-sdr-suite",
        "name": "douya-sdr-suite",
        "sub": "豆芽SDR套件",
        "mono": "SS",
        "tone": "purple",
        "version": "v1.0.2",
        "license": "MIT",
        "platform_zh": "Windows 10/11 x64 · Android 7.0+",
        "platform_en": "Windows 10/11 x64 · Android 7.0+",
        "lang_zh": "简体中文 / English（四级切换）",
        "lang_en": "Simplified Chinese / English",
        "updated": "2027-01-01",
        "tagline_zh": "跨平台 SDR 全功能套件：17 个模块、8 类解码器、32 款内置设备，桌面与安卓共用同一套 C 语言 DSP 核心。",
        "tagline_en": "A cross-platform SDR toolkit: 17 modules, 8 decoder families and 32 built-in devices over one shared C DSP core.",
        "overview_zh": [
            "完全独立的软件定义无线电工作台，目标是把 SDRSharp、HDSDR、SDR++、SDRAngel、GQRX、CubicSDR 的主要能力合到一处：频谱、瀑布、解调、解码、录放、地图、卫星、插件都在同一个界面里。",
            "Windows 版是 Python 3.10+ 的 tkinter + matplotlib 桌面程序，安卓版是 Kotlin + Jetpack Compose，通过 JNI 加载同一个 libdspcore —— 同一份解码和 DSP 逻辑，两端行为一致。1.0.2 是一次可用性专项：放大点击目标、左右栏都能滚动、面板不再被裁切，设备支持扩到「认得出就接得上」。",
        ],
        "overview_en": [
            "A standalone software-defined-radio workbench that pulls the main capabilities of SDRSharp, HDSDR, SDR++, SDRAngel, GQRX and CubicSDR into one window: spectrum, waterfall, demodulation, decoders, recording, maps, satellites and plugins.",
            "The Windows build is a Python 3.10+ tkinter + matplotlib app; the Android build is Kotlin + Jetpack Compose loading the same libdspcore over JNI — one copy of the decoding and DSP logic, identical behaviour on both sides. Version 1.0.2 is a usability pass: bigger hit targets, scrollable rails on both sides, no more clipped panels, and device support widened to \"if it is identifiable, it connects\".",
        ],
        "features": [
            (
                "界面可用性（1.0.2）：启动 / 停止 / 扫描 / 设备四个主按钮加大加高，「设备」常驻工具栏；左栏可竖向滚动，右栏 11 个功能页改成「面板下拉 + ◀ ▶」切换，每页自带滚动容器，参数控件不会再被右边吃掉",
                "Usability (1.0.2): the four main buttons are taller and easier to hit with Devices pinned to the toolbar; the left rail scrolls vertically, the eleven right-hand pages switch via a panel dropdown plus arrows, and each page scrolls inside itself so controls are never clipped",
            ),
            (
                "频谱与瀑布：FFT 频谱、五种平均、RBW/VBW、峰值搜索、滚轮缩放、拖动平移、框选放大、单击调谐；瀑布支持五种配色、速度 1~100、深度 64~2048，缩放时按真实像素重绘、不留白块",
                "Spectrum & waterfall: FFT display, five averaging modes, RBW/VBW, peak search, wheel zoom, drag pan, box zoom, click-to-tune; five waterfall palettes, speed 1–100, depth 64–2048, redrawn at real pixel size on resize with no white blocks",
            ),
            (
                "解调与 S 表：WFM/NFM/AM/USB/LSB/CW/RTTY/RAW，带宽、音频滤波、静噪、AGC、自动陷波；S 表条形与弧形双显示，峰值锁定与门限线",
                "Demodulation & S-meter: WFM/NFM/AM/USB/LSB/CW/RTTY/RAW with bandwidth, audio filters, squelch, AGC and auto-notch; bar and arc S-meter with peak hold and threshold",
            ),
            (
                "8 类解码器：RDS、POCSAG、ADS-B、ACARS、APRS、DCF77、气象传真、DMR/P25/D-STAR",
                "8 decoder families: RDS, POCSAG, ADS-B, ACARS, APRS, DCF77, weather fax, DMR/P25/D-STAR",
            ),
            (
                "设备覆盖：32 款内置型号（RTL-SDR 全系含 Nooelec/Terrratec、Airspy、HackRF、SDRplay RSP、LimeSDR、ADALM-PLUTO、bladeRF、Funcube、USRP B200/B210 等）+ 未收录设备自动归入「通用 SDR」交给 SoapySDR；Windows 走系统 PnP 枚举，插上即可见；另有 RTL-TCP 网络源，填 host:port 就能用树莓派或远端的 rtl_tcp",
                "Device coverage: 32 built-in models (RTL-SDR including Nooelec and Terrratec, Airspy, HackRF, SDRplay RSP, LimeSDR, ADALM-PLUTO, bladeRF, Funcube, USRP B200/B210 and more), unlisted devices fall back to a generic SoapySDR path, Windows enumerates through native PnP, and an RTL-TCP source turns any rtl_tcp host into a local radio",
            ),
            (
                "录放与 IQ：WAV 录制回放、变速与进度拖动；.cs16 IQ 落盘、元信息 JSON、频谱重绘、任意定位",
                "Recording & IQ: WAV record/playback with speed and scrubbing; .cs16 IQ capture with JSON metadata, spectrum redraw and arbitrary seek",
            ),
            (
                "地图与卫星：七图层地图、瓦片缓存、五色阶覆盖圈、KML/GeoJSON 导出；TLE 管理、含 J2 摄动的过境预报、自动调谐与自动 IQ 录制",
                "Maps & satellites: seven map layers, tile cache, five-step coverage rings, KML/GeoJSON export; TLE management, J2-perturbed pass prediction, auto-tune and auto-IQ",
            ),
            (
                "工程化：Q 语言 111 条、本地 Whisper 转写、信号热力图、10 段均衡与降噪、定时扫描、plugin.json 插件系统，151 项单元测试",
                "Engineering: 111 Q-codes, local Whisper transcription, signal heatmaps, 10-band EQ and noise reduction, scheduled scans, a plugin.json plugin system, 151 unit tests",
            ),
        ],
        "steps": [
            ("下载成品：Windows 版是单文件 exe，双击即出主界面；安卓版是 APK，传手机装好就能用。两个都内置运行时，不需要装 Python 或编译。", "Grab a build: a single-file exe on Windows, an APK on Android. Both bundle their runtime — no Python, no compiling."),
            ("接上设备：插好 RTL-SDR 等受支持的设备，软件会识别型号并隔离各自的配置。", "Plug in a supported device; the suite identifies the model and keeps per-device configuration separate."),
            ("从源码跑：装依赖后直接启动主程序；要改 DSP 就先编译 C 核心。", "From source: install requirements and launch the main program; compile the C core if you touch DSP."),
        ],
        "code": "pip install -r requirements.txt\ncd 源代码\npython 主程序/main_windows.py            # 加 --lang=en_US 切英文\ncd c核心 && make                         # 编译 libdspcore",
        "downloads": [
            ("Windows x64 单文件 exe（72.9 MB）", "Windows x64 single-file exe (72.9 MB)", "https://github.com/yzxhha/douya-sdr-suite/releases/download/v1.0.2/douya-sdr-suite-1.0.2-windows-x64.exe"),
            ("Android APK（18.3 MB）", "Android APK (18.3 MB)", "https://github.com/yzxhha/douya-sdr-suite/releases/download/v1.0.2/douya-sdr-suite-1.0.2-android.apk"),
        ],
        "shots": [],
        "limits": [
            ("需要自备受支持的 SDR 设备（如 RTL-SDR）才能收到信号，纯软件无法凭空产生 IQ 数据。", "You need a supported SDR (RTL-SDR and friends) to receive anything — the software cannot invent IQ data."),
            ("exe 里没有打包 libdspcore.dll，DSP 目前走纯 Python：功能一样，速度慢一些；要极致性能请自行编译 C 核心。安卓端本次只同步了版本号。", "The exe does not bundle libdspcore.dll, so DSP runs in pure Python: same features, slower; compile the C core yourself if you need top speed. The Android build only carries the version bump this round."),
            ("安卓工程未附带 gradle wrapper，且工程路径不能含中文，否则 AGP 会直接拒绝构建。", "The Android project ships without a gradle wrapper, and its path must not contain Chinese characters or AGP refuses to build."),
            ("exe 与 APK 未做代码签名，首次运行需要手动放行。", "The exe and APK are not code-signed, so the first launch needs a manual allow."),
        ],
    },
    {
        "slug": "esp32-sdr-console",
        "name": "ESP32 SDR Console",
        "sub": "ESP32 调谐控制台",
        "mono": "ES",
        "tone": "slate",
        "version": "v0.2.0",
        "license": "MIT",
        "platform_zh": "Windows（USB CDC 串口）",
        "platform_en": "Windows (USB CDC serial)",
        "lang_zh": "English",
        "lang_en": "English",
        "updated": "2026-12-29",
        "tagline_zh": "给 ESP32-S3 用的调谐控制台：设频率、模式、步进，管理预设，导出离线 HTML 报告。",
        "tagline_en": "A tuning console for ESP32-S3: set frequency, mode and step, keep local presets, export an offline HTML report.",
        "overview_zh": [
            "Windows 桌面端通过 USB CDC 串口把频率、模式、步进下发给 ESP32-S3；如果本机装了驱动和 pyrtlsdr，也能顺手改 RTL-SDR v6 的中心频率。",
            "定位是「把硬件旋钮搬到屏幕上」：预设存在本地，报告导出成离线 HTML，不依赖任何服务端。解调、频谱显示和音频播放不在这个项目范围内。",
        ],
        "overview_en": [
            "A native Windows console that sends frequency, mode and step to an ESP32-S3 over USB CDC serial; with local drivers and pyrtlsdr installed it can also retune an RTL-SDR v6.",
            "The point is to put the hardware knob on the screen: presets live locally, reports export to offline HTML, and nothing needs a server. Demodulation, spectrum display and audio playback are out of scope.",
        ],
        "features": [
            ("串口调谐：选定 COM 口后直接下发频率、模式与步进，界面即时回显", "Serial tuning: pick a COM port and push frequency, mode and step; the UI reflects it immediately"),
            ("本地预设：常用频点存成预设，随时切换", "Local presets: keep your usual frequencies and switch between them"),
            ("离线报告：当前状态导出成自包含 HTML，双击就能看", "Offline report: export the current state as self-contained HTML you can double-click"),
            ("可选 RTL-SDR 控制：装了驱动与 pyrtlsdr 后同步改中心频率", "Optional RTL-SDR control: with drivers and pyrtlsdr, retune the dongle's centre frequency"),
            ("文档齐全：源码、固件与英文说明都在仓库里", "Documented: source, firmware and English notes all live in the repo"),
        ],
        "steps": [
            ("下载 Setup.exe 安装桌面端，或用仓库里的源码直接跑。", "Install the desktop app from Setup.exe, or run it straight from the source tree."),
            ("插上 ESP32-S3，在界面里选串口，设好频率与模式。", "Plug in the ESP32-S3, choose the serial port, set frequency and mode."),
            ("需要留档就导出 HTML 报告，预设会自动保存在本地。", "Export an HTML report when you need a record; presets are stored locally."),
        ],
        "code": "",
        "downloads": [
            ("Windows 安装程序（11.7 MB）", "Windows setup (11.7 MB)", "https://github.com/yzxhha/esp32-sdr-console/releases/download/v0.2.0/Setup.exe"),
        ],
        "shots": [],
        "limits": [
            ("界面、导出的报告、源码注释与文档目前都是英文。", "The interface, exported reports, source comments and docs are currently English-only."),
            ("不含解调、频谱显示与音频播放，只做调谐控制。", "No demodulation, spectrum or audio playback — tuning control only."),
        ],
    },
    {
        "slug": "douya-freq-log",
        "name": "Douya Frequency Log",
        "sub": "豆芽守听日志",
        "mono": "FL",
        "tone": "teal",
        "version": "v1.0.0",
        "license": "MIT",
        "platform_zh": "Windows（离线桌面）",
        "platform_en": "Windows (offline desktop)",
        "lang_zh": "中文",
        "lang_en": "Chinese",
        "updated": "2026-12-29",
        "tagline_zh": "记录守听到的频率、呼号与信号强度，用筛选和热图回看整段守听历程。",
        "tagline_en": "Log the frequencies, callsigns and signal strengths you hear, then review the whole session with filters and heatmaps.",
        "overview_zh": [
            "给业余无线电学习者用的守听日志本：新增一条记录填频率、时间、信号、呼号/台站和备注；列表里按频率、呼号、日期组合筛选，点列头排序。",
            "列表下方是统计与热图，一眼能看出哪个频段、哪个时段最活跃。数据存本地，导出 JSON 备份，或者导出自包含的 HTML 离线报告，不需要网络和后端。",
        ],
        "overview_en": [
            "A listening log for people learning amateur radio: add a record with frequency, time, signal, callsign/station and notes; filter by frequency, callsign and date, and sort by clicking a column.",
            "Statistics and a heatmap sit under the list, so the busiest band and hour are obvious at a glance. Everything is local: export JSON for backup or a self-contained HTML report — no network, no backend.",
        ],
        "features": [
            ("结构化记录：频率、时间、信号强度、呼号 / 台站、备注一次填完", "Structured records: frequency, time, signal strength, callsign/station and notes in one entry"),
            ("组合筛选与排序：按频率、呼号、日期过滤，点列头切换排序", "Combined filters and sorting: filter by frequency, callsign or date and sort by any column"),
            ("统计与热图：列表下方直接看分布，找出最活跃的频段和时段", "Statistics and heatmap: spot the busiest band and hour right under the list"),
            ("JSON 备份：一键导出，换机器或误删都能恢复", "JSON backup: one-click export, restorable on another machine"),
            ("自包含 HTML 报告：单个文件，发给别人也能打开", "Self-contained HTML report: a single file anyone can open"),
            ("纯本地存储：日志放在 %LOCALAPPDATA%\\DouyaFreqLog\\logs.json，不联网", "Local-only storage: logs live in %LOCALAPPDATA%\\DouyaFreqLog\\logs.json, never online"),
        ],
        "steps": [
            ("下载 DouyaFreqLog-Setup.exe 安装，安装后的应用不需要 Python。", "Download and run DouyaFreqLog-Setup.exe; the installed app needs no Python."),
            ("从开始菜单启动，新增守听记录。", "Launch it from the Start menu and add a record."),
            ("筛选、排序、看热图，需要留档就导出 JSON 或 HTML。", "Filter, sort, read the heatmap, and export JSON or HTML when you need a record."),
        ],
        "code": "python -m pip install -r 源代码\\requirements.txt\npython -m unittest discover -s 测试 -v\n# 构建 EXE 与安装程序的完整步骤见 文档/README.md",
        "downloads": [
            ("Windows 安装程序（11.6 MB）", "Windows setup (11.6 MB)", "https://github.com/yzxhha/douya-freq-log/releases/download/v1.0.0/DouyaFreqLog-Setup.exe"),
        ],
        "shots": [],
        "limits": [],
    },
    {
        "slug": "python-packaging-tool",
        "name": "Fully automatic Python packaging tool",
        "sub": "Python 打包工作台",
        "mono": "PT",
        "tone": "amber",
        "version": "",
        "license": "",
        "platform_zh": "Windows / macOS / Linux",
        "platform_en": "Windows / macOS / Linux",
        "lang_zh": "中文",
        "lang_en": "Chinese",
        "updated": "2026-11-07",
        "tagline_zh": "黑色系桌面打包工作台：粒子动画首页、一键 PyInstaller 构建、ZIP/TAR 多格式归档。",
        "tagline_en": "A dark desktop packaging workbench: particle welcome screen, one-click PyInstaller builds, ZIP/TAR archiving.",
        "overview_zh": [
            "把「打包」做成一个工作台的小工具。启动是深黑背景 + 蓝色粒子网络的动画首页，点进去就是构建设置：选单文件或目录模式构建可执行程序，也可以把整个项目打成 ZIP、TAR.GZ、TAR.BZ2、TAR.XZ。",
            "构建在后台跑，日志实时刷到界面，输出目录可以自己选。粒子数量固定、动画帧只更新已有图元，所以主页动画不会吃掉性能。",
        ],
        "overview_en": [
            "A small workbench that makes packaging its own job. It opens on a dark welcome screen with a blue particle network, then drops you into build settings: build an executable in one-file or one-folder mode, or archive the whole project as ZIP, TAR.GZ, TAR.BZ2 or TAR.XZ.",
            "Builds run in the background with live logs and a directory you pick. The particle count is fixed and each frame only updates existing canvas items, so the welcome animation stays cheap.",
        ],
        "features": [
            ("PyInstaller 构建：单文件与目录两种模式，当前平台直接出可执行程序", "PyInstaller builds: one-file or one-folder, producing an executable for the current platform"),
            ("四种归档：ZIP、TAR.GZ、TAR.BZ2、TAR.XZ 覆盖常见分发场景", "Four archive formats: ZIP, TAR.GZ, TAR.BZ2, TAR.XZ"),
            ("后台构建与实时日志：入口扫描、构建过程都在界面里看得到", "Background builds with live logs: entry scanning and build output in the UI"),
            ("输出目录可选：构建完直接落到指定位置", "Pick the output directory and the build lands there"),
            ("轻量动画：粒子与连线只创建一次，帧内只更新既有图元，日志行数有上限", "Cheap animation: particles and links are created once, frames only update existing items, and log lines are capped"),
        ],
        "steps": [
            ("装好 Python 3.10+ 与 Tkinter，克隆仓库。", "Install Python 3.10+ with Tkinter and clone the repo."),
            ("运行 python gui.py 打开工作台，选项目目录与构建模式。", "Run python gui.py, pick a project directory and a build mode."),
            ("等日志跑完，产物出现在你选的输出目录。", "When the log finishes, the build is in the output directory you chose."),
        ],
        "code": "python gui.py                            # 启动打包工作台\npython -m unittest discover -s tests -v   # 跑测试",
        "downloads": [],
        "shots": [],
        "limits": [
            ("Windows 的 exe 要在 Windows 上构建，跨平台交叉打包不在支持范围。", "Windows executables must be built on Windows; cross-platform builds are out of scope."),
            ("PyInstaller 会分析并打包项目代码，只对可信项目使用。", "PyInstaller analyses and bundles project code — only use it on projects you trust."),
            ("分享归档前先检查里面有没有密钥或敏感文件。", "Check archives for keys or secrets before sharing them."),
            ("仓库暂未附许可证文件。", "The repository does not ship a license file yet."),
        ],
    },
    {
        "slug": "drosophila-brain-cells-ai",
        "name": "Drosophila Brain Cell AI",
        "sub": "果蝇脑细胞 AI",
        "mono": "BA",
        "tone": "ghost",
        "version": "",
        "license": "MIT",
        "platform_zh": "Windows / macOS / Linux（本地运行）",
        "platform_en": "Windows / macOS / Linux (local)",
        "lang_zh": "中文",
        "lang_en": "Chinese",
        "updated": "2026-09-30",
        "tagline_zh": "本地可运行的果蝇脑细胞 AI 模板：CSV 表达矩阵、公开模型或本地权重，都能接。",
        "tagline_en": "A locally runnable Drosophila brain-cell AI template: CSV expression matrices, public models or local weights all plug in.",
        "overview_zh": [
            "一个可插拔的开源模板：用公开的果蝇脑细胞数据与公开模型接口，在自己电脑上搭一条推理流程，跑通之后按需替换模型或数据。仓库不附带大模型权重，所以克隆下来不会几百兆。",
            "默认 demo 用细胞 marker 的规则建模演示整条链路，装完就能运行；换成真实的表达矩阵、Hugging Face 公开模型或本地 .pt/.pkl/.onnx 权重，只改 app.py 里的加载逻辑。",
        ],
        "overview_en": [
            "A pluggable open-source template: wire public Drosophila cell data to public model interfaces and run the pipeline on your own machine, then swap models or data as you go. No model weights are bundled, so a clone stays small.",
            "The default demo models cell markers by rule to exercise the whole path and runs right after install; swap in real expression matrices, a Hugging Face model or local .pt/.pkl/.onnx weights by changing the loader in app.py.",
        ],
        "features": [
            ("本地可运行：不依赖服务器，装完依赖就能跑 demo", "Runs locally: no server, and the demo works right after installing requirements"),
            ("CSV 表达矩阵：直接喂自己的单细胞表达数据", "CSV matrices: feed your own single-cell expression data"),
            ("可插拔模型：Hugging Face 公开模型、本地 .pt/.pkl/.onnx 权重都能接", "Pluggable models: Hugging Face repos or local .pt/.pkl/.onnx weights"),
            ("输出可读：细胞类型预测、每个样本的置信度、模型来源说明", "Readable output: cell-type predictions, per-sample confidence and the model source"),
            ("适合二次开发：科研原型、教学演示、数据分析都能拿它起步", "Made to extend: a starting point for research prototypes, teaching demos and data analysis"),
        ],
        "steps": [
            ("建虚拟环境并装依赖。", "Create a virtual environment and install requirements."),
            ("跑默认 demo 确认链路通。", "Run the default demo to confirm the pipeline works."),
            ("换成自己的数据或模型：--input 指 CSV，--hf-repo 指公开模型，--model-path 指本地权重。", "Point it at your own data or model: --input for CSV, --hf-repo for a public model, --model-path for local weights."),
        ],
        "code": "python -m venv .venv && source .venv/bin/activate\npip install -r requirements.txt\npython app.py --demo                     # 默认演示\npython app.py --input data/example_cell_expression.csv\npython app.py --hf-repo your-org/your-drosophila-model",
        "downloads": [],
        "shots": [],
        "limits": [
            ("仓库不含大型模型权重，需要自己准备或从公开仓库拉取。", "No large model weights are bundled; bring your own or pull a public one."),
            ("默认 demo 是规则建模演示，不是训练好的科研级分类器。", "The default demo is rule-based and meant to show the pipeline, not to be a trained research classifier."),
            ("使用第三方数据或模型时，要遵守它们各自的许可。", "Third-party data and models keep their own licenses."),
        ],
    },
]

# 排序：最近更新的在前
PROJECTS.sort(key=lambda p: p["updated"], reverse=True)


# ---------------------------------------------------------------- 片段工具
def esc(text):
    return html.escape(text, quote=False)


def badge(text, extra=""):
    return '<span class="badge %s">%s</span>' % (extra, esc(text))


def bi_badge(zh, en, extra=""):
    return '<span class="badge %s"><span class="en">%s</span><span class="zh">%s</span></span>' % (
        extra,
        esc(en),
        esc(zh),
    )


def bilingual(zh, en, tag="span", cls=""):
    cls_attr = ' class="%s"' % cls if cls else ""
    return (
        "<%s%s><span class=\"en\">%s</span><span class=\"zh\">%s</span></%s>"
        % (tag, cls_attr, esc(en), esc(zh), tag)
    )


def code_block(code):
    if not code:
        return ""
    lines = []
    for line in code.split("\n"):
        if "#" in line:
            body, comment = line.split("#", 1)
            lines.append(
                esc(body) + '<span class="c">#%s</span>' % esc(comment)
            )
        else:
            lines.append(esc(line))
    return '<pre class="code-block"><code>%s</code></pre>' % "\n".join(lines)


def head(title_zh, title_en, desc, canonical, depth):
    """depth：相对站点根的层级，项目详情页为 2，总览页为 1。"""
    css = "/assets/style.css?v=11"
    p_css = "/projects/assets/projects.css?v=10"
    p_js = "/projects/assets/projects.js?v=6"
    return """<!DOCTYPE html>
<html lang="zh-CN" data-lang="zh" data-title-zh="%(tz)s" data-title-en="%(te)s">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>%(tz)s</title>

    <meta name="description" content="%(desc)s">
    <meta name="author" content="yzxhha">
    <meta name="theme-color" content="#ffffff">
    <meta name="color-scheme" content="light">
    <link rel="canonical" href="%(canonical)s">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="yzxhha">
    <meta property="og:title" content="%(tz)s">
    <meta property="og:description" content="%(desc)s">
    <meta property="og:url" content="%(canonical)s">
    <meta property="og:image" content="https://yzxhha.dpdns.org/assets/og.png">
    <meta name="twitter:card" content="summary_large_image">

    <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
    <link rel="stylesheet" href="%(css)s">
    <link rel="stylesheet" href="%(pcss)s">
</head>
<body>
    <header class="site-header">
        <div class="wrap header-inner">
            <a class="brand" href="/index.html" aria-label="返回首页">
                <span class="brand-avatar" aria-hidden="true"><img src="/assets/avatar.png" alt="yzxhha 的 GitHub 头像" width="36" height="36"></span>
                <span class="brand-name">yzxhha</span>
            </a>

            <nav class="nav" aria-label="主导航">
                <a href="/projects.html"><span class="zh">项目</span><span class="en">Projects</span></a>
                <a href="/about.html"><span class="zh">关于</span><span class="en">About</span></a>
                <a href="/skills.html"><span class="zh">技能</span><span class="en">Skills</span></a>
                <a href="/log.html"><span class="zh">记录</span><span class="en">Log</span></a>
                <a href="/contact.html"><span class="zh">联系</span><span class="en">Contact</span></a>
            </nav>

            <div class="header-tools">
                <a class="gh" href="https://github.com/yzxhha" target="_blank" rel="noopener">
                    <svg viewBox="0 0 16 16" width="17" height="17" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8a8 8 0 0 0 5.47 7.59c.4.07.55-.17.55-.38l-.01-1.34c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.23 1.88.87 2.34.67.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.03 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48l-.01 2.2c0 .21.14.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>
                    <span>GitHub</span>
                </a>
                <button class="lang-btn" id="langBtn" type="button" aria-label="切换语言 / Switch language">EN</button>
            </div>
        </div>
    </header>
""" % {
        "tz": esc(title_zh),
        "te": esc(title_en),
        "desc": esc(desc),
        "canonical": canonical,
        "css": css,
        "pcss": p_css,
    }


def foot():
    return f"""
    <footer class="site-footer">
        <div class="wrap">
            <div class="footer-grid">
                <div class="footer-col footer-brand">
                    <a class="brand" href="/"><span class="dot" aria-hidden="true"></span><span class="brand-name">yzxhha</span></a>
                    <p>
                        <span class="zh">零依赖 · 离线优先 · 全部 MIT</span>
                        <span class="en">Zero dependencies · offline first · all MIT</span>
                    </p>
                </div>

                <div class="footer-col">
                    <h4><span class="zh">站点</span><span class="en">Site</span></h4>
                    <ul>
                        <li><a href="/projects.html"><span class="zh">项目</span><span class="en">Projects</span></a></li>
                        <li><a href="/projects.html"><span class="zh">项目总览</span><span class="en">All projects</span></a></li>
                        <li><a href="/about.html"><span class="zh">关于</span><span class="en">About</span></a></li>
                        <li><a href="/log.html"><span class="zh">更新记录</span><span class="en">Log</span></a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4><span class="zh">项目</span><span class="en">Projects</span></h4>
                    <ul>
                        <li><a href="/projects/douya-html-studio/">Douya HTML Studio</a></li>
                        <li><a href="/projects/douya-sdr-suite/">douya-sdr-suite</a></li>
                        <li><a href="/projects/esp32-sdr-console/">esp32-sdr-console</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4><span class="zh">联系</span><span class="en">Contact</span></h4>
                    <ul>
                        <li><a href="/contact.html"><span class="zh">联系方式</span><span class="en">Contact</span></a></li>
                        <li><a href="https://github.com/yzxhha" target="_blank" rel="noopener">GitHub</a></li>
                        <li><a href="https://space.bilibili.com/3632319273371997" target="_blank" rel="noopener">Bilibili</a></li>
                    </ul>
                </div>
            </div>

            <div class="footer-meta">
                <span><span class="zh">站点</span><span class="en">Site</span> <b>yzxhha.dpdns.org</b></span>
                <span><span class="zh">托管</span><span class="en">Hosted</span> <b>Cloudflare Pages</b></span>
                <span><span class="zh">协议</span><span class="en">Licence</span> <b>MIT</b></span>
                <span><span class="zh">构建</span><span class="en">Build</span> <b><span class="zh">零依赖静态站</span><span class="en">zero-dependency static</span></b></span>
                <span><span class="zh">更新</span><span class="en">Updated</span> <b>{YEAR}-01-01</b></span>
            </div>

            <div class="footer-bottom">
                <p>
                    &copy; {YEAR} yzxhha
                    <span class="sep">·</span>
                    <span class="zh">零依赖构建 · 托管于 Cloudflare Pages</span>
                    <span class="en">Zero-dependency build · hosted on Cloudflare Pages</span>
                </p>
                <p class="footer-links">
                    <a href="https://github.com/yzxhha/yzxhha.github.io" target="_blank" rel="noopener">
                        <span class="zh">本站源码</span><span class="en">View source</span>
                    </a>
                    <span class="sep">·</span>
                    <a href="/"><span class="zh">回到首页</span><span class="en">Back home</span></a>
                </p>
            </div>
        </div>
    </footer>

    <script src="/projects/assets/projects.js?v=6" defer></script>
</body>
</html>
"""


def hero_cover(project):
    if project["shots"]:
        src, cap_zh, cap_en, wide = project["shots"][0]
        return (
            '<figure class="hero-cover"><img src="%s" alt="%s" width="1280" height="762" '
            'loading="eager" decoding="async"></figure>'
            % (src, esc(project["name"] + " screenshot"))
        )
    return """<div class="hero-cover"><div class="cover-art tone-%s">
        <span class="big" aria-hidden="true">%s</span>
        <span class="cap">%s</span>
    </div></div>""" % (project["tone"], project["mono"], esc(project["name"]))


def render_detail(p):
    path = "/projects/%s/" % p["slug"]
    canonical = SITE + path
    title_zh = "%s · %s" % (p["name"], p["sub"])
    title_en = p["name"]
    desc = p["tagline_zh"]

    badges = []
    if p["version"]:
        badges.append(badge(p["version"], "is-version"))
    if p["license"]:
        badges.append(badge(p["license"]))
    badges.append(bi_badge(p["platform_zh"], p["platform_en"]))
    badges.append(bi_badge(p["lang_zh"], p["lang_en"]))
    if not p["version"]:
        badges.insert(0, bi_badge("未发布版本", "unreleased", "is-muted"))

    actions = []
    if p["downloads"]:
        actions.append(
            '<a class="btn btn-primary" href="https://github.com/yzxhha/%s/releases/latest" target="_blank" rel="noopener">'
            '<span class="en">Download</span><span class="zh">下载</span></a>' % p["slug"]
        )
    actions.append(
        '<a class="btn" href="%s/%s" target="_blank" rel="noopener">'
        '<span class="en">Source on GitHub</span><span class="zh">GitHub 源码</span></a>' % (GH, p["slug"])
    )
    if p["version"]:
        actions.append(
            '<a class="btn" href="https://github.com/yzxhha/%s/releases" target="_blank" rel="noopener">'
            '<span class="en">Releases</span><span class="zh">版本列表</span></a>' % p["slug"]
        )

    feat_items = "\n".join(
        "            <li><span class=\"en\">%s</span><span class=\"zh\">%s</span></li>" % (esc(en), esc(zh))
        for zh, en in p["features"]
    )

    steps_html = ""
    if p["steps"]:
        items = "\n".join(
            "            <li><span class=\"en\">%s</span><span class=\"zh\">%s</span></li>" % (esc(en), esc(zh))
            for zh, en in p["steps"]
        )
        steps_html = """
        <h2><span class="en">How to start</span><span class="zh">怎么开始</span></h2>
        <ol class="steps">
%s
        </ol>""" % items

    download_html = ""
    if p["downloads"]:
        rows = "\n".join(
            "            <li><a href=\"%s\" target=\"_blank\" rel=\"noopener\"><span class=\"en\">%s</span>"
            "<span class=\"zh\">%s</span> ↓</a></li>" % (url, esc(en), esc(zh))
            for zh, en, url in p["downloads"]
        )
        download_html = """
        <h2><span class="en">Download</span><span class="zh">下载</span></h2>
        <ul class="other-list">
%s
        </ul>""" % rows

    shots_html = ""
    if len(p["shots"]) > 1:
        figs = []
        for src, czh, cen, klass in p["shots"][1:]:
            figs.append(
                """            <figure class="%s">
                <img src="%s" alt="%s" loading="lazy" decoding="async">
                <figcaption><span class="en">%s</span><span class="zh">%s</span></figcaption>
            </figure>""" % (klass, src, esc(cen), esc(cen), esc(czh))
            )
        shots_html = """
        <h2><span class="en">Screenshots</span><span class="zh">截图</span></h2>
        <div class="shots">
%s
        </div>""" % "\n".join(figs)

    limits_html = ""
    if p["limits"]:
        items = "\n".join(
            "            <li><span class=\"en\">%s</span><span class=\"zh\">%s</span></li>" % (esc(en), esc(zh))
            for zh, en in p["limits"]
        )
        limits_html = """
        <h2><span class="en">Known limits</span><span class="zh">已知限制</span></h2>
        <ul class="feat">
%s
        </ul>""" % items

    overview = "\n".join(
        "        <p><span class=\"en\">%s</span><span class=\"zh\">%s</span></p>" % (esc(en), esc(zh))
        for zh, en in zip(p["overview_zh"], p["overview_en"])
    )

    others = [q for q in PROJECTS if q["slug"] != p["slug"]][:4]
    other_rows = "\n".join(
        "            <li><a href=\"/projects/%s/\"><span><span class=\"en\">%s</span>"
        "<span class=\"zh\">%s</span></span><span class=\"v\">%s</span></a></li>"
        % (q["slug"], esc(q["name"]), esc(q["sub"]), esc(q["version"] or "—"))
        for q in others
    )

    lic_zh = p["license"] or "未声明"
    lic_en = p["license"] or "none"
    meta_rows = [
        ("版本", "Version", p["version"] or "—", p["version"] or "—"),
        ("许可", "License", lic_zh, lic_en),
        ("平台", "Platform", p["platform_zh"], p["platform_en"]),
        ("界面语言", "Interface", p["lang_zh"], p["lang_en"]),
        ("最近更新", "Updated", p["updated"], p["updated"]),
    ]
    meta_html = "\n".join(
        '                <div><dt><span class="en">%s</span><span class="zh">%s</span></dt>'
        '<dd><span class="en">%s</span><span class="zh">%s</span></dd></div>'
        % (esc(k_en), esc(k_zh), esc(v_en), esc(v_zh))
        for k_zh, k_en, v_zh, v_en in meta_rows
    )

    body = """    <main>
        <section class="p-hero">
            <div class="wrap">
                <a class="crumb" href="/projects/">← <span class="en">All projects</span><span class="zh">全部项目</span></a>

                <div class="hero-grid">
                    <div class="hero-copy">
                        <h1><span class="ico" aria-hidden="true">%(emoji)s</span>%(name)s</h1>
                        <p class="p-tagline">%(tagline)s</p>
                        <div class="badges">
                            %(badges)s
                        </div>
                        <div class="hero-actions">
                            %(actions)s
                        </div>
                    </div>

                    %(cover)s
                </div>
            </div>
        </section>

        <section class="wrap p-body">
            <article class="p-main">
                <h2><span class="en">Overview</span><span class="zh">概览</span></h2>
%(overview)s

                <h2><span class="en">Highlights</span><span class="zh">亮点</span></h2>
                <ul class="feat">
%(feats)s
                </ul>

                %(shots)s
                %(download)s
                %(steps)s

                %(code)s

                %(limits)s
            </article>

            <aside class="p-side">
                <div class="card">
                    <h3><span class="en">Details</span><span class="zh">项目信息</span></h3>
                    <dl class="meta-list">
%(meta)s
                    </dl>
                </div>

                <div class="card">
                    <h3><span class="en">Other projects</span><span class="zh">其他项目</span></h3>
                    <ul class="other-list">
%(others)s
                    </ul>
                </div>

                <div class="card">
                    <p>
                        <span class="en">Everything here is open source. Found a bug or want a feature? Open an issue on GitHub.</span>
                        <span class="zh">这里的项目全部开源。发现 bug 或想要新功能，去 GitHub 提 issue 就行。</span>
                    </p>
                    <p style="margin-top:8px">
                        <a href="%(repo)s/issues" target="_blank" rel="noopener">
                            <span class="en">Open an issue →</span>
                            <span class="zh">提一个 issue →</span>
                        </a>
                    </p>
                </div>
            </aside>
        </section>
    </main>
""" % {
        "emoji": p["mono"],
        "name": esc(p["name"]),
        "tagline": bilingual(p["tagline_zh"], p["tagline_en"]),
        "badges": "\n                            ".join(badges),
        "actions": "\n                            ".join(actions),
        "cover": hero_cover(p),
        "overview": overview,
        "feats": feat_items,
        "shots": shots_html,
        "download": download_html,
        "steps": steps_html,
        "code": code_block(p["code"]),
        "limits": limits_html,
        "meta": meta_html,
        "others": other_rows,
        "repo": GH + "/" + p["slug"],
    }

    return head(title_zh, title_en, desc, canonical, 2) + body + foot()


def render_index():
    canonical = SITE + "/projects/"
    title_zh = "所有项目 · yzxhha"
    title_en = "All projects · yzxhha"
    desc = "yzxhha 的开源项目：豆芽HTML编辑器、豆芽SDR套件、守听日志、ESP32 调谐控制台、Python 打包工具、果蝇脑细胞 AI。"

    cards = []
    for p in PROJECTS:
        tags = []
        if p["version"]:
            tags.append(badge(p["version"], "is-version"))
        if p["license"]:
            tags.append('<span class="chip">%s</span>' % esc(p["license"]))
        cards.append(
            """            <article class="p-card">
                <div class="p-card-top">
                    <span class="mini tone-%s" aria-hidden="true">%s</span>
                    <h2><a href="/projects/%s/">%s</a></h2>
                </div>
                <p class="p-desc"><span class="en">%s</span><span class="zh">%s</span></p>
                <div class="tags">%s</div>
                <div class="p-foot">
                    <a href="/projects/%s/"><span class="en">Read more →</span><span class="zh">查看详情 →</span></a>
                    <span class="v">%s</span>
                </div>
            </article>"""
            % (
                p["tone"],
                p["mono"],
                p["slug"],
                esc(p["name"]),
                esc(p["tagline_en"]),
                esc(p["tagline_zh"]),
                "".join(tags),
                p["slug"],
                esc(p["updated"]),
            )
        )

    published = sum(1 for p in PROJECTS if p["version"])
    body = """    <main>
        <section class="overview-hero">
            <div class="wrap">
                <h1><span class="en">All projects</span><span class="zh">所有项目</span><span>.</span></h1>
                <p class="lead">
                    <span class="en">Six open-source projects, one rule: it has to run offline after a double-click. Desktop tools, a cross-platform SDR suite, phone apps and an ESP32 console.</span>
                    <span class="zh">六个开源项目，一条原则：双击就能离线运行。有桌面工具、跨平台 SDR 套件、手机应用，还有 ESP32 控制台。</span>
                </p>
                <div class="overview-stats">
                    <div class="stat"><b>%(count)s</b><span class="en">Projects</span><span class="zh">个项目</span></div>
                    <div class="stat"><b>%(pub)s</b><span class="en">Published releases</span><span class="zh">个已发布版本</span></div>
                    <div class="stat"><b>2</b><span class="en">Platforms shipped</span><span class="zh">个已发布平台</span></div>
                    <div class="stat"><b>MIT</b><span class="en">License</span><span class="zh">开源协议</span></div>
                </div>
            </div>
        </section>

        <section class="wrap">
            <div class="p-grid">
%(cards)s
            </div>
        </section>
    </main>
""" % {"count": len(PROJECTS), "pub": published, "cards": "\n".join(cards)}

    return head(title_zh, title_en, desc, canonical, 1) + body + foot()


def write_page(path, text):
    """写入页面，并把页脚版权年份换成当前年份。"""
    text = text.replace("&copy; 2026 yzxhha", "&copy; <span data-year>%d</span> yzxhha" % YEAR)
    path.write_text(text, encoding="utf-8")


REDIRECT = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>全部项目 · yzxhha</title>
    <link rel="canonical" href="https://yzxhha.dpdns.org/projects.html">
    <meta name="robots" content="noindex,follow">
    <meta http-equiv="refresh" content="0; url=/projects.html">
</head>
<body style="font-family:system-ui,sans-serif;padding:40px">
    <p>项目总览已移到 <a href="/projects.html">/projects.html</a>。</p>
    <script>location.replace("/projects.html");</script>
</body>
</html>
"""


def main():
    out = ROOT / "projects"
    write_page(out / "index.html", REDIRECT)
    for p in PROJECTS:
        d = out / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        write_page(d / "index.html", render_detail(p))
    print("生成 %d 个项目页 + 1 个总览页" % len(PROJECTS))


if __name__ == "__main__":
    main()
