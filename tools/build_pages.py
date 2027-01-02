# -*- coding: utf-8 -*-
"""
把原来的单页 index.html 拆分并升级为多页面站点（零依赖，纯手写 HTML/CSS/JS）。
运行：python3 tools/build_pages.py
产物：index / projects / about / skills / log / contact 六个页面 + 统一顶栏页脚。
"""
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEGACY = ROOT / "tools" / "_legacy_index.html"
if not LEGACY.exists():  # 第一次运行时把旧单页留档，之后都从留档重新生成
    LEGACY.write_text((ROOT / "index.html").read_text(encoding="utf-8"), encoding="utf-8")
SRC = LEGACY.read_text(encoding="utf-8")

# ---------------------------------------------------------------- 1. 切块
MARKERS = ["顶栏", "首屏", "数据条", "精选", "项目", "关于", "技能", "记录", "常见问题", "联系", "页脚"]


def marker_line(name):
    for i, line in enumerate(SRC.split("\n")):
        if line.strip().startswith("<!-- ===== " + name):
            return i
    raise SystemExit("找不到标记：" + name)


def cut(name):
    """取出某个标记之后、下一个标记之前的整段 HTML"""
    lines = SRC.split("\n")
    start = marker_line(name) + 1
    end = len(lines)
    for other in MARKERS:
        if other == name:
            continue
        try:
            pos = marker_line(other)
        except SystemExit:
            continue
        if pos > start:
            end = min(end, pos)
    if name == "联系":
        end = min(end, marker_line("页脚"))
    block = "\n".join(lines[start:end]).rstrip()
    return block


HERO = cut("首屏")
STATS = cut("数据条")
FEATURED = cut("精选")
PROJECTS = cut("项目")
ABOUT = cut("关于")
SKILLS = cut("技能")
LOG = cut("记录").replace('<ol class="timeline">', '''<ol class="timeline">
                    <li class="reveal">
                        <time>2027-01-02</time>
                        <h4><span class="zh">站点改版 v11：六页面拆分 + 春节皮肤</span><span class="en">Site v11: six pages and a spring skin</span></h4>
                        <p>
                            <span class="zh">单页拆成首页 / 项目 / 关于 / 技能 / 记录 / 联系六个页面；换成官方配色，加入鼠标粒子拖尾、除夕倒计时、封面图与装饰层。</span>
                            <span class="en">The single page became six; the palette switched to GitHub official colours, with cursor particles, a New Year countdown, a locally rendered cover and a decoration layer.</span>
                        </p>
                    </li>
''', 1)
FAQ = cut("常见问题")
CONTACT_OLD = cut("联系")

# ---------------------------------------------------------------- 2. 内容修正
# 2.1 Now 列表：删掉已完成的那条（站点已迁到 Cloudflare Pages）
NOW_ITEM_OLD = re.search(
    r"\n\s*<li>\s*\n\s*<span class=\"zh\">把站点从 GitHub Pages.*?</li>", ABOUT, re.S)
NOW_CARD = re.search(r'<aside class="card now-card reveal">.*?</aside>', ABOUT, re.S)
NOW_HTML = NOW_CARD.group(0) if NOW_CARD else ""
if NOW_ITEM_OLD:
    NOW_HTML = NOW_HTML.replace(NOW_ITEM_OLD.group(0), "\n")
    ABOUT = ABOUT.replace(NOW_ITEM_OLD.group(0), "\n")
ABOUT = ABOUT.replace(NOW_HTML, "")  # Now 卡片从「关于」搬到首页
ABOUT = ABOUT.replace('<div class="about-grid">', '<div class="about-grid about-grid--full">')

# 2.2 明文邮箱全部下架，改成「邮箱见 GitHub Profile」
GH_PROFILE = "https://github.com/yzxhha"
HERO = HERO.replace(
    '<a class="btn btn-ghost" href="mailto:wangminghan8888@outlook.com">\n'
    '                            <span class="zh">邮件联系</span>\n'
    '                            <span class="en">Get in touch</span>\n'
    '                        </a>',
    '<a class="btn btn-ghost" href="/contact">\n'
    '                            <span class="zh">邮件联系</span>\n'
    '                            <span class="en">Get in touch</span>\n'
    '                        </a>')

