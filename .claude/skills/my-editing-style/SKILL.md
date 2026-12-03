---
name: my-editing-style
description: Nuveau Plastic Surgery's house editing style for vertical Instagram Reels and TikToks (1080x1920) - hooks, pacing, punch-ins, Advercase normal-case captions with lavender key words, black/white/lavender graphics, the blur-to-logo end card, sound and export rules. Use every time you edit, cut, caption, grade or export a video for this user, together with the video-use skill, and whenever they say "edit this", "make a reel", "cut this footage" or give notes on an edit.
---

# Nuveau editing style

The house style for every video edited for Nuveau Plastic Surgery + Medical
Aesthetics. Use it **with** the `video-use` skill: video-use does the
mechanics (transcribe, cut, render), this file decides how it should look,
sound and feel. Where they disagree, this file wins, except video-use's Hard
Rules, which always apply.

Learned from reference reels in `references/` (3 of 5 analysed; 2 could not
be downloaded yet) and the user's answers. Approved by the user on 2026-12-03.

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

## Two styles (plus anything else)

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

## Captions

- **Font:** Advercase, file `brand/fonts/Advercase-Demo-Regular.otf`
  (family name "Advercase Demo"). If the file is missing, ask the user to
  re-send it.
- **Case:** normal sentence case, as spoken. Never all caps. Proper nouns and
  "I" capitalised; no full stops at the end of a caption chunk.
- **Colour:** white `#FFFFFF`, with a soft dark shadow (black at about 60%,
  blurred, no hard outline, no box behind).
- **Size:** about 80-90 px tall text on a 1080x1920 frame. Must be easy to
  read on a phone.
- **Position:** centred horizontally, the caption block centred about 58% down
  the frame (around chest height), never in the bottom 480 px. Move it up or
  down if it would cover the face or a graphic.
- **Chunking:** 1-2 lines, about 2-5 words in total, broken at natural
  pauses. Each chunk stays on screen at least about 0.35 s.
- **Animation:** each chunk comes in with a quick soft blur and fade (about
  0.12-0.15 s); no bouncing or word-by-word typewriter.
- **Key words:** 1-2 meaningful words per chunk at most (the procedure, the
  answer, a number) in lavender `#C4B9D6`, same size. Not every chunk needs
  one.
- **Payoff word:** 1-2 times per video only, the single most important word
  or figure (the "yes", a key statistic) goes on its own line, about 1.5x
  larger, in lavender, with a gentle scale-in.
- Captions are verbatim to the speech, apart from removed fillers. Check
  medical terms and names are spelled right.

**Missing characters (demo font).** The demo version has no apostrophe
( ' or ’ ), %, +, quotation marks, brackets, # or @ and no accented letters.
Until the user sends the full version: show a word that needs one of these
in a clean fallback sans-serif at the same size, or rephrase only if the
meaning is unchanged (e.g. "50%" can read "50 percent"). Never let a blank
box or missing letter reach an export. Remind the user the demo licence is
usually personal-use only.

**How to build them.** video-use's `render.py` captions force ALL CAPS and
its own style, so do not use `--build-subtitles` or its SRT style for this
user. Instead build an `.ass` subtitle file from the word-level transcript
using output-timeline times (Hard Rule 5), with:
- a default style: Fontname "Advercase Demo", white, shadow, centred, the
  position above;
- override tags for the effects: lavender = `{\c&HD6B9C4&}` (ASS colours are
  blue-green-red), payoff size = `{\fs...}` about 1.5x, blur-in/fade =
  `{\blur..}` with `{\fad(120,0)}` or `\t` transitions.
Burn it as the very last step (Hard Rule 1), after overlays and the end card
timing are final: `subtitles=<file>.ass:fontsdir=<repo>/brand/fonts`.
Verify on a rendered frame that the Advercase font actually loaded (no
fallback face) and that lavender words are lavender.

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

- Last shot blurs and fades (about 0.5-0.7 s) into black, and the white
  vertical logo (`nuveau-logo-vertical-wht.png`, about 480-520 px wide,
  centred) fades in over it.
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
3. Captions in Advercase, normal case, white, lavender key words, payoff
   word big; no missing-character boxes; nothing in the unsafe areas.
4. Graphics only black, white and lavender.
5. Blur-to-logo end card, last word not clipped.
6. No music; voice at about -14 LUFS, true peak at or below -1 dBTP.
7. 1080x1920 and the expected length (check with ffprobe).
8. Say which team member is speaking and list anything flagged.

## Notes log

<!-- The user's review notes, newest first. Each entry: date, video, note,
and what changed. Notes here override the rules above. -->
