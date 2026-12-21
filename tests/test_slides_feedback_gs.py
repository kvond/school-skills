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
from test_paper_not_an_answer import CASES, QUESTION, paper as na_paper, reply as na_reply  # noqa: E402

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

    def test_capitals_after_the_label_stay_the_answer(self):
        # Review of #47: a short answer such as "AB", or an answer typed in capitals, is the student's.
        slides = [
            {"title": "ABO", "boxes": ["ABO", "Which markers are on type AB cells?", "Your answer", "AB"], "notes": ""},
            {"title": "Three tests", "boxes": ["Three tests", "Your answers", "1   SCREENING",
                                               "The screening test is positive. What can you say so far?",
                                               "THE BLOOD IS HUMAN"], "notes": ""},
        ]
        got, = gs(["sftReadDeck_", [slides]])[:-1]
        one, two = got["answers"]
        self.assertEqual((one["question"], one["answer"]), ("Which markers are on type AB cells?", "AB"))
        self.assertEqual(two["question"], "1 SCREENING The screening test is positive. What can you say so far?")
        self.assertEqual(two["answer"], "THE BLOOD IS HUMAN")

    def test_unmarked_decks_are_read_together(self):
        def deck(name, why, tests, define, drop_patterns=False):
            slides = [
                {"title": "Fingerprints", "boxes": ["Fingerprints", "Name: " + name], "notes": ""},
                {"title": "Ridge patterns", "boxes": ["Ridge patterns", "Loops, whorls and arches."], "notes": ""},
                {"title": "Why prints differ", "boxes": ["Why prints differ", "Why do twins have different prints?",
                                                         "Your answer"] + why, "notes": ""},
                {"title": "Three tests", "boxes": ["Three tests", "Your answers", "1   SCREENING",
                                                   "2   SPECIES (precipitin test )",
                                                   "The species test shows human blood. What do you know now?"] + tests,
                 "notes": ""},
                {"title": "Define", "boxes": ["Define", "screening test"] + define, "notes": ""},
                {"title": "", "boxes": ["Next: slide 6"], "notes": ""},
            ]
            return [s for s in slides if not (drop_patterns and s["title"] == "Ridge patterns")]
        decks = [deck("Avery Q.", ["Because the womb presses each finger differently"], ["THE BLOOD IS HUMAN"],
                      ["a first check before other tests"]),
                 deck("Jordan T.", ["Pressure in the womb"], ["AB"], [], drop_patterns=True),
                 deck("Riley S.", [], [], [])]
        common, marked = gs(["sftCommon_", [decks]], ["sftMarked_", [decks[0]]])[:-1]
        self.assertFalse(marked)
        got = gs(*[["sftReadDeck_", [d, common]] for d in decks])[:-1]
        for g in got:
            self.assertEqual([a["code"] for a in g["answers"]], ["AUTO:3", "AUTO:4", "AUTO:5"])
            self.assertEqual(g["aspects"], ["The lesson idea"])
            self.assertEqual(g["answers"][1]["question"], "1 SCREENING 2 SPECIES (precipitin test ) "
                                                          "The species test shows human blood. What do you know now?")
            self.assertEqual(g["answers"][2]["question"], "screening test")
        self.assertEqual([a["answer"] for a in got[0]["answers"]],
                         ["Because the womb presses each finger differently", "THE BLOOD IS HUMAN",
                          "a first check before other tests"])
        self.assertEqual([a["answer"] for a in got[1]["answers"]], ["Pressure in the womb", "AB", ""])
        self.assertEqual([a["answer"] for a in got[2]["answers"]], ["", "", ""])
        self.assertEqual([g["extra"] for g in got], [0, 0, 0])
        for name in ("Avery", "Jordan", "Riley"):
            self.assertNotIn(name, json.dumps(got))
        # The same lesson block for every unmarked paper, so it is read from cache.
        blocks = gs(*[["sftLessonBlock_", [dict(course="Forensics", lesson="Fingerprints", names=[], allNames=[],
                                                 aspects=g["aspects"], answers=g["answers"])]] for g in got])[:-1]
        self.assertEqual(len(set(blocks)), 1)

    def test_schema_has_a_field_for_every_slide_and_one_per_lesson(self):
        p1, p2 = PAPERS[0], PAPERS[1]
        none = dict(p1, answers=[])
        got = gs(*[["sftSchemaFor_", [js_paper(p)]] for p in (p1, p2, none)])[:-1]
        self.assertEqual(got, [bf.schema_for(p) for p in (p1, p2, none)])
        rq = got[1]["properties"]["revision_questions"]
        self.assertEqual(rq["required"], ["q1_NOTES_99_CA1", "q2_NOTES_99_CA2"])
        self.assertEqual(rq["additionalProperties"], False)
        self.assertIn("Empty when the answer for [NOTES:99:CA2] is (blank).",
                      rq["properties"]["q2_NOTES_99_CA2"]["description"])
        # Avery left CA2 blank and Jordan did not: the same lesson, so the same schema (and cache).
        self.assertEqual(got[0], got[1])
        self.assertEqual(got[2], bf.SCHEMA)

    def test_empty_field_for_a_blank_slide_is_dropped(self):
        p1 = PAPERS[0]
        reply = dict(GOOD_1, revision_questions={
            "q1_NOTES_99_CA1": "You wrote \"turns it into sugar.\" What does the plant build from that sugar?",
            "q2_NOTES_99_CA2": ""})
        got, = gs(["sftTidy_", [js_paper(p1), reply]])[:-1]
        self.assertEqual(got, bf.tidy(p1, reply))
        self.assertEqual([r["code"] for r in got["revision_questions"]], ["NOTES:99:CA1"])
        self.assertEqual(bf.check_paper(p1, got), [])

    def test_estimate_writes_the_cache_once_per_lesson_block(self):
        papers = [PAPERS[0], PAPERS[1], PAPERS[1]]
        js, = gs(["sftEstimate_", [[js_paper(p) for p in papers], "claude-sonnet-5-5"]])[:-1]
        py, _ = bf.estimate(papers, "claude-sonnet-5-5")
        self.assertEqual(js["tokens"], py)
        block = len(bf.SYSTEM_PROMPT) // 4 + len(bf.lesson_block(PAPERS[0])) // 4
        self.assertEqual(py["cache_creation_input_tokens"], block)
        self.assertEqual(py["cache_read_input_tokens"], 2 * block)

    def test_lines_few_decks_share_never_reach_another_paper(self):
        # Review of #50: a name typed in a slide title, lab partners' extra slide and a name typed
        # on the title slide stay out of every lesson block; an answer two students typed alike
        # stays theirs; a teacher line starting "Name" stays in the question.
        def deck(name, title_slide="", why_title="Why prints differ", why=(), common=(), extra=False):
            slides = [
                {"title": "Fingerprints", "boxes": ["Fingerprints", "Name: " + name] + ([title_slide] if title_slide else []), "notes": ""},
                {"title": why_title, "boxes": [why_title, "Why do twins have different prints?", "Your answer"] + list(why), "notes": ""},
                {"title": "Patterns", "boxes": ["Patterns", "Name the three ridge patterns.", "Which is most common?",
                                                "Answer: ____"] + list(common), "notes": ""},
            ]
            if extra:
                slides.append({"title": "Our lab notes", "boxes": ["Our lab notes", "Jordan Tate and Riley Shaw we think it is a loop"], "notes": ""})
            return slides
        decks = [deck("Avery Quill", why_title="Why prints differ - Avery Quill", why=["the womb presses"]),
                 deck("Jordan Tate", why=["pressure"], common=["Loops"], extra=True),
                 deck("Riley Shaw", why=["random"], common=["Loops"], extra=True),
                 deck("Sam Lee", title_slide="Sammy Lee, per 3", why=["genes are not all"], common=["Whorls"]),
                 deck("Pat Kim", common=["Arches"])]
        common, = gs(["sftCommon_", [decks]])[:-1]
        got = gs(*[["sftReadDeck_", [d, common]] for d in decks])[:-1]
        self.assertEqual([g["extra"] for g in got], [1, 0, 0, 0, 0])
        self.assertTrue(all(g["together"] for g in got))
        for g in got:
            self.assertEqual([a["code"] for a in g["answers"]], ["AUTO:2", "AUTO:3"])
            self.assertEqual(g["answers"][1]["question"], "Name the three ridge patterns. Which is most common?")
        self.assertEqual([g["answers"][1]["answer"] for g in got], ["", "Loops", "Loops", "Whorls", "Arches"])
        self.assertEqual([g["answers"][0]["answer"] for g in got[3:]], ["genes are not all", ""])
        sent = json.dumps([[a["question"] for a in g["answers"]] + g["aspects"] + [a["answer"] for a in g["answers"]] for g in got])
        for word in ("Avery", "Quill", "Jordan", "Tate", "Riley", "Shaw", "Sammy", "loop", "____", "womb"):
            self.assertNotIn(word, sent)

    def test_lab_partners_slide_stays_out_of_other_papers(self):
        # Second review of #50: three lab partners in five decks add a slide naming all three. It is
        # not read, and the partner who typed more on it is held. With four partners in five decks
        # the slide is read, and every student's name is blanked from the question.
        group = "Ana Ruiz, Ben Cole, Cy Dale and Dee Fox"
        def deck(name, drop, partner=False, more=False):
            slides = [
                {"title": "Bloodstains", "boxes": ["Bloodstains", "Name: " + name], "notes": ""},
                {"title": "Drop shape", "boxes": ["Drop shape", "What does the drop shape tell you?", "Your answer", drop], "notes": ""},
                {"title": "Direction", "boxes": ["Direction", "Which way was the drop moving?", "Your answer"], "notes": ""},
            ]
            if partner:
                slides.append({"title": "Lab group", "boxes": ["Lab group", group] + (["we swabbed the door"] if more else []), "notes": ""})
            return slides
        names = ["Ana Ruiz", "Ben Cole", "Cy Dale", "Dee Fox", "Eli Park"]
        roster = [part for n in names for part in n.split()]
        for partners, extra in ((3, [1, 0, 0, 0, 0]), (4, [0, 0, 0, 0, 0])):
            drops = ["round so it fell straight", "it fell from high up", "a tail points the way", "", "small and round"]
            decks = [deck(n, drops[i], partner=i < partners, more=i == 0) for i, n in enumerate(names)]
            common, = gs(["sftCommon_", [decks]])[:-1]
            got = gs(*[["sftReadDeck_", [d, common]] for d in decks])[:-1]
            self.assertEqual([g["extra"] for g in got], extra)
            codes = ["AUTO:2"] if partners == 3 else ["AUTO:2", "AUTO:4"]
            self.assertEqual([[a["code"] for a in g["answers"]] for g in got], [codes] * 5)
            asked = gs(*[["sftClassQuestions_", [g["answers"], roster]] for g in got])[:-1]
            sent = json.dumps([[a["question"] for a in q] + g["aspects"] + [a["answer"] for a in g["answers"]]
                               for q, g in zip(asked, got)])
            for word in roster:
                self.assertNotIn(word, sent)
            self.assertIn("What does the drop shape tell you?", sent)

    def test_student_is_the_one_named_in_the_file_name(self):
        # Schoology leaves the teacher as owner and the student as commenter or editor; the
        # teacher's other account is an editor too and must never be taken for the student.
        me = "teacher@school.example"
        owner = {"email": me, "name": "Dr. V"}
        other = {"email": "teacher@uni.example", "name": "drv"}
        ana = {"email": "s.ana.ruiz@school.example", "name": "Ana Ruiz"}
        cases = [["Ana Ruiz - Wk 13 · Blood Evidence (Notes) - 1758", owner, [other, ana], me],
                 ["Ana Ruiz - Wk 13 · Blood Evidence (Notes) - 1758", owner, [ana, other], me],
                 ["Copy of Blood Evidence", ana, [other], me],
                 ["Copy of Blood Evidence", owner, [other], me],
                 ["Ana Cole - Wk 13 · Blood Evidence - 1758", owner, [other, ana], me]]
        got = gs(*[["sftPickStudent_", c] for c in cases])[:-1]
        self.assertEqual(got, ["Ana Ruiz", "Ana Ruiz", "Ana Ruiz", "", ""])

    def test_teacher_accounts_are_never_the_student(self):
        # Run from the university account: the school account owns every copy, so it is a teacher
        # account too, and a student whose account name differs from the file name is not found.
        school = {"email": "teacher@school.example", "name": "Dr. V"}
        uni = {"email": "teacher@uni.example", "name": "drv"}
        kids = [{"email": "s%d@school.example" % i, "name": n}
                for i, n in enumerate(["Ana Maria Ruiz", "Ben Cole", "Cy Dale", "Dee Fox"])]
        sharers = [{"owner": school, "people": [uni, k]} for k in kids]
        files = ["Ana Ruiz - Wk 13 · Blood Evidence - 1758", "Ben Cole - Wk 13 · Blood Evidence - 1759",
                 "Cy Dale - Wk 13 · Blood Evidence - 1760", "Dee Fox - Wk 13 · Blood Evidence - 1761"]
        teachers, one = gs(["sftTeachers_", [sharers, uni["email"]]], ["sftTeachers_", [sharers[:1], uni["email"]]])[:-1]
        self.assertEqual(sorted(teachers), sorted([school["email"], uni["email"]]))
        self.assertEqual(one, [uni["email"]])
        got, = gs(["sftPickAll_", [[dict(d, fileName=f) for f, d in zip(files, sharers)], uni["email"]]])[:-1]
        self.assertEqual(got, ["", "Ben Cole", "Cy Dale", "Dee Fox"])
        # A file name that also holds every part of the teacher's name still names the student.
        named = [f.replace(" · Blood Evidence", " · Dr. V Blood Lab") for f in files]
        got, = gs(["sftPickAll_", [[dict(d, fileName=f) for f, d in zip(named, sharers)], uni["email"]]])[:-1]
        self.assertEqual(got, ["", "Ben Cole", "Cy Dale", "Dee Fox"])

    def test_lab_partners_who_shared_copies_are_still_found(self):
        # Two partners shared their copies with each other, so both are on every deck and count as
        # teacher accounts; the file name still names each deck's student.
        school = {"email": "teacher@school.example", "name": "Dr. V"}
        ana = {"email": "s1@school.example", "name": "Ana Ruiz"}
        ben = {"email": "s2@school.example", "name": "Ben Cole"}
        sharers = [{"owner": school, "people": [ana, ben]}, {"owner": school, "people": [ben, ana]}]
        teachers, = gs(["sftTeachers_", [sharers, school["email"]]])[:-1]
        self.assertEqual(sorted(teachers), sorted([school["email"], ana["email"], ben["email"]]))
        files = ["Ana Ruiz - Wk 13 · Blood Evidence - 1758", "Ben Cole - Wk 13 · Blood Evidence - 1759"]
        decks = [dict(d, fileName=f) for f, d in zip(files, sharers)]
        got, who = gs(["sftPickAll_", [decks, school["email"]]], ["sftStudent_", ["Ana Maria Ruiz"]])[:-1]
        self.assertEqual(got, ["Ana Ruiz", "Ben Cole"])
        self.assertEqual(who, {"display": "Ana R.", "names": ["Ana"], "allNames": ["Ana", "Maria", "Ruiz"]})

    def test_class_names_left_where_they_are_words(self):
        roster = ["Do", "Will", "An", "Ana", "Ruiz"]
        texts = ["Do twins have different prints? Will the drop spread? An arch is common.",
                 "Ask Ana Ruiz and Will.", "Ana measured the drops."]
        got = gs(*[["sftBlankClass_", [t, roster]] for t in texts])[:-1]
        self.assertEqual(got, ["Do twins have different prints? Will the drop spread? An arch is common.",
                               "Ask [name] [name] and [name].", "[name] measured the drops."])

    def test_quote_repair_keeps_word_order(self):
        p = dict(PAPERS[1], answers=[dict(PAPERS[1]["answers"][0],
                                          answer="I think plants get their mass from the soil they grow in becuase roots"),
                                     PAPERS[1]["answers"][1]])
        flipped = dict(GOOD_2, aspects=[dict(GOOD_2["aspects"][0], evidence="plants do not get their mass from the soil"),
                                        GOOD_2["aspects"][1]])
        slip = dict(GOOD_2, aspects=[dict(GOOD_2["aspects"][0], evidence="Plants get their mass from the soil they grow in because roots."),
                                     GOOD_2["aspects"][1]])
        got = gs(["sftTidy_", [js_paper(p), flipped]], ["sftTidy_", [js_paper(p), slip]])[:-1]
        self.assertEqual(got, [bf.tidy(p, flipped), bf.tidy(p, slip)])
        self.assertEqual(got[0]["aspects"][0]["evidence"], "plants do not get their mass from the soil")
        self.assertIn("evidence is not the student's own words", bf.check_paper(p, got[0]))
        self.assertEqual(got[1]["aspects"][0]["evidence"], "plants get their mass from the soil they grow in becuase roots")

    def test_question_mark_only_for_questions(self):
        qs = ["Have another look at slide 3.", "Do the test again.", "Have you checked the control.",
              "You wrote \"heat.\" Where does it go", "Can the stain identify a person.",
              "If you get stuck, look at your first answer again.", "What you wrote about heat is right.",
              "When you test it, write down the color.", "If the drop fell from higher, what would change.",
              "What if the stain came from below.",
              "Look at the ridge ending, where the line stops.", "Read slide 3 again, which shows the print.",
              "When the stain dries, write the color down.", "Look at the ridge, where it is darkest.",
              "How the drop spreads tells you the height.", "Why not test it again.", "When does the drop dry.",
              "In your answer, how many drops fell.", "After the test, which drop is larger.",
              "Look at the left drop, which is darker.", "Look at the left drop, which was darker.",
              "After the te\u017ft, what \u017fhape is it."]
        got = gs(*[["sftFixAsk_", [q]] for q in qs])[:-1]
        self.assertEqual(got, [bf.fix_ask(q) for q in qs])
        self.assertEqual(got, ["Have another look at slide 3.", "Do the test again.", "Have you checked the control?",
                               "You wrote \"heat.\" Where does it go?", "Can the stain identify a person?",
                               "If you get stuck, look at your first answer again.", "What you wrote about heat is right.",
                               "When you test it, write down the color.", "If the drop fell from higher, what would change?",
                               "What if the stain came from below?",
                               "Look at the ridge ending, where the line stops.", "Read slide 3 again, which shows the print.",
                               "When the stain dries, write the color down.", "Look at the ridge, where it is darkest.",
                               "How the drop spreads tells you the height.", "Why not test it again?", "When does the drop dry?",
                               "In your answer, how many drops fell?", "After the test, which drop is larger?",
                               "Look at the left drop, which is darker.", "Look at the left drop, which was darker.",
                               "After the te\u017ft, what \u017fhape is it."])

    def test_quote_repair_never_swaps_a_word_for_its_opposite(self):
        pairs = [("decrease", "increase"), ("exothermic", "endothermic"), ("hypotonic", "hypertonic"), ("becuase", "because")]
        got = gs(*[["sftSameWord_", [a, b]] for a, b in pairs])[:-1]
        self.assertEqual(got, [bf._same_word(a, b) for a, b in pairs])
        self.assertEqual(got, [False, False, False, True])
        p = dict(PAPERS[1], answers=[dict(PAPERS[1]["answers"][0], answer="the cell will shrink because the water is hypertonic outside"),
                                     PAPERS[1]["answers"][1]])
        flip = dict(GOOD_2, aspects=[dict(GOOD_2["aspects"][0], evidence="the water is hypotonic outside"), GOOD_2["aspects"][1]])
        got, = gs(["sftTidy_", [js_paper(p), flip]])[:-1]
        self.assertEqual(got, bf.tidy(p, flip))
        self.assertEqual(got["aspects"][0]["evidence"], "the water is hypotonic outside")

    def test_word_count_matches_python(self):
        texts = ["it ' s here", "' '", "students' prints don't match", "x' 'y", "rock'n'roll and _ too"]
        got = gs(*[["sftWords_", [t]] for t in texts])[:-1]
        self.assertEqual(got, [bf.words(t) for t in texts])

    def test_reply_is_tidied_like_python_then_checked(self):
        p2 = PAPERS[1]
        reply = dict(GOOD_2, aspects=[
            {"name": GOOD_2["aspects"][0]["name"], "level": "Beginning", "evidence": "From the soil!"},
            {"name": GOOD_2["aspects"][1]["name"], "level": "Proficient",
             "evidence": "Energy leaves as heat, so it has to keep coming from the Sun."}],
            question="Why does a tree keep growing if soil weight stays the same.",
            revision_questions={"q1_NOTES_99_CA1": "What else besides soil could add mass",
                                "q2_NOTES_99_CA2": "You wrote \"leaves as heat.\" Where does the heat go?\""})
        far = dict(BAD_2)  # quotes that are not the student's words stay, and the checks catch them
        got = gs(["sftTidy_", [js_paper(p2), reply]], ["sftTidy_", [js_paper(p2), far]])[:-1]
        self.assertEqual(got, [bf.tidy(p2, reply), bf.tidy(p2, far)])
        ok, still = got
        self.assertEqual([a["evidence"] for a in ok["aspects"]],
                         ["from the soil", "energy leaves as heat so it has to keep coming from the sun"])
        self.assertEqual([r["code"] for r in ok["revision_questions"]], ["NOTES:99:CA1", "NOTES:99:CA2"])
        self.assertEqual(ok["question"], "Why does a tree keep growing if soil weight stays the same?")
        self.assertEqual(ok["revision_questions"][0]["question"], "What else besides soil could add mass?")
        self.assertEqual(still["aspects"], BAD_2["aspects"])
        checks = gs(["sftCheck_", [js_paper(p2), ok]], ["sftCheck_", [js_paper(p2), still]])[:-1]
        self.assertEqual(checks[0], [])
        self.assertEqual(bf.check_paper(p2, ok), [])
        self.assertIn("evidence is not the student's own words", checks[1])

    def test_long_exact_quote_is_cut_to_25_words(self):
        words = ("the stain could be blood but a screening test only gives a clue so the lab still has to "
                 "run a species test and then a blood type test before it can rule anyone out at all")
        p = dict(PAPERS[1], answers=[dict(PAPERS[1]["answers"][0], answer=words), PAPERS[1]["answers"][1]])
        reply = dict(GOOD_2, aspects=[dict(GOOD_2["aspects"][0], evidence=words), GOOD_2["aspects"][1]])
        got, = gs(["sftTidy_", [js_paper(p), reply]])[:-1]
        self.assertEqual(got, bf.tidy(p, reply))
        self.assertEqual(got["aspects"][0]["evidence"], " ".join(words.split()[:25]))
        self.assertEqual(bf.check_paper(p, got), [])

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

    def test_runs_row_carries_the_real_cost_and_no_name(self):
        usage = {"input_tokens": 300, "cache_creation_input_tokens": 1200, "cache_read_input_tokens": 0,
                 "output_tokens": 500}
        x = {"when": "2026-12-21 1:00 PM", "lesson": "Wk 13 Blood Evidence", "papers": 16, "ready": 12,
             "needs": 4, "usd": 0.10237, "tokens": usage, "model": "claude-sonnet-5-5",
             "batch": "msgbatch_FAKE", "link": "https://docs.google.com/spreadsheets/d/FAKE/edit"}
        done, gone = gs(["sftRunsCells_", [x]], ["sftRunsCells_", [dict(x, usd=None, why="batch cancelled")]])[:-1]
        self.assertEqual(done["Route"], "API: claude-sonnet-5-5, half-price batch")
        self.assertEqual(done["Estimated cost"], "$0.1024")
        self.assertEqual(done["State"], "done")
        self.assertEqual(done["Job"], "slides_feedback_api")
        self.assertIn("$0.0064 a paper", done["What it did"])
        self.assertNotIn(PAPERS[0]["display_name"], json.dumps(done))
        self.assertEqual((gone["Estimated cost"], gone["State"]), ("unknown", "Partial"))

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

    def test_aspects_property_gives_every_paper_her_aspects(self):
        # Katherine, 2026-12-10 ("Approve", then "today"): the Wk 13 Blood Evidence test rated one
        # general idea because the Forensics decks name no critical aspects. ASPECTS gives hers.
        raw = " Screening is a clue, not proof |A different type rules out\nA match does not identify | |Screening is a clue, not proof"
        names, = gs(["sftAspectList_", [raw]])[:-1]
        self.assertEqual(names, ["Screening is a clue, not proof", "A different type rules out",
                                 "A match does not identify"])
        p = {"course": "Forensics", "lesson": "Blood Evidence", "names": [], "allNames": [],
             "aspects": ["The lesson idea"],
             "answers": [{"code": "AUTO:3", "aspect": "The lesson idea", "question": "What does a positive screen show?",
                          "answer": "it might be blood"},
                         {"code": "AUTO:4", "aspect": "A match does not identify", "question": "Does a match prove it?",
                          "answer": "no, many people share a type"},
                         {"code": "AUTO:5", "aspect": "The lesson idea", "question": "Read the wells.", "answer": ""}]}
        used, none, bare = gs(["sftUseAspects_", [json.loads(json.dumps(p)), names]],
                              ["sftUseAspects_", [json.loads(json.dumps(p)), []]],
                              ["sftNoAspects_", [[p]]])[:-1]
        self.assertEqual(used["aspects"], names)
        self.assertEqual([a["aspect"] for a in used["answers"]], ["", "A match does not identify", ""])
        self.assertEqual(none["aspects"], ["The lesson idea"])
        self.assertEqual(bare, 1)
        block, = gs(["sftLessonBlock_", [used]])[:-1]
        self.assertIn("- A different type rules out", block)
        self.assertIn("[AUTO:3] aspect: any (rate it under each critical aspect it shows)", block)
        self.assertIn("[AUTO:4] aspect: A match does not identify", block)
        out = {"aspects": [{"name": names[0], "level": "Developing", "evidence": "it might be blood"},
                           {"name": names[1], "level": "Evidence unavailable", "evidence": ""},
                           {"name": names[2], "level": "Proficient", "evidence": "many people share a type"}],
               "how_you_did": "You see that a match is shared by many people.",
               "question": "What else could make a screening test turn pink?",
               "revision_questions": [{"code": "AUTO:3", "question": "What else could cause that result?"},
                                      {"code": "AUTO:4", "question": "What would a different type tell you?"}],
               "possible_ai": "no", "ai_reason": "", "teacher_notes": ""}
        ok, = gs(["sftCheck_", [used, out]])[:-1]
        self.assertEqual(ok, [])
        # Evidence must still be the student's own words, from a slide that can show that aspect.
        bad = json.loads(json.dumps(out))
        bad["aspects"][2]["evidence"] = "it might be blood and more"
        bad["aspects"][0]["level"] = "Evidence unavailable"
        bad["aspects"][0]["evidence"] = ""
        problems, = gs(["sftCheck_", [used, bad]])[:-1]
        self.assertEqual(problems, ["evidence is not the student's own words"])

    def test_each_section_folder_is_read_on_its_own(self):
        # Wk 13 Blood Evidence, 2026-12-10: two sections in one run held back 13 of 17 decks,
        # because each section's copies have slides the other's do not. Each folder is read alone.
        def deck(name, section, answer):
            extra = "Section A warm-up" if section == "A" else "Section B exit ticket"
            return [
                {"title": "Blood evidence", "boxes": ["Blood evidence", "Name: " + name], "notes": ""},
                {"title": "Screening", "boxes": ["Screening", "What does a positive screen show?", "Your answer", answer], "notes": ""},
                {"title": extra, "boxes": [extra, "Write one thing you know.", "Your answer", answer + " too"], "notes": ""},
            ]
        a = [dict(group="FOLDER_A", slides=deck(n, "A", "a clue " + n[0])) for n in ("Avery Q.", "Jordan T.", "Riley S.")]
        b = [dict(group="FOLDER_B", slides=deck(n, "B", "maybe blood " + n[0])) for n in ("Sam L.", "Pat K.", "Lee M.")]
        both, = gs(["sftCommon_", [[d["slides"] for d in a + b]]])[:-1]
        mixed = gs(*[["sftReadDeck_", [d["slides"], both]] for d in a + b])[:-1]
        self.assertTrue(all(g["extra"] for g in mixed))
        commons, = gs(["sftCommonByGroup_", [a + b]])[:-1]
        self.assertEqual(sorted(commons), ["FOLDER_A", "FOLDER_B"])
        got = gs(*[["sftReadDeck_", [d["slides"], commons[d["group"]]]] for d in a + b])[:-1]
        self.assertEqual([g["extra"] for g in got], [0] * 6)
        self.assertEqual([[a_["code"] for a_ in g["answers"]] for g in got], [["AUTO:2", "AUTO:3"]] * 6)
        self.assertEqual(got[3]["answers"][1]["question"], "Write one thing you know.")

    def test_name_box_left_out_of_the_question_fallback(self):
        slides = [
            {"title": "", "boxes": ["Name: Avery Q.", "Where does a tree's mass come from?"], "notes": ""},
            {"title": "Your answer — Critical Aspect 1 · Carbon",
             "boxes": ["Your answer — Critical Aspect 1 · Carbon", "from the air [[NOTES:99:CA1]]"], "notes": ""},
        ]
        got, = gs(["sftReadDeck_", [slides]])[:-1]
        self.assertEqual(got["answers"][0]["question"], "Where does a tree's mass come from?")


    def test_not_an_answer_matches_python(self):
        # Katherine, 2026-12-17: "idk counts as a no answer". Same words, same pasted-question test.
        with tempfile.TemporaryDirectory() as d:
            mod = Path(d) / "sft.cjs"
            mod.write_text(GS.read_text(encoding="utf-8"), encoding="utf-8")
            out = subprocess.run([NODE, "-e", "const m = require(process.argv[1]); process.stdout.write("
                                  "JSON.stringify([m.SFT_NO_ANSWER_WORDS_, m.SFT_NOT_AN_ANSWER_NOTES_]))", str(mod)],
                                 capture_output=True, text=True, check=True).stdout
        words, notes = json.loads(out)
        self.assertEqual(set(words), bf.NO_ANSWER_WORDS)
        self.assertEqual(notes, bf.NOT_AN_ANSWER_NOTES)
        long_q = ("When a fictional enzyme is heated a little at a time, its reaction speeds up and then "
                  "suddenly slows down. Explain what happens to the active site and to the bonds that hold "
                  "the fictional protein in its folded shape once the temperature passes the best point.")
        pairs = [(a, QUESTION) for _, a in CASES] + [
            ("IDK!!", ""), ("i\u2018m not sure", ""), ("I don't know, but it speeds up.", ""), (None, QUESTION),
            ("why does a catalyst make the reaction go faster", QUESTION),
            ("why does a fictional catalyst make the reaction go faster at the same", QUESTION),
            ("Osmosis is the diffusion of water", "Osmosis is the diffusion of ____."),
            (long_q, long_q), (long_q[:150], long_q), (long_q.replace("suddenly ", ""), long_q)]
        calls = ([["sftNotAnAnswer_", [a, q]] for a, q in pairs]
                 + [["sftNotAnswerNote_", [{"answer": a, "question": q}]] for a, q in pairs]
                 + [["sftNormWords_", [a]] for a, _ in pairs])
        got = gs(*calls)[:-1]
        n = len(pairs)
        self.assertEqual(got[:n], [bf.not_an_answer(a, q) for a, q in pairs])
        self.assertEqual(got[n:2 * n], [bf.not_an_answer_note({"answer": a, "question": q}) for a, q in pairs])
        self.assertEqual(got[2 * n:], [bf._norm_words(a) for a, _ in pairs])
        self.assertEqual(got[:5], [False, True, True, True, False])

    def test_ratio_matches_difflib(self):
        import random
        from difflib import SequenceMatcher
        rng = random.Random(20261218)
        pairs = []
        for _ in range(150):
            b = "".join(rng.choice("abcde ") for _ in range(rng.choice([0, 5, 40, 199, 200, 260, 450])))
            a = "".join(c for c in b if rng.random() > 0.1) + "".join(rng.choice("abxyz ") for _ in range(rng.randint(0, 8)))
            pairs.append((a, b))
        got = gs(*[["sftRatio_", [a, b]] for a, b in pairs])[:-1]
        self.assertEqual(got, [SequenceMatcher(None, a, b).ratio() for a, b in pairs])

    def test_not_an_answer_paper_matches_python(self):
        p = na_paper()
        r = na_reply()
        bad = na_reply()
        bad["revision_questions"][bf.question_key("NOTES:99:CA4", 3)] = "What does the catalyst change?"
        only = dict(p, answers=p["answers"][:4])
        got = gs(["sftStudentBlock_", [js_paper(p)]], ["sftTidy_", [js_paper(p), r]], ["sftTidy_", [js_paper(p), bad]],
                 ["sftTidy_", [js_paper(only), na_reply(revision_questions={})]])[:-1]
        self.assertEqual(got, [bf.student_block(p), bf.tidy(p, r), bf.tidy(p, bad),
                               bf.tidy(only, na_reply(revision_questions={}))])
        wrong = json.loads(json.dumps(got[1]))
        wrong["revision_questions"][0]["question"] = "What does a catalyst change?"
        cases = [(p, got[1]), (p, wrong), (only, got[3])]
        checks = gs(*[["sftCheck_", [js_paper(x), o]] for x, o in cases])[:-1]
        self.assertEqual(checks, [bf.check_paper(x, o) for x, o in cases])
        self.assertEqual(checks[0], [])
        self.assertIn("NOTES:99:CA2 is not an answer and needs the not-an-answer note", checks[1])


if __name__ == "__main__":
    unittest.main()
