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


def main(frames):
    frames = Path(frames)
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("cover-microneedling-*.jpg"):
        old.unlink()
    picks = {"9.0": 930, "0.3": 930}     # frame -> title centre y
    for t, cy in picks.items():
        img = Image.open(frames / f"full_{t}.png").convert("RGB")
        img = bright(img, dim=0.82)   # a touch darker so the white title reads (no shadow)
        title(img, cy).save(OUT / f"cover-microneedling-collagen-{t}.jpg", quality=95)
    print("wrote", sorted(p.name for p in OUT.glob("cover-microneedling-*.jpg")))


if __name__ == "__main__":
    main(sys.argv[1])
