# Sprite Atlas Builder
같은 크기의 PNG 프레임을 투명 스프라이트 시트와 JSON 메타데이터로 묶습니다.

Pack equally sized PNG frames into a transparent grid in filename order. Use zero-padded names like 0001.png and 0002.png. No artwork is included.

## Quick start

Use Python 3.10+ and put your 64 × 64 PNG files in a folder named frames.

```sh
python -m pip install -r requirements.txt
python build_sprite_atlas.py --frames-dir frames --out-png out/walk.png --out-json out/walk.json --frame-w 64 --frame-h 64 --cols 8 --fps 12
python -m unittest
```

Choose fresh output names. Existing outputs are replaced. For zero-based frame i, crop at x = (i % cols) × frameWidth and y = floor(i / cols) × frameHeight. Stop at frames, as the last row can contain blank cells. fps is playback metadata. Report a problem with frame dimensions and a minimal synthetic example.
