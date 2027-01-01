#!/usr/bin/env python3
"""生成站点分享图 assets/og.png（1200×630，白底 + 深蓝细线，与 v9 正式版式一致）。

用法：python3 tools/make_og.py
依赖：Pillow、DejaVu 字体、Noto Sans CJK（Debian/Ubuntu 默认 apt 源可装）。
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og.png"

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
CJK_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

INK = "#0e141b"
MUTED = "#6b7684"
ACCENT = "#123f75"
LINE = "#e5e8ed"
GREEN = "#1f7a4d"
PAD = 80


def tracked(draw, xy, text, font, fill, tracking=2.0):
    """逐字绘制以实现字距控制，返回结束 x。"""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def tracked_width(draw, text, font, tracking=2.0):
    return sum(draw.textlength(ch, font=font) + tracking for ch in text) - tracking


def main():
    img = Image.new("RGB", (W, H), "#ffffff")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=LINE)

    f_mono = ImageFont.truetype(MONO, 17)
    f_name = ImageFont.truetype(SANS, 96)
    f_role = ImageFont.truetype(CJK, 27)
    f_desc = ImageFont.truetype(CJK, 21)
    f_foot = ImageFont.truetype(MONO, 17)

    # 顶部：站点标记 + 年份
    d.ellipse([PAD, 74, PAD + 8, 82], fill=GREEN)
    tracked(d, (PAD + 20, 68), "PERSONAL SITE", f_mono, MUTED, 2.2)
    year = "2027"
    d.text((W - PAD - tracked_width(d, year, f_mono, 2.2), 68), year, font=f_mono, fill=MUTED)

    # 站名
    d.text((PAD - 4, 132), "yzxhha", font=f_name, fill=INK)

    # 身份
    role = "学生开发者 / 开源爱好者 · Student developer & open source enthusiast"
    role_font = f_role
    while d.textlength(role, font=role_font) > W - 2 * PAD:
        size = role_font.size - 1
        role_font = ImageFont.truetype(CJK, size)
    d.text((PAD, 272), role, font=role_font, fill=ACCENT)

    # 一句话说明
    desc = "零依赖的离线工具：可视化 HTML 编辑器 · 跨平台 SDR 套件 · ESP32 硬件"
    d.text((PAD, 330), desc, font=f_desc, fill="#55606d")

    # 分隔线 + 页脚信息
    d.line([PAD, 520, W - PAD, 520], fill=LINE)
    d.text((PAD, 548), "yzxhha.dpdns.org", font=f_foot, fill=ACCENT)
    right = "6 projects · MIT · Windows / Android / ESP32"
    d.text((W - PAD - d.textlength(right, font=f_foot), 548), right, font=f_foot, fill=MUTED)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, optimize=True)
    print(f"已生成 {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
