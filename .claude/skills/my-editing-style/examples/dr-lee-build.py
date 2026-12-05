"""Build the Dr. Lee lift + implant reel (Nuveau house style).

Per-segment extract (30 ms audio fades) -> lossless concat -> one final pass
that burns the .ass captions LAST and masters audio to -14 LUFS.
Run: python build.py [--preview]
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent            # .../edit
RAW = ROOT.parent
REPO = RAW.parent.parent
FONTS = REPO / "brand" / "fonts"
LOGO = REPO / "brand" / "logos" / "nuveau-logo-vertical-wht.png"
SEG = ROOT / "segments"
SEG.mkdir(exist_ok=True)

W, H, FPS = 1080, 1920, 30
LAV = "&HD6B9C4&"  # #C4B9D6 in ASS (BGR) - no longer used for captions
CAP, BIG, CAP_Y = 72, 108, 1290   # caption size, payoff size, caption centre y

# Clean-up chain for the 720p phone footage: lanczos upscale, light denoise,
# gentle sharpen, light contrast lift.
FINISH = (f"scale={W}:{H}:flags=lanczos,hqdn3d=1.5:1.2:4:4,"
          "unsharp=5:5:0.55:5:5:0.0,eq=contrast=1.04:saturation=1.03,"
          f"fps={FPS},format=yuv420p")


def crop(w, h, x, y):
    return f"crop={w}:{h}:{x}:{y},"


FULL = ""                                  # whole 720x1280 frame
DOC_LEE_1 = crop(640, 1138, 0, 0)          # 1.125x, left side (clean, early 7629)
DOC_LEE_TIGHT = crop(540, 960, 0, 80)      # 1.33x punch-in on Dr. Lee
DOC_LEE_XTIGHT = crop(480, 853, 0, 110)    # 1.5x, keeps breast out of frame
DOC_7631 = crop(480, 853, 0, 20)           # 1.5x, crops out tissue and breast
DOC_7642_PUNCH = crop(576, 1024, 0, 20)    # 1.25x on Dr. Lee
SIDE_CROP = crop(520, 924, 200, 0)         # side-by-side, tissue tray below y=930
EARLY_CROP = crop(520, 924, 200, 100)      # 7629: frames both breasts, not Dr. Lee

# Nipple positions in source pixels (720x1280), measured on full-size gridded
# frames: (source time, x, y). Per clip: list of (blur diameter, track).
# Points off-frame (x >= 800) just park the patch outside the picture.
NIPPLE_TRACKS = {
    "IMG_7631": [
        (96, [  # sizer side (raw nipple, screen left)
            (2.6, 542, 838), (3.0, 482, 829), (3.3, 458, 792), (3.4, 465, 790),
            (3.5, 470, 785), (3.6, 470, 790), (3.7, 460, 805), (3.8, 452, 805),
            (3.9, 460, 775), (4.2, 462, 771), (4.6, 469, 762), (5.0, 443, 754),
            (5.4, 442, 750), (5.6, 470, 720), (5.8, 490, 712), (6.0, 500, 705),
            (6.1, 500, 710), (6.2, 500, 710), (6.3, 505, 710), (6.4, 505, 720),
            (6.5, 505, 725), (6.6, 505, 700), (6.8, 502, 690), (6.9, 500, 680),
            (7.0, 515, 675), (7.4, 494, 700), (7.8, 469, 700),
            (8.0, 446, 697), (8.2, 416, 697), (8.4, 389, 697), (8.6, 351, 697),
            (8.8, 331, 697), (9.0, 315, 697), (9.2, 300, 692), (9.4, 292, 688),
            (9.7, 290, 683), (10.0, 292, 700), (10.3, 300, 695), (10.6, 315, 690),
            (10.9, 335, 686), (11.2, 344, 670), (11.4, 351, 677), (11.6, 351, 686),
            (11.8, 360, 692), (12.0, 403, 720), (12.2, 475, 749), (12.4, 548, 792),
            (12.6, 590, 821), (12.8, 619, 850), (13.0, 630, 860)]),
        (104, [  # lift-only side (marked circle, screen right)
            (2.6, 860, 720), (7.8, 860, 720),
            (8.0, 740, 720), (8.2, 717, 720), (8.4, 681, 716), (8.6, 643, 713),
            (8.8, 623, 711), (9.0, 591, 710), (9.2, 572, 710), (9.4, 575, 710),
            (9.7, 582, 710), (10.0, 581, 720), (10.3, 584, 719), (10.6, 618, 710),
            (10.9, 643, 710), (11.2, 659, 710), (11.4, 663, 692), (11.6, 677, 706),
            (11.8, 677, 735), (12.0, 692, 735), (12.2, 860, 735), (13.0, 860, 735)]),
    ],
    "IMG_7629": [
        (96, [  # sizer side (raw nipple)
            (19.0, 557, 704), (19.4, 578, 714), (19.8, 594, 719), (20.2, 610, 714),
            (20.6, 599, 698), (21.0, 557, 697), (21.4, 515, 703), (21.8, 473, 697),
            (22.2, 437, 703), (22.6, 421, 697), (23.0, 426, 696), (23.4, 421, 701),
            (23.8, 426, 701), (24.2, 442, 722), (24.6, 463, 728)]),
        (124, [  # untouched side (natural areola, larger)
            (19.0, 880, 800), (20.8, 830, 800), (21.0, 800, 800), (21.2, 775, 797),
            (21.3, 760, 795), (21.4, 745, 790), (21.5, 725, 785), (21.6, 700, 775),
            (21.7, 675, 762), (21.8, 689, 745), (22.2, 647, 750),
            (22.6, 605, 760), (23.0, 636, 775), (23.4, 631, 780), (23.8, 631, 786),
            (24.2, 641, 796), (24.6, 652, 828)]),
    ],
}

# (audio clip, a_start, a_end, visual)
#   visual = ("same", crop)                       picture from the audio clip
#          = ("video", clip, v_start, crop)       B-roll from another clip
#          = ("photo", file, z0, z1, group)       photo with slow push-in;
#            segments sharing a group continue one smooth move
SEGMENTS = [
    # INTRO (opens on Dr. Lee - user note, draft 3). Draft 5: one unbroken
    # take with a slow push-in on him (was 3 jump cuts - "choppy"). The zoom
    # reaches 1.45x before the breast enters frame on the right (~5 s).
    ("IMG_7629", 0.99, 7.74, ("zoom", 1.12, 1.45, 4.0)),
    # Draft 9: the earlier stage first - one side lift + sizer, the other
    # untouched - with his own line explaining it. Both nipples blurred.
    ("IMG_7629", 19.09, 24.44, ("blurvid", "IMG_7629", 19.09, EARLY_CROP)),
    # COMPARISON - draft 5: audio runs on across picture changes (contiguous
    # ranges, no fades between them) so his pauses stay natural.
    # Draft 9: the real mid-surgery footage he is pointing at runs under the
    # whole comparison (was finished-result clips).
    ("IMG_7631", 0.99, 3.13, ("same", DOC_7631)),
    ("IMG_7631", 3.13, 8.02, ("blurvid", "IMG_7631", 3.13, SIDE_CROP)),
    # Draft 7: "...lift alone" ran straight into "As you can see" - give it a
    # breath of the room's own background sound (from his pause at 8.78).
    # Draft 8: show the real side-by-side (sizer one side, lift alone the
    # other) from 7631 8.02-11.20, nipples blurred, tray cropped out. Picture
    # runs continuously; "fullness up here" lands on his actual hand gesture.
    ("IMG_7631", 8.78, 9.08, ("blurvid", "IMG_7631", 8.02, SIDE_CROP)),
    ("IMG_7631", 8.02, 8.78, ("blurvid", "IMG_7631", 8.32, SIDE_CROP)),
    ("IMG_7631", 9.08, 11.20, ("blurvid", "IMG_7631", 9.08, SIDE_CROP)),
    ("IMG_7631", 11.20, 12.74, ("blurvid", "IMG_7631", 11.20, SIDE_CROP)),
    ("IMG_7631", 14.33, 15.34, ("same", DOC_7631)),
    # WRAP-UP. Draft 9: the finished-result clip moves here as the reveal,
    # after all the surgery footage ("So we're done" + a short breath).
    ("IMG_7642", 0.22, 0.90, ("video", "IMG_7639", 0.30, FULL)),
    ("IMG_7642", 7.80, 8.38, ("video", "IMG_7639", 0.98, FULL)),  # room tone
    # (procedure recap cut - it repeated the intro)
    # the "pull" line, over the straight-on result
    # photo_1 = most symmetrical result view (user note, draft 4).
    # "pull" line removed in draft 5: it repeated the comparison.
    ("IMG_7642", 8.49, 11.00, ("photo", "photo_1.jpg", 1.00, 1.05, "result")),
    # Draft 6: ending was too fast - keep his natural pace (short pauses and
    # small fillers stay); only the "bridge seal and, uh" stumble, one long
    # pause and the "So, uh" before the last line are cut.
    ("IMG_7642", 16.09, 16.70, ("photo", "photo_6.jpg", 1.00, 1.01, "brij")),
    ("IMG_7642", 19.08, 20.68, ("photo", "photo_6.jpg", 1.01, 1.04, "brij")),
    ("IMG_7642", 21.60, 23.19, ("same", FULL)),
    # draft 12: split at his pauses so each part can be level-matched
    ("IMG_7642", 23.19, 24.60, ("same", DOC_7642_PUNCH)),  # for post-operative, uh,
    ("IMG_7642", 24.60, 25.80, ("same", DOC_7642_PUNCH)),  # scarring. So,
    ("IMG_7642", 25.80, 27.62, ("same", DOC_7642_PUNCH)),  # uh, looking forward... results
]
END_CARD = ("IMG_7639", 5.0, 2.4)   # result shot that blurs under the logo

# Caption chunks: (text, words they cover in output order). Built from the
# transcript words; "*" marks lavender key words, "^" the big payoff word.
CHUNKS = [
    "Today we’re doing a",
    "*mastopexy, which is a",
    "breast lift/reduction,",
    "and also *implant",
    "augmentation",
    "The point here is",
    "that this is before",
    "any lift or augmentation.",
    "This is augmentation",
    "with the lift.",
    "On this side, we",
    "simulated a lift",
    "with an *implant,",
    "a small implant,",
    "but gives her *fullness",
    "versus lift alone",
    "As you can see,",
    "the *implant gives you",
    "that *fullness up here,",
    "which you don’t have",
    "with just lift alone",
    "So we’re done.",
    "We put *230 cc",
    "*Motiva implants",
    "We used *Brijjit",
    "to help keep the",
    "wounds closed and",
    "for post-operative scarring",
    "So, looking forward to",
    "her final results",
]

LEVEL = "highpass=f=70,dynaudnorm=f=300:g=11:p=0.7:m=3.2:s=0"  # draft 12: even out his level (wrap-up was 4-8 dB quieter)
PREVIEW = "--preview" in sys.argv


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:])
        raise SystemExit(f"failed: {' '.join(map(str, cmd[:6]))}...")


def photo_filter(z0, z1, dur):
    # 3:4 photo -> 9:16 centre crop at 4x resolution, then smooth push-in.
    n = max(1, round(dur * FPS))
    return (f"scale=-2:{H*2},crop={W*2}:{H*2},"
            f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':"
            f"y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
            "eq=contrast=1.03:saturation=1.03,format=yuv420p")


def lerp_expr(keys, idx, v0):
    """Piecewise-linear ffmpeg expression of segment-local t (source = v0+t)."""
    pts = [(k[0] - v0, k[idx]) for k in keys]
    expr = f"{pts[-1][1]}"
    for (t0, a), (t1, b) in reversed(list(zip(pts, pts[1:]))):
        expr = f"if(lt(t\\,{t1:.3f})\\,{a}+({b}-{a})*(t-({t0:.3f}))/{t1 - t0:.3f}\\,{expr})"
    return f"if(lt(t\\,{pts[0][0]:.3f})\\,{pts[0][1]}\\,{expr})"


def blur_chain(clip, v0):
    """Soft round blur patches that follow each nipple track of a clip."""
    tracks = NIPPLE_TRACKS[clip]
    n = len(tracks)
    parts = [f"split={n + 1}[base]" + "".join(f"[p{i}]" for i in range(n))]
    for i, (d, keys) in enumerate(tracks):
        r = d // 2
        x, y = lerp_expr(keys, 1, v0), lerp_expr(keys, 2, v0)
        parts.append(
            f"[p{i}]crop={d}:{d}:x={x}-{r}:y={y}-{r},"
            f"gblur=sigma=26,format=rgba,"
            f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
            f"a='255*clip(({r}-hypot(X-{r},Y-{r}))/22,0,1)'[q{i}]")
    prev = "base"
    for i, (d, keys) in enumerate(tracks):
        r = d // 2
        x, y = lerp_expr(keys, 1, v0), lerp_expr(keys, 2, v0)
        out = f"o{i}"
        parts.append(f"[{prev}][q{i}]overlay=x={x}-{r}:y={y}-{r}:eval=frame[{out}]")
        prev = out
    parts.append(f"[{prev}]null")
    return ";".join(parts)


def build_segments():
    """Video-only segments + separate PCM audio segments.

    Draft 7: every segment length is a whole number of frames, and audio is
    kept as PCM and joined into one continuous track (no AAC priming gaps
    at joins, which were clipping word ends). Contiguous ranges carry their
    exact end point forward so continuous speech stays sample-continuous.
    """
    files, wavs, timeline = [], [], []
    t = 0.0
    carry = None   # exact source end of the previous segment, if contiguous
    for i, (aclip, a0, a1, vis) in enumerate(SEGMENTS):
        prev = SEGMENTS[i - 1] if i > 0 else None
        if prev and prev[0] == aclip and abs(prev[2] - a0) < 1e-6 and carry is not None:
            shift = carry - a0
            a0 = carry
            if vis[0] in ("video", "blurvid"):
                vis = (vis[0], vis[1], vis[2] + shift, vis[3])
        nframes = max(1, round((a1 - a0) * FPS))
        dur = nframes / FPS
        a1 = a0 + dur
        carry = a1
        out = SEG / f"seg_{i:02d}.mp4"
        wav = SEG / f"seg_{i:02d}.wav"
        # 30 ms fades only where the audio actually jumps (Hard Rule 3);
        # contiguous ranges of the same clip join without a dip.
        nxt = SEGMENTS[i + 1] if i + 1 < len(SEGMENTS) else None
        orig = SEGMENTS[i]
        fades = []
        if not (prev and prev[0] == aclip and abs(prev[2] - orig[1]) < 1e-6):
            fades.append("afade=t=in:st=0:d=0.03")
        if not (nxt and nxt[0] == aclip and abs(nxt[1] - orig[2]) < 1e-6):
            fades.append(f"afade=t=out:st={dur-0.03:.4f}:d=0.03")
        afilt = ",".join(fades) or "anull"
        audio_in = ["-ss", f"{a0}", "-t", f"{dur}", "-i", str(RAW / f"{aclip}.mp4")]
        if vis[0] == "same":
            vin = ["-ss", f"{a0}", "-t", f"{dur + 0.25}", "-i", str(RAW / f"{aclip}.mp4")]
            vf = vis[1] + FINISH
        elif vis[0] == "zoom":
            # smooth ease-out push-in anchored left/upper on the speaker
            _, z0, z1, ramp = vis
            n = round(ramp * FPS)
            vin = ["-ss", f"{a0}", "-t", f"{dur + 0.25}", "-i", str(RAW / f"{aclip}.mp4")]
            vf = (f"scale=1440:2560:flags=lanczos,"
                  f"zoompan=z='{z0}+({z1}-{z0})*(1-pow(1-min(1,in/{n}),3))':"
                  f"x=0:y='(ih-ih/zoom)*0.25':d=1:s={W}x{H}:fps={FPS},"
                  "hqdn3d=1.5:1.2:4:4,unsharp=5:5:0.55:5:5:0.0,"
                  "eq=contrast=1.04:saturation=1.03,format=yuv420p")
        elif vis[0] == "blurvid":
            _, vclip, v0, c = vis
            # draft 10: footage pre-blurred frame by frame by track_blur.py
            vin = ["-ss", f"{v0}", "-t", f"{dur + 0.25}", "-i",
                   str(ROOT / "blurred" / f"{vclip}_blur.mp4")]
            vf = c + FINISH
        elif vis[0] == "video":
            _, vclip, v0, c = vis
            vin = ["-ss", f"{v0}", "-t", f"{dur + 0.25}", "-i", str(RAW / f"{vclip}.mp4")]
            vf = c + FINISH
        else:
            _, pfile, z0, z1, _g = vis
            vin = ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur}",
                   "-i", str(RAW / pfile)]
            vf = photo_filter(z0, z1, dur)
        run(["ffmpeg", "-y", "-v", "error", *vin,
             "-vf", vf, "-frames:v", str(nframes), "-an",
             "-c:v", "libx264", "-preset", "slow" if not PREVIEW else "veryfast",
             "-crf", "14", "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)])
        nsamp = round(dur * 48000)
        run(["ffmpeg", "-y", "-v", "error", *audio_in,
             "-af", f"aresample=48000,{afilt},apad,atrim=end_sample={nsamp}",
             "-ac", "2", "-c:a", "pcm_s24le", str(wav)])
        files.append(out)
        wavs.append(wav)
        timeline.append((t, aclip, a0, a1))
        t += dur
    return files, wavs, timeline, t


def build_end_card(start_t):
    clip, v0, dur = END_CARD
    out = SEG / "seg_end.mp4"
    blur_at, fade = 0.35, 0.9
    src = str(RAW / f"{clip}.mp4")
    fc = (f"[0:v]{FINISH},split[a][b];"
          f"[b]gblur=sigma=28,eq=brightness=-0.06[bl];"
          f"[a][bl]xfade=transition=fade:duration={fade}:offset={blur_at}[bg];"
          f"[1:v]scale=500:-1,format=rgba,fade=t=in:st={blur_at+0.3}:d=0.7:alpha=1[lg];"
          f"[bg][lg]overlay=(W-w)/2:(H-h)/2,tpad=stop_mode=clone:stop=4,"
          "format=yuv420p[v]")
    # two copies of the clip so xfade has both inputs the full length
    nframes = round(dur * FPS)
    run(["ffmpeg", "-y", "-v", "error",
         "-ss", f"{v0}", "-t", f"{dur + fade}", "-i", src,
         "-loop", "1", "-t", f"{dur}", "-i", str(LOGO),
         "-filter_complex", fc, "-map", "[v]", "-frames:v", str(nframes), "-an",
         "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-r", str(FPS),
         "-pix_fmt", "yuv420p", str(out)])
    wav = SEG / "seg_end.wav"
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
         "anullsrc=r=48000:cl=stereo", "-af", f"atrim=end_sample={round(nframes / FPS * 48000)}",
         "-c:a", "pcm_s24le", str(wav)])
    return out, wav, start_t, start_t + nframes / FPS


def words_in_output(timeline):
    """Transcript words mapped onto the output timeline (Hard Rule 5)."""
    out = []
    cache = {}
    for (t0, clip, a0, a1) in timeline:
        if clip not in cache:
            d = json.load(open(ROOT / "transcripts" / f"{clip}.json"))
            cache[clip] = [w for w in d.get("words", d) if w.get("type") != "spacing"
                           and w.get("start") is not None]
        for w in cache[clip]:
            if w["start"] >= a0 - 0.01 and w["end"] <= a1 + 0.02:
                if w["text"].strip(",.").lower() in {"uh", "um"}:
                    continue
                out.append((t0 + w["start"] - a0, t0 + w["end"] - a0, w["text"]))
    return out


def ass_time(s):
    s = max(0, s)
    h = int(s // 3600); m = int(s % 3600 // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"


def chunk_markup(text):
    parts = []
    for tok in text.split(" "):
        # User note 2026-12-03: no lavender (hard to read) - all white.
        if tok.startswith("^"):
            parts.append(("{\\fs" + str(BIG) + "\\fscx88\\fscy88\\t(0,160,\\fscx100\\fscy100)}"
                          + tok[1:] + "{\\r}"))
        elif tok.startswith("*"):
            parts.append(tok[1:])
        else:
            parts.append(tok)
    return " ".join(parts)


def plain(text):
    return " ".join(t.lstrip("*^") for t in text.split(" "))


def build_ass(words, total, end_start):
    # Assign words to chunks in order by word count.
    events = []
    wi = 0
    spans = []
    for ch in CHUNKS:
        n = len(plain(ch).split(" "))
        seg = words[wi:wi + n]
        if len(seg) < n:
            raise SystemExit(f"ran out of words at chunk: {ch}")
        spans.append((seg[0][0], seg[-1][1], ch, [w[2] for w in seg]))
        wi += n
    if wi != len(words):
        leftover = " ".join(w[2] for w in words[wi:])
        raise SystemExit(f"{len(words) - wi} words not captioned: {leftover}")
    for i, (s, e, ch, ws) in enumerate(spans):
        nxt = spans[i + 1][0] if i + 1 < len(spans) else end_start
        end = nxt if nxt - e < 0.6 else e + 0.3
        end = max(end, s + 0.5)
        if i + 1 == len(spans):
            end = end_start + 1.0   # last line lingers into the end card
        txt = chunk_markup(ch)
        anim = "{\\fad(110,0)\\blur5\\t(0,130,\\blur0)}"
        shadow = "{\\fad(110,0)\\blur7\\1a&H70&\\3a&HFF&}" + plain(ch).replace("^", "")
        big = ch.startswith("^")
        sh_txt = ("{\\fad(110,0)\\blur7\\1a&H70&\\fs" + str(BIG) + "}" + plain(ch)) if big else shadow
        events.append(f"Dialogue: 0,{ass_time(s)},{ass_time(end)},Shadow,,0,0,0,,{sh_txt}")
        events.append(f"Dialogue: 1,{ass_time(s)},{ass_time(end)},Cap,,0,0,0,,{anim}{txt}")
    # Topic title, pinned top, from 0.3 s through the intro.
    title_end = spans[4][1] + 0.3   # through "augmentation"
    title = "Lift vs. lift + implant"
    # Title removed (user note, draft 4).
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Advercase,{CAP},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: Shadow,Advercase,{CAP},&H00000000,&H00000000,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: Title,Advercase,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,60,60,0,1
Style: TitleSh,Advercase,74,&H00000000,&H00000000,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    # Position everything with \pos so libass doesn't reflow.
    fixed = []
    for ev in events:
        pre, txt = ev.rsplit(",,", 1)
        if ",Title" in pre or ",TitleSh" in pre:
            off = 3 if "TitleSh" in pre else 0
            txt = "{\\an8\\pos(%d,%d)}" % (540 + off, 300 + off) + txt
        else:
            off = 3 if ",Shadow," in pre else 0
            txt = "{\\an5\\pos(%d,%d)}" % (540 + off, CAP_Y + off) + txt
        fixed.append(pre + ",," + txt)
    (ROOT / "captions.ass").write_text(head + "\n".join(fixed) + "\n", encoding="utf-8")
    return spans


def speech_db(path):
    """Speech level: mean RMS of the loudest half of 50 ms windows."""
    import numpy as np
    import soundfile as sf
    y, sr = sf.read(str(path))
    if y.ndim > 1:
        y = y.mean(axis=1)
    w = int(0.05 * sr)
    rms = sorted(float(np.sqrt(np.mean(y[i:i + w] ** 2))) for i in range(0, len(y) - w, w))
    if not rms:
        return None
    top = rms[len(rms) // 2:]
    db = 20 * np.log10(sum(top) / len(top) + 1e-9)
    # room tone / breaths / very short pieces: leave alone
    return db if (db > -35 and len(y) / sr >= 0.45) else None


def level_match(wavs):
    """Draft 12: lift quieter speech pieces toward the median (boost only,
    max +8 dB) so his level stays even, e.g. the quieter wrap-up clip."""
    levels = {w: speech_db(w) for w in wavs}
    spoken = sorted(v for v in levels.values() if v is not None)
    target = spoken[len(spoken) // 2]
    for w, db in levels.items():
        if db is None or db >= target - 1.0:
            continue
        gain = min(8.0, target - db)
        tmp = w.with_suffix(".lvl.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", str(w), "-af", f"volume={gain:.2f}dB",
             "-c:a", "pcm_s24le", str(tmp)])
        tmp.replace(w)
        print(f"  level: {w.name} {db:.1f} dB -> +{gain:.1f} dB")


def main():
    files, wavs, timeline, t = build_segments()
    level_match(wavs)
    endf, endw, end_start, total = build_end_card(t)
    files.append(endf)
    wavs.append(endw)
    (SEG / "list.txt").write_text("".join(f"file '{f}'\n" for f in files))
    (SEG / "alist.txt").write_text("".join(f"file '{f}'\n" for f in wavs))
    vbase, abase = SEG / "video.mp4", SEG / "audio.wav"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(SEG / "list.txt"), "-c", "copy", str(vbase)])
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(SEG / "alist.txt"), "-c", "copy", str(abase)])
    base = ROOT / "base.mkv"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(vbase), "-i", str(abase),
         "-map", "0:v", "-map", "1:a", "-c", "copy", str(base)])
    words = words_in_output(timeline)
    spans = build_ass(words, total, end_start)
    # loudness pass 1
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(base), "-af",
                        f"{LEVEL},loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:"
          f"measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
          f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
    out = ROOT / ("preview.mp4" if PREVIEW else "final.mp4")
    ass = str(ROOT / "captions.ass").replace(":", "\\:")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(base),
         "-vf", f"subtitles='{ass}':fontsdir='{FONTS}'",
         "-af", f"{LEVEL},{ln},aresample=192000,"
                "alimiter=limit=0.74:attack=1:release=50:level=false,aresample=48000",
         "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", "-c:a", "aac", "-b:a", "256k", str(out)])
    print(f"built {out}  ({total:.2f}s, {len(SEGMENTS)} segments + end card, "
          f"{len(words)} words in {len(spans)} captions)")


if __name__ == "__main__":
    main()
