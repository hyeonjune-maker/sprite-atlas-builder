#!/usr/bin/env python3
"""Build simple grid-based sprite atlas from a folder of numbered PNG frames.

- Input: a directory containing 0001.png..N.png (or any *.png, sorted)
- Output: atlas PNG + small JSON meta.

This uses a fixed frame size (defaults to 200x200) and packs frames into a grid.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from PIL import Image


def build_atlas(
    frames_dir: Path,
    out_png: Path,
    out_json: Path,
    *,
    frame_w: int = 200,
    frame_h: int = 200,
    cols: int = 16,
    fps: float = 30.0,
):
    if min(frame_w, frame_h, cols) <= 0 or not math.isfinite(fps) or fps <= 0:
        raise ValueError("Frame dimensions, columns and fps must be positive")
    if out_png.resolve() == out_json.resolve() or out_png.parent.resolve() == frames_dir.resolve():
        raise ValueError("Use distinct outputs and put the atlas outside the frames folder")
    frames = sorted([p for p in frames_dir.glob("*.png") if p.is_file()])
    if any(p.resolve() in {out_png.resolve(), out_json.resolve()} for p in frames):
        raise ValueError("An output would replace an input")
    if not frames:
        raise SystemExit(f"No frames found in: {frames_dir}")

    count = len(frames)
    rows = int(math.ceil(count / cols))

    out_png.parent.mkdir(parents=True, exist_ok=True)
    out_json.parent.mkdir(parents=True, exist_ok=True)

    atlas = Image.new("RGBA", (cols * frame_w, rows * frame_h), (0, 0, 0, 0))

    for i, fp in enumerate(frames):
        im = Image.open(fp).convert("RGBA")
        if im.size != (frame_w, frame_h):
            raise SystemExit(f"Frame size mismatch: {fp} size={im.size} expected={(frame_w, frame_h)}")
        x = (i % cols) * frame_w
        y = (i // cols) * frame_h
        atlas.paste(im, (x, y))

    atlas.save(out_png)

    meta = {
        "frames": count,
        "frameWidth": frame_w,
        "frameHeight": frame_h,
        "cols": cols,
        "rows": rows,
        "fps": fps,
    }

    out_json.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames-dir", required=True)
    ap.add_argument("--out-png", required=True)
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--frame-w", type=int, default=200)
    ap.add_argument("--frame-h", type=int, default=200)
    ap.add_argument("--cols", type=int, default=16)
    ap.add_argument("--fps", type=float, default=30.0)
    args = ap.parse_args()

    build_atlas(
        Path(args.frames_dir),
        Path(args.out_png),
        Path(args.out_json),
        frame_w=args.frame_w,
        frame_h=args.frame_h,
        cols=args.cols,
        fps=args.fps,
    )


if __name__ == "__main__":
    main()
