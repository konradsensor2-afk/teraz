"""Tworzy brakujące ikony NORSOK (folder icons/ i android-icons/) z pliku ikona_norsok.png.
Uruchamiane automatycznie na GitHubie przed budowaniem APK – działa także wtedy,
gdy przy wgrywaniu do repozytorium nie przeszły podfoldery z ikonami."""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
src = next((os.path.join(HERE, p) for p in ("ikona_norsok.png", "icons/icon-512.png", "norsok.png") if os.path.exists(os.path.join(HERE, p))), None)
if src:
    img = Image.open(src).convert("RGBA")
else:
    # Brak jakiejkolwiek ikony w repozytorium – rysujemy ikonę NORSOK sami (zielone sukno, złote N).
    from PIL import ImageDraw, ImageFont
    print("Brak ikona_norsok.png – rysuję ikonę NORSOK.")
    img = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((8, 8, 504, 504), 96, fill=(11, 61, 46, 255), outline=(227, 182, 74, 255), width=22)
    font = None
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(f):
            font = ImageFont.truetype(f, 330); break
    if font:
        d.text((256, 270), "N", font=font, fill=(242, 207, 107, 255), anchor="mm")
    else:
        d.polygon([(140, 400), (140, 112), (200, 112), (312, 300), (312, 112), (372, 112), (372, 400), (312, 400), (200, 212), (200, 400)], fill=(242, 207, 107, 255))
    img.save(os.path.join(HERE, "ikona_norsok.png"))
sq = lambda n: img.resize((n, n), Image.LANCZOS)

def padded(n, scale, bg=(11, 61, 46, 255)):
    im = Image.new("RGBA", (n, n), bg)
    ic = img.resize((int(n * scale),) * 2, Image.LANCZOS)
    im.alpha_composite(ic, ((n - ic.width) // 2,) * 2)
    return im

I = os.path.join(HERE, "icons"); os.makedirs(I, exist_ok=True)
for name, make in (("icon-192.png", lambda: sq(192)), ("icon-512.png", lambda: sq(512)), ("favicon-32.png", lambda: sq(32)),
                   ("maskable-192.png", lambda: padded(192, .78)), ("maskable-512.png", lambda: padded(512, .78)),
                   ("apple-touch-icon.png", lambda: padded(180, .9).convert("RGB"))):
    path = os.path.join(I, name)
    if not os.path.exists(path):
        make().save(path); print("utworzono", path)

M = os.path.join(HERE, "android-icons")
for d, n in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
    os.makedirs(os.path.join(M, f"mipmap-{d}"), exist_ok=True)
    for f in ("ic_launcher.png", "ic_launcher_round.png"):
        p = os.path.join(M, f"mipmap-{d}", f)
        if not os.path.exists(p):
            sq(n).save(p)
    p = os.path.join(M, f"mipmap-{d}", "ic_launcher_foreground.png")
    if not os.path.exists(p):
        fg = Image.new("RGBA", (int(n * 2.25),) * 2, (0, 0, 0, 0))
        ic = img.resize((int(n * 2.25 * .62),) * 2, Image.LANCZOS)
        fg.alpha_composite(ic, ((fg.width - ic.width) // 2,) * 2); fg.save(p)
os.makedirs(os.path.join(M, "values"), exist_ok=True)
x = os.path.join(M, "values", "ic_launcher_background.xml")
if not os.path.exists(x):
    open(x, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0B3D2E</color>\n</resources>\n')
print("Ikony gotowe.")
