"""Reel cover options for the Dr. Lee lift vs. lift + implant reel (v2).

House cover style (from the Nuveau grid): one huge word in capitals with
small italic words tucked tight above/below, centred, plain white, NO shadow,
no dark bars. Labels are small white tags with lavender italic text (like the
BEFORE/AFTER tags). Font: Instrument Serif (brand/fonts-open).

1080x1920; everything important inside the middle 1080x1350 (grid crop).
Patient images go to exports/ (not committed). Run from the repo root:
    python3 instagram/posts/2026-12-dr-lee-lift-vs-lift-implant/cover.py <frames_dir>
<frames_dir> holds side_8.9.png (blurred surgery frame) and lee_1.6.png.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

REPO = Path(__file__).resolve().parents[3]
RAW = REPO / "raw" / "dr-lee-breast-aug-11-20"
OUT = REPO / "exports"
REG = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Regular.ttf")
ITA = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Italic.ttf")
MONO = REPO / "brand" / "logos" / "nuveau-monogram-filled-wht.png"
W, H = 1080, 1920
WHITE = (255, 255, 255)
LAV = (160, 140, 192)      # lavender for tag text on white


def fit(img, cx=0.5, cy=0.5):
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = int(min(max(img.width * cx - W / 2, 0), img.width - W))
    y = int(min(max(img.height * cy - H / 2, 0), img.height - H))
    return img.crop((x, y, x + W, y + H))


def calm(img, dim=0.86, sat=0.9):
    """Gentle overall dim/desaturate so white type reads - no shadows, no bars."""
    img = ImageEnhance.Color(img).enhance(sat)
    return ImageEnhance.Brightness(img).enhance(dim)


def centred(d, cy, s, path, size, fill=WHITE, dx=0):
    f = ImageFont.truetype(path, size)
    d.text((W / 2 + dx, cy), s, font=f, fill=fill, anchor="ms")


def title(img, y, k=1.0):
    """LIFT / vs / LIFT / with implant - stacked tight, like BUSY or GOLD STANDARD.
    y = baseline of the first LIFT; k scales the whole block."""
    d = ImageDraw.Draw(img)
    centred(d, y, "LIFT", REG, int(300 * k))
    centred(d, y + 92 * k, "vs", ITA, int(120 * k))
    centred(d, y + 330 * k, "LIFT", REG, int(300 * k))
    centred(d, y + 432 * k, "with implant", ITA, int(132 * k))
    return img


def tag(img, cx, cy, s, size=50):
    """White tag with lavender italic text (house BEFORE/AFTER style)."""
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(ITA, size)
    w = f.getlength(s)
    pad_x, h = 26, size + 18
    box = [cx - w / 2 - pad_x, cy - h / 2, cx + w / 2 + pad_x, cy + h / 2]
    d.rectangle(box, fill=WHITE)
    d.text((cx, cy + 2), s, font=f, fill=LAV, anchor="mm")
    return img


def monogram(img, cy, size=84):
    m = Image.open(MONO).convert("RGBA")
    m = m.resize((size, round(m.height * size / m.width)), Image.LANCZOS)
    img = img.convert("RGBA")
    img.alpha_composite(m, (W // 2 - size // 2, cy - m.height // 2))
    return img.convert("RGB")


def main(frames):
    frames = Path(frames)
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("cover-*.jpg"):
        old.unlink()

    # 1: side-by-side in surgery, sides tagged. Crop stops above the tray.
    src = Image.open(frames / "side_8.9.png").convert("RGB")       # 720x1280
    crop = src.crop((170, 40, 170 + 520, 40 + 924))                  # 9:16
    a = calm(crop.resize((W, H), Image.LANCZOS), dim=0.86)
    a = title(a, 600)
    a = tag(a, 330, 1330, "with implant")                             # sizer side
    a = tag(a, 790, 1330, "lift alone")                               # lift-only side
    a.save(OUT / "cover-1-comparison.jpg", quality=95)

    # 2: Dr. Lee in the OR (no patient in frame); title on his gown, face clear
    c = Image.open(frames / "lee_1.6.png").convert("RGB")
    c = calm(c.crop((0, 230, 560, 230 + 996)).resize((W, H), Image.LANCZOS), dim=0.88)
    c = title(c, 1050, k=0.9)
    c.save(OUT / "cover-2-dr-lee.jpg", quality=95)

    # 3: the result up top, title on the plain green drape below
    ph = Image.open(RAW / "photo_1.jpg").convert("RGB")             # 1500x2000
    z = 1.104                                                        # 0.96 fit x 1.15
    ph = ph.resize((round(ph.width * z), round(ph.height * z)), Image.LANCZOS)
    x0 = (ph.width - W) // 2
    r = calm(ph.crop((x0, 288, x0 + W, 288 + H)), dim=0.9)
    r = title(r, 1195, k=0.9)
    r.save(OUT / "cover-3-result.jpg", quality=95)
    print("wrote", [p.name for p in sorted(OUT.glob("cover-*.jpg"))])


if __name__ == "__main__":
    main(sys.argv[1])