# 2.3 首屏加「下载整站离线包」入口（指向 GitHub 上的整站 ZIP）
ZIP_BTN = """
                        <a class="btn btn-zip" href="https://github.com/yzxhha/yzxhha.github.io/archive/refs/heads/main.zip" target="_blank" rel="noopener">
                            <span class="ico" aria-hidden="true">⇩</span>
                            <span class="zh">下载整站离线包 (.zip)</span>
                            <span class="en">Download site bundle (.zip)</span>
                        </a>"""
HERO = HERO.replace('''<a class="btn" href="/projects/">
                            <span class="zh">项目总览</span>
                            <span class="en">All projects</span>
                        </a>''', '''<a class="btn" href="/projects">
                            <span class="zh">项目总览</span>
                            <span class="en">All projects</span>
                        </a>''' + ZIP_BTN)

# 2.4 首屏「浏览项目」指向新项目页
HERO = HERO.replace('<a class="btn btn-primary" href="#projects">', '<a class="btn btn-primary" href="/projects">')

# 2.5 数据条：数字滚动需要 data-count
STATS = STATS.replace("<b>6</b>", '<b data-count="6">6</b>')
STATS = STATS.replace("<b>4</b>", '<b data-count="4">4</b>')
STATS = STATS.replace("<b>7</b>", '<b data-count="7">7</b>')

# 2.6 封面缩略图（插在首屏左侧文案末尾，facts 之后）
COVER_PREVIEW = """
                    <figure class="cover-preview reveal" id="coverPreview" tabindex="0"
                        role="button" aria-label="查看站点封面大图">
                        <span class="cover-skeleton" aria-hidden="true"></span>
                        <img src="/assets/og-cover.png" alt="yzxhha 站点封面：零依赖 · 离线优先 · 全部 MIT"
                            width="1280" height="640" loading="lazy" decoding="async">
                        <figcaption>
                            <span>og-cover.png · 1280×640</span>
                            <span class="zh">悬停放大 · 点击看大图</span>
                            <span class="en">Hover to zoom · click for full size</span>
                        </figcaption>
                    </figure>
"""
HERO = HERO.replace("                    </ul>\n                </div>", "                    </ul>\n" + COVER_PREVIEW + "                </div>", 1)

# 2.7 项目页：项目卡片补平台标签 + 伪元素角标数据
PLATFORM_MAP = {
    "douya-html-studio": ("MIT", ["Windows 10/11", "Android 7.0+", "v6.0.0"]),
    "douya-sdr-suite": ("MIT", ["Windows", "Android", "v1.0.2"]),
    "douya-freq-log": ("MIT", ["Windows", "v1.0.0"]),
    "esp32-sdr-console": ("ESP32", ["ESP32-S3", "v0.2.0"]),
    "python-packaging-tool": ("CLI", ["Windows", "macOS", "Linux"]),
    "drosophila-brain-cells-ai": ("AI", ["Windows", "macOS", "Linux"]),
}

card_starts = [m for m in re.finditer(r'<article class="card project reveal">', PROJECTS)]
out = []
cursor = 0
for m in card_starts:
    chunk_end = PROJECTS.find("</article>", m.start())
    chunk = PROJECTS[m.start():chunk_end]
    slug_m = re.search(r'href="/projects/([a-z0-9\-]+)/"', chunk)
    slug = slug_m.group(1) if slug_m else ""
    badge, pills = PLATFORM_MAP.get(slug, ("MIT", []))
    new_head = '<article class="card project reveal" data-badge="%s">' % badge
    chunk2 = chunk.replace('<article class="card project reveal">', new_head, 1)
    # 平台 / 版本标签插在 .tags 之后
    pill_html = '\n                            <div class="platforms">\n' + "".join(
        '                                <span class="%s">%s</span>\n' % ("is-rel" if p.startswith("v") else "", p) for p in pills
    ) + "                            </div>"
    chunk2 = re.sub(r'(\n\s*</div>\s*\n\s*<div class="links">)', pill_html + r"\1", chunk2, count=1)
    out.append(PROJECTS[cursor:m.start()])
    out.append(chunk2)
    cursor = chunk_end
