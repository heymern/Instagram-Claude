---
name: my-editing-style
description: Nuveau Plastic Surgery's house editing style for vertical Instagram Reels and TikToks (1080x1920) - hooks, pacing, punch-ins, Advercase normal-case white captions, black/white/lavender graphics, the blur-to-logo end card, sound and export rules. Use every time you edit, cut, caption, grade or export a video for this user, together with the video-use skill, and whenever they say "edit this", "make a reel", "cut this footage" or give notes on an edit.
---

# Nuveau editing style

The house style for every video edited for Nuveau Plastic Surgery + Medical
Aesthetics. Use it **with** the `video-use` skill: video-use does the
mechanics (transcribe, cut, render), this file decides how it should look,
sound and feel. Where they disagree, this file wins, except video-use's Hard
Rules, which always apply.

Learned from 5 reference reels in `references/` and the user's answers.
Two of them (`drive_ref_1.mov`, the facial story, and `drive_ref_2.mp4`,
the patient testimonial) are Nuveau's own reels: when in doubt, match those.
Approved by the user on 2026-12-03.

Before every edit: read the **Notes log** at the bottom. Notes there override
anything above them.

## Delivery

- 1080x1920, 9:16, 30 fps (keep 60 fps only if the source is 60 and it is a
  montage), H.264, AAC. Exports go in `exports/`, drafts for the user to check
  go in `review/`. Raw footage lives in `raw/`.
- Keep important things out of Instagram's UI: nothing in the top 250 px or
  the bottom 480 px, and keep clear of the right edge (about 150 px) where the
  like/comment buttons sit.
- Say which team member is speaking in every plan and summary (CLAUDE.md
  rule). Any text written for the video (titles, on-screen lines) follows
  `instagram/voice.md`.

## Four styles (plus anything else)

The practice posts many kinds of video. Pick the style from the footage, say
which one in the strategy, and ask if unsure. For a type not listed, use the
Explainer rules for captions, brand, sound and look, and invent the rest.

### 1. Explainer (default) - a team member talking to camera

**Hook (0-3 s)**
- No intro, logo, title card or silence. The speaker is mid-sentence on frame 1.
- Open on the patient's question and answer it within about 3 s
  ("A very common question is if...", "Can you switch...? Yes, you can.").
  If the take doesn't start that way, look for the question later in the
  footage and move it to the front.
- Captions are on screen from frame 1.
- One visual change lands between 1.5 s and 3.5 s: a topic graphic, a
  punch-in or a B-roll cutaway.

**Pacing**
- Tight jump cuts: trim breaths and pauses so no gap is longer than about
  0.3-0.4 s. Cut fillers (um, uh, so, like) and false starts.
- Something visual changes every 2-4 s; never hold the same unchanged shot
  for more than about 4 s.
- References: shots averaged 2.9 s and about 4 s.

**Punch-ins**
- On the same camera angle, alternate between the normal framing and a
  punch-in of about 115% (range 110-120%), centred on the face. Hard cut, no
  animated zoom.
- Use a punch-in on most jump cuts, so cuts read as intentional, and to
  stress a key line. Return to the wide framing for the next segment.
- Check the punched-in frame stays sharp; for 1080p sources keep it at or
  below 115%.

**B-roll**
- Cut to B-roll exactly when the words describe it (implant held up when
  "implant" is said, consult room when "patients" is said).
- Typical B-roll: hands holding an implant, the doctor with a patient,
  close-ups of products or the clinic.
- Keep the speaker's audio running under B-roll (an L-cut). B-roll shots
  last 1.5-3 s.

**Graphics**
- At most one main graphic per video, usually a topic title with a simple
  illustration, pinned at the top of the frame (inside the safe area) from
  about 1.5 s until it stops being relevant. Example: "Above or below?"
  with a muscle drawing.
- Colours: white, black, and lavender only (see Brand). Titles in Advercase,
  normal case.
- No stock emoji, stickers, arrows or pop-up spam.

### 2. Montage - operating-room and behind-the-scenes mood

- Black and white, high contrast, deep blacks.
- Very fast: a new shot about every 0.15-0.25 s, cut on the beat of the
  guide track.
- One short line of text held for the whole video, small, centred, in
  lavender or white (the reference used a 2-word phrase).
- Shots: loupes and headlight, eyes over the mask, hands and instruments,
  scrubbing in, the team. Patients only as the user allows (see Privacy).
