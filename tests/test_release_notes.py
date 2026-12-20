"""Protect the App-managed bilingual release history."""
import json
from pathlib import Path
import re
import unittest


class TestReleaseNotes(unittest.TestCase):
    def test_single_history(self):
        root = Path(__file__).resolve().parents[1]
        path = root / "RELEASE_NOTES.md"
        self.assertEqual(list(root.glob("RELEASE_NOTES*.md")), [path])
        version = json.loads((root / "custom_components/sbc5_control_center/manifest.json").read_bytes())["version"]
        sections = re.split(r"^## (\d+\.\d+\.\d+)$", path.read_text(encoding="utf-8"), flags=re.M)
        self.assertEqual(sections[1], version)
        self.assertEqual(len(sections[1::2]), len(set(sections[1::2])))
        for block in sections[2::2]:
            self.assertEqual(re.findall("^### (.+)$", block, flags=re.M), ["English", "Polski"])
