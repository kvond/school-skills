"""Two-week prep check on fictional, student-free fixtures. No network, no writes
outside a temporary folder."""
import contextlib
import importlib.util
import io
import json
import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("two_week_prep_check", ROOT / "scripts/two_week_prep_check.py")
prep = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(prep)

TEST_RUN = Path("/mnt/project-files/TEST - system run Dec 1")

HEADER = ["Course", "Lesson ID", "Lesson", "Meetings", "First meeting", "Last meeting", "Week",
          "Status", "Student copy", "Teacher deck", "Folder", "Guide", "Lab / prep", "To-do", "Plan",
          "Notes", "_fromWk", "_idx1", "_idx2", "_studentURL", "_teacherURL", "_folderURL",
          "_guideURL", "Lesson override"]
CSV_LEAD = ["email", "unique_user_id", "first_name", "last_name", "section"]


def points(*values):
    """A Points row: "Points" in column A, blank ID and name cells, then points."""
    return ["Points", "", "", "", ""] + list(values)
DECK_FOR = "FICTIONALforensicsDeck0000000001"
DECK_AP = "FICTIONALanatomyDeck000000000002"
DECK_BIO8 = "FICTIONALbiologyDeck000000000008"


def row(course, lid, lesson, meetings, first, last, deck="", override=""):
    url = "https://docs.google.com/presentation/d/%s/copy" % deck if deck else ""
    return [course, lid, lesson, str(meetings), first, last] + [""] * 13 + [url, "", "", "", override]


def text_shape(oid, text):
    return {"objectId": oid, "shape": {"text": {"textElements": [
        {"textRun": {"content": text + "\n", "style": {"fontFamily": "Arial",
                                                         "fontSize": {"magnitude": 18, "unit": "PT"}}}}]}}}


def deck(*texts, grouped=None):
    elements = [text_shape("t%d" % i, t) for i, t in enumerate(texts)]
    if grouped:
        elements.append({"objectId": "grp", "elementGroup": {"children": [text_shape("g1", grouped)]}})
    return {"content": {"pageSize": {"width": {"magnitude": 9144000}, "height": {"magnitude": 6858000}},
                        "slides": [{"objectId": "s1", "pageElements": elements}]}}


class PrepCheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "decks").mkdir()
        (self.dir / "questions").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, data):
        path = self.dir / name
        path.write_text(json.dumps(data))
        return str(path)

    def run_check(self, rows, tabs, today="2026-12-03", exempt=None):
        argv = ["--agenda", self.write("agenda.json", {"values": [["THIS WEEK"], HEADER] + rows}),
                "--csv-upload", self.write("csv.json", tabs),
                "--decks", str(self.dir / "decks"), "--questions", str(self.dir / "questions"),
                "--today", today, "--json", str(self.dir / "report.json")]
        for lid in exempt or []:
            argv += ["--exempt", lid]
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = prep.main(argv)
        report = json.loads((self.dir / "report.json").read_text())
        return code, report, out.getvalue()

    def by_id(self, report):
        return {r["lesson_id"]: r for r in report["lessons"]}

    # -- Agenda window -------------------------------------------------------

    def test_window_keeps_only_lessons_meeting_in_the_next_fourteen_days(self):
        rows = [row("Biology", "B-PAST", "Cycle 08 · Cells", 2, "Mon 11/30", "Wed 12/02"),
                row("Biology", "B-NOW", "Cycle 09 · Transport", 2, "Mon 12/07", "Wed 12/09"),
                row("Biology", "B-EDGE", "Cycle 10 · Enzymes", 3, "Thu 12/17", "Mon 12/21"),
                row("Biology", "B-LATER", "Cycle 11 · Cell Cycle", 2, "Mon 01/04", "Wed 01/06"),
                row("Biology", "B-HELD", "Cycle 12 · Meiosis", 0, "", "")]
        lessons = prep.agenda_lessons([HEADER] + rows, prep.dt.date(2026, 12, 3), 14)
        self.assertEqual([l["lesson_id"] for l in lessons], ["B-NOW", "B-EDGE"])

    def test_default_scope_takes_two_distinct_lessons_per_course_across_break(self):
        rows = [row("Forensics", "F-CURRENT", "Ballistics", 3, "Mon 11/30", "Thu 12/03"),
                row("Forensics", "F-TODAY", "Blood Review", 1, "Thu 12/03", "Thu 12/03"),
                row("Forensics", "F1", "Blood Evidence (Part 1)", 2, "Mon 12/07", "Wed 12/09"),
                row("Forensics", "F1", "Blood Evidence (Part 1)", 2, "Mon 12/07", "Wed 12/09"),
                row("Forensics", "F-FLEX", "Forensics catch-up / flex", 1, "Fri 12/18", "Fri 12/18"),
                row("Forensics", "F2", "DNA Profiling (Part 1)", 1, "Mon 01/04", "Mon 01/04"),
                row("Forensics", "F3", "DNA Profiling (Part 2)", 1, "Wed 01/06", "Wed 01/06"),
                row("Biology", "B1", "Cycle 09 · Transport", 1, "Mon 12/07", "Mon 12/07"),
                row("Biology", "B2", "Cycle 10 · Enzymes", 1, "Mon 12/14", "Mon 12/14")]
        lessons = prep.agenda_lessons([HEADER] + rows, prep.dt.date(2026, 12, 3))
        by_course = {course: [l["lesson_id"] for l in lessons if l["course"] == course]
                     for course in ("Forensics", "Biology")}
        self.assertEqual(by_course, {"Forensics": ["F1", "F2"], "Biology": ["B1", "B2"]})
        diagnostic = prep.agenda_lessons([HEADER] + rows, prep.dt.date(2026, 12, 3), 14)
        self.assertEqual([l["lesson_id"] for l in diagnostic[:2]], ["F-CURRENT", "F-TODAY"])

    def test_teacher_deck_is_diagnostic_not_verified_student_attachment(self):
        self.write("decks/%s.json" % DECK_AP, deck("[[NOTES:AP13:A]]"))
        lesson = row("A&P", "AP13", "Muscles (System)", 1, "Fri 12/04", "Fri 12/04")
        lesson[HEADER.index("_studentURL")] = "https://school.example/assignment/990001"
        lesson[HEADER.index("_teacherURL")] = ("https://docs.google.com/presentation/d/"
                                                + DECK_AP + "/edit")
        tabs = {"B3 A&P": [CSV_LEAD + ["Wk 12 · Muscles (System)_F"], points(10)]}
        code, report, _ = self.run_check([lesson], tabs)
        actual = self.by_id(report)["AP13"]
        self.assertEqual(code, 1)
        self.assertEqual(actual["codes"]["scored_codes"], 1)
        self.assertEqual(actual["codes"]["source"], "teacher deck (diagnostic only)")
        self.assertIn("ROUTE: verify the Schoology student attachment; "
                      "teacher deck evidence does not verify it", actual["failures"])

    def test_spring_dates_fall_in_the_second_calendar_year(self):
        self.assertEqual(prep.parse_meeting("Mon 01/04", 2026), prep.dt.date(2027, 1, 4))
        self.assertEqual(prep.parse_meeting("Mon 12/07", 2026), prep.dt.date(2026, 12, 7))

    def test_lesson_override_names_the_lesson(self):
        rows = [row("Biology", "B1", "old name", 2, "Mon 12/07", "Wed 12/09", override="Cycle 09 · Cell Transport")]
        lesson = prep.agenda_lessons([HEADER] + rows, prep.dt.date(2026, 12, 3), 14)[0]
        self.assertEqual(lesson["lesson"], "Cycle 09 · Cell Transport")

    # -- Response codes ------------------------------------------------------

    def test_deck_without_response_codes_fails_like_blood_evidence_part_1(self):
        self.write("decks/%s.json" % DECK_FOR, deck("A stain needs testing", "Critical aspect: none"))
        rows = [row("Forensics", "F1", "Blood Evidence (Part 1)", 2, "Mon 12/07", "Wed 12/09", DECK_FOR)]
        tabs = {"A2 Forensics": [CSV_LEAD + ["Wk 13 · Blood Evidence (Part 1)_F"], points(10)],
                "A3 Forensics": [CSV_LEAD + ["Wk 13 · Blood Evidence (Part 1)_F"], points(10)]}
        code, report, out = self.run_check(rows, tabs)
        self.assertEqual(code, 1)
        self.assertEqual(self.by_id(report)["F1"]["failures"],
                         ["CODES: no scored response codes in the deck"])
        self.assertIn("For the Morning School Brief:", out)
        self.assertIn("no scored response codes in the deck", report["brief"][1])

    def test_codes_inside_groups_and_tables_count_but_not_the_inventory(self):
        d = deck("[[MARKER-INVENTORY: NOTES:FX:A]]", grouped="[[NOTES:FX13:CA1-TYPE]]")
        d["content"]["slides"][0]["pageElements"].append({"objectId": "tbl", "table": {"tableRows": [
            {"tableCells": [{"text": {"textElements": [{"textRun": {"content": "[[OPTIONAL:FX13:EXTRA]]"}}]}}]}]}})
        _pres, codes = prep.deck_codes(d)
        self.assertEqual(codes, {"[[NOTES:FX13:CA1-TYPE]]": "NOTES", "[[OPTIONAL:FX13:EXTRA]]": "OPTIONAL"})

    def test_only_optional_codes_still_fail(self):
        self.write("decks/%s.json" % DECK_AP, deck("[[OPTIONAL:AP12:EXTRA]]", "[[BANK:AP12:TERMS]]"))
        rows = [row("A&P", "A1", "Muscles (System)", 2, "Fri 12/04", "Tue 12/08", DECK_AP)]
        tabs = {"B3 A&P": [CSV_LEAD + ["Wk 12 · Muscles (System)_F"], points(10)]}
        _code, report, _ = self.run_check(rows, tabs)
        self.assertIn("CODES: no scored response codes in the deck", self.by_id(report)["A1"]["failures"])

    def test_biology_from_cycle_09_reads_the_lesson_host_question_list(self):
        self.write("questions/c09.json", {"P:D1-X": {"kind": "practice"},
                                          "NOTES:C09:CA1-A": {"kind": "scored"}})
        self.write("questions/c10.json", {"P:D1-Y": {"kind": "practice"}})
        rows = [row("Biology", "B9", "Cycle 09 · Cell Transport", 2, "Mon 12/07", "Wed 12/09"),
                row("Biology", "B10", "Cycle 10 · Enzymes", 2, "Mon 12/14", "Wed 12/16")]
        tabs = {"Biology IDS": [CSV_LEAD + ["Cycle 09 · Cell Membrane & Transport (review)_F", "Cycle 10 · Enzymes_F"],
                                points(10, 10)]}
        _code, report, _ = self.run_check(rows, tabs)
        got = self.by_id(report)
        self.assertEqual(got["B9"]["failures"], [])
        self.assertEqual(got["B9"]["codes"]["source"], "Lesson Host question list c09")
        self.assertEqual(got["B10"]["failures"],
                         ["CODES: no scored response codes in the Lesson Host question list c10"])

    def test_biology_before_cycle_09_reads_the_deck(self):
        self.write("decks/%s.json" % DECK_BIO8, deck("[[NOTES:C08:CA1-A]]"))
        rows = [row("Biology", "B8", "Cycle 08 · Cells & Organelles", 2, "Mon 12/07", "Wed 12/09", DECK_BIO8)]
        tabs = {"Biology IDS": [CSV_LEAD + ["Cycle 08 · Cells & Organelles_F"], points(10)]}
        _code, report, _ = self.run_check(rows, tabs)
        self.assertEqual(self.by_id(report)["B8"]["codes"]["source"], "deck")
        self.assertEqual(self.by_id(report)["B8"]["failures"], [])

    def test_unreadable_deck_is_not_a_pass(self):
        rows = [row("Forensics", "F2", "Blood Evidence (Part 2)", 2, "Mon 12/07", "Wed 12/09", DECK_FOR),
                row("Forensics", "F3", "DNA Profiling (Part 1)", 2, "Mon 12/14", "Wed 12/16")]
        tabs = {"A2 Forensics": [CSV_LEAD], "A3 Forensics": [CSV_LEAD]}
        code, report, _ = self.run_check(rows, tabs)
        got = self.by_id(report)
        self.assertEqual(code, 1)
        self.assertIn("NOT READ: the deck could not be read (not found, no access or not exported)",
                      got["F2"]["failures"])
        self.assertIn("NOT READ: the Agenda row links no deck", got["F3"]["failures"])

    # -- Schoology CSV Upload ------------------------------------------------

    def test_forensics_column_matches_by_topic_across_week_numbers(self):
        lesson = {"course": "Forensics", "lesson": "Arson"}
        header = CSV_LEAD + ["Wk 11 · Arson_F", "Wk 11 · Arson_S", "Fire Evidence Review Worksheet"]
        self.assertEqual(prep.matching_columns(lesson, header), ["Wk 11 · Arson_F", "Wk 11 · Arson_S"])

    def test_part_one_does_not_match_part_two(self):
        lesson = {"course": "Forensics", "lesson": "Blood Evidence (Part 1)"}
        header = CSV_LEAD + ["Wk 14 · Blood Evidence (Part 2)_F"]
        self.assertEqual(prep.matching_columns(lesson, header), [])

    def test_generic_blood_evidence_column_cannot_match_either_numbered_part(self):
        header = CSV_LEAD + ["Wk 13 · Blood Evidence_F",
                             "Wk 14 · Blood Evidence (Part II)_F"]
        first = {"course": "Forensics", "lesson": "Blood Evidence (Part 1)"}
        second = {"course": "Forensics", "lesson": "Blood Evidence (Part 2)"}
        self.assertEqual(prep.matching_columns(first, header), [])
        self.assertEqual(prep.matching_columns(second, header), [header[-1]])

    def test_biology_column_matches_by_cycle_number_only(self):
        lesson = {"course": "Biology", "lesson": "Cycle 09 · Cell Transport"}
        header = CSV_LEAD + ["Cycle 09 · Cell Membrane & Transport (review)_F", "Cycle 19 · Evolution_F", "Sage Modeling"]
        self.assertEqual(prep.matching_columns(lesson, header), ["Cycle 09 · Cell Membrane & Transport (review)_F"])

    def test_missing_column_and_missing_points_fail_separately(self):
        self.write("decks/%s.json" % DECK_FOR, deck("[[NOTES:FX13:A]]"))
        rows = [row("Forensics", "F1", "Blood Evidence (Part 1)", 2, "Mon 12/07", "Wed 12/09", DECK_FOR)]
        tabs = {"A2 Forensics": [CSV_LEAD + ["Wk 11 · Arson_F"]],
                "A3 Forensics": [CSV_LEAD + ["Wk 13 · Blood Evidence (Part 1)_F"]]}
        _code, report, _ = self.run_check(rows, tabs)
        self.assertEqual(self.by_id(report)["F1"]["failures"], [
            "CSV COLUMN: no column in A2 Forensics",
            "POINTS: no Points row in A3 Forensics"])

    def test_points_row_needs_a_number_under_the_lesson_column(self):
        self.write("decks/%s.json" % DECK_FOR, deck("[[NOTES:FX13:A]]"))
        rows = [row("Forensics", "F1", "Blood Evidence (Part 1)", 2, "Mon 12/07", "Wed 12/09", DECK_FOR)]
        cols = CSV_LEAD + ["Wk 11 · Arson_F", "Wk 13 · Blood Evidence (Part 1)_F"]
        tabs = {"A2 Forensics": [cols, points(10, "")], "A3 Forensics": [cols, points(10, "ten")]}
        _code, report, _ = self.run_check(rows, tabs)
        self.assertEqual(self.by_id(report)["F1"]["failures"], [
            "POINTS: no points in the A2 Forensics Points row for Wk 13 · Blood Evidence (Part 1)_F",
            "POINTS: no points in the A3 Forensics Points row for Wk 13 · Blood Evidence (Part 1)_F"])

    def test_points_row_with_a_user_id_fails_so_the_import_cannot_take_it(self):
        self.write("decks/%s.json" % DECK_AP, deck("[[NOTES:AP12:A]]"))
        rows = [row("A&P", "A1", "Muscles (System)", 2, "Fri 12/04", "Tue 12/08", DECK_AP)]
        bad = points(10)
        bad[1] = "990001"
        tabs = {"B3 A&P": [CSV_LEAD + ["Wk 12 · Muscles (System)_F"], bad]}
        _code, report, _ = self.run_check(rows, tabs)
        self.assertEqual(self.by_id(report)["A1"]["failures"], [
            "POINTS ROW: the Points row in B3 A&P has a unique_user_id, so an import could read it as a student"])

    def test_missing_csv_tab_is_not_a_pass(self):
        self.write("decks/%s.json" % DECK_AP, deck("[[NOTES:AP12:A]]"))
        rows = [row("A&P", "A1", "Muscles (System)", 2, "Fri 12/04", "Tue 12/08", DECK_AP)]
        _code, report, _ = self.run_check(rows, {})
        self.assertEqual(self.by_id(report)["A1"]["failures"],
                         ["NOT READ: Schoology CSV Upload tab B3 A&P was not read"])

    # -- Whole run -----------------------------------------------------------

    def test_clean_run_exits_zero_with_one_brief_line(self):
        self.write("decks/%s.json" % DECK_AP, deck("[[NOTES:AP12:A]]"))
        rows = [row("A&P", "A1", "Muscles (System)", 2, "Fri 12/04", "Tue 12/08", DECK_AP)]
        tabs = {"B3 A&P": [CSV_LEAD + ["Wk 12 · Muscles (System)_F"], points(10)]}
        code, report, _ = self.run_check(rows, tabs)
        self.assertEqual(code, 0)
        self.assertEqual(len(report["brief"]), 1)
        self.assertIn("all 1 lessons have scored response codes", report["brief"][0])

    def test_exempt_lesson_is_listed_and_not_checked(self):
        rows = [row("A&P", "A-EXAM", "Skeletal System — unit exam", 1, "Fri 12/04", "Fri 12/04")]
        code, report, out = self.run_check(rows, {}, exempt=["A-EXAM"])
        self.assertEqual(code, 0)
        self.assertTrue(self.by_id(report)["A-EXAM"]["exempt"])
        self.assertIn("EXEMPT", out)

    def test_unreadable_agenda_exits_two(self):
        path = self.write("bad.json", {"values": [["no header here"]]})
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(prep.main(["--agenda", path]), 2)


@unittest.skipUnless(TEST_RUN.is_dir(), "December 1 TEST copies are only on the project share")
class TestCopiesTests(unittest.TestCase):
    """Read-only: the December 1 TEST copies of three real decks."""

    def test_blood_evidence_part_1_copy_has_no_codes_and_ap_copy_has_some(self):
        raw = json.loads((TEST_RUN / "templates/forensics-blood-evidence-p1.json").read_text())
        self.assertEqual(prep.deck_codes(raw)[1], {})
        raw = json.loads((TEST_RUN / "templates/ap-skeletal-wk10.json").read_text())
        scored = [c for c, k in prep.deck_codes(raw)[1].items() if k == "NOTES"]
        self.assertEqual(len(scored), 7)


if __name__ == "__main__":
    unittest.main()
