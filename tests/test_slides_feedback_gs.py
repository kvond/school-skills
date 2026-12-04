"""The Apps Script one-lesson test (apps-script/SlidesFeedbackTest.gs) against batch_feedback.py.

Fictional students only. Runs the script's plain functions in Node and checks they match the
Python writer: same prompt, same name blanking, same checks, nothing private in a request.
Skipped where Node is not installed."""
import importlib.util
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GS = ROOT / "skills/student-feedback/apps-script/SlidesFeedbackTest.gs"
SPEC = importlib.util.spec_from_file_location(
    "batch_feedback", ROOT / "skills/student-feedback/scripts/batch_feedback.py")
bf = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bf)

from test_batch_feedback import PAPERS, GOOD_1, BAD_2, GOOD_2  # noqa: E402

NODE = shutil.which("node")

RUNNER = r"""
const fs = require('fs');
const m = require(process.argv[2]);
const job = JSON.parse(fs.readFileSync(0, 'utf8'));
const out = job.calls.map(([fn, args]) => m[fn](...args));
out.push(m.SFT_SYSTEM_);
process.stdout.write(JSON.stringify(out));
"""


def gs(*calls):
    """Call the script's functions in Node; returns their results, then the system prompt."""
    with tempfile.TemporaryDirectory() as d:
        mod = Path(d) / "sft.cjs"
        mod.write_text(GS.read_text(encoding="utf-8"), encoding="utf-8")
        run = Path(d) / "run.cjs"
        run.write_text(RUNNER, encoding="utf-8")
        res = subprocess.run([NODE, str(run), str(mod)], input=json.dumps({"calls": list(calls)}),
                             capture_output=True, text=True, check=True)
        return json.loads(res.stdout)


def js_paper(p):
    return dict(p, names=[bf.first_name(p["display_name"])])


