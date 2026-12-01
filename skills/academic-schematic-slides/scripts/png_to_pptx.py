"""Assemble the NN_slug.png files of a folder into a 16:9 .pptx, one full-bleed picture per slide.

Usage (needs python-pptx; install it in the project's own Python environment, not globally):
    python png_to_pptx.py --png-dir deck/png --out deck/deck.pptx [--notes deck/notes.json] [--title "Deck title"]

- Each slide is one full-bleed PNG (1920x1080 -> 13.333x7.5 in), so layout and typeset maths match the PNGs exactly; the text is not editable in PowerPoint.
- The picture's alt text is set to the file-name slug (helps screen readers and the outline view).
- ``--notes`` (optional): a JSON object ``{"01_cover": "speaker notes ...", ...}`` (keys are file names without extension) written to each slide's notes pane.
- Only files matching ``^\\d+_.*\\.png$`` are used; other files (thumbnails, temporary files) are skipped; with no matching PNG the script exits non-zero.
- After saving, the output file is re-opened and checked: slide count and exactly one picture per slide, otherwise the script fails.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches

SLIDE_W_IN, SLIDE_H_IN = 13.333, 7.5
PNG_RE = re.compile(r"^\d+_.*\.png$")


def collect_pngs(png_dir: Path) -> list[Path]:
    files = sorted(p for p in png_dir.iterdir() if PNG_RE.match(p.name))
    if not files:
        raise SystemExit(f"no NN_slug.png files found in {png_dir}")
    return files


def build(pngs: list[Path], out: Path, notes: dict[str, str], title: str | None) -> None:
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(SLIDE_W_IN), Inches(SLIDE_H_IN)
    blank = prs.slide_layouts[6]
    for png in pngs:
        slide = prs.slides.add_slide(blank)
        pic = slide.shapes.add_picture(str(png), 0, 0, width=prs.slide_width, height=prs.slide_height)
        pic.name = png.stem
        pic._element.nvPicPr.cNvPr.set("descr", png.stem.split("_", 1)[-1].replace("_", " "))
        if png.stem in notes:
            slide.notes_slide.notes_text_frame.text = notes[png.stem]
    if title:
        prs.core_properties.title = title
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out))


def verify(out: Path, expected: int) -> None:
    prs = Presentation(str(out))
    if len(prs.slides) != expected:
        raise SystemExit(f"slide count mismatch: expected {expected}, got {len(prs.slides)}")
    for i, slide in enumerate(prs.slides, 1):
        pics = [s for s in slide.shapes if s.shape_type == 13]
        if len(pics) != 1:
            raise SystemExit(f"slide {i} should hold exactly 1 picture, got {len(pics)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--png-dir", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--notes", type=Path, default=None)
    ap.add_argument("--title", default=None)
    args = ap.parse_args()

    pngs = collect_pngs(args.png_dir)
    notes = json.loads(args.notes.read_text(encoding="utf-8")) if args.notes else {}
    build(pngs, args.out, notes, args.title)
    verify(args.out, len(pngs))
    print(f"{len(pngs)} slides -> {args.out} ({args.out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    sys.exit(main())
