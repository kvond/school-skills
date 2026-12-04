"""student-feedback Copy Report renderer, on fictional data only."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
try:
    import reportlab  # noqa: F401
    from pypdf import PdfReader
    HAVE = True
except ImportError:
    HAVE = False

SAMPLE = {
    "kicker": "TEST COURSE | COPY REPORT",
    "name": "Fake S.",
    "lesson": "Sample Lesson Notes",
    "date": "2099-01-01",
    "seen": ["Two answers on slide 3 match another student's answers word for word."],
    "do": ["Rewrite slide 3 in your own words."],
}


def load():
    spec = importlib.util.spec_from_file_location(
        "copy_report", ROOT / "skills/student-feedback/scripts/copy_report.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@unittest.skipUnless(HAVE, "reportlab and pypdf are not installed")
class CopyReportTest(unittest.TestCase):
    def setUp(self):
        self.cr = load()

    def test_check_rejects_bad_input(self):
        for bad in ({**SAMPLE, "name": ""}, {**SAMPLE, "seen": []},
                    {**SAMPLE, "seen": ["a"] * 5}, {**SAMPLE, "do": ["a"] * 4}):
            with self.assertRaises(self.cr.ReportError):
                self.cr.check(bad)

    def test_renders_one_page_with_rule_and_no_accusation(self):
        with tempfile.TemporaryDirectory() as d:
            out = str(Path(d) / "r.pdf")
            self.cr.build(SAMPLE, out)
            pages = PdfReader(out).pages
            self.assertEqual(len(pages), 1)
            text = " ".join(pages[0].extract_text().split())
            self.assertIn("not an accusation", text)
            self.assertIn("25%", text)
            self.assertIn("Fake S.", text)


if __name__ == "__main__":
    unittest.main()
