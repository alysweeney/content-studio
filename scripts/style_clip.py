#!/usr/bin/env python3
"""Apply the Syllabus color grade and an optional text overlay to a clip.

Fonts and colors here are the ones fixed in The Syllabus (Materials section):
Fraunces italic for reflective titles, Work Sans for everyday labels,
IBM Plex Mono for timestamps/tags. The grade is a warm, slightly faded push
toward the parchment/rust/olive palette, not a single canned filter.
"""
import argparse
import shlex
import subprocess
from pathlib import Path

FONT_DIR = Path(__file__).resolve().parent.parent / "assets" / "fonts"

FONTS = {
    "display": FONT_DIR / "Fraunces-Italic.ttf",
    "body": FONT_DIR / "WorkSans.ttf",
    "mono": FONT_DIR / "PlexMono-Medium.ttf",
}

RUST = "0xA8502B"
TEXT_COLOR = {"display": "white", "body": "white", "mono": RUST}
FONT_SIZE = {"display": 64, "body": 40, "mono": 28}

GRADE_FILTER = (
    "eq=contrast=0.96:brightness=0.02:saturation=0.88,"
    "curves=master='0/0.05 0.5/0.52 1/0.97',"
    "colorbalance=rs=0.08:gs=0.02:bs=-0.06:rm=0.06:gm=0.0:bm=-0.05:rh=0.03:gh=0.0:bh=-0.03,"
    "vignette=PI/6"
)

POSITIONS = {
    "bottom-left": "x=64:y=h-th-64",
    "top-left": "x=64:y=64",
    "center": "x=(w-tw)/2:y=(h-th)/2",
}


def build_drawtext(text: str, style: str, position: str) -> str:
    font = FONTS[style]
    color = TEXT_COLOR[style]
    size = FONT_SIZE[style]
    pos = POSITIONS[position]
    escaped = text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")
    return (
        f"drawtext=fontfile='{font}':text='{escaped}':fontsize={size}:"
        f"fontcolor={color}:{pos}:shadowcolor=black@0.35:shadowx=1:shadowy=1"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True)
    ap.add_argument("--title", help="Text to burn in")
    ap.add_argument("--style", choices=["display", "body", "mono"], default="display",
                     help="display=Fraunces italic, body=Work Sans, mono=IBM Plex Mono")
    ap.add_argument("--position", choices=list(POSITIONS), default="bottom-left")
    ap.add_argument("--no-grade", action="store_true", help="Skip the color grade, overlay only")
    args = ap.parse_args()

    filters = [] if args.no_grade else [GRADE_FILTER]
    if args.title:
        filters.append(build_drawtext(args.title, args.style, args.position))

    vf = ",".join(filters) if filters else "null"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-i", str(args.input), "-vf", vf, "-c:a", "copy", str(args.output)]
    print(" ".join(shlex.quote(c) for c in cmd))
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
