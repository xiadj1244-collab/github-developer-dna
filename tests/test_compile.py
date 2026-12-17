import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.compile import validate, verify, render

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples/micrograd.json"


class Tests(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(FIXTURE.read_text())
        self.login = "karpathy"
        self.message = self.d["evidence"][0]["quote"]
        self.license = "MIT"

    def api(self, url):
        if "/license?" in url:
            return {"license": {"spdx_id": self.license}, "html_url": self.d["license_url"]}
        return {"sha": url.rsplit("/", 1)[1], "author": {"login": self.login},
                "parents": [{}], "commit": {"message": self.message},
                "files": [{"filename": "test/test_basic.py"}]}

    def test_example(self):
        validate(self.d)
        verify(self.d, self.api)
        self.assertEqual(render(self.d, True), (ROOT / "examples/expected-draft.md").read_text())

    def test_author(self):
        self.login = "other"
        with self.assertRaises(ValueError):
            verify(self.d, self.api)

    def test_license(self):
        self.license = "Apache-2.0"
        with self.assertRaises(ValueError):
            verify(self.d, self.api)

    def test_quote(self):
        self.message = "different"
        with self.assertRaises(ValueError):
            verify(self.d, self.api)

    def test_coauthor(self):
        self.message += "\nCo-authored-by: someone"
        with self.assertRaises(ValueError):
            verify(self.d, self.api)

    def test_wrong_file(self):
        self.d["evidence"][0]["file"] = "README.md"
        with self.assertRaises(ValueError):
            verify(self.d, self.api)

    def test_unpinned(self):
        self.d["evidence"][0]["commit"] = "main"
        with self.assertRaises(ValueError):
            validate(self.d)

    def test_duplicate(self):
        self.d["evidence"].append(self.d["evidence"][0])
        with self.assertRaises(ValueError):
            validate(self.d)

    def test_path_escape(self):
        self.d["name"] = "../draft"
        with self.assertRaises(ValueError):
            validate(self.d)

    def test_cli(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            cmd = [sys.executable, str(ROOT / "scripts/compile.py"), str(FIXTURE), "--out", tmp]
            out = subprocess.run(cmd, check=True, capture_output=True, text=True)
            path = Path(out.stdout.strip())
            self.assertEqual(path.read_text(), render(self.d, False))
            again = subprocess.run(cmd, capture_output=True)
            self.assertNotEqual(again.returncode, 0)
            self.assertEqual(path.read_text(), render(self.d, False))
