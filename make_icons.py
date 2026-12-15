import os, sys, shutil
from PIL import Image, ImageDraw

SRC = "icon.png"
RES = "android/app/src/main/res"
if not os.path.exists(SRC):
    print("icon.png tidak ada, pakai ikon bawaan")
    sys.exit(0)

img = Image.open(SRC).convert("RGBA")
w, h = img.size
s = min(w, h)
x, y = (w - s) // 2, (h - s) // 2
img = img.crop((x, y, x + s, y + s))

for d, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
    out = os.path.join(RES, "mipmap-" + d)
    os.makedirs(out, exist_ok=True)
    ic = img.resize((px, px), Image.LANCZOS)
    ic.save(os.path.join(out, "ic_launcher.png"))
    mask = Image.new("L", (px * 4, px * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, px * 4 - 1, px * 4 - 1), fill=255)
    rd = ic.copy()
    rd.putalpha(mask.resize((px, px), Image.LANCZOS))
    rd.save(os.path.join(out, "ic_launcher_round.png"))

shutil.rmtree(os.path.join(RES, "mipmap-anydpi-v26"), ignore_errors=True)
print("ikon diganti")