- Length 6-15 s, built to loop: the last frame should flow into the first.
- Music is still added by the user in Instagram. Ask the user which song
  they will use, cut to its beat (or a stand-in with the same tempo), then
  remove the guide audio before export.

### 3. Treatment story - treatment footage told in written lines

Like Nuveau's own facial reel (`references/drive_ref_1.mov`).

- No one speaks to camera. The story is told in short written lines that
  build a sentence across shots, e.g. "Googled my symptoms" / "and found
  out" / "I just needed" / "a Nuveau Glow." then one closing line with the
  offer or news. Write these lines with `instagram/voice.md` and show them
  to the user before rendering.
- Text uses the caption style below but sits a little higher (about 35-45%
  down the frame) and holds each line for 2-3 s; the closing line can be a
  short 3-5 line paragraph held about 4-5 s. Brand or treatment name can be
  the payoff word.
- Shots: close-ups of the treatment, hands, products, the glow result. A
  new shot every 2-4 s.
- Transitions are soft crossfades of about 0.3-0.5 s between shots, not
  hard cuts.
- Ends on the logo end card (below), over the final result shot.
- Total length usually 20-35 s.

### 4. Testimonial - a patient talking about their experience

Like Nuveau's own testimonial (`references/drive_ref_2.mp4`).

- Keep it real: one continuous take as far as possible. Only cut stumbles,
  false starts and long pauses; no punch-ins, no B-roll, no graphics.
- Captions in the house style, one line, and payoff words only where the
  patient lands a clear verdict ("I highly recommend").
- Open on the strongest line if it is not at the start, otherwise keep the
  patient's own order.
- End with a short fade, then the logo end card.

## Captions

- **Font:** Advercase (full licensed version 2.0 by Indieground, family
  name "Advercase"). Captions use `brand/fonts/Advercase-Font-Regular.otf`;
  Bold, Italic and Bold Italic are there too if a design needs them.
  The font files are NOT in git (licence: no shared or downloadable
  copies), so a new session will not have them. If `brand/fonts/` is
  missing or empty, ask the user to attach their Advercase zip
  (indieground-advercase-font-v2.zip), unzip it in its own scratch folder
  and copy the four `.otf` files into `brand/fonts/`. Never commit them,
  share them by link, or include them in anything sent to others; rendered
  videos and images are fine.
- **Case:** normal sentence case, as spoken. Never all caps. Proper nouns and
  "I" capitalised; no full stops at the end of a caption chunk.
- **Colour:** white `#FFFFFF`, with a soft dark shadow (black at about 60%,
  blurred, no hard outline, no box behind).
- **Size:** about 72 px on a 1080x1920 frame (ASS `Fontsize` 72): elegant
  but easy to read on a phone. (Tried 64 px first; the user asked for
  slightly bigger.)
- **Position:** centred horizontally, about 67% down the frame (centre at
  y ≈ 1290), never in the bottom 480 px. Move it up if it would cover a
  face or a graphic.
- **Chunking:** one line of about 2-5 words, broken at natural pauses. Each
  chunk stays on screen at least about 0.35 s.
- **Animation:** each chunk comes in with a quick soft blur and fade (about
  0.12-0.15 s); no bouncing or word-by-word typewriter.
- **No coloured key words.** All caption text is white. (Lavender was tried
  and the user found it too hard to read.)
- **Payoff word:** 1-2 times per video only, the single most important word
  or figure (the "yes", a key statistic) goes on its own line, about 1.5x
  larger (about 108 px), white, with a gentle scale-in.
- Captions are verbatim to the speech, apart from removed fillers. Check
  medical terms and names are spelled right.

Use curly apostrophes and quotes (’ “ ”) in captions; the full font has
them. Never let a blank box or missing letter reach an export.

**How to build them.** video-use's `render.py` captions force ALL CAPS and
its own style, so do not use `--build-subtitles` or its SRT style for this
user. Instead build an `.ass` subtitle file from the word-level transcript
using output-timeline times (Hard Rule 5), with:
- a default style: Fontname "Advercase", white, shadow, centred, the
  position above;
- override tags for the effects: payoff size = `{\fs...}` about 1.5x,
  blur-in/fade = `{\blur..}` with `{\fad(120,0)}` or `\t` transitions;
- the soft shadow as a second, black, blurred copy of each line on a lower
  layer, offset 3 px.