out.append(PROJECTS[cursor:])
PROJECTS = "".join(out)

# 项目页里的「项目总览」按钮改成「返回首页」
PROJECTS = PROJECTS.replace('''<a class="sec-more" href="/projects/">
                        <span class="zh">项目总览</span><span class="en">Overview</span> →''', '''<a class="sec-more" href="/">
                        <span class="zh">返回首页</span><span class="en">Home</span> →''')

# ---------------------------------------------------------------- 3. 公共片段
AVATAR = '<img src="/assets/avatar.png" alt="yzxhha 的 GitHub 头像" width="36" height="36">'

NAV_ITEMS = [
    ("/", "首页", "Home"),
    ("/projects", "项目", "Projects"),
    ("/about", "关于", "About"),
    ("/skills", "技能", "Skills"),
    ("/log", "记录", "Log"),
    ("/contact", "联系", "Contact"),
]


def header_html():
    parts = []
    for i, (href, zh, en) in enumerate(NAV_ITEMS):
        if i:
            parts.append('<i class="nav-sep" aria-hidden="true"></i>')
        parts.append('<a href="%s"><span class="zh">%s</span><span class="en">%s</span></a>' % (href, zh, en))
    nav = "\n                ".join(parts)
    return """    <header class="site-header">
        <div class="wrap header-inner">
            <a class="brand" href="/" aria-label="返回首页">
                <span class="brand-avatar" aria-hidden="true">""" + AVATAR + """</span>
                <span class="brand-name">yzxhha</span>
            </a>

            <nav class="nav" aria-label="主导航">
                """ + nav + """
            </nav>

            <div class="header-tools">
                <button class="season-btn" id="seasonBtn" type="button" aria-pressed="false"
                    title="切换春节主题">
                    <span class="sb-dot" aria-hidden="true"></span>
                    <span class="sb-text">春节模式</span>
                </button>
                <a class="gh" href="https://github.com/yzxhha" target="_blank" rel="noopener">
                    <svg viewBox="0 0 16 16" width="17" height="17" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8a8 8 0 0 0 5.47 7.59c.4.07.55-.17.55-.38l-.01-1.34c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.23 1.88.87 2.34.67.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.03 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48l-.01 2.2c0 .21.14.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>
                    <span>GitHub</span>
                </a>
                <button class="lang-btn" id="langBtn" type="button" aria-label="切换语言 / Switch language">EN</button>
            </div>
        </div>
    </header>
"""


FOOTER = """    <footer class="site-footer">
        <div class="wrap">
            <hr class="ornament ornament--footer" aria-hidden="true">
            <div class="footer-grid">
                <div class="footer-col footer-brand">
                    <a class="brand" href="/"><span class="brand-name">yzxhha</span></a>
                    <p>
                        <span class="zh">零依赖 · 离线优先 · 全部 MIT</span>
                        <span class="en">Zero dependencies · offline first · all MIT</span>
                    </p>
                </div>

                <div class="footer-col">
                    <h4><span class="zh">站点</span><span class="en">Site</span></h4>
                    <ul>
                        <li><a href="/projects"><span class="zh">项目</span><span class="en">Projects</span></a></li>
                        <li><a href="/about"><span class="zh">关于</span><span class="en">About</span></a></li>
                        <li><a href="/log"><span class="zh">更新记录</span><span class="en">Log</span></a></li>
                        <li><a href="/about#faq">FAQ</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4><span class="zh">项目</span><span class="en">Projects</span></h4>
                    <ul>
                        <li><a href="/projects/douya-html-studio/">Douya HTML Studio</a></li>
                        <li><a href="/projects/douya-sdr-suite/">douya-sdr-suite</a></li>
                        <li><a href="/projects">← <span class="zh">全部项目</span><span class="en">All projects</span></a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4><span class="zh">联系</span><span class="en">Contact</span></h4>
                    <ul>
                        <li><a href="/contact"><span class="zh">联系方式</span><span class="en">Contact</span></a></li>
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
                <span><span class="zh">更新</span><span class="en">Updated</span> <b>2027-01-02</b></span>
            </div>

            <div class="footer-bottom">
                <p>
                    &copy; <span data-year>2027</span> yzxhha
                    <span class="sep">·</span>
                    <span class="zh">零依赖构建 · 托管于 Cloudflare Pages</span>
                    <span class="en">Zero-dependency build · hosted on Cloudflare Pages</span>
                </p>
                <p class="footer-links">
                    <a href="#top"><span class="zh">回到顶部</span><span class="en">Back to top</span></a>
                </p>
            </div>
        </div>
    </footer>
"""

