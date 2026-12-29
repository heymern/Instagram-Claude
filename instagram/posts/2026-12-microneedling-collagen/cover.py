"""Reel cover for the microneedling "400% collagen" clip.

House cover style (voice.md): Instrument Serif, one big upright CAPITALS word
with small italic lines set close, centred in the feed crop (y ~960), plain
white, NO shadow. Light and bright (the clip itself is graded moody). Title
never over a face. Frames come from the raw clip (not committed); covers go
to exports/.
Run from the repo root:
    python3 instagram/posts/2026-12-microneedling-collagen/cover.py <frames_dir>
<frames_dir> holds full_<t>.png frames of the clip.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "exports"
REG = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Regular.ttf")
ITA = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Italic.ttf")
W, H = 1080, 1920
WHITE = (255, 255, 255)


def bright(img, b=1.12, c=0.97, dim=1.0):
    img = ImageEnhance.Brightness(img).enhance(b * dim)
    return ImageEnhance.Contrast(img).enhance(c)


def line(img, y, text, font, size):
    d = ImageDraw.Draw(img)
    d.text((W / 2, y), text, font=ImageFont.truetype(font, size), fill=WHITE, anchor="ms")


def title(img, cy):
    """microneedling boosts your / COLLAGEN / by how much?  cy = middle of COLLAGEN."""
    base = cy + 200 * 0.345
    line(img, base - 175, "microneedling boosts your", ITA, 92)
    line(img, base, "COLLAGEN", REG, 200)
    line(img, base + 120, "by how much?", ITA, 118)
    return img


def runs(img, y, parts):
    """Centred line of (text, font, size) runs; (None, None, px) is a gap."""
    d = ImageDraw.Draw(img)
    items = [(t, ImageFont.truetype(f, z) if t else None,
              ImageFont.truetype(f, z).getlength(t) if t else z) for t, f, z in parts]
    x = W / 2 - sum(w for *_, w in items) / 2
    for t, f, w in items:
        if t:
            d.text((x, y), t, font=f, fill=WHITE, anchor="ls")
        x += w


def t_400(img, cy):
    """400% / more collagen?  - the audio's payoff number, huge."""
    base = cy + 330 * 0.345
    line(img, base, "400%", REG, 330)
    line(img, base + 130, "more collagen?", ITA, 130)
    return img


def t_hype(img, cy):
    """worth the HYPE? / microneedling"""
    base = cy + 250 * 0.345
    runs(img, base, [("worth the", ITA, 110), (None, None, 16), ("HYPE?", REG, 250)])
    line(img, base + 130, "microneedling", ITA, 130)
    return img


def t_elena(img, cy):
    """Elena's / COLLAGEN / boost - for the collab post"""
    base = cy + 220 * 0.345
    line(img, base - 175, "Elena’s", ITA, 120)
    line(img, base, "COLLAGEN", REG, 220)
    line(img, base + 125, "boost", ITA, 130)
    return img


def t_glow(img, cy):
    """the GLOW / starts with collagen"""
    base = cy + 300 * 0.345
    runs(img, base, [("the", ITA, 120), (None, None, 16), ("GLOW", REG, 300)])
    line(img, base + 130, "starts with collagen", ITA, 110)
    return img


def t_over30(img, cy):
    """over 30? / this is for you.  - user note: "over 30?" in italics,
    "this is for you." upright (not italic)."""
    base = cy + 240 * 0.345
    line(img, base, "OVER 30?", ITA, 250)
    line(img, base + 112, "This is for you.", REG, 130)   # tightened (was +140)
    return img


# (name, frame time, title function, title centre y)
OPTIONS = [
    ("over30", "0.3", t_over30, 860),
    ("how-much", "0.3", title, 930),
    ("how-much", "9.0", title, 930),
    ("400", "0.3", t_400, 830),   # higher: keeps "more collagen?" off her face
    ("hype", "9.0", t_hype, 930),
    ("elena", "8.2", t_elena, 960),
    ("glow", "1.5", t_glow, 900),
]


def main(frames):
    frames = Path(frames)
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("cover-microneedling-*.jpg"):
        old.unlink()
    for name, t, fn, cy in OPTIONS:
        img = Image.open(frames / f"full_{t}.png").convert("RGB")
        if name == "over30":
            # user note: crop Elena's bun out of the feed view. Zoom 1.10 so
            # source y 425 (her bangs) lands on the grid's top edge (y 285).
            z = 1.10
            y0 = 425 - 285 / z
            x0 = (W - W / z) / 2
            img = img.crop((round(x0), round(y0), round(x0 + W / z), round(y0 + H / z)))
            img = img.resize((W, H), Image.LANCZOS)
        img = bright(img, dim=0.82)   # a touch darker so the white title reads (no shadow)
        fn(img, cy).save(OUT / f"cover-microneedling-{name}-{t}.jpg", quality=95)
    print("wrote", sorted(p.name for p in OUT.glob("cover-microneedling-*.jpg")))


if __name__ == "__main__":
    main(sys.argv[1])