A working example is `.claude/skills/my-editing-style/examples/dr-lee-build.py`
(the approved Dr. Lee reel): segment list, smooth zooms, photo push-ins,
the blur-to-logo end card, .ass captions, a continuous PCM soundtrack with
frame-exact segments, and two-pass loudnorm plus limiter. Copy it into a
new video's edit/ folder and change SEGMENTS, CHUNKS and END_CARD.
Burn it as the very last step (Hard Rule 1), after overlays and the end card
timing are final: `subtitles=<file>.ass:fontsdir=<repo>/brand/fonts`.
Verify on a rendered frame that the Advercase font actually loaded (no
fallback face).

## Brand

- **Colours:** black `#000000`, white `#FFFFFF`, lavender accent `#C4B9D6`.
  Nothing else in graphics.
- **Logos:** `brand/logos/` (transparent PNGs). Use the white versions on
  footage or black backgrounds, black versions on light backgrounds:
  - `nuveau-logo-vertical-wht.png` / `-blk`: monogram above "nuveau" (end card default)
  - `nuveau-logo-biz-vertical-blk.png`: with "Plastic Surgery + Medical Aesthetics"
  - `nuveau-logo-horizontal-blk.png`, `nuveau-full-biz-horizontal-wht.png` / `-blk`
  - `nuveau-logotype-wht.png` / `-blk`: "nuveau" word only
  - `nuveau-monogram-filled-wht.png` / `-blk`, `nuveau-monogram-outline-wht.png` / `-blk`: the N
  - `nuveau-tagline-wht.png`: tagline only
- The team's name embroidered on scrubs is the main on-screen branding during
  the video. No logo bug or watermark in the corner.

## End card

- As in Nuveau's own facial reel: the last shot keeps playing and gradually
  blurs (over about 0.7-1 s, and darken it slightly if needed so the logo
  reads), while the white vertical logo (`nuveau-logo-vertical-wht.png`,
  about 480-520 px wide, centred) fades in on top of the blurred footage.
  Do not cut to black.
- Hold the logo about 1.5 s. Total end card about 2-2.5 s.
- Don't cut off the speaker's last word: the blur starts after it lands.
- Montages: optional; ask if unsure, since a logo can break the loop.

## Look

- Natural, clean and true to life. Correct exposure and white balance, a
  gentle contrast lift, and protect skin tones. No creative filter, no
  teal-and-orange, no heavy LUTs (video-use `grade.py` auto mode or
  `neutral_punch` are the right starting points).
- Keep all clips in one video matched to each other.
- Black and white is for the Montage style only.

## Sound

- **No music in the export.** The user adds trending audio inside Instagram
  when posting. Never bake music into the file unless the user asks.
- Speech must be clean and clear: remove hum or room noise lightly if needed,
  no pops at cuts (30 ms fades, Hard Rule 3).
- Master to about -14 LUFS integrated, true peak at or below -1 dBTP (the
  references all measured about -14 LUFS).
- Sound effects: rare and only when tied to something on screen (the topic
  graphic landing, the end card). Usually none; a soft whoosh or pop from
  earshot at most. Never under speech louder than the voice.
- Montage: export with no audio unless the user wants a guide track.

## Privacy

- The user only sends footage where patients have consented, so do not blur
  by default. Still flag anything that looks like it should not be public
  (a chart, a screen with patient details, a full name) before export.
- Never upload raw footage or exports to GitHub. `raw/`, `references/`,
  `exports/` and `review/` are kept out of git on purpose.

## Checklist before showing an edit

1. Speaker talking on frame 1, question answered within about 3 s.
2. No gap over about 0.4 s; something changes every 2-4 s.
3. Style named (Explainer, Montage, Treatment story, Testimonial or other).
   Captions in Advercase, normal case, one line, about 72 px, all white,
   payoff word big; no missing-character boxes; nothing
   in the unsafe areas.
4. Graphics only black, white and lavender.
5. Blur-to-logo end card, last word not clipped.
6. No music; voice at about -14 LUFS, true peak at or below -1 dBTP.
7. 1080x1920 and the expected length (check with ffprobe).
8. Say which team member is speaking and list anything flagged.

## Notes log

<!-- The user's review notes, newest first. Each entry: date, video, note,
and what changed. Notes here override the rules above. -->

### 2026-12-03 - Dr. Lee, lift vs. lift + implant (draft 1 to 2)
- Lavender key words were too hard to read: captions are all white now
  (rules above updated). Lavender stays allowed for graphics only.
- Captions moved lower (about 67% down) and slightly bigger (72 px, payoff
  108 px). Rules above updated.
