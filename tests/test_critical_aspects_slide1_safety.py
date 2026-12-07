"""Safety tests for the deck scripts: no network, no Google libraries, synthetic decks only.

critical_aspects_slide1: with --apply and no extra flag, the input file is left byte for byte unchanged.
"""
import hashlib
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from pptx import Presentation
from pptx.util import Inches

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def make_deck(path):
    prs = Presentation()
    s = prs.slides.add_slide(prs.slide_layouts[6])
    tb = s.shapes.add_textbox(Inches(1), Inches(1), Inches(6), Inches(1))
    tb.text_frame.text = "Critical aspect: cells are the unit of life"
    s2 = prs.slides.add_slide(prs.slide_layouts[6])
    tb2 = s2.shapes.add_textbox(Inches(1), Inches(1), Inches(6), Inches(1))
    tb2.text_frame.text = "Reopen this deck and revise"
    s3 = prs.slides.add_slide(prs.slide_layouts[6])
    tb3 = s3.shapes.add_textbox(Inches(1), Inches(1), Inches(6), Inches(1))
    tb3.text_frame.text = "Why do cells need a membrane to stay alive in water?"
    s3.notes_slide.notes_text_frame.text = "REVISION PROMPT old"
    prs.save(str(path))


class PptxScriptsKeepInputTests(unittest.TestCase):
    def run_script(self, name, extra=()):
        mod = load(name)
        with tempfile.TemporaryDirectory() as d:
            deck = Path(d) / "Cycle 01 Test.pptx"
            make_deck(deck)
            before = digest(deck)
            argv = [name + ".py", d, "--apply", *extra]
            with mock.patch.object(sys, "argv", argv):
                try:
                    mod.main()
                except SystemExit:
                    pass
            self.assertEqual(digest(deck), before, name + " changed its input")
            self.assertTrue((Path(d) / "marked-output" / deck.name).exists(),
                            name + " wrote no separate output file")

    def test_critical_aspects_slide1(self):
        self.run_script("critical_aspects_slide1")


if __name__ == "__main__":
    unittest.main()
