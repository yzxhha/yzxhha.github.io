# -*- coding: utf-8 -*-
"""生成本站所需的本地图片资源：头像、春节背景、OG 封面（全部离线生成，不引用网络图）"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

random.seed(7)
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANS_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

def font(path, size):
    try: return ImageFont.truetype(path, size)
    except Exception: return ImageFont.load_default()

# ---------- 1. 头像：裁圆 + 主题色描边 ----------
src = Image.open("/tmp/avatar_src.png").convert("RGB")
s = min(src.size); src = src.crop(((src.width-s)//2, (src.height-s)//2, (src.width+s)//2, (src.height+s)//2))
src = src.resize((512,512), Image.LANCZOS)
mask = Image.new("L", (512,512), 0); ImageDraw.Draw(mask).ellipse((0,0,511,511), fill=255)
out = Image.new("RGBA", (512,512), (0,0,0,0)); out.paste(src, (0,0), mask)
ImageDraw.Draw(out).ellipse((1,1,510,510), outline=(9,105,218,255), width=6)
out.save("assets/avatar.png", optimize=True)

# ---------- 2. 春节背景：红金渐变 + 细条纹 + 金色尘点 ----------
W,H = 1600,900
bg = Image.new("RGB", (W,H), (255,33,33))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y/H
    r = int(255 - 55*t); g = int(33 + 8*math.sin(t*3.14)); b = int(33 + 26*(1-t))
    d.line([(0,y),(W,y)], fill=(r,g,b))
# 斜向细条纹
stripes = Image.new("RGBA", (W,H), (0,0,0,0)); sd = ImageDraw.Draw(stripes)
for x in range(-H, W+H, 64):
    sd.line([(x,0),(x+H,H)], fill=(255,255,255,10), width=18)
bg = Image.alpha_composite(bg.convert("RGBA"), stripes)
# 金色尘点
dust = Image.new("RGBA", (W,H), (0,0,0,0)); dd = ImageDraw.Draw(dust)
for _ in range(320):
    x,y = random.randint(0,W), random.randint(0,H)
    rr = random.choice([1,1,2,2,3]); a = random.randint(20,70)
    dd.ellipse((x,y,x+rr,y+rr), fill=(234,205,118,a))
bg = Image.alpha_composite(bg, dust)
# 顶部/底部暗角
vig = Image.new("L", (W,H), 0); vd = ImageDraw.Draw(vig)
for i in range(260):
    vd.rectangle((0,0,W,i), fill=int(70*(1-i/260)))
    vd.rectangle((0,H-i,W,H), fill=int(70*(1-i/260)))
bg = Image.composite(Image.new("RGBA",(W,H),(120,0,0,255)), bg, vig.point(lambda v: v))
bg.convert("RGB").save("assets/spring-bg.jpg", quality=82, optimize=True, progressive=True)

# ---------- 3. OG 封面 1280×640 ----------
W,H = 1280,640
cover = Image.new("RGB", (W,H), (13,17,23))
cd = ImageDraw.Draw(cover)
# 径向光
glow = Image.new("RGB",(W,H),(13,17,23)); gd = ImageDraw.Draw(glow)
for r in range(520,0,-6):
    a = int(38*(1-r/520))
    gd.ellipse((120-r,150-r,120+r,150+r), fill=(13+int(1.6*a),17+int(1.4*a),23+int(2.2*a)))
cover = Image.blend(cover, glow, 0.9)
cd = ImageDraw.Draw(cover)
# 细网格
for x in range(0,W,40): cd.line([(x,0),(x,H)], fill=(20,25,32))
for y in range(0,H,40): cd.line([(0,y),(W,y)], fill=(20,25,32))
# 头像 + 金色光晕
av = Image.open("assets/avatar.png").convert("RGBA").resize((220,220), Image.LANCZOS)
halo = Image.new("RGBA",(W,H),(0,0,0,0)); hd = ImageDraw.Draw(halo)
hd.ellipse((80-26, 190-26, 80+220+26, 190+220+26), outline=(234,205,118,90), width=3)
hd.ellipse((80-14, 190-14, 80+220+14, 190+220+14), outline=(234,205,118,150), width=2)
cover = Image.alpha_composite(cover.convert("RGBA"), halo.filter(ImageFilter.GaussianBlur(6)))
cover.alpha_composite(av, (80,190))
cd_gold = ImageDraw.Draw(cover)
cd_gold.ellipse((80-10,190-10,80+230,190+230), outline=(234,205,118,200), width=3)
cd_gold.ellipse((80-18,190-18,80+238,190+238), outline=(234,205,118,60), width=2)
cd = ImageDraw.Draw(cover)

# 频谱波形（右下）
random.seed(11)
base_y = 566
pts = [(620, base_y)]
for i in range(0, 620, 4):
    v = (math.sin(i/38)*0.5 + math.sin(i/13)*0.3 + random.uniform(-0.35,0.35))
    v = max(-1,min(1,v))
    pts.append((620+i, base_y - v*52))
cd.line(pts, fill=(234,205,118,235), width=2, joint="curve")
cd.line([(620,566),(1240,566)], fill=(234,205,118,60), width=1)

# 文字
f_title = font(SANS, 108); f_sub = font(SANS_R, 30); f_tag = font(SANS_R, 24); f_small = font(SANS_R,20)
cd.text((360,138), "yzxhha", font=f_title, fill=(240,246,252))
cd.text((364,296), "零依赖 · 离线优先 · 全部 MIT", font=f_sub, fill=(234,205,118))
# 四个项目标签
tags = ["Douya HTML Studio","SDR Suite","ESP32 Console","Drosophila AI"]
x, y = 364, 372
for t in tags:
    tw = cd.textlength(t, font=f_tag)
    cd.rounded_rectangle((x,y,x+tw+34,y+44), radius=22, outline=(48,54,61,255), width=1, fill=(22,27,34,255))
    cd.text((x+17,y+10), t, font=f_tag, fill=(201,209,217))
    x += tw + 34 + 12
cd.text((364,468), "yzxhha.dpdns.org", font=f_small, fill=(110,118,129))
cd.text((344,500), "姜：MIT · Cloudflare Pages · 2027", font=f_small, fill=(72,79,88)) if False else None
cover.convert("RGB").save("assets/og-cover.png", optimize=True)
print("ok")
