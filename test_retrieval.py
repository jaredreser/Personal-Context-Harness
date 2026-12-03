from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from app import retrieve


class PassageSearchTests(unittest.TestCase):
    def test_late_evidence_beats_title_only_hits(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "interruption.md").write_text("\n\n".join(["Other material"] * 8))
            (root / "observations.md").write_text("Earlier thoughts. " * 160 + "An interruption disrupted recall.")
            hits = retrieve(root, "interruption recall")
            self.assertEqual(hits[0]["source"], "observations.md")
            self.assertIn("An interruption disrupted recall.", hits[0]["text"])
            self.assertLessEqual(len(hits[0]["text"]), 1800)

    def test_unknown_word_returns_no_hits(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "note.md").write_text("A different topic.")
            self.assertEqual(retrieve(root, "galaxies"), [])