- Result shots: only use angles where the result looks its best, usually
  straight-on. The side photo "didn't look like a good result" - avoid
  unflattering angles even if they are on-topic.
- Graphic close-ups (fresh incisions, Brijjit clips): keep them short, only
  while the product or detail is named, then cut back to the doctor's face.
- Breast uncovered in surgery footage: punch in on the doctor, or cover the
  line with a result photo or clip that has the N stickers. Don't stick
  circles on moving footage (looks cheap). Crop removed tissue out of frame.

### 2026-12-03 - Dr. Lee, drafts 3 and 4
- Structure the user preferred for a surgery-day explainer: open on the
  doctor introducing the procedure ("Today we're doing a..."), then the
  explanation, then "So we're done" after surgery, then the strongest
  line over the best result shot, then product details, then the ending.
  Don't repeat the procedure recap after surgery if the intro covered it.
- Result shots: pick the most symmetrical front-on view (compare where the
  N stickers sit from the midline). The user notices when one side points
  outward.
- No topic title at the top for this kind of video ("not needed"). Only add
  one if the user asks.

### 2026-12-03 - Dr. Lee, draft 5
- Opening felt choppy (three jump cuts and framing changes in 7 s to remove
  two tiny "uh"s). Prefer flow over tightness: keep a doctor's opening
  sentence as one take, and leave very short fillers (under ~0.15 s) and
  natural pauses in when cutting them would jar. Use a slow eased push-in
  instead of jump-cut punch-ins to keep the shot alive and to frame out
  anything that must not show.
- When the picture changes but the speech is continuous, keep the audio
  running across the change (no cut, no fade), so only real edits are heard.
- Remove lines where the speaker repeats a point already made, even if it
  is a strong line (the "pull" line was dropped for this reason).

### 2026-12-03 - Dr. Lee, draft 6
- The ending felt rushed and captions were hard to catch. Let the last
  lines play at the speaker's natural pace (keep short pauses and small
  fillers), aim for each caption to stay up at least ~1 s, merge a lone
  short word into the line before it, and let the final caption linger
  about 1 s into the end card before the logo comes in.

### 2026-12-03 - Dr. Lee, draft 7
- A word ending ran straight into the next sentence at a picture change and
  felt "cut off". Leave a short breath (about 0.2-0.3 s of the room's own
  background sound, taken from a pause in the same clip) after a sentence
  ends before the next one starts, especially where the picture changes.
- Technical: build the soundtrack as one continuous PCM track and make
  every segment a whole number of video frames. Joining separately encoded
  AAC pieces can shave word endings at each join.

### 2026-12-03 - Dr. Lee, FINAL approved (draft 7)
- Approved as final. Reuse `examples/dr-lee-build.py` as the starting point
  for the next surgery-day explainer.

### 2026-12-03 - Dr. Lee, final revised (draft 8)
- The edit dropped the shot that proves the point (sizer on one side, lift
  alone on the other), so the explanation didn't make sense. If the speaker
  says "as you can see" or points at a difference, SHOW that exact footage
  at that moment, synced to his gesture. Never cover the key demonstration
  with B-roll.
- For uncovered nipples in that kind of shot: a soft round blur (about 160
  source px, feathered) that tracks each nipple frame by frame is fine with
  the user. Measure positions on full-size gridded frames every ~0.3 s; the
  top of an incision line can look like exposed nipple, so check close up.
  See `NIPPLE_TRACKS` and `blur_chain()` in `examples/dr-lee-build.py`.
- Give every video piece a little extra input (~0.25 s) and cut to an exact
  frame count, or very short pieces lose a frame.

### 2026-12-05 - Dr. Lee, drafts 9 and 10
- Order for a "compare the two sides" surgery video: show the earliest stage
  first (one side done, the other untouched), then the mid-surgery
  comparison he is pointing at, and only show finished-result shots AFTER
  all the surgery footage ("So we're done" = the reveal).
- Nipple blur size: cover the nipple/areola only, not the whole breast, so
  viewers can see the shape he is talking about (raw nipple ~96 px, natural
  areola ~124 px in 720p source). Grow it smoothly only during moments with
  hands all over and a fast camera.
- Small blurs need frame-accurate tracking: use
  `examples/dr-lee-track_blur.py` (OpenCV template tracking between
  hand-measured keyframes, forward + backward, falling back to the
  measurements when a hand covers it). Check every frame at 5-10 fps,
  zoomed in, before showing the user. A "nip slip" got through once when
  keyframes were 0.4 s apart.
