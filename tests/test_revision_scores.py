"""Grading Manager: Biology Lesson Host first-answer day scores and typed-revision
completion, on fictional fixtures only (students FAKE-0001 to FAKE-0006, unit
c99). No network, no writes outside a temporary folder."""
import contextlib
import csv
import importlib.util
import io
import json
import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "revision_scores", ROOT / "skills/grading-manager/scripts/revision_scores.py")
rs = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rs)

FIX = ROOT / "tests/fixtures/grading-manager"
ANSWERS = FIX / "answers-c99.csv"
QUESTIONS = FIX / "questions-c99.json"
CONCEPTUAL = FIX / "conceptual-c99.json"
INLINE = FIX / "inline-revisions-c99.csv"
TAUGHT = ["Day 1", "Day 2"]
POINTS = {"Day 1": "10", "Day 2": "5"}


def run(**kw):
    scored, checks = rs.read_questions(QUESTIONS)
    args = dict(conceptual=rs.read_conceptual(CONCEPTUAL), question_checks=checks)
    args.update(kw)
    return rs.compute(rs.read_answers(ANSWERS), scored, "c99", args.pop("taught", TAUGHT),
                      args.pop("points", POINTS), **args)


def cell(table, sid, day):
    found = [r for r in table if r["Unique User ID"] == sid and r["Day"] == day]
    assert len(found) == 1, (sid, day, found)
    return found[0]


