import os
from PIL import Image, ImageDraw

src = Image.open("icon.png").convert("RGB")
res = "android/app/src/main/res"
legacy = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
fore = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}

for d in legacy:
    folder = os.path.join(res, "mipmap-" + d)
    os.makedirs(folder, exist_ok=True)
    n = legacy[d]
    sq = src.resize((n, n), Image.LANCZOS)
    sq.save(os.path.join(folder, "ic_launcher.png"))
    big = Image.new("L", (n * 4, n * 4), 0)
    ImageDraw.Draw(big).ellipse((0, 0, n * 4 - 1, n * 4 - 1), fill=255)
    mask = big.resize((n, n), Image.LANCZOS)
    rd = sq.convert("RGBA")
    rd.putalpha(mask)
    rd.save(os.path.join(folder, "ic_launcher_round.png"))
    f = fore[d]
    canvas = Image.new("RGBA", (f, f), (0, 0, 0, 0))
    inner = int(f * 0.62)
    logo = src.resize((inner, inner), Image.LANCZOS).convert("RGBA")
    canvas.paste(logo, ((f - inner) // 2, (f - inner) // 2))
    canvas.save(os.path.join(folder, "ic_launcher_foreground.png"))

vals = os.path.join(res, "values")
os.makedirs(vals, exist_ok=True)
with open(os.path.join(vals, "ic_launcher_background.xml"), "w") as fh:
    fh.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#000000</color>\n</resources>\n')
print("icons done")