@unittest.skipUnless(NODE, "node not installed")
class SlidesFeedbackGs(unittest.TestCase):
    def test_same_system_prompt_as_python(self):
        self.assertEqual(gs()[-1], bf.SYSTEM_PROMPT)

    def test_same_schema(self):
        with tempfile.TemporaryDirectory() as d:
            mod = Path(d) / "sft.cjs"
            mod.write_text(GS.read_text(encoding="utf-8"), encoding="utf-8")
            out = subprocess.run([NODE, "-e", "process.stdout.write(JSON.stringify(require(process.argv[1]).SFT_SCHEMA_))",
                                  str(mod)], capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(out), bf.SCHEMA)

    def test_name_blanking_matches_python(self):
        cases = [
            ("Avery thinks avery is right. AVERY!", "Avery"),
            ("Will the cell divide? It will.", "Will"),
            ("Will said the cell grows", "Will"),
            ("the cell will grow and Mark wrote it", "Mark"),
            ("José dice que José", "José"),
            ("Averyl is not Avery", "Avery"),
            ("", "Avery"),
        ]
        got = gs(*[["sftBlankNames_", [t, [n]]] for t, n in cases])[:-1]
        self.assertEqual(got, [bf.blank_name(t, n) for t, n in cases])

    def test_checks_match_python(self):
        p1, p2 = PAPERS[0], PAPERS[1]
        cases = [(p1, GOOD_1), (p2, BAD_2), (p2, GOOD_2),
                 (p2, dict(GOOD_2, how_you_did="Jordan, great job — you see it.")),
                 (p2, dict(GOOD_2, question="Explain more."))]
        got = gs(*[["sftCheck_", [js_paper(p), o]] for p, o in cases])[:-1]
        want = [[w.replace('%r' % w.split("uses ")[-1][1:-1], "'%s'" % w.split("uses ")[-1][1:-1])
                 if "uses" in w else w for w in bf.check_paper(p, o)] for p, o in cases]
        self.assertEqual(got, want)
        self.assertEqual(got[0], [])
        self.assertIn("evidence is not the student's own words", got[1])

    def test_request_holds_no_name_or_deck(self):
        p = dict(js_paper(PAPERS[0]), deck="FAKE-DECK-ID-0001", display="Avery Q.")
        params, = gs(["sftParams_", [p, "claude-sonnet-5-5"]])[:-1]
        text = json.dumps(params)
        self.assertNotIn("FAKE-DECK-ID", text)
        self.assertNotIn("Avery", text)
        self.assertIn("[name] thinks", text)
        self.assertEqual(params["system"][0]["text"], bf.SYSTEM_PROMPT)
        self.assertEqual([b.get("cache_control") for b in params["system"]], [{"type": "ephemeral"}] * 2)
        py = bf.request_params(PAPERS[0], "claude-sonnet-5-5")
        self.assertEqual(params, py)

    def test_reads_a_vt_deck(self):
        slides = [
            {"title": "Cycles of matter", "boxes": ["Cycles of matter", "Name: Avery Q."], "notes": ""},
            {"title": "Where does a tree's mass come from?", "boxes": ["Where does a tree's mass come from?"], "notes": ""},
            {"title": "Your answer — Critical Aspect 1 · Carbon moves from the air into living things",
             "boxes": ["Your answer — Critical Aspect 1 · Carbon moves from the air into living things",
                       "Your first answer\nfrom the air [[NOTES:99:CA1]]", "Your revised answer\n[[DRAFT:99:CA1]]",
                       "Think first. Discuss with a partner. Then write."],
             "notes": "REVISION PROMPT\nQUESTION: Where does a tree's mass come from, really?"},
            {"title": "What if? · Matter cycles, energy does not",
             "boxes": ["What if? · Matter cycles, energy does not", "[[NOTES:99:WI2]]", "Your first answer"],
             "notes": ""},
        ]
        got, = gs(["sftReadDeck_", [slides]])[:-1]
        self.assertEqual(got["aspects"], ["Carbon moves from the air into living things", "Matter cycles, energy does not"])
        self.assertEqual([a["code"] for a in got["answers"]], ["NOTES:99:CA1", "NOTES:99:WI2"])
        self.assertEqual(got["answers"][0]["answer"], "from the air")
        self.assertEqual(got["answers"][0]["question"], "Where does a tree's mass come from, really?")
        self.assertEqual(got["answers"][1]["answer"], "")
        self.assertNotIn("Avery", json.dumps(got))

    def test_reads_an_unmarked_deck_by_its_labels(self):
        slides = [
            {"title": "Fingerprints", "boxes": ["Fingerprints", "Name: Avery Q."], "notes": ""},
            {"title": "Ridge patterns", "boxes": ["Ridge patterns", "Loops, whorls and arches."], "notes": ""},
            {"title": "Critical Aspect 1 · Ridge patterns are inherited",
             "boxes": ["Critical Aspect 1 · Ridge patterns are inherited", "Why do twins have different prints?",
                       "Your answer", "Because the womb presses each finger differently",
                       "Next: slide 5"], "notes": ""},
            {"title": "", "boxes": ["Your first claim", "WHICH PATTERN IS MOST COMMON?", "Loops"], "notes": ""},
            {"title": "Blank", "boxes": ["Blank", "Your answers"], "notes": ""},
        ]
        got, = gs(["sftReadDeck_", [slides]])[:-1]
        self.assertEqual([a["code"] for a in got["answers"]], ["AUTO:3", "AUTO:4", "AUTO:5"])
        self.assertEqual(got["aspects"], ["Ridge patterns are inherited", "The lesson idea"])
        one, two, three = got["answers"]
        self.assertEqual(one["question"], "Why do twins have different prints?")
        self.assertEqual(one["answer"], "Because the womb presses each finger differently")
        self.assertEqual(two["question"], "WHICH PATTERN IS MOST COMMON?")
        self.assertEqual(two["answer"], "Loops")
        self.assertEqual((three["question"], three["answer"]), ("Blank", ""))
        self.assertNotIn("Avery", json.dumps(got))

    def test_marked_decks_ignore_labels(self):
        slides = [{"title": "T", "boxes": ["T", "Your answer", "a guess"], "notes": ""},
                  {"title": "U", "boxes": ["U", "x [[NOTES:1:CA1]]"], "notes": ""}]
        got, = gs(["sftReadDeck_", [slides]])[:-1]
        self.assertEqual([a["code"] for a in got["answers"]], ["NOTES:1:CA1"])

    def test_results_and_cost(self):
        p = js_paper(PAPERS[0])
        usage = {"input_tokens": 300, "cache_creation_input_tokens": 1200, "cache_read_input_tokens": 0,
                 "output_tokens": 500}
        ok = {"type": "succeeded", "message": {"stop_reason": "end_turn", "usage": usage,
                                                "content": [{"type": "text", "text": json.dumps(GOOD_1)}]}}
        refused = {"type": "succeeded", "message": {"stop_reason": "refusal", "usage": usage, "content": []}}
        a, b, c, cost = gs(["sftResult_", [p, ok]], ["sftResult_", [p, refused]],
                           ["sftResult_", [p, {"type": "errored"}]],
                           ["sftCost_", ["claude-sonnet-5-5", usage]])[:-1]
        self.assertEqual((a["status"], a["problems"]), ("ready", []))
        self.assertEqual(b["problems"], ["model declined"])
        self.assertEqual(c["problems"], ["batch request errored"])
        self.assertAlmostEqual(cost, bf.cost_of("claude-sonnet-5-5", usage))

    def test_custom_ids_and_links(self):
        reqs, ids = gs(["sftRequests_", [[js_paper(p) for p in PAPERS], "claude-sonnet-5-5"]],
                       ["sftIds_", ["https://drive.google.com/drive/folders/FAKEFOLDER0001xyz "
                                    "https://docs.google.com/presentation/d/FAKEDECK00000000002/edit"]])[:-1]
        self.assertEqual([r["custom_id"] for r in reqs], ["p0001", "p0002"])
        self.assertEqual(ids, [{"id": "FAKEFOLDER0001xyz", "kind": "folder"},
                               {"id": "FAKEDECK00000000002", "kind": "file"}])

    def test_no_name_in_the_shared_lesson_block(self):
        # Review of #43: a deck's file name or the slide before an answer can hold the full name.
        parts, = gs(["sftNameParts_", ["Avery Quill-Moss"]])[:-1]
        self.assertEqual(parts, ["Avery", "Quill-Moss", "Quill", "Moss"])
        p = dict(js_paper(PAPERS[0]), allNames=parts, lesson="Avery Quill-Moss Cycle 09",
                 answers=[dict(PAPERS[0]["answers"][0], question="Name: Avery Quill-Moss. Where does mass come from?"),
                          PAPERS[0]["answers"][1]])
        block, params = gs(["sftLessonBlock_", [p]], ["sftParams_", [p, "claude-sonnet-5-5"]])[:-1]
        for name in ("Avery", "Quill", "Moss"):
            self.assertNotIn(name, block)
            self.assertNotIn(name, json.dumps(params))

    def test_aspect_names_go_as_written_and_last_names_stay_words(self):
        # Re-review of #43: "Jordan Moss" and an aspect "Moss needs water to reproduce".
        aspect = "Moss needs water to reproduce"
        p = {"course": "Biology", "lesson": "Plants", "names": ["Jordan"], "allNames": ["Jordan", "Moss"],
             "aspects": [aspect],
             "answers": [{"code": "NOTES:99:CA1", "aspect": aspect, "question": "How long can moss dry out?",
                          "answer": "the moss needs water for sperm to swim. Jordan Moss"}]}
        out = {"aspects": [{"name": aspect, "level": "Developing", "evidence": "the moss needs water for sperm to swim"}],
               "how_you_did": "You link water to how moss sperm move.",
               "question": "What would happen to moss in a dry summer?",
               "revision_questions": [{"code": "NOTES:99:CA1", "question": "Why does sperm need water to swim?"}],
               "possible_ai": "no", "ai_reason": "", "teacher_notes": ""}
        block, check, student, held = gs(["sftLessonBlock_", [p]], ["sftCheck_", [p, out]],
                                         ["sftBlankStudent_", [p["answers"][0]["answer"], p]],
                                         ["sftHold_", [dict(p, aspects=["Jordan's idea"])]])[:-1]
        self.assertIn("- " + aspect, block)
        self.assertIn("How long can moss dry out?", block)
        self.assertEqual(check, [])
        self.assertEqual(student, "the moss needs water for sperm to swim. [name] [name]")
        self.assertEqual(held, "an aspect name holds the student's name")

    def test_no_name_found_drops_the_slide_before_question(self):
        p = {"course": "Biology", "lesson": "Plants", "names": [], "allNames": [], "aspects": ["A"],
             "answers": [{"code": "NOTES:99:CA1", "aspect": "A", "question": "Avery Quill", "fromNotes": False, "answer": "x"},
                         {"code": "NOTES:99:CA2", "aspect": "A", "question": "From the notes?", "fromNotes": True, "answer": "y"}]}
        held, dropped, kept = gs(["sftHold_", [p]], ["sftDropFallback_", [p]],
                                 ["sftDropFallback_", [dict(p, names=["Avery"], allNames=["Avery"])]])[:-1]
        self.assertEqual(held, "")
        self.assertEqual([a["question"] for a in dropped["answers"]], ["", "From the notes?"])
        self.assertEqual(kept["answers"][0]["question"], "Avery Quill")

    def test_name_box_left_out_of_the_question_fallback(self):
        slides = [
            {"title": "", "boxes": ["Name: Avery Q.", "Where does a tree's mass come from?"], "notes": ""},
            {"title": "Your answer — Critical Aspect 1 · Carbon",
             "boxes": ["Your answer — Critical Aspect 1 · Carbon", "from the air [[NOTES:99:CA1]]"], "notes": ""},
        ]
        got, = gs(["sftReadDeck_", [slides]])[:-1]
        self.assertEqual(got["answers"][0]["question"], "Where does a tree's mass come from?")


if __name__ == "__main__":
    unittest.main()
