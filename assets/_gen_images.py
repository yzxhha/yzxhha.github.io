"""生成站点分享图（og.png）与 iOS 图标（apple-touch-icon.png）。

纯本地渲染，不依赖网络；运行：python3 assets/_gen_images.py
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
CJK_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
CJK_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

BG_TOP = (10, 14, 20)
BG_BOTTOM = (13, 20, 30)
ACCENT = (74, 168, 255)
TEXT = (242, 247, 253)
DIM = (139, 155, 171)
GREEN = (63, 185, 80)
PURPLE = (163, 113, 247)


def font(path, size):
    return ImageFont.truetype(path, size)


def vertical_gradient(size, top, bottom):
    w, h = size
    strip = Image.new("RGB", (1, h))
    px = strip.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        px[0, y] = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return strip.resize((w, h), Image.BILINEAR)


def add_glow(canvas, center, radius, color, strength=70):
    layer = Image.new("RGBA", (radius * 2, radius * 2), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    steps = 44
    for i in range(steps, 0, -1):
        r = radius * i / steps
        alpha = int(strength * (1 - i / steps) ** 1.7)
        draw.ellipse([radius - r, radius - r, radius + r, radius + r], fill=color + (alpha,))
    canvas.alpha_composite(layer, (center[0] - radius, center[1] - radius))


def gradient_tile(size, radius, start, end):
    grad = vertical_gradient((size, size), start, end)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    tile.paste(grad, (0, 0), mask)
    return tile


def build_og():
    w, h = 1200, 630
    canvas = vertical_gradient((w, h), BG_TOP, BG_BOTTOM).convert("RGBA")
    add_glow(canvas, (250, -40), 640, ACCENT, 80)
    add_glow(canvas, (1050, 30), 520, PURPLE, 55)

    # 极淡网格（单独图层叠加，避免 alpha 丢失）
    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, w, 64):
        gd.line([(x, 0), (x, h)], fill=(255, 255, 255, 9))
    for y in range(0, h, 64):
        gd.line([(0, y), (w, y)], fill=(255, 255, 255, 9))
    canvas.alpha_composite(grid)

    # 头像块
    canvas.alpha_composite(gradient_tile(104, 28, (29, 78, 137), (109, 62, 207)), (90, 74))
    draw = ImageDraw.Draw(canvas)
    draw.text((142, 74 + 54), "Y", font=font(CJK_BOLD, 58), fill=(236, 244, 255), anchor="mm")

    # 逐行排版，用实际行高控制间距
    y = 206
    f_name = font(CJK_BOLD, 88)
    draw.text((88, y), "yzxhha", font=f_name, fill=TEXT)
    y += 128

    f_role = font(CJK_BOLD, 32)
    draw.text((92, y), "学生开发者 / 开源爱好者", font=f_role, fill=ACCENT)
    y += 46

    draw.text(
        (93, y),
        "Student Developer & Open Source Enthusiast",
        font=font(MONO, 20),
        fill=DIM,
    )

    # 分割线 + 副信息
    draw.line([(94, 478), (1106, 478)], fill=(34, 48, 60), width=2)
    draw.text(
        (94, 496),
        "零依赖的离线工具 · 可视化 HTML 编辑器 · SDR 套件 · ESP32 小硬件",
        font=font(CJK_REG, 24),
        fill=DIM,
    )
    draw.text((94, 552), "yzxhha.github.io", font=font(MONO, 24), fill=GREEN)

    # 右侧信号波形装饰
    points = []
    for i in range(0, 300):
        x = 830 + i
        yv = 150 + math.sin(i / 20.0) * 44 * (0.35 + 0.65 * abs(math.sin(i / 88.0)))
        points.append((x, yv))
    draw.line(points, fill=ACCENT + (200,), width=3, joint="curve")
    draw.text((830, 226), "17 modules / 8 decoders", font=font(MONO, 18), fill=(126, 146, 166))
    draw.text((830, 252), "Windows + Android", font=font(MONO, 18), fill=(126, 146, 166))

    out = ROOT / "og.png"
    canvas.convert("RGB").save(out, "PNG", optimize=True)
    print("og.png", out.stat().st_size)


def build_icon(size, name):
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.alpha_composite(gradient_tile(size, int(size * 0.23), (29, 78, 137), (109, 62, 207)))
    draw = ImageDraw.Draw(canvas)
    draw.text((size / 2, size * 0.53), "Y", font=font(CJK_BOLD, int(size * 0.54)),
              fill=(255, 255, 255), anchor="mm")
    out = ROOT / name
    canvas.save(out, "PNG", optimize=True)
    print(name, out.stat().st_size)


if __name__ == "__main__":
    build_og()
    build_icon(180, "apple-touch-icon.png")
    build_icon(512, "icon-512.png")
