"""The one student paper format (student-feedback/scripts/paper.py), on fictional students only.

Katherine, 2026-12-21: "you keep changing the format for student response papers be consistent
and attractive". These tests fail when a paper leaves the one format.
"""
import copy
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/student-feedback/scripts/paper.py"
EXAMPLES = ROOT / "skills/student-feedback/examples/papers"


def load():
    spec = importlib.util.spec_from_file_location("paper", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


paper = load()
SAMPLES = {p.stem: json.loads(p.read_text()) for p in sorted(EXAMPLES.glob("*.json"))}


def doc_text(docx_bytes):
    """Plain text of a .docx, paragraph by paragraph, close to Drive's text export."""
    with zipfile.ZipFile(__import__("io").BytesIO(docx_bytes)) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    paras = re.findall(r"<w:p>(.*?)</w:p>|<w:p/>", xml)
    out = []
    for p in paras:
        out.append("".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", p or "")))
    import html
    return "\n".join(html.unescape(t) for t in out)


class Samples(unittest.TestCase):
    def test_one_sample_of_each_paper_type(self):
        self.assertEqual(sorted(s["type"] for s in SAMPLES.values()), sorted(paper.TYPES))

    def test_samples_are_fictional(self):
        for spec in SAMPLES.values():
            self.assertTrue(spec["date"].startswith("2099"), "sample dates are fictional")
            self.assertIn(spec["student"]["first"], {"Avery", "Jordan", "Riley", "Casey"})

    def test_every_sample_renders_and_passes_the_readback_check(self):
        for name, spec in SAMPLES.items():
            text = doc_text(paper.render_docx(spec))
            self.assertEqual(paper.check_text(text), [], name)

    def test_packet_starts_each_paper_on_a_new_page_and_passes(self):
        data = paper.docx_bytes([paper.render_body(s) for s in SAMPLES.values()])
        with zipfile.ZipFile(__import__("io").BytesIO(data)) as z:
            xml = z.read("word/document.xml").decode()
        self.assertEqual(xml.count('<w:br w:type="page"/>'), len(SAMPLES) - 1)
        self.assertEqual(paper.check_text(doc_text(data)), [])


class HouseStyle(unittest.TestCase):
    def setUp(self):
        self.xml = "".join(
            zipfile.ZipFile(__import__("io").BytesIO(paper.render_docx(s)))
            .read("word/document.xml").decode() for s in SAMPLES.values())

    def test_only_arial(self):
        fonts = set(re.findall(r'w:ascii="([^"]+)"', self.xml))
        self.assertEqual(fonts, {"Arial"})

    def test_only_house_sizes_and_colors(self):
        sizes = {int(v) // 2 for v in re.findall(r'<w:sz w:val="(\d+)"/>', self.xml)}
        allowed = {paper.BODY_PT, paper.KICKER_PT, paper.TITLE_PT, paper.HEAD_PT, paper.QUOTE_PT,
                   paper.NOTE_PT, paper.STEP_LABEL_PT, 12, 14, 1}
        self.assertLessEqual(sizes, allowed)
        colors = {c.lower() for c in re.findall(r'<w:color w:val="([0-9A-Fa-f]{6})"/>', self.xml)}
        house = {c.lstrip("#") for c in (paper.INK, paper.GREY, paper.BLUE, paper.STEP_NOW,
                                         paper.STAR)}
        self.assertLessEqual(colors, house)

    def test_margins_are_point_seven_inch_letter(self):
        self.assertIn('w:pgSz w:w="12240" w:h="15840"', self.xml)
        self.assertIn('w:left="1008"', self.xml)


class Refusals(unittest.TestCase):
    def bad(self, name, **change):
        spec = copy.deepcopy(SAMPLES[name])
        spec.update(change)
        with self.assertRaises(paper.PaperError):
            paper.render_docx(spec)

    def test_refuses_bad_input(self):
        self.bad("revision", type="feedback")
        self.bad("revision", date="Dec 21")
        self.bad("revision", student={"first": "Avery", "last_initial": "Quinn"})
        self.bad("revision", shows="word " * 41)
        self.bad("revision", question="Why \u2014 really?")
        self.bad("revision", colour="blue")
        self.bad("revision", aspects=[{"name": "x", "now": "Almost there"}])
        self.bad("revision", aspects=[{"name": str(i), "now": "Developing"} for i in range(4)])
        self.bad("copy_report", seen=[])
        self.bad("copy_report", do=["a"] * 4)

    def test_refuses_to_write_inside_a_checkout(self):
        src = EXAMPLES / "revision.json"
        out = ROOT / "should-not-exist.docx"
        r = subprocess.run([sys.executable, str(SCRIPT), "render", str(src), str(out)],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertFalse(out.exists())

    def test_cli_render_and_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "p.docx"
            r = subprocess.run([sys.executable, str(SCRIPT), "render",
                                str(EXAMPLES / "copy_report.json"), str(out)],
                               capture_output=True, text=True, check=True)
            self.assertEqual(r.stdout.strip(),
                             "2099-01-05 COPY REPORT Week 14 Blood Spatter Casey L")
            txt = Path(tmp) / "p.txt"
            txt.write_text("\ufeff" + doc_text(out.read_bytes()), encoding="utf-8")
            r = subprocess.run([sys.executable, str(SCRIPT), "check", str(txt)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)


class ReadbackCheck(unittest.TestCase):
    def test_old_hand_made_formats_fail(self):
        # Shapes of the formats used before 2026-12-21, with fictional names.
        old = [
            "Conceptual feedback is not a grade.\nTYPE: REVISION    Revision assignment /10 pts | "
            "Summative\nLesson | Avery Q. | 2099-01-05\n1  YOUR GROWTH\nAspect: Beginning \u25cb "
            "Developing \u25cf",
            "FORENSICS \u00b7 MY GROWTH RECORD\nAvery Q.: my science and writing so far\n"
            "Earlier scale: Developing on 3",
            "A3 FORENSICS | COPY REPORT\nCasey L.\n1 WHAT I NOTICED",
        ]
        for text in old:
            self.assertNotEqual(paper.check_text(text), [], text[:30])

    def test_missing_or_reordered_section_fails(self):
        text = doc_text(paper.render_docx(SAMPLES["revision"]))
        self.assertNotEqual(paper.check_text(text.replace("One question to think about", "")),
                            [])
        swapped = text.replace("What your answers show", "@@").replace(
            "One question to think about", "What your answers show").replace(
            "@@", "One question to think about")
        self.assertNotEqual(paper.check_text(swapped), [])

    def test_wrong_title_fails(self):
        text = doc_text(paper.render_docx(SAMPLES["growth"]))
        self.assertNotEqual(paper.check_text(text.replace("here is how you have grown",
                                                          "my growth so far")), [])


class StaircaseRules(unittest.TestCase):
    """growth-page-staircase.md, computed in one place."""

    def stairs(self, units):
        return paper._units_staircases({"units": units})[1]

    def test_median_rounds_down_and_start_uses_first_tries(self):
        units = [{"unit": "A", "science": [{"idea": "a", "level": "Beginning\u2192Developing"}]},
                 {"unit": "B", "science": [{"idea": "b", "level": "Developing"},
                                           {"idea": "c", "level": "Proficient"}]}]
        sci = self.stairs(units)[0]
        self.assertEqual((sci["start"], sci["now"]), ("Starting", "Getting there"))
        self.assertIn("One idea already went further.", sci["caption"])

    def test_one_unit_has_no_start_mark(self):
        sci = self.stairs([{"unit": "A", "science": [{"idea": "a", "level": "Proficient"}]}])[0]
        self.assertIsNone(sci["start"])
        self.assertEqual(sci["caption"], "Got it in your first rated unit.")

    def test_no_rated_unit_gets_the_starts_page(self):
        spec = copy.deepcopy(SAMPLES["growth"])
        spec["units"] = [{"unit": "A", "science": [{"idea": "a", "level": "?"}]}]
        spec.pop("quote")
        text = doc_text(paper.render_docx(spec))
        self.assertIn("Riley, here is where your growth starts", text)
        self.assertEqual(paper.check_text(text), [])


class ReviewFixes(unittest.TestCase):
    """Cases from the independent review on 2026-12-21."""

    def render_text(self, name, **change):
        spec = copy.deepcopy(SAMPLES[name])
        spec.update(change)
        return doc_text(paper.render_docx(spec)), paper.render_docx(spec)

    def test_control_characters_never_reach_the_file(self):
        _, data = self.render_text("revision", shows="Line one\x0bline two.")
        import xml.dom.minidom
        with zipfile.ZipFile(__import__("io").BytesIO(data)) as z:
            xml.dom.minidom.parseString(z.read("word/document.xml"))

    def test_quote_gets_the_same_checks(self):
        for q in ({"text": "a \u2014 b", "from": "x"}, {"text": 5, "from": "x"},
                  {"text": "word " * 21, "from": "x"}):
            spec = copy.deepcopy(SAMPLES["revision"])
            spec["quote"] = q
            with self.assertRaises(paper.PaperError):
                paper.render_docx(spec)

    def test_lesson_and_course_names_do_not_trip_the_check(self):
        text, _ = self.render_text("revision", lesson="Cycle 99 Summative", course="A.P. Biology")
        self.assertEqual(paper.check_text(text), [])

    def test_two_word_first_name(self):
        text, _ = self.render_text("copy_report", student={"first": "Mary Kate",
                                                           "last_initial": "L"})
        self.assertIn("Mary Kate, here is what I noticed", text)
        self.assertEqual(paper.check_text(text), [])

    def test_two_lessons_still_one_page_or_refused(self):
        spec = copy.deepcopy(SAMPLES["revision"])
        spec["aspects"] = [{"lesson": "Fictional Lesson A", "aspects": spec["aspects"]},
                           {"lesson": "Fictional Lesson B", "aspects": spec["aspects"][:1]}]
        try:
            blocks = paper.render_body(spec)
        except paper.PaperError:
            return
        self.assertLessEqual(paper.estimate_height(blocks), paper.PAGE_PT)


if __name__ == "__main__":
    unittest.main()