# 悬浮装饰 SVG（内联，零外部文件）
DECO_GEAR = """<svg class="deco deco--gear" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="1.4" d="M12 15.2a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4Z"/><path fill="none" stroke="currentColor" stroke-width="1.4" d="M12 2v2.6M12 19.4V22M2 12h2.6M19.4 12H22M4.9 4.9l1.9 1.9M17.2 17.2l1.9 1.9M19.1 4.9l-1.9 1.9M6.8 17.2l-1.9 1.9"/></svg>"""
DECO_WAVE = """<svg class="deco deco--wave" viewBox="0 0 120 40" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="2" d="M0 20h8l4-12 5 24 5-18 5 12 4-6h8l4 10 5-20 5 16 4-6h8l4-8 5 16 4-8h10"/></svg>"""
DECO_CODE = """<svg class="deco deco--code" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M15 12 6 20l9 8M25 12l9 8-9 8"/></svg>"""

# ---------------------------------------------------------------- 4. 页面骨架
HEAD_TPL = """<!DOCTYPE html>
<html lang="zh-CN" data-lang="zh">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>

    <meta name="description" content="{desc}">
    <meta name="author" content="yzxhha">
    <meta name="theme-color" content="#ffffff">
    <meta name="color-scheme" content="light">
    <link rel="canonical" href="https://yzxhha.dpdns.org{path}">

    <!-- 社交分享 -->
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="yzxhha">
    <meta property="og:locale" content="zh_CN">
    <meta property="og:locale:alternate" content="en_US">
    <meta property="og:title" content="{ogtitle}">
    <meta property="og:description" content="{ogdesc}">
    <meta property="og:url" content="https://yzxhha.dpdns.org{path}">
    <meta property="og:image" content="https://yzxhha.dpdns.org/assets/og-cover.png">
    <meta property="og:image:width" content="1280">
    <meta property="og:image:height" content="640">
    <meta property="og:image:alt" content="yzxhha — 零依赖 · 离线优先 · 全部 MIT">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{ogtitle}">
    <meta name="twitter:description" content="{ogdesc}">
    <meta name="twitter:image" content="https://yzxhha.dpdns.org/assets/og-cover.png">

    <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
    <link rel="manifest" href="/manifest.json">
    <link rel="preload" href="/assets/style.css?v=11" as="style">
    <link rel="stylesheet" href="/assets/style.css?v=11">
{jsonld}</head>
<body data-title-zh="{title_zh}" data-title-en="{title_en}">
    <div class="progress" aria-hidden="true"><i id="progressBar"></i></div>
    <a class="skip" href="#main"><span class="zh">跳到正文</span><span class="en">Skip to content</span></a>

{header}
    <main id="main">
{body}
    </main>

{footer}
    <button class="to-top" id="toTop" type="button" aria-label="回到顶部 / Back to top">↑</button>
{extra}
    <script src="/assets/app.js?v=8" defer></script>
</body>
</html>
"""

JSONLD = """    <script type="application/ld+json">
    {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "yzxhha",
        "alternateName": "一只小晗晗",
        "url": "https://yzxhha.dpdns.org/",
        "image": "https://yzxhha.dpdns.org/assets/og-cover.png",
        "jobTitle": "学生开发者",
        "description": "来自中国天津的学生开发者，做零依赖的离线工具。",
        "knowsAbout": ["Python", "Kotlin", "C", "RTL-SDR", "ESP32", "数字信号处理"],
        "sameAs": [
            "https://github.com/yzxhha",
            "https://space.bilibili.com/3632319273371997"
        ]
    }
    </script>
"""

