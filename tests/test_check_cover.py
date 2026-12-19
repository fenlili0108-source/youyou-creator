import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_cover.py"


class CheckCover(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.path = Path(work.name) / "test cover.png"
        Image.new("RGB", (90, 120)).save(self.path)

    def check(self, ratio, code):
        proc = subprocess.run([sys.executable, str(SCRIPT), str(self.path),
                               "--ratio", ratio], capture_output=True, text=True)
        self.assertEqual(proc.returncode, code, proc.stderr)
        if code != 2:
            return json.loads(proc.stdout)

    def test_exact_and_unchanged(self):
        before = self.path.read_bytes()
        result = self.check("3:4", 0)
        self.assertEqual(result["sha256"], hashlib.sha256(before).hexdigest())
        self.assertEqual(before, self.path.read_bytes())

    def test_mismatch(self):
        self.assertFalse(self.check("16:9", 1)["exact_ratio"])

    def test_orientation(self):
        exif = Image.Exif()
        exif[274] = 6
        Image.new("RGB", (160, 90)).save(self.path, exif=exif)
        self.assertEqual(self.check("9:16", 0)["width"], 90)

    def test_invalid_ratio(self):
        for ratio in ("0:4", "3", "a:b", "1:2:3"):
            self.check(ratio, 2)

    def test_broken_image(self):
        self.path.write_bytes(b"broken")
        self.check("1:1", 2)