- (draft 11) Watch for a breast ENTERING frame from an edge as the camera
  pans. The nipple/areola can show before the first keyframe where it is
  measured. Add positions every 0.1 s while it comes in from the edge, and
  check edge frames as carefully as the middle.

### 2026-12-05 - Dr. Lee, draft 12
- The wrap-up clip (filmed from further away, sentences trailing off) was
  4-8 dB quieter than the rest and the user noticed. Before mastering, MEASURE
  the speech level of every line (not just whole-video LUFS) and even it out:
  lift quieter speech pieces toward the median (boost only, max +8 dB,
  split long clips at pauses), plus gentle dynaudnorm. Never boost room-tone
  breaths. Report the per-line numbers. See `level_match()` in
  `examples/dr-lee-build.py`.

### 2026-12-08 - Maria, ULTRA laser (treatment story)
- Tried ASMR (real treatment sound): user passed. Default for treatment
  stories is a silent export; music goes on in Instagram.
- Pacing: shorter clips (~1.5-2 s) and quicker crossfades (~0.25 s);
  target 22-24 s total. The 0.4 s fades / 2.5-3 s clips felt slow.
- "Medium" moody grade approved for bright white treatment rooms: walls to
  soft grey, deeper shadows, slightly warm, less saturated, soft vignette
  (see GRADE in raw/2026-09-22-shoot/edit/build_story.py; copy into
  examples/ once final).
- Text overlay (hook line held through a treatment story): NO shadow, plain
  white Advercase, centred in the middle of the frame (x 540, y 960).
  Same no-shadow preference as covers. Captions on talking videos had a
  soft shadow and were approved; ask before changing those.

### 2026-12-10 - Maria, ULTRA laser: FINAL approved
- Treatment story, 22.7 s, 13 shots + logo end card, 0.25 s crossfades,
  medium moody grade, silent export. Hook line held on screen the whole
  time ("The treatment I'd book / before January 1st"), Advercase, white,
  no shadow, centred; treatment details go in the caption, not on screen.
  Reusable: `examples/maria-ultra-build_story.py` + `maria-ultra-overlay.ass`.
- Cover (separate from the video): light and bright, not the moody grade;
  most flattering frame (team member unmasked); crop in to flatter faces;
  subtle retouch only when asked, and remind the user to check with the
  person.

### 2026-12-23 - Dr. Lee, surgery-day recap (IMG_2217), draft 2
- Phone filmed a few feet away in a noisy OR: ffmpeg denoise (afftdn,
  anlmdn) made his voice "a little muffled". User wants "studio
  enhancement". Use DeepFilterNet3 (local, free; venv ~/dfn-venv, model
  from raw.githubusercontent.com/Rikorose/DeepFilterNet/main/models/
  DeepFilterNet3.zip, run with `--atten-lim 28`), then EQ: -3 dB at 250 Hz,
  +3 dB at 3.5 kHz, +2 dB shelf at 9 kHz, 3:1 compression, light de-ess.
  Noise went from 12 dB under speech to 34 dB under, highs kept. (The
  ElevenLabs key lacks the audio_isolation permission.)
- "Shorter" still means keep his personal context lines ("It's been a very
  busy few weeks"): the user asked for that one back. Cut repeats and
  side explanations first.
- Talking-head shot from far away: virtual camera that follows his face
  (`track_face.py` + `frame_view()` in
  raw/2026-12-22-dr-lee-talking/edit/build.py), alternating 1.3x and 1.6x
  framing at each cut, with a slow push inside each piece.

### 2026-12-11 - Cleaning dirty windows (Dr. Lee outside the building)
- Orange-brown haze on the frosted front windows can be removed: shift warm,
  light, near-neutral pixels (LAB b* > 6, a* <= 3) back to the clean glass
  colour, frame by frame. Protect people with a DeepLab v3 person mask
  (TFLite via ai-edge-litert; model from storage.googleapis.com/mediapipe-models)
  AND a skin-colour guard (skip a* >= 10; rust stains reach a* ~6): the mask alone misses thin,
  fast-moving arms and the hand went grey. Check every few frames where
  limbs move. Scripts: `examples/window-clean.py`, `window-clean_video.py`.
- Stains are darker as well as warmer: also lift brightness in proportion
  to the stain (b* 20 -> about +28 L). Fixing colour only left a grey-brown
  smudge under "AU" that the user still saw. Measure the leftover patch
  against clean glass (L ~186) before calling it done.