COUNTDOWN = """        <!-- 【春节皮肤】除夕倒计时，只在春节模式（body.spring）下显示 -->
        <div class="wrap">
            <section class="countdown" id="countdown" aria-label="除夕倒计时">
                <div class="countdown-head">
                    <h2><span class="zh">距离除夕还有</span><span class="en">Countdown to Lunar New Year's Eve</span></h2>
                    <span class="cd-tag">2027 · 春节模式</span>
                </div>
                <div class="cd-units">
                    <div class="cd-unit"><b id="cdD">00</b><span>天 / d</span></div>
                    <div class="cd-unit"><b id="cdH">00</b><span>时 / h</span></div>
                    <div class="cd-unit"><b id="cdM">00</b><span>分 / m</span></div>
                    <div class="cd-unit"><b id="cdS">00</b><span>秒 / s</span></div>
                </div>
                <p class="cd-done"><span class="zh">新年快乐，2027 丁未羊年大吉 🎉</span><span class="en">Happy New Year — welcome the Year of the Goat 🎉</span></p>
                <p class="countdown-foot">2027 · 丁未羊年 · 正月初一</p>
            </section>
        </div>
"""

LIGHTBOX = """    <div class="lightbox" id="lightbox" hidden role="dialog" aria-modal="true" aria-label="封面大图">
        <button class="lightbox-close" type="button" aria-label="关闭">×</button>
        <img src="/assets/og-cover.png" alt="yzxhha 站点封面大图" width="1280" height="640">
    </div>
"""


def renumber(body):
    """每页的章节编号都从 01 重新数，避免拆页后出现「02 全部项目」这种断号"""
    n = [0]

    def repl(m):
        n[0] += 1
        return '<span class="sec-no">%02d</span>' % n[0]

    return re.sub(r'<span class="sec-no">\d+</span>', repl, body)


def build(path, title, desc, ogtitle, ogdesc, body, extra="", jsonld="", title_zh=None, title_en=None):
    body = renumber(body)
    # Cloudflare Pages 开启了 Pretty URLs：对外地址无 .html 后缀，canonical 也按无后缀写
    canonical_path = "/" if path.lstrip("/") == "index.html" else "/" + path.lstrip("/").replace(".html", "")
    html = HEAD_TPL.format(
        title=title, desc=desc, path=canonical_path, ogtitle=ogtitle, ogdesc=ogdesc,
        title_zh=title_zh or title, title_en=title_en or title,
        jsonld=jsonld, header=header_html(), body=body, footer=FOOTER, extra=extra,
    )
    (ROOT / path.lstrip("/")).write_text(html, encoding="utf-8")
    print("写出", path, len(html), "字节")


# ---------------------------------------------------------------- 5. 首页
NOW_SECTION = """        <!-- 【内容修正】最近在做 Now：已完成的迁移日记事已移除，换成进行中的两件事 -->
        <section class="sec" id="now">
            <div class="wrap">
                <div class="sec-head">
                    <span class="sec-no">06</span>
                    <div class="sec-copy">
                        <h2><span class="zh">最近在做</span><span class="en">Now</span></h2>
                        <p>
                            <span class="zh">手上正在推进的两件事。</span>
                            <span class="en">Two things in progress right now.</span>
                        </p>
                    </div>
                </div>
                %s
            </div>
        </section>
""" % NOW_HTML

