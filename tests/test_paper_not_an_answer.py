"""student-feedback batch_feedback.py: "idk" and a pasted-back question are not answers.

Katherine, 2026-12-17: "yes those work for new cases - tell them why an answer was not
accepted and idk counts as a no answer" (student-feedback SKILL.md, not-an-answer-2026-12-17).
Fictional students and questions only (FAKE-0101). No network, no API key, no writes."""
import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bf = load("batch_feedback", "skills/student-feedback/scripts/batch_feedback.py")
rs = load("revision_scores", "skills/grading-manager/scripts/revision_scores.py")

ASPECT = "Fictional aspect: what a catalyst changes"
QUESTION = "Why does a fictional catalyst make the reaction go faster at the same temperature?"
PASTED = "why does a fictional catalyst make the reaction go faster at the same temperature"
REAL = "it lowers the energy the reaction needs to get started"

# The five cases: blank, idk, "I don't know", the question pasted back, a real answer.
CASES = [("CA1", ""), ("CA2", "idk"), ("CA3", "I don\u2019t know."), ("CA4", PASTED), ("CA5", REAL)]
NOTE_IDK = bf.NOT_AN_ANSWER_NOTES["idk"]
NOTE_PASTED = bf.NOT_AN_ANSWER_NOTES["pasted"]


def paper():
    return {"paper_id": "FAKE-0101", "course": "Biology", "lesson": "Fictional lesson: Catalysts",
            "date": "2026-12-18", "display_name": "Avery Q.", "kicker": "BIOLOGY / REVISION",
            "aspects": [ASPECT],
            "answers": [{"code": "NOTES:99:" + c, "aspect": ASPECT, "question": QUESTION, "answer": a}
                        for c, a in CASES]}


def reply(**changes):
    out = {"aspects": [{"name": ASPECT, "level": "Developing", "evidence": "lowers the energy the reaction needs"}],
           "how_you_did": "You see that a catalyst lowers the energy a reaction needs. Why that speeds it up is still developing.",
           "question": "If the temperature stays the same, what does lower starting energy let more particles do?",
           "revision_questions": {bf.question_key("NOTES:99:" + c, i): "" for i, (c, _) in enumerate(CASES)},
           "possible_ai": "no", "ai_reason": "", "teacher_notes": ""}
    out["revision_questions"][bf.question_key("NOTES:99:CA5", 4)] = (
        "You wrote \"lowers the energy.\" What do more particles do once less energy is needed?")
    out.update(changes)
    return out


class NotAnAnswer(unittest.TestCase):
    def test_each_case(self):
        verdicts = [bf.not_an_answer(a, QUESTION) for _, a in CASES]
        self.assertEqual(verdicts, [False, True, True, True, False])
        blanks = [bf.is_blank(a) for _, a in CASES]
        self.assertEqual(blanks, [True, False, False, False, False])
        notes = [bf.not_an_answer_note({"answer": a, "question": QUESTION}) for _, a in CASES]
        self.assertEqual(notes, ["", NOTE_IDK, NOTE_IDK, NOTE_PASTED, ""])

    def test_same_word_list_and_verdicts_as_revision_scores(self):
        self.assertEqual(bf.NO_ANSWER_WORDS, rs.NO_ANSWER_WORDS)
        more = ["IDK!", "i dunno", "no idea", "I don't know, but it speeds up.", "osmosis is the diffusion of water",
                "Yes, a fictional catalyst makes the reaction go faster at the same temperature."]
        for answer in [a for _, a in CASES] + more:
            self.assertEqual(bf.not_an_answer(answer, QUESTION), rs.not_an_answer(answer, QUESTION), answer)

    def test_notes_say_why_within_the_paper_limits(self):
        for note in (NOTE_IDK, NOTE_PASTED):
            self.assertTrue(note.endswith("?"))
            self.assertLessEqual(bf.words(note), 30)
            self.assertIsNone(bf.DASHES.search(note))
            self.assertIn("own words", note)
        self.assertNotIn(PASTED, bf.norm(NOTE_PASTED))  # no quote of the pasted question


class PaperFlow(unittest.TestCase):
    def test_api_sees_a_blank_for_each_no_answer(self):
        block = bf.student_block(paper())
        self.assertEqual(block.splitlines()[1:], [
            "[NOTES:99:CA1] (blank)", "[NOTES:99:CA2] (blank)", "[NOTES:99:CA3] (blank)",
            "[NOTES:99:CA4] (blank)", "[NOTES:99:CA5] " + REAL])
        self.assertNotIn("Avery", json.dumps(bf.build_requests(bf.custom_ids([paper()]), "claude-sonnet-5-5")))
        self.assertEqual(bf.answered_codes(paper()), ["NOTES:99:CA5"])

    def test_tidy_puts_the_note_on_each_no_answer_and_the_paper_passes(self):
        p = paper()
        out = bf.tidy(p, reply())
        self.assertEqual([(r["code"], r["question"]) for r in out["revision_questions"]], [
            ("NOTES:99:CA2", NOTE_IDK), ("NOTES:99:CA3", NOTE_IDK), ("NOTES:99:CA4", NOTE_PASTED),
            ("NOTES:99:CA5", "You wrote \"lowers the energy.\" What do more particles do once less energy is needed?")])
        self.assertEqual(bf.check_paper(p, out), [])

    def test_a_question_written_for_a_no_answer_is_replaced_by_the_note(self):
        p = paper()
        r = reply()
        r["revision_questions"][bf.question_key("NOTES:99:CA4", 3)] = "What does the catalyst change?"
        self.assertEqual(bf.tidy(p, r)["revision_questions"][2]["question"], NOTE_PASTED)

    def test_checks_catch_a_missing_note_and_a_rated_no_answer(self):
        p = paper()
        out = bf.tidy(p, reply())
        out["revision_questions"][0]["question"] = "What does a catalyst change?"
        self.assertIn("NOTES:99:CA2 is not an answer and needs the not-an-answer note", bf.check_paper(p, out))
        only = dict(p, answers=p["answers"][:4])  # blank, idk, I don't know, pasted: no real answer
        rated = bf.tidy(only, reply(revision_questions={}))
        self.assertIn("blank aspect rated Developing", bf.check_paper(only, rated))
        unrated = dict(rated, aspects=[{"name": ASPECT, "level": "Evidence unavailable", "evidence": ""}])
        self.assertEqual(bf.check_paper(only, unrated), [])

    def test_a_pasted_question_is_not_evidence(self):
        p = dict(paper(), answers=paper()["answers"][3:])  # pasted, then real
        out = bf.tidy(p, reply(aspects=[{"name": ASPECT, "level": "Beginning", "evidence": PASTED}],
                               revision_questions={}))
        self.assertIn("evidence is not the student's own words", bf.check_paper(p, out))


if __name__ == "__main__":
    unittest.main()
