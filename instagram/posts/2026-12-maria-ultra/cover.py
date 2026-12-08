"""Reel cover: Maria, ULTRA laser resurfacing.

Instrument Serif, white, no shadow, close letter and line spacing, centred on
the frame middle (x 540, y 960) so it is centred on both the Reels page
(1080x1920) and the feed/grid crop (1080x1350, y 285-1635).
Light and bright grade (not the moody video grade).
Run from repo root: python3 -I instagram/posts/2026-12-maria-ultra/cover.py
Images go to exports/ (not committed).
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[3]
RAW = REPO / "raw" / "2026-09-22-shoot"
OUT = REPO / "exports"
SCR = Path("/tmp/claude-0/-home-user-Instagram-Claude/c59b03ee-8d69-5edb-8702-8fab15949ddc/scratchpad/shoot/cov")
REG = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Regular.ttf")
ITA = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Italic.ttf")
W, H = 1080, 1920
TRACK = -0.02          # letter spacing as a fraction of size (close-ish)

# light & bright: lift mids, gentle warmth, clean whites, no vignette
BRIGHT = ("curves=all='0/0 0.25/0.29 0.5/0.57 0.8/0.86 1/1',"
          "eq=contrast=1.02:saturation=1.04,colorbalance=rm=0.015:bm=-0.015")

FRAMES = {"6368-1.8": ("IMG_6368", 1.8), "6368-0.7": ("IMG_6368", 0.7),
          "6368-2.9": ("IMG_6368", 2.9), "6362-1.8": ("IMG_6362", 1.8)}


def frame(clip, t):
    out = SCR / f"{clip}_{t}_bright.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(RAW / f"{clip}.mov"),
                    "-frames:v", "1", "-vf", f"scale={W}:{H}:flags=lanczos,{BRIGHT}", str(out)],
                   check=True)
    return Image.open(out).convert("RGB")


def width(s, f, size):
    return sum(f.getlength(c) for c in s) + TRACK * size * (len(s) - 1)


def line(d, cy, s, path, size):
    """Draw s centred on x=540 with its vertical middle (x-height-ish) at cy."""
    f = ImageFont.truetype(path, size)
    x = W / 2 - width(s, f, size) / 2
    base = cy + size * 0.33
    for c in s:
        d.text((x, base), c, font=f, fill=(255, 255, 255), anchor="ls")
        x += f.getlength(c) + TRACK * size
    return size


def title(img):
    """The treatment / I'D BOOK / before January 1st - block centred on y=960."""
    d = ImageDraw.Draw(img)
    rows = [("The treatment", ITA, 104), ("I'D BOOK", REG, 210), ("before January 1st", ITA, 104)]
    gaps = [148, 134]                       # more room above I'D BOOK so gaps look even
    total = sum(gaps)
    y = 960 - total / 2 + 8
    for (s, p, sz), g in zip(rows, gaps + [0]):
        line(d, y, s.replace("'", "’"), p, sz)
        y += g
    return img


def main():
    OUT.mkdir(exist_ok=True)
    for key, (clip, t) in FRAMES.items():
        img = title(frame(clip, t))
        img.save(OUT / f"cover-maria-ultra-{key}.jpg", quality=95)
    print("wrote", sorted(p.name for p in OUT.glob("cover-maria-ultra-*.jpg")))


if __name__ == "__main__":
    main()