HOME_BODY = COUNTDOWN + HERO + "\n" + STATS + "\n" + FEATURED + "\n" + NOW_SECTION + """
        <hr class="ornament" aria-hidden="true">

        <!-- 项目入口：不在首页堆全套卡片，引导到独立项目页 -->
        <section class="sec" id="more">
            <div class="wrap">
                <div class="sec-head">
                    <span class="sec-no">07</span>
                    <div class="sec-copy">
                        <h2><span class="zh">六个项目，一条原则</span><span class="en">Six projects, one rule</span></h2>
                        <p>
                            <span class="zh">全部开源、全部 MIT、全部下载即用。完整清单与版本信息在项目页。</span>
                            <span class="en">All open source, all MIT, all ready offline. Full list and versions live on the projects page.</span>
                        </p>
                    </div>
                    <a class="sec-more" href="/projects"><span class="zh">全部项目</span><span class="en">All projects</span> →</a>
                </div>
                <div class="actions">
                    <a class="btn btn-primary" href="/projects"><span class="zh">查看项目清单</span><span class="en">Browse projects</span></a>
                    <a class="btn btn-zip" href="https://github.com/yzxhha/yzxhha.github.io/archive/refs/heads/main.zip" target="_blank" rel="noopener"><span class="ico" aria-hidden="true">⇩</span><span class="zh">下载整站离线包 (.zip)</span><span class="en">Download site bundle (.zip)</span></a>
                    <a class="btn btn-ghost" href="/contact"><span class="zh">联系我</span><span class="en">Contact</span></a>
                </div>
            </div>
        </section>
""" + DECO_GEAR

build(
    "index.html",
    "yzxhha — 天津学生开发者 · 零依赖离线工具",
    "中学生自学编程，做下载即用的离线工具：Douya HTML 编辑器、跨平台 SDR 套件、ESP32 控制台，全部 MIT 协议。",
    "yzxhha · 学生开发者 / 开源爱好者",
    "零依赖 · 离线优先 · 全部 MIT",
    HOME_BODY, extra=LIGHTBOX, jsonld=JSONLD,
    title_zh="yzxhha — 天津学生开发者 · 零依赖离线工具",
    title_en="yzxhha — Student developer in Tianjin · zero-dependency offline tools",
)

# ---------------------------------------------------------------- 6. 项目页
PROJECT_BODY = PROJECTS + """
        <hr class="ornament" aria-hidden="true">

        <!-- 【项目自动同步】由 build.js 生成 projects.json，页面加载时动态渲染；失败则回退静态卡片 -->
        <section class="sec" id="sync">
            <div class="wrap">
                <div class="sec-head">
                    <span class="sec-no">03</span>
                    <div class="sec-copy">
                        <h2><span class="zh">GitHub 仓库实时状态</span><span class="en">Live from GitHub</span></h2>
                        <p>
                            <span class="zh">构建时由 GitHub API 拉取公开仓库，星标与更新时间自动更新。</span>
                            <span class="en">Pulled from the GitHub API at build time — stars and update times stay current.</span>
                        </p>
                    </div>
                    <a class="sec-more" href="https://github.com/yzxhha?tab=repositories" target="_blank" rel="noopener">GitHub →</a>
                </div>
                <div class="gh-repos" id="ghRepos" aria-live="polite"></div>
                <p class="contact-note" id="ghStamp">加载 projects.json…</p>
            </div>
        </section>
"""

build(
    "projects.html",
    "项目 · yzxhha — 六个零依赖离线工具",
    "yzxhha 的六个开源项目：可视化 HTML 编辑器、跨平台 SDR 套件、ESP32 控制台、频率日志、打包工具与果蝇脑细胞 AI，全部 MIT。",
    "项目 · yzxhha",
    "六个零依赖离线工具，全部 MIT 协议，含平台与版本信息。",
    PROJECT_BODY + DECO_WAVE,
    title_zh="项目 · yzxhha — 六个零依赖离线工具",
    title_en="Projects · yzxhha — six zero-dependency offline tools",
)

# ---------------------------------------------------------------- 7. 关于页
build(
    "about.html",
    "关于 · yzxhha — 天津中学生，自学编程",
    "关于 yzxhha：天津中学生，自学编程，做零依赖的离线工具，折腾 RTL-SDR、业余无线电与 ESP32 小硬件。",
    "关于 · yzxhha",
    "天津中学生，自学编程，做零依赖的离线工具。",
    ABOUT + "\n        <hr class=\"ornament\" aria-hidden=\"true\">\n\n" + FAQ + DECO_CODE,
    title_zh="关于 · yzxhha — 天津中学生，自学编程",
    title_en="About · yzxhha — self-taught student developer in Tianjin",
)

