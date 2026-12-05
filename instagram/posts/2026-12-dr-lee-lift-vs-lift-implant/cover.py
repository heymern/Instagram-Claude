"""Reel cover options for the Dr. Lee lift vs. lift + implant reel (v2).

House cover style (from the Nuveau grid): one huge word in capitals with
small italic words tucked tight above/below, centred, plain white, NO shadow,
no dark bars. Labels are small white tags with lavender italic text (like the
BEFORE/AFTER tags). Font: Instrument Serif (brand/fonts-open).

1080x1920; everything important inside the middle 1080x1350 (grid crop).
Patient images go to exports/ (not committed). Run from the repo root:
    python3 instagram/posts/2026-12-dr-lee-lift-vs-lift-implant/cover.py <frames_dir>
<frames_dir> holds r35_1.0.png (IMG_7635 at 1.0 s).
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
    """LIFT / vs / Lift / + implant - first LIFT in capitals, second Lift in
    normal case (both upright), small words italic. Stacked tight, centred.
    y = baseline of the first LIFT; k scales the whole block."""
    d = ImageDraw.Draw(img)
    centred(d, y, "LIFT", REG, int(300 * k))
    centred(d, y + 92 * k, "vs", ITA, int(120 * k))
    centred(d, y + 330 * k, "Lift", REG, int(300 * k))
    centred(d, y + 440 * k, "+ implant", ITA, int(140 * k))
    return img


def runs_line(img, cx, y, parts):
    """One line of runs centred on x=cx, baseline y. No shadow.
    A run is (text, font_path, size); (None, None, px) adds a gap of px."""
    d = ImageDraw.Draw(img)
    items = []
    for t, fp, sz in parts:
        if t is None:
            items.append((None, None, sz))
        else:
            f = ImageFont.truetype(fp, sz)
            items.append((t, f, f.getlength(t)))
    x = cx - sum(w for _, _, w in items) / 2
    for t, f, w in items:
        if t is not None:
            d.text((x, y), t, font=f, fill=WHITE, anchor="ls")
        x += w
    return img


def title2(img, cx, cy, k=1.0):
    """Two lines: "LIFT vs" (LIFT upright capitals, vs italic, set close) /
    "lift + implant" (all italic, lowercase). Line 1 is centred on (cx, cy):
    cy is the vertical middle of the capitals."""
    big = int(230 * k)
    base = cy + big * 0.345           # capital height is ~0.69 of the size
    img = runs_line(img, cx, base, [("LIFT", REG, big), (None, None, 14 * k),
                                     ("vs", ITA, int(120 * k))])
    img = runs_line(img, cx, base + 150 * k, [("lift + implant", ITA, int(150 * k))])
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

    # User's pick (draft 3 layout): result at the top, title on the drape.
    # A: photo_1 (most symmetrical front photo)
    ph = Image.open(RAW / "photo_1.jpg").convert("RGB")             # 1500x2000
    z = 1.104
    ph = ph.resize((round(ph.width * z), round(ph.height * z)), Image.LANCZOS)
    # crop so her midline is at x=540 and the breasts sit at the frame centre
    x0, y0 = 240, 28
    r = calm(ph.crop((x0, y0, x0 + W, y0 + H)), dim=0.9)
    r = title2(r, 544, 882)     # centred between the two N stickers (213,879)/(876,885)
    r.save(OUT / "cover-A-photo1.jpg", quality=95)

    print("wrote", [p.name for p in sorted(OUT.glob("cover-*.jpg"))])


if __name__ == "__main__":
    main(sys.argv[1])
