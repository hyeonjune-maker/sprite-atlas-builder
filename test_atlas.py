import tempfile
import unittest
from pathlib import Path
import json
from PIL import Image
from build_sprite_atlas import build_atlas

class Atlas(unittest.TestCase):
    def test_grid(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            frames = root / 'frames'
            frames.mkdir()
            for n in (3, 1, 2):
                Image.new('RGBA', (2, 2), (n, 0, 0, 128)).save(frames / f'{n}.png')
            args = frames, root / 'a.png', root / 'a.json'
            build_atlas(*args, frame_w=2, frame_h=2, cols=2)
            with Image.open(args[1]) as img:
                self.assertEqual(img.size, (4, 4))
                self.assertEqual(img.getpixel((0, 2)), (3, 0, 0, 128))
                self.assertEqual(img.getpixel((2, 2))[3], 0)
            self.assertEqual(json.loads(args[2].read_text())['frames'], 3)
            with self.assertRaises(ValueError):
                build_atlas(*args, cols=0)
            with self.assertRaises(SystemExit):
                build_atlas(*args)