# ---------------------------------------------------------------- 8. 技能页
build(
    "skills.html",
    "技能 · yzxhha — Python / Kotlin / C / DSP",
    "yzxhha 的技术栈：Python 桌面工具、Kotlin Android、C 语言数字信号处理、ESP32 嵌入式与前端原生三件套。",
    "技能 · yzxhha",
    "Python、Kotlin、C、DSP、ESP32 与原生前端。",
    SKILLS + DECO_WAVE,
    title_zh="技能 · yzxhha — Python / Kotlin / C / DSP",
    title_en="Skills · yzxhha — Python / Kotlin / C / DSP",
)

# ---------------------------------------------------------------- 9. 记录页
build(
    "log.html",
    "记录 · yzxhha — 版本与更新日志",
    "yzxhha 的更新记录：项目版本发布、功能迭代与站点变更，按时间倒序排列。",
    "记录 · yzxhha",
    "项目版本发布与站点变更的时间线。",
    LOG,
    title_zh="记录 · yzxhha — 版本与更新日志",
    title_en="Log · yzxhha — releases and updates",
)

# ---------------------------------------------------------------- 10. 联系页
CONTACT_BODY = """        <!-- 【联系页面】平台卡片 + 留言表单（邮箱明文已下架，统一指向 GitHub Profile） -->
        <section class="sec" id="contact">
            <div class="wrap">
                <div class="sec-head">
                    <span class="sec-no">01</span>
                    <div class="sec-copy">
                        <h2><span class="zh">联系方式</span><span class="en">Contact</span></h2>
                        <p>
                            <span class="zh">GitHub 私信或 Issue 是最稳妥的方式；邮箱见 GitHub Profile。</span>
                            <span class="en">GitHub issues or DMs are the most reliable route — the email address lives on my GitHub profile.</span>
                        </p>
                    </div>
                </div>

                <div class="contact-grid">
                    <a class="contact-item reveal" href="https://github.com/yzxhha" target="_blank" rel="noopener">
                        <span class="icon" aria-hidden="true"><svg viewBox="0 0 16 16" fill="currentColor"><path d="M8 0C3.58 0 0 3.58 0 8a8 8 0 0 0 5.47 7.59c.4.07.55-.17.55-.38l-.01-1.34c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.23 1.88.87 2.34.67.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.03 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48l-.01 2.2c0 .21.14.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg></span>
                        <span class="meta">
                            <span class="label">GitHub</span>
                            <span class="handle">@yzxhha</span>
                        </span>
                    </a>

                    <a class="contact-item reveal" href="https://github.com/yzxhha" target="_blank" rel="noopener">
                        <span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="m3.5 6.5 8.5 6 8.5-6"/></svg></span>
                        <span class="meta">
                            <span class="label"><span class="zh">邮箱</span><span class="en">Email</span></span>
                            <span class="handle zh">邮箱见 GitHub Profile</span>
                            <span class="handle en">Email on my GitHub profile</span>
                        </span>
                    </a>

                    <a class="contact-item reveal" href="https://space.bilibili.com/3632319273371997" target="_blank" rel="noopener">
                        <span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="2.5" y="6" width="19" height="13" rx="3"/><path d="m8 3 3 3M16 3l-3 3M8.5 11v3M15.5 11v3"/></svg></span>
                        <span class="meta">
                            <span class="label"><span class="zh">哔哩哔哩</span><span class="en">Bilibili</span></span>
                            <span class="handle">一只小晗晗啊</span>
                        </span>
                    </a>

                    <div class="contact-item reveal">
                        <span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M14 3v11.2a3.6 3.6 0 1 1-3-3.55"/><path d="M14 3c.4 2.6 2.2 4.3 4.8 4.6"/></svg></span>
                        <span class="meta">
                            <span class="label"><span class="zh">抖音</span><span class="en">Douyin</span></span>
                            <span class="handle">一只小晗晗a</span>
                        </span>
                    </div>
                </div>
                <p class="contact-note zh">为避免被爬虫抓取，页面不再展示明文邮箱；需要邮件联系请到 GitHub 主页查看。</p>
                <p class="contact-note en">To keep scrapers away, the address is no longer printed here — check my GitHub profile.</p>

                <hr class="ornament" aria-hidden="true">

                <div class="form-card">
                    <h3><span class="zh">留言</span><span class="en">Send a message</span></h3>
                    <p class="contact-note">
                        <span class="zh">提交后走本站 /api/contact 接口；接口不可用时会提示改用 GitHub。</span>
                        <span class="en">Submissions go to /api/contact; if that endpoint is unavailable you'll be pointed to GitHub.</span>
                    </p>
                    <form id="contactForm" class="form-grid" novalidate>
                        <div class="field">
                            <label for="cf-name"><span class="zh">称呼</span><span class="en">Name</span></label>
                            <input id="cf-name" name="name" type="text" autocomplete="name" placeholder="怎么称呼你">
                        </div>
                        <div class="field">
                            <label for="cf-contact"><span class="zh">联系方式（GitHub / 邮箱）</span><span class="en">Contact (GitHub / email)</span></label>
                            <input id="cf-contact" name="contact" type="text" required autocomplete="email" placeholder="@github 或邮箱">
                        </div>
                        <div class="field field--full">
                            <label for="cf-msg"><span class="zh">留言内容</span><span class="en">Message</span></label>
                            <textarea id="cf-msg" name="message" required placeholder="想聊点什么：项目反馈、合作、还是技术问题？"></textarea>
                        </div>
                        <div class="field--full form-actions">
                            <button class="btn btn-primary" type="submit">
                                <span class="ico" aria-hidden="true">↗</span>
                                <span class="zh">发送</span><span class="en">Send</span>
                            </button>
                            <span class="form-status" id="formStatus" role="status" aria-live="polite"></span>
                        </div>
                    </form>
                </div>
            </div>
        </section>
"""

