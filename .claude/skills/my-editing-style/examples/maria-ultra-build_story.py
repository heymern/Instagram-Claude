"""ULTRA laser resurfacing with Maria - treatment story, cut 3 (no text yet).

User notes (cut 3): no ASMR -> silent video (music added in Instagram);
faster fades, shorter clips, about 22-24 s. Medium moody grade kept.
Ends with the house end card: last shot blurs, white Nuveau logo fades in.
Run: python3 -I build_story.py [--preview]
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT.parent
REPO = RAW.parent.parent
LOGO = REPO / "brand" / "logos" / "nuveau-logo-vertical-wht.png"
W, H, FPS = 1080, 1920, 30
XF = 0.25                     # crossfade length (was 0.4)
PREVIEW = "--preview" in sys.argv

GRADE = ("curves=all='0/0 0.25/0.18 0.5/0.42 0.8/0.68 1/0.86',"
         "eq=contrast=1.1:saturation=0.85,"
         "colorbalance=rs=0.05:bs=-0.03:rm=0.02:bm=-0.02:rh=0.03:bh=-0.04,"
         "vignette=angle=PI/4.2")

# (clip, start, duration)
SHOTS = [
    ("IMG_6381", 0.3, 1.6),   # teaser: handpiece + red light close-up
    ("IMG_6363", 2.4, 1.6),   # cleanse
    ("IMG_6368", 0.8, 1.8),   # Maria's hands, massage
    ("IMG_6369", 2.2, 1.6),   # forehead massage, close
    ("IMG_6371", 1.2, 1.6),   # detail work, fine tool
    ("IMG_6373", 0.6, 1.5),
    ("IMG_6374", 1.0, 1.8),   # laser begins
    ("IMG_6376", 1.4, 2.0),
    ("IMG_6378", 1.8, 1.8),
    ("IMG_6380", 0.6, 1.8),   # top-down
    ("IMG_6383", 0.4, 1.6),   # Maria, focused
    ("IMG_6377", 2.2, 1.8),
    ("IMG_6385", 1.0, 2.0),   # soothing finish
]
END = ("IMG_6387", 0.2, 3.45)  # last shot: plays, then blurs under the logo
BLUR_AT, BLUR_FADE, LOGO_AT = 1.3, 0.8, 1.6


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2500:])
        raise SystemExit("ffmpeg failed")


def main():
    inputs, fc = [], []
    for clip, ss, dur in SHOTS + [END]:
        inputs += ["-ss", f"{ss}", "-t", f"{dur + 0.1}", "-i", str(RAW / f"{clip}.mov")]
    n = len(SHOTS)
    inputs += ["-loop", "1", "-t", f"{END[2]}", "-i", str(LOGO)]
    for i, (clip, ss, dur) in enumerate(SHOTS):
        fc.append(f"[{i}:v]scale={W}:{H}:flags=lanczos,fps={FPS},{GRADE},format=yuv420p,"
                  f"trim=0:{dur},setpts=PTS-STARTPTS[v{i}]")
    # end card: last shot sharp -> blurred (slightly darker), logo fades in
    d = END[2]
    fc.append(f"[{n}:v]scale={W}:{H}:flags=lanczos,fps={FPS},{GRADE},format=yuv420p,"
              f"trim=0:{d},setpts=PTS-STARTPTS,split[es][eb0]")
    fc.append("[eb0]gblur=sigma=30,eq=brightness=-0.05[eb]")
    fc.append(f"[es][eb]xfade=transition=fade:duration={BLUR_FADE}:offset={BLUR_AT}[ebg]")
    fc.append(f"[{n + 1}:v]scale=500:-1,format=rgba,fade=t=in:st={LOGO_AT}:d=0.7:alpha=1[lg]")
    fc.append(f"[ebg][lg]overlay=(W-w)/2:(H-h)/2:shortest=1,trim=0:{d},"
              f"setpts=PTS-STARTPTS,format=yuv420p[v{n}]")
    chain, offset = "v0", SHOTS[0][2]
    durs = [s[2] for s in SHOTS] + [d]
    for i in range(1, n + 1):
        offset -= XF
        fc.append(f"[{chain}][v{i}]xfade=transition=fade:duration={XF}:offset={offset:.3f}[x{i}]")
        chain = f"x{i}"
        offset += durs[i]
    total = offset
    out = ROOT / ("story_preview.mp4" if PREVIEW else "story_final.mp4")
    # silent stereo track so every app treats it as a normal video
    run(["ffmpeg", "-y", "-v", "error", *inputs,
         "-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", ";".join(fc),
         "-map", f"[{chain}]", "-map", f"{n + 2}:a", "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "veryfast" if PREVIEW else "slow", "-crf", "16",
         "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)])
    print(f"built {out.name}: {total:.2f}s, {n} shots + end card")


if __name__ == "__main__":
    main()
