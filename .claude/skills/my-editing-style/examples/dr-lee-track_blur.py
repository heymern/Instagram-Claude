"""Frame-accurate nipple tracking + blur for the Dr. Lee reel (draft 10).

For each clip: decode at constant 30 fps, track every nipple between the
hand-measured keyframes (template matching forward from one keyframe and
backward from the next, blended; falls back to the measured line where a
hand covers it), then paint a soft round blur at the tracked position on
every frame and write <clip>_blur.mp4 (near-lossless). build.py uses these
files for the surgery shots.

Run: python track_blur.py            (writes blurred clips + a check sheet)
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent
RAW = ROOT.parent
OUT = ROOT / "blurred"
OUT.mkdir(exist_ok=True)
W, H, FPS = 720, 1280, 30

sys.path.insert(0, str(ROOT))
from build import NIPPLE_TRACKS  # noqa: E402  (keyframes live in build.py)

TEMPLATE = 44      # template size, px
SEARCH = 46        # search radius per frame, px
MAX_DEV = 55       # max allowed distance from the measured line, px
MIN_SCORE = 0.55   # below this the match is not trusted
FEATHER = 14       # soft edge of the blur, px
# Busy windows (hands all over, fast camera): no auto-tracking, follow the
# dense hand measurements, and grow the blur so a +-30 px error can't show.
BUSY = {"IMG_7631": {0: [(3.25, 4.05), (5.45, 7.45)]},
        "IMG_7629": {1: [(20.85, 21.85)]}}   # untouched side entering frame
BIG_D = 150
RAMP = 0.2         # s to grow/shrink the blur at a busy window edge


def decode(clip):
    cmd = ["ffmpeg", "-v", "error", "-i", str(RAW / f"{clip}.mp4"), "-vf", f"fps={FPS}",
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def interp(keys, t):
    if t <= keys[0][0]:
        return keys[0][1], keys[0][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            w = (t - t0) / (t1 - t0)
            return x0 + (x1 - x0) * w, y0 + (y1 - y0) * w
    return keys[-1][1], keys[-1][2]


def match(gray, tpl, cx, cy):
    h = TEMPLATE // 2
    x0, y0 = int(max(0, cx - h - SEARCH)), int(max(0, cy - h - SEARCH))
    x1, y1 = int(min(W, cx + h + SEARCH)), int(min(H, cy + h + SEARCH))
    win = gray[y0:y1, x0:x1]
    if win.shape[0] < TEMPLATE or win.shape[1] < TEMPLATE:
        return cx, cy, 0.0
    res = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED)
    _, score, _, loc = cv2.minMaxLoc(res)
    return x0 + loc[0] + h, y0 + loc[1] + h, score


def patch(gray, cx, cy):
    h = TEMPLATE // 2
    cx, cy = int(round(cx)), int(round(cy))
    if cx - h < 0 or cy - h < 0 or cx + h > W or cy + h > H:
        return None
    return gray[cy - h:cy + h, cx - h:cx + h].copy()


def run_dir(gray, keys, i0, i1, step):
    """Track from frame i0 toward i1 (step +1/-1), starting at the keyframe."""
    pos = {}
    cx, cy = interp(keys, i0 / FPS)
    tpl0 = patch(gray[i0], cx, cy)
    tpl = tpl0
    pos[i0] = (cx, cy, 1.0)
    i = i0
    while i != i1:
        i += step
        if tpl is None:
            pos[i] = (*interp(keys, i / FPS), 0.0)
            continue
        nx, ny, s = match(gray[i], tpl, cx, cy)
        lx, ly = interp(keys, i / FPS)
        if s < MIN_SCORE or np.hypot(nx - lx, ny - ly) > MAX_DEV:
            nx, ny, s = lx, ly, 0.0          # occluded / lost: use measured line
        else:
            newp = patch(gray[i], nx, ny)
            if newp is not None:             # slow template update vs drift
                tpl = cv2.addWeighted(tpl0, 0.5, newp, 0.5, 0)
        cx, cy = nx, ny
        pos[i] = (cx, cy, s)
    return pos


def in_busy(windows, t, pad=0.0):
    return any(a - pad <= t <= b + pad for a, b in windows)


def diameter(d, windows, t):
    """Small blur normally; grows smoothly to BIG_D inside busy windows."""
    w = 0.0
    for a, b in windows:
        if a <= t <= b:
            w = 1.0
        elif a - RAMP < t < a:
            w = max(w, (t - (a - RAMP)) / RAMP)
        elif b < t < b + RAMP:
            w = max(w, ((b + RAMP) - t) / RAMP)
    return int(round(d + (BIG_D - d) * w))


def track(gray, keys, n, windows=()):
    """Per-frame (x, y) for frames covered by the keyframes."""
    out = {}
    for (t0, x0, y0), (t1, x1, y1) in zip(keys, keys[1:]):
        i0, i1 = round(t0 * FPS), min(round(t1 * FPS), n - 1)
        if i1 <= i0:
            continue
        offscreen = x0 >= 760 or x1 >= 760 or in_busy(windows, (t0 + t1) / 2)
        if offscreen:
            for i in range(i0, i1 + 1):
                out[i] = interp(keys, i / FPS)
            continue
        fw = run_dir(gray, keys, i0, i1, +1)
        bw = run_dir(gray, keys, i1, i0, -1)
        for i in range(i0, i1 + 1):
            w = (i - i0) / (i1 - i0)
            (fx, fy, fs), (bx, by, bs) = fw[i], bw[i]
            if fs == 0.0 and bs > 0:
                w = 1.0
            elif bs == 0.0 and fs > 0:
                w = 0.0
            out[i] = (fx * (1 - w) + bx * w, fy * (1 - w) + by * w)
    return out


def paint(frame, cx, cy, d):
    r = d // 2
    x0, y0 = int(cx) - r, int(cy) - r
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + d), min(H, y0 + d)
    if xb <= xa or yb <= ya:
        return
    pad = 40
    px0, py0, px1, py1 = max(0, xa - pad), max(0, ya - pad), min(W, xb + pad), min(H, yb + pad)
    region = frame[py0:py1, px0:px1]
    blurred = cv2.GaussianBlur(region, (0, 0), sigmaX=d / 5)
    yy, xx = np.mgrid[py0:py1, px0:px1]
    dist = np.hypot(xx - cx, yy - cy)
    a = np.clip((r - dist) / FEATHER, 0, 1)[..., None]
    frame[py0:py1, px0:px1] = (blurred * a + region * (1 - a)).astype(np.uint8)


def main():
    sheet = []
    for clip, tracks in NIPPLE_TRACKS.items():
        frames = decode(clip).copy()
        gray = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
        n = len(frames)
        dense = []
        busy = BUSY.get(clip, {})
        for ti, (d, keys) in enumerate(tracks):
            dense.append((d, busy.get(ti, []), track(gray, keys, n, busy.get(ti, []))))
        (OUT / f"{clip}_track.json").write_text(json.dumps(
            [{"d": d, "pos": {str(k): v for k, v in pts.items()}} for d, _w, pts in dense]))
        for d, wins, pts in dense:
            for i, (x, y) in pts.items():
                dd = diameter(d, wins, i / FPS)
                if i < n and x < W + dd:
                    paint(frames[i], x, y, dd)
        enc = subprocess.Popen(
            ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
             "-crf", "8", "-preset", "medium", "-pix_fmt", "yuv420p",
             str(OUT / f"{clip}_blur.mp4")], stdin=subprocess.PIPE)
        enc.stdin.write(frames.tobytes())
        enc.stdin.close()
        enc.wait()
        print(f"{clip}: {n} frames, {sum(len(p) for _, _w, p in dense)} tracked points")


if __name__ == "__main__":
    main()