build(
    "contact.html",
    "联系 · yzxhha — GitHub / Bilibili / 抖音",
    "联系 yzxhha：GitHub、哔哩哔哩、抖音，以及站内留言表单。邮箱不再明文展示，请见 GitHub Profile。",
    "联系 · yzxhha",
    "GitHub、Bilibili、抖音与站内留言表单。",
    CONTACT_BODY + DECO_GEAR,
    title_zh="联系 · yzxhha — GitHub / Bilibili / 抖音",
    title_en="Contact · yzxhha — GitHub / Bilibili / Douyin",
)

# ---------------------------------------------------------------- 11. 站点根文件
(ROOT / "_headers").write_text(
    "/*\n"
    "  X-Content-Type-Options: nosniff\n"
    "  Referrer-Policy: strict-origin-when-cross-origin\n"
    "  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"
    "  Strict-Transport-Security: max-age=31536000; includeSubDomains\n",
    encoding="utf-8")

(ROOT / "robots.txt").write_text(
    "User-agent: *\n"
    "Allow: /\n"
    "\n"
    "Sitemap: https://yzxhha.dpdns.org/sitemap.xml\n", encoding="utf-8")

(ROOT / "sitemap.xml").write_text("""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url>
<loc>https://yzxhha.dpdns.org/</loc>
<lastmod>2027-01-02</lastmod>
<changefreq>monthly</changefreq>
<priority>1.0</priority>
</url>
<url>
<loc>https://yzxhha.dpdns.org/projects</loc>
<lastmod>2027-01-02</lastmod>
<changefreq>monthly</changefreq>
<priority>0.8</priority>
</url>
<url>
<loc>https://yzxhha.dpdns.org/about</loc>
<lastmod>2027-01-02</lastmod>
<changefreq>monthly</changefreq>
<priority>0.8</priority>
</url>
<url>
<loc>https://yzxhha.dpdns.org/skills</loc>
<lastmod>2027-01-02</lastmod>
<changefreq>monthly</changefreq>
<priority>0.7</priority>
</url>
<url>
<loc>https://yzxhha.dpdns.org/log</loc>
<lastmod>2027-01-02</lastmod>
<changefreq>monthly</changefreq>
<priority>0.7</priority>
</url>
<url>
<loc>https://yzxhha.dpdns.org/contact</loc>
<lastmod>2027-01-02</lastmod>
<changefreq>monthly</changefreq>
<priority>0.7</priority>
</url>
</urlset>
""", encoding="utf-8")

print("根文件写出完成")
