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

FRAMES = {"6362-1.8-slim-more": ("IMG_6362", 1.8, 1.5)}
# 6368 at 2.9 s, cropped in from the 2160x3840 source: keeps the front of
# Maria's face (cuts the side of her head and under-chin) and makes the
# patient's face bigger. (x, y, w) of a 9:16 crop.
CROPS = {"6368-2.9-tight": ("IMG_6368", 2.9, (450, 800, 1710)),
         "6368-2.9-mild": ("IMG_6368", 2.9, (190, 338, 1970))}


def slim_neck(img, k):
    """Subtle neck slimming (user request; check Maria is happy with it).
    Smooth local warp: lifts the under-chin line and brings both neck edges in.
    Coordinates are for IMG_6362 at 1.8 s on the 1080x1920 frame."""
    import numpy as np, cv2
    a = np.array(img)[:, :, ::-1]
    hh, ww = a.shape[:2]
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    mx, my = xx.copy(), yy.copy()
    def g(cx, cy, sx, sy):
        return np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2) / 2)
    my += k * 11 * g(240, 805, 95, 32)
    mx += k * 12 * g(345, 905, 26, 75)
    mx -= k * 9 * g(175, 885, 40, 60)
    out = cv2.remap(a, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return Image.fromarray(out[:, :, ::-1].copy())


def crop_frame(clip, t, box):
    x, y, w = box
    h = round(w * 16 / 9)
    out = SCR / f"{clip}_{t}_crop.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(RAW / f"{clip}.mov"),
                    "-frames:v", "1", "-vf",
                    f"crop={w}:{h}:{x}:{y},scale={W}:{H}:flags=lanczos,{BRIGHT}", str(out)],
                   check=True)
    return Image.open(out).convert("RGB")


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
    for key, (clip, t, slim) in FRAMES.items():
        img = frame(clip, t)
        if slim:
            img = slim_neck(img, slim)
        img = title(img)
        img.save(OUT / f"cover-maria-ultra-{key}.jpg", quality=95)
    for key, (clip, t, box) in CROPS.items():
        title(crop_frame(clip, t, box)).save(OUT / f"cover-maria-ultra-{key}.jpg", quality=95)
    print("wrote", sorted(p.name for p in OUT.glob("cover-maria-ultra-*.jpg")))


if __name__ == "__main__":
    main()
