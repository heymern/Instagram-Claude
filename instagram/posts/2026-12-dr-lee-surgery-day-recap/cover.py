"""Reel cover options for Dr. Lee's surgery-day recap (IMG_2217).

House cover style (voice.md): Instrument Serif, big upright CAPITALS with
small italic words set close, centred, plain white, NO shadow. Title sits on
his black scrubs, never over his face. Light and bright (not graded moody).
Everything important inside the middle 1080x1350 (grid crop, y 285-1635).

Frames come from the raw footage (not committed); covers go to exports/.
Run from the repo root:
    python3 instagram/posts/2026-12-dr-lee-surgery-day-recap/cover.py <frames_dir>
<frames_dir> holds full_4.9.png and full_47.3.png (IMG_2217 at those seconds).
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


def frame(path, face, z, face_y=600):
    """Crop the 4K frame at zoom z with his face centred at (540, face_y)."""
    img = Image.open(path).convert("RGB")
    cw, ch = img.width / z, img.height / z
    x0 = min(max(face[0] - cw / 2, 0), img.width - cw)
    y0 = min(max(face[1] - face_y / H * ch, 0), img.height - ch)
    img = img.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch)))
    img = img.resize((W, H), Image.LANCZOS)
    img = ImageEnhance.Brightness(img).enhance(1.04)     # light and bright
    return ImageEnhance.Contrast(img).enhance(1.03)


def runs_line(img, y, parts, cx=W / 2):
    """One line of runs centred on cx, baseline y. A run is (text, font, size);
    (None, None, px) is a gap."""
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


def no_slowing_down(img, base):
    """NO / slowing down - big upright NO, italic line under it."""
    img = runs_line(img, base, [("NO", REG, 300)])
    return runs_line(img, base + 150, [("slowing down", ITA, 150)])


def last_surgeries(img, base):
    """the LAST / surgeries of 2026."""
    img = runs_line(img, base, [("the", ITA, 120), (None, None, 18), ("LAST", REG, 260)])
    return runs_line(img, base + 140, [("surgeries of 2026", ITA, 128)])


def today_in_the_or(img, base):
    """TODAY / in the OR - user's pick of words. Big upright TODAY, italic
    line under it with OR kept in capitals."""
    img = runs_line(img, base, [("TODAY", REG, 235)])
    return runs_line(img, base + 125, [("in the OR", ITA, 125)])


def main(frames):
    frames = Path(frames)
    OUT.mkdir(exist_ok=True)
    smile = frame(frames / "full_4.9.png", (1126, 1098), 1.30, face_y=610)
    calm = frame(frames / "full_47.3.png", (1154, 1463), 1.30, face_y=610)
    for old in OUT.glob("cover-dr-lee-recap-*.jpg"):
        old.unlink()
    for name, img in (("smile", smile), ("calm", calm)):
        today_in_the_or(img.copy(), 1075).save(OUT / f"cover-dr-lee-recap-today-in-the-or-{name}.jpg", quality=95)
    print("wrote", sorted(p.name for p in OUT.glob("cover-dr-lee-recap-*.jpg")))


if __name__ == "__main__":
    main(sys.argv[1])
