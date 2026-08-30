# Content Studio

Turning raw footage into edited vlogs, without a CapCut session per video.

## The problem this solves

Editing every reel by hand in CapCut is the reason posting stopped happening.
The style — palette, fonts, the color grade — is fixed and documented in
[The Syllabus](https://claude.ai/code/artifact/aa81f266-0985-460c-bb75-ec2565cec099).
This repo is where that style gets baked into an actual pipeline, so a clip
in `raw/` comes out the other side already graded and captioned, instead of
requiring the same styling decisions over and over by hand.

## Status

| Piece | State |
|---|---|
| Color grade (warm, faded, pushed toward the Syllabus palette) | working |
| Text overlay — three registers: Fraunces italic / Work Sans / IBM Plex Mono | working |
| Cutting raw footage into a vlog structure | not started |
| Batch processing a whole shoot at once | not started |

## Usage

Requires `ffmpeg` on PATH.

```
python3 scripts/style_clip.py raw/clip.mov -o output/clip_graded.mp4 \
  --title "a new season had begun" --style display --position bottom-left
```

- `--style display` — Fraunces italic, white. Reflective titles, quote moments.
- `--style body` — Work Sans, white. Everyday labels ("currently reading").
- `--style mono` — IBM Plex Mono, rust. Timestamps and unit tags.
- `--position` — `bottom-left` (default), `top-left`, or `center`.
- `--no-grade` — skip the color grade, overlay only.

Drop raw clips in `raw/` (gitignored — footage doesn't belong in git history)
and graded output lands in `output/`.

## Fonts

`assets/fonts/` holds the three typefaces fixed in The Syllabus, pulled from
Google's `google/fonts` repo (SIL Open Font License): Fraunces, Work Sans,
IBM Plex Mono.
