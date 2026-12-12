"""產生 40 張媽媽早安圖（1080x1080 JPG），全部自繪，無外部素材。"""
import math, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
S = 1080
TITLE = ImageFont.truetype("/System/Library/Fonts/Supplemental/Songti.ttc", 300, index=2)  # Songti TC Bold
BODY = ImageFont.truetype("/System/Library/Fonts/STHeiti Medium.ttc", 64, index=0)          # Heiti TC

PALETTES = [  # 上、下漸層，標題色
    ((255, 224, 178), (255, 171, 145), (180, 60, 40)),
    ((255, 245, 200), (255, 205, 120), (170, 80, 10)),
    ((210, 240, 255), (160, 210, 250), (20, 80, 150)),
    ((220, 250, 220), (150, 220, 170), (30, 110, 60)),
    ((255, 225, 240), (245, 170, 200), (160, 40, 90)),
    ((235, 225, 255), (190, 170, 240), (80, 50, 150)),
    ((255, 240, 220), (250, 200, 160), (150, 70, 30)),
    ((225, 250, 245), (150, 225, 210), (20, 110, 100)),
    ((255, 250, 225), (240, 225, 150), (140, 100, 10)),
    ((255, 230, 225), (250, 180, 170), (170, 50, 50)),
]
BLESS = [
    "平安喜樂 天天開心", "願您今天笑口常開", "好心情 從早上開始", "陽光正好 萬事順心",
    "心想事成 福氣滿滿", "願您每天都溫暖自在", "日日是好日", "早晨好 一切美好",
    "幸福常在 平安相隨", "微笑面對每一天", "願您今天輕鬆愉快", "福氣臨門 喜事連連",
    "花開富貴 吉祥如意", "今天也要開開心心", "感恩有您 早安", "願好運一直陪著您",
    "清晨第一份祝福送給您", "美好的一天開始了", "心情好 日子就好", "願您被溫柔對待",
    "家和萬事興", "知足常樂 自在安心", "早安 今天也很棒", "願您處處遇見美好",
    "晨光溫暖 心也溫暖", "平平安安 快快樂樂", "笑一笑 好運到", "願您今天順順利利",
    "一早送上滿滿的愛", "歲月靜好 早安", "吉祥如意 事事順心", "願您天天有好心情",
    "好事正在發生", "新的一天 新的喜悅", "祝您今天心情晴朗", "平安是福 早安",
    "願您日子甜甜的", "早安 愛您", "春風滿面 喜氣洋洋", "願幸福常伴左右",
]

def grad(top, bot):
    im = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(im)
    for y in range(S):
        t = y / (S - 1)
        d.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bot)))
    return im

def sun(d, cx, cy, r):
    for k in range(16):
        a = k * math.pi / 8
        d.line([(cx + math.cos(a) * r * 1.25, cy + math.sin(a) * r * 1.25),
                (cx + math.cos(a) * r * 1.65, cy + math.sin(a) * r * 1.65)], fill=(255, 190, 60), width=14)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 200, 70), outline=(255, 160, 40), width=8)

def flower(d, cx, cy, r, col):
    for k in range(6):
        a = k * math.pi / 3
        px, py = cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.9
        d.ellipse([px - r * 0.6, py - r * 0.6, px + r * 0.6, py + r * 0.6], fill=col)
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=(255, 210, 80))

def hills(d, col):
    d.ellipse([-300, 860, 700, 1500], fill=col)
    d.ellipse([400, 900, 1400, 1500], fill=tuple(max(0, c - 25) for c in col))

def card(i):
    rnd = random.Random(i)
    top, bot, ink = PALETTES[i % 10]
    im = grad(top, bot)
    d = ImageDraw.Draw(im)
    motif = (i // 10) % 4
    fcols = [(255, 120, 150), (255, 160, 90), (240, 100, 120), (200, 120, 230), (255, 140, 170)]
    if motif == 0:
        sun(d, 860, 200, 95)
    elif motif == 1:
        for _ in range(7):
            flower(d, rnd.randint(60, 1020), rnd.choice([rnd.randint(60, 180), rnd.randint(900, 1020)]), rnd.randint(40, 70), rnd.choice(fcols))
    elif motif == 2:
        hills(d, (120, 190, 120)); sun(d, 540, 900, 110)
        hills(d, (120, 190, 120))
    else:
        sun(d, 200, 190, 85)
        for k in range(5):
            flower(d, 160 + k * 190, 980, 55, fcols[k])
    # 標題「早安」帶白色描邊
    d.text((S / 2, 470), "早安", font=TITLE, fill=ink, anchor="mm", stroke_width=10, stroke_fill=(255, 255, 255))
    # 祝福語白底圓角
    msg = BLESS[i]
    w = d.textlength(msg, font=BODY)
    box = [S / 2 - w / 2 - 40, 690, S / 2 + w / 2 + 40, 800]
    ov = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle(box, 40, fill=(255, 255, 255, 200))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im)
    d.text((S / 2, 745), msg, font=BODY, fill=ink, anchor="mm")
    im.save(OUT / f"{i + 1:02d}.jpg", quality=88)
    im.resize((240, 240)).save(OUT / f"{i + 1:02d}_s.jpg", quality=80)

for i in range(40):
    card(i)
print("ok")