class FirstAnswerDayScores(unittest.TestCase):
    def test_first_answer_credit_with_zero_revisions(self):
        # No inline file, no revision arguments: first answers still score.
        result = run()
        self.assertEqual(cell(result["first"], "FAKE-0001", "Day 1")["Day score"], "10")
        self.assertEqual(cell(result["first"], "FAKE-0001", "Day 2")["Day score"], "5")
        self.assertTrue(all(r["Status"] == rs.HELD_REVISION for r in result["revision"]))
        self.assertEqual(result["summary"]["first_answer_scores"], 9)

    def test_idk_or_pasted_question_is_not_an_answer(self):
        # Katherine, 2026-12-17: "idk counts as a no answer".
        self.assertTrue(rs.not_an_answer("IDK", "Fictional scored question 1A."))
        self.assertTrue(rs.not_an_answer("i don\u2019t know.", ""))
        self.assertTrue(rs.not_an_answer("fictional scored question 1A", "Fictional scored question 1A."))
        self.assertFalse(rs.not_an_answer("Fictional answer.", "Fictional scored question 1A."))
        self.assertFalse(rs.not_an_answer("", "Fictional scored question 1A."))
        self.assertFalse(rs.not_an_answer("I don't know, but the cell gets bigger.", ""))
        self.assertTrue(rs.not_an_answer("I don\u2018t know", ""))
        # A filled-in blank or a yes/no answer that reuses the question keeps credit.
        self.assertFalse(rs.not_an_answer("osmosis is the diffusion of water", "Osmosis is the diffusion of ____."))
        self.assertFalse(rs.not_an_answer("A new variant can be transmitted to a child through sexual reproduction when in sperm",
                                          "A new variant can be transmitted to a child through sexual reproduction when ____________."))
        self.assertFalse(rs.not_an_answer("Yes, enzymes speed up reactions by lowering activation energy.",
                                          "Do enzymes speed up reactions by lowering activation energy?"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "answers.csv"
            with open(ANSWERS, encoding="utf-8") as src:
                rows = list(csv.DictReader(src))
                fields = list(rows[0].keys())
            for r in rows:
                if r["Unique User ID"] == "FAKE-0001" and r["Response code"] == "NOTES:C99:D1-A":
                    r["Answer text"] = "idk"
                if r["Unique User ID"] == "FAKE-0001" and r["Response code"] == "NOTES:C99:D1-B":
                    r["Answer text"] = "Fictional scored question 1B."
            with open(path, "w", encoding="utf-8", newline="") as out:
                writer = csv.DictWriter(out, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            scored, checks = rs.read_questions(QUESTIONS)
            result = rs.compute(rs.read_answers(path), scored, "c99", TAUGHT, POINTS,
                                conceptual=rs.read_conceptual(CONCEPTUAL), question_checks=checks)
        row = cell(result["first"], "FAKE-0001", "Day 1")
        self.assertEqual(row["Answered"], 1)
        self.assertEqual(result["summary"]["rows_not_an_answer"], 2)

    def test_real_answer_after_idk_counts_as_the_first_answer(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "answers.csv"
            with open(ANSWERS, encoding="utf-8") as src:
                rows = list(csv.DictReader(src))
                fields = list(rows[0].keys())
            late = None
            for r in rows:
                if (late is None and r["Unique User ID"] == "FAKE-0001" and r["School year"] == "2026-27"
                        and r["Response code"] == "NOTES:C99:D1-A" and r["Version"] == "first answer"):
                    r["Answer text"] = "idk"
                    late = dict(r, Version="revision 1", **{"Saved at": "2026-12-01T15:00:00Z",
                                                            "Answer text": "Fictional later answer."})
            rows.append(late)
            with open(path, "w", encoding="utf-8", newline="") as out:
                writer = csv.DictWriter(out, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            scored, checks = rs.read_questions(QUESTIONS)
            result = rs.compute(rs.read_answers(path), scored, "c99", TAUGHT, POINTS,
                                conceptual=rs.read_conceptual(CONCEPTUAL), question_checks=checks)
        self.assertEqual(cell(result["first"], "FAKE-0001", "Day 1")["Answered"], 3)
        self.assertTrue(any("counted as the first answer" in c for c in result["checks"]))

    def test_revision_row_does_not_raise_a_day_score(self):
        # FAKE-0002: 2 of 3 first answers, one saved again, one revision row.
        row = cell(run()["first"], "FAKE-0002", "Day 1")
        self.assertEqual((row["Answered"], row["Scored questions"], row["Day score"]), (2, 3, "6.67"))
        with_inline = cell(run(inline=rs.read_inline(INLINE))["first"], "FAKE-0005", "Day 1")
        self.assertEqual(with_inline["Day score"], "10")

    def test_untaught_day_gets_nothing(self):
        result = run()
        for table in (result["first"], result["revision"]):
            self.assertFalse([r for r in table if r["Day"] == "Day 3"])

    def test_not_started_gets_zero(self):
        # Katherine, 2026-12-03: assigned and not done by the end of the day gets 0.
        result = run()
        practice_only = cell(result["first"], "FAKE-0004", "Day 1")
        self.assertEqual((practice_only["Day score"], practice_only["Status"]),
                         ("0", rs.NOT_STARTED))
        self.assertEqual(cell(result["first"], "FAKE-0003", "Day 2")["Day score"], "0")
        self.assertNotIn("", [r["Day score"] for r in result["first"]])

    def test_challenge_counts_only_if_answered(self):
        result = run()
        answered_challenge = cell(result["first"], "FAKE-0004", "Day 2")   # 1 core + challenge
        self.assertEqual((answered_challenge["Answered"], answered_challenge["Scored questions"],
                          answered_challenge["Day score"]), (2, 3, "3.33"))
        skipped_challenge = cell(result["first"], "FAKE-0005", "Day 2")    # 2 core, no challenge
        self.assertEqual((skipped_challenge["Scored questions"], skipped_challenge["Day score"]), (2, "5"))

    def test_points_possible_are_required_and_never_defaulted(self):
        with self.assertRaises(rs.InputError):
            run(points={"Day 1": "10"})
        with self.assertRaises(rs.InputError):
            run(points={"Day 1": "10", "Day 2": "5", "Day 3": "10"})
        with self.assertRaises(rs.InputError):
            run(points={"Day 1": "10", "Day 2": "0"})
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            rs.main(["--answers", str(ANSWERS), "--questions", str(QUESTIONS), "--unit", "c99",
                     "--taught-day", "Day 1", "--out-dir", "unused"])

    def test_other_school_year_and_other_unit_are_ignored(self):
        result = run()
        self.assertEqual(result["summary"]["school_year"], "2026-27")
        # The 2025-26 revision row for FAKE-0001 is not counted.
        self.assertEqual(cell(result["revision"], "FAKE-0001", "Day 1")["Revised"], 0)


class TypedRevisionCompletion(unittest.TestCase):
    def test_revision_table_held_without_both_arguments(self):
        result = run(inline=rs.read_inline(INLINE))
        self.assertTrue(result["revision"])
        for row in result["revision"]:
            self.assertEqual(row["Status"], rs.HELD_REVISION)
            self.assertEqual(row["Revision score"], "")
        with self.assertRaises(rs.InputError):
            run(revision_points="10")
        with self.assertRaises(rs.InputError):
            run(revision_column="Fictional revision column")

    def test_feedback_or_follow_up_never_counts_as_a_revision(self):
        result = run()
        # FAKE-0003 has page hints in "Feedback shown after this version" and a
        # row whose Version is not an answer version: neither is a revision.
        self.assertEqual(cell(result["revision"], "FAKE-0003", "Day 1")["Revised"], 0)
        self.assertTrue(any("'follow-up'" in c for c in result["checks"]))

    def test_page_and_inline_revisions_count_once_per_question(self):
        result = run(inline=rs.read_inline(INLINE))
        both = cell(result["revision"], "FAKE-0005", "Day 1")
        self.assertEqual((both["Revised on page"], both["Revised inline"], both["Revised"]), (1, 1, 1))
        inline_only = cell(result["revision"], "FAKE-0004", "Day 2")
        self.assertEqual((inline_only["Conceptual questions"], inline_only["Revised"]), (2, 1))
        self.assertEqual(result["summary"]["inline_rows_outside_scope"], 1)  # a practice code

    def test_revision_without_a_first_answer_is_not_counted(self):
        result = run()
        self.assertEqual(cell(result["revision"], "FAKE-0006", "Day 1")["Revised"], 0)
        self.assertTrue(any("no saved first answer" in c for c in result["checks"]))

    def test_paper_revisions_never_mix_with_typed_revisions(self):
        result = run()
        # FAKE-0005 has a "paper revision" row on 1B: not counted as typed.
        self.assertEqual(cell(result["revision"], "FAKE-0005", "Day 1")["Revised"], 1)
        self.assertTrue(any("'paper revision'" in c for c in result["checks"]))
        for name in ("inline-revisions-with-paper.csv", "inline-revisions-with-text.csv"):
            with self.assertRaises(rs.InputError):
                rs.read_inline(FIX / name)

    def test_scores_one_column_per_lesson_day(self):
        # Katherine, December 3, 2026: typed revisions score per lesson day, a day later.
        per_day = run(revision_points={"Day 1": "4", "Day 2": "4"},
                      revision_column={"Day 1": "Fictional Day 1 column", "Day 2": "Fictional Day 2 column"})
        self.assertEqual(cell(per_day["revision"], "FAKE-0002", "Day 1")["Revision score"], "2")
        self.assertEqual(cell(per_day["revision"], "FAKE-0002", "Day 1")["Revision column"],
                         "Fictional Day 1 column")
        self.assertEqual(cell(per_day["revision"], "FAKE-0001", "Day 1")["Revision score"], "")
        # First-answer scores are the same whichever way revisions are set.
        self.assertEqual(per_day["first"], run()["first"])

    def test_a_day_not_named_stays_held(self):
        # Day 1 is scored a day later; Day 2 was taught today, so it is not named yet.
        result = run(revision_points={"Day 1": "10"}, revision_column={"Day 1": "Fictional Day 1 column"})
        self.assertEqual(cell(result["revision"], "FAKE-0002", "Day 1")["Status"], "scored")
        held = cell(result["revision"], "FAKE-0002", "Day 2")
        self.assertEqual((held["Revision score"], held["Status"]), ("", rs.HELD_REVISION))
        self.assertEqual(result["summary"]["revision_days_scored"], ["Day 1"])
        self.assertEqual(result["summary"]["revision_days_held"], ["Day 2"])

    def test_one_column_for_the_whole_cycle_is_refused(self):
        with self.assertRaises(rs.InputError):
            run(revision_points="10", revision_column="Fictional cycle column")
        with self.assertRaises(rs.InputError):
            rs._revision_arg(["10"], "--revision-points")
        with self.assertRaises(rs.InputError):
            run(revision_points={"Day 1": "10"}, revision_column={"Day 2": "Fictional Day 2 column"})
        with self.assertRaises(rs.InputError):
            run(revision_points={"Day 9": "10"}, revision_column={"Day 9": "Fictional Day 9 column"})


class CycleSRevisionCompletion(unittest.TestCase):
    # Katherine, December 10, 2026: "whatever revisions they do for all questions
    # are a completion score for _S".
    def test_one_s_score_per_student_for_the_whole_cycle(self):
        result = run(inline=rs.read_inline(INLINE), cycle_points="10",
                     cycle_column="Fictional Cells_S (Revision)")
        per_day = run(inline=rs.read_inline(INLINE))
        sids = sorted({r["Unique User ID"] for r in result["first"]})
        self.assertEqual(sorted(r["Unique User ID"] for r in result["cycle"]), sids)
        for row in result["cycle"]:
            days = [r for r in per_day["revision"] if r["Unique User ID"] == row["Unique User ID"]]
            questions = sum(r["Conceptual questions"] for r in days)
            revised = sum(r["Revised"] for r in days)
            self.assertEqual((row["Questions in scope"], row["Revised"]), (questions, revised))
            self.assertEqual(row["Revision column"], "Fictional Cells_S (Revision)")
            if revised:
                self.assertEqual(row["Revision score"], rs.fmt(10 * revised / questions))
                self.assertEqual(row["Status"], "scored")
            else:
                self.assertEqual((row["Revision score"], row["Status"]),
                                 ("", "blank: no typed revision yet"))
        self.assertTrue(any(r["Status"] == "scored" for r in result["cycle"]))
        self.assertTrue(all(r["Status"] == rs.HELD_CYCLE for r in result["revision"]))
        self.assertEqual(result["first"], run()["first"])

    def test_cycle_revision_out_of_answered_questions(self):
        # From Cycle 10 (70/30 split, Katherine, 2026-12-21): revision points are out of the
        # answers that got a follow-up, which is each answered question in scope.
        result = run(inline=rs.read_inline(INLINE), cycle_points="30",
                     cycle_column="Revisions (part of Cycle 99)", cycle_of="answered")
        default = run(inline=rs.read_inline(INLINE), cycle_points="30",
                      cycle_column="Revisions (part of Cycle 99)")
        self.assertTrue(any(r["Answered in scope"] < r["Questions in scope"] for r in result["cycle"]))
        for row, old in zip(result["cycle"], default["cycle"]):
            self.assertEqual(row["Revision out of"], row["Answered in scope"])
            self.assertEqual(old["Revision out of"], old["Questions in scope"])
            if row["Revised"]:
                self.assertEqual(row["Revision score"],
                                 rs.fmt(30 * row["Revised"] / row["Answered in scope"]))
                self.assertLessEqual(float(row["Revision score"]), 30)
        self.assertEqual(result["summary"]["cycle_revision_out_of"], "answered")
        with self.assertRaises(rs.InputError):
            run(cycle_points="30", cycle_column="X", cycle_of="all")

    def test_never_both_per_day_and_cycle(self):
        with self.assertRaises(rs.InputError):
            run(cycle_points="10", cycle_column="Fictional Cells_S (Revision)",
                revision_points={"Day 1": "10"}, revision_column={"Day 1": "Fictional Day 1 column"})
        with self.assertRaises(rs.InputError):
            run(cycle_points="10")
        with self.assertRaises(rs.InputError):
            run(cycle_points="0", cycle_column="Fictional Cells_S (Revision)")
        with self.assertRaises(rs.InputError):
            run(cycle_points="10", cycle_column="   ")
        self.assertEqual(run()["cycle"], [])


class CommandLine(unittest.TestCase):
    def test_writes_two_tables_and_prints_counts_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = rs.main(["--answers", str(ANSWERS), "--questions", str(QUESTIONS), "--unit", "c99",
                                "--taught-day", "Day 1", "--taught-day", "Day 2",
                                "--points", "Day 1=10", "--points", "Day 2=5",
                                "--conceptual", str(CONCEPTUAL), "--inline-revisions", str(INLINE),
                                "--out-dir", tmp])
            self.assertEqual(code, 0)
            self.assertNotIn("FAKE-", out.getvalue())
            self.assertEqual(json.loads(out.getvalue())["revision_days_held"], ["Day 1", "Day 2"])
            with open(os.path.join(tmp, "first-answer-day-scores.csv"), newline="") as f:
                self.assertEqual(next(csv.reader(f)), rs.FIRST_HEADER)
            with open(os.path.join(tmp, "typed-revision-completion.csv"), newline="") as f:
                self.assertEqual(next(csv.reader(f)), rs.REVISION_HEADER)

    def test_refuses_to_write_scores_inside_a_git_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.mkdir(os.path.join(tmp, ".git"))
            with self.assertRaises(rs.InputError):
                rs.write_tables(run(), os.path.join(tmp, "out"))
            self.assertFalse(os.path.exists(os.path.join(tmp, "out")))


if __name__ == "__main__":
    unittest.main()
