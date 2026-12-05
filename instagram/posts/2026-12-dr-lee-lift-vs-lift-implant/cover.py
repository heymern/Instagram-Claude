"""Reel cover options for the Dr. Lee lift vs. lift + implant reel.

1080x1920. Everything important sits in the middle 1080x1350 (y 285-1635),
which is what the profile grid shows. Patient images are written to
exports/ (not committed). Run from the repo root:
    python3 instagram/posts/2026-12-dr-lee-lift-vs-lift-implant/cover.py <frames_dir>
where <frames_dir> holds side_8.9.png (blurred surgery frame) and
lee_1.6.png (Dr. Lee) extracted from the footage.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[3]
RAW = REPO / "raw" / "dr-lee-breast-aug-11-20"
OUT = REPO / "exports"
# Covers use Instrument Serif (user's cover font, OFL, kept in brand/fonts-open)
FONT = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Regular.ttf")
FONT_I = str(REPO / "brand" / "fonts-open" / "InstrumentSerif-Italic.ttf")
MONO = REPO / "brand" / "logos" / "nuveau-monogram-filled-wht.png"
W, H = 1080, 1920
GRID_TOP, GRID_BOT = 285, 1635


def fit(img, cx=0.5, cy=0.5):
    """Scale to cover 1080x1920, crop around (cx, cy) as fractions."""
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = int(min(max(img.width * cx - W / 2, 0), img.width - W))
    y = int(min(max(img.height * cy - H / 2, 0), img.height - H))
    return img.crop((x, y, x + W, y + H))


def shade(img, top=(0, 520, 0.62), bottom=(1300, 1920, 0.78)):
    """Dark gradients at top and bottom so white text reads."""
    ov = Image.new("L", (W, H), 0)
    px = ov.load()
    for yy in range(H):
        a = 0.0
        y0, y1, amax = top
        if yy < y1:
            a = max(a, amax * (1 - max(0, yy - y0) / (y1 - y0)))
        y0, y1, amax = bottom
        if yy > y0:
            a = max(a, amax * min(1, (yy - y0) / (y1 - y0)))
        v = int(255 * a)
        for xx in range(W):
            px[xx, yy] = v
    black = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.composite(black, img, ov)


def rich_line(img, cy, parts):
    """One centred line made of (text, font_path, size) runs, soft shadow."""
    runs = [(s, ImageFont.truetype(fp, sz)) for s, fp, sz in parts]
    widths = [f.getlength(s) for s, f in runs]
    x = W / 2 - sum(widths) / 2
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    pos = []
    for (s, f), w in zip(runs, widths):
        ds.text((x + 3, cy + 5), s, font=f, fill=(0, 0, 0, 170), anchor="ls")
        pos.append((x, s, f))
        x += w
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    img = Image.alpha_composite(img.convert("RGBA"), sh)
    d = ImageDraw.Draw(img)
    for x, s, f in pos:
        d.text((x, cy), s, font=f, fill=(255, 255, 255), anchor="ls")
    return img


def text(img, xy, s, size, anchor="mm", fill=(255, 255, 255), italic=False):
    f = ImageFont.truetype(FONT_I if italic else FONT, size)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 3, xy[1] + 4), s, font=f, fill=(0, 0, 0, 170), anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    img = Image.alpha_composite(img.convert("RGBA"), sh)
    ImageDraw.Draw(img).text(xy, s, font=f, fill=fill, anchor=anchor)
    return img


def monogram(img, cy, size=96):
    m = Image.open(MONO).convert("RGBA")
    m = m.resize((size, round(m.height * size / m.width)), Image.LANCZOS)
    img = img.convert("RGBA")
    img.alpha_composite(m, (W // 2 - size // 2, cy - m.height // 2))
    return img


def title_block(img, y=430):
    # "LIFT vs / LIFT with implant": caps upright, small words italic
    big, small = 168, 132
    img = rich_line(img, y + 40, [("LIFT ", FONT, big), ("vs", FONT_I, small)])
    img = rich_line(img, y + 212, [("LIFT ", FONT, big), ("with implant", FONT_I, small)])
    return img


def label(img, xy_text, xy_point, s):
    d = ImageDraw.Draw(img)
    d.line([xy_text[0], xy_text[1] + 40, xy_point[0], xy_point[1]], fill=(255, 255, 255), width=3)
    d.ellipse([xy_point[0] - 7, xy_point[1] - 7, xy_point[0] + 7, xy_point[1] + 7],
              outline=(255, 255, 255), width=3)
    return text(img, xy_text, s, 64, italic=True)


def main(frames):
    frames = Path(frames)
    OUT.mkdir(exist_ok=True)

    # A: the result (most symmetrical front view, N stickers)
    a = fit(Image.open(RAW / "photo_1.jpg").convert("RGB"), 0.5, 0.52)
    a = shade(a)
    a = title_block(a)
    a = text(a, (W // 2, 1480), "Dr. Lee shows the difference", 62, italic=True)
    a = monogram(a, 1580)
    a.convert("RGB").save(OUT / "cover-A-result.jpg", quality=95)

    # B: the side-by-side in surgery (blurred frame, hands clear), sides labelled
    src = Image.open(frames / "side_8.9.png").convert("RGB")       # 720x1280
    crop = src.crop((170, 150, 170 + 560, 150 + 996))               # 9:16
    b = crop.resize((W, H), Image.LANCZOS)
    # bottom fades to near-black by y=1500 so the tissue tray never shows
    b = shade(b, top=(0, 620, 0.7), bottom=(1230, 1500, 0.97))
    b = title_block(b, y=410)
    b = b.convert("RGB")
    b = label(b, (300, 740), (430, 935), "Lift + implant")      # sizer side, upper pole
    b = label(b, (790, 740), (840, 955), "Lift alone")          # lift-only side, upper pole
    b = text(b, (W // 2, 1490), "Dr. Lee shows the difference", 62, italic=True)
    b = monogram(b, 1590)
    b.convert("RGB").save(OUT / "cover-B-comparison.jpg", quality=95)

    # C: Dr. Lee in the OR
    c = Image.open(frames / "lee_1.6.png").convert("RGB")
    c = fit(c.crop((0, 0, 620, 1102)), 0.5, 0.45)
    c = shade(c, top=(0, 640, 0.7), bottom=(1250, 1920, 0.85))
    c = title_block(c)
    c = text(c, (W // 2, 1470), "Dr. Lee explains", 66, italic=True)
    c = monogram(c, 1575)
    c.convert("RGB").save(OUT / "cover-C-dr-lee.jpg", quality=95)
    print("wrote", [p.name for p in sorted(OUT.glob("cover-*.jpg"))])


if __name__ == "__main__":
    main(sys.argv[1])
