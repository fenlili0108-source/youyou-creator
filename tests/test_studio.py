import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'studio.py'


class StudioTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.home = Path(work.name)

    def call(self, *args, fail=False):
        p = subprocess.run([sys.executable, str(SCRIPT), *args],
                           env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home)),
                           capture_output=True, text=True)
        if fail:
            self.assertNotEqual(p.returncode, 0)
        else:
            self.assertEqual(p.returncode, 0, p.stderr)
            return json.loads(p.stdout)

    def test_scopes(self):
        self.assertEqual(self.call('list'), [])
        self.assertFalse((self.home / '.youyou-creator').exists())
        self.call('add', 'prefer', '留白')
        self.call('add', 'avoid', '绿', '--project', 'a')
        self.call('add', 'review', '只认可衣服', '--project', 'b')
        self.assertEqual(len(self.call('list')), 1)
        self.assertEqual([r['note'] for r in self.call('list', '--project', 'a')], ['绿', '留白'])
        self.assertEqual(self.call('--profile', 'demo', 'list', '--all'), [])

    def test_outfit(self):
        source = self.home / 'look.png'
        Image.new('RGB', (10, 10)).save(source)
        args = ('add', 'outfit', '蓝夹克', '--image', source)
        entry = self.call(*args)
        self.assertEqual(entry, self.call(*args))
        target = self.home / 'copy.png'
        self.call('extract', '1', target)
        self.assertEqual(source.read_bytes(), target.read_bytes())
        self.call('extract', '1', target, fail=True)
        self.call('forget', '1')
        self.assertEqual(self.call('list'), [])
        self.assertTrue(source.exists())
        self.call('extract', '1', self.home / 'again.png', fail=True)

    def test_invalid(self):
        self.call('--profile', '../x', 'list', fail=True)
        self.call('add', 'outfit', 'coat', fail=True)
        self.call('add', 'review', 'draft', fail=True)
