#!/usr/bin/env python3
"""Two-week prep check: response codes and Schoology CSV Upload columns.

Thursday's Two Week Lesson Preparation ([skill][1]) checks the next two
distinct Agenda lessons per course (all its sections) starting after the run date. It fails the prep when a
lesson's answers cannot be read or its scores cannot be staged, so the gap is
fixed before students answer instead of being found at grading time.

Why it exists (December 1, 2026 fake-student test): the live Forensics Blood
Evidence Part 1 deck had no response codes, so the answer reader found 0 of 4
answers and no completion score could be staged; and Schoology CSV Upload had
no column or points for the test lessons, so the staged scores were held.

Read-only. It opens only the local JSON files named below, makes no network
call and writes nothing except the optional --json report. It never changes a
deck, sheet, grade, due date or schedule.

WHAT FAILS THE PREP (exit 1)
----------------------------
  CODES      the lesson's answer source carries no scored response code.
             Biology from Cycle 09 answers on the Lesson Host, so its source
             is the lesson's question list (`questions/cNN*.json`); a code is
             scored when its kind is "scored" or it starts NOTES:. Every other
             lesson answers in its Slides deck; a code is a `[[NOTES:...]]`
             marker in the deck text (same pattern as response_bindings.py).
  NOT READ   the answer source should exist but was not supplied, so the
             lesson cannot be called ready. Unknown is not a pass.
  CSV COLUMN no column in a Schoology CSV Upload tab for that course matches
             the lesson (Biology by cycle number; other courses by topic and
             exact part number when either name identifies one).
  POINTS     the tab has no Points row, or the Points row has no positive
             number under a matched column (see POINTS below).
  POINTS ROW the Points row carries a unique_user_id, so a gradebook import
             could read it as a student.

REPORTED, NOT FAILING
---------------------
  live_deck_check.py findings for the deck (Critical aspect labels, slide 1
  block, fonts and so on). They are useful to the deck owner, but most live
  decks carry some today, and a check that fails every week gets ignored.

POINTS
------
Points live in Schoology CSV Upload, not the Agenda (Katherine, 2026-12-01:
"points go on the csv file, agenda is only lessons"). The proposed schema is one Points row per tab, row 2 under the header: column A (email) reads "Points",
unique_user_id is blank, the name columns are blank, and each assignment
column holds that assignment's points possible. It is not a student row:
Schoology: Import CSV leaves it out of every import file and uses it to
confirm points possible once the school-side row and saved import prompt cutover
have been verified. Until then these are read-only readiness warnings, not an
import gate. This script reads those points; it adds no scale of its own.

INPUTS (fetch read-only, then run)
----------------------------------
  --agenda       Sheets values.get of the Agenda tab of "Agenda 26-27 CLEAN",
                 range `Agenda!A6:X` (the row starting "Course, Lesson ID" is
                 the header). The Agenda is the source of which lessons come.
  --csv-upload   JSON {"<tab>": [[row 1], ...]} from "Schoology CSV Upload":
                 rows 1 and 2 of each tab (the header and the Points
                 row). Fetch only those rows; student rows are not needed.
  --decks        folder of Slides presentations.get JSON, one file per deck,
                 named `<presentationId>.json` (the ID in the Agenda's student
                 copy or teacher URL). Any connector envelope is accepted.
  --questions    folder of the LIVE Lesson Host question lists
                 (`questions/cNN*.json` of the version now serving). A GitHub
                 backup may be older than what is serving.
  --today        YYYY-MM-DD (default: today).
  --days N       Use an explicit diagnostic calendar window instead of the
                 next two lessons per course.
  --exempt ID    an Agenda Lesson ID to skip, for a lesson the owner has said
                 collects no coded answers (an exam, a teacher-graded lab).
                 Repeatable. Exempt lessons are still listed.

USAGE
-----
  python3 scripts/two_week_prep_check.py --agenda agenda.json \\
      --csv-upload csv_upload.json --decks decks/ --questions questions/ \\
      [--today 2026-12-03] [--json report.json]

  The last block printed, "For the Morning School Brief", is the text the
  prep handoff carries to the next brief. Exit 0 clean, 1 a lesson fails,
  2 an input could not be read.

[1]: ../skills/scheduled-school-work/SKILL.md#two-week-lesson-preparation
"""
import argparse
import datetime as dt
import glob
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def _load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# Reuse the existing checks rather than restating them.
live_deck_check = _load_module("live_deck_check", HERE / "live_deck_check.py")
response_bindings = _load_module(
    "response_bindings",
    ROOT / "skills/student-feedback/scripts/response_bindings.py")
MARKER = response_bindings.MARKER

# Schoology CSV Upload tabs per Agenda course, as the sheet stands on
# 2026-12-01 ("Biology IDS", "A2 Forensics", "A3 Forensics", "B3 A&P").
COURSE_TABS = {
    "biology": ["Biology IDS"],
    "forensics": ["A2 Forensics", "A3 Forensics"],
    "a&p": ["B3 A&P"],
}
LESSON_HOST_FIRST_CYCLE = 9  # scheduled-school-work: Lesson Host from Cycle 09
POINTS_ROW_LABEL = "points"  # column A of the Points row
DECK_ID = re.compile(r"/presentation/d/([A-Za-z0-9_-]{20,})")


# ---------------------------------------------------------------- inputs

def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def values_of(raw):
    """A values array from a bare list or a Sheets values.get envelope."""
    if isinstance(raw, list):
        return raw
    if isinstance(raw, dict):
        for key in ("values", "structuredContent", "content"):
            if key in raw:
                return values_of(raw[key])
    raise ValueError("no values array found")


def school_year_start(today):
    return today.year if today.month >= 7 else today.year - 1


def parse_meeting(text, start_year):
    """'Mon 11/30' -> date, placing Jul-Dec in the start year."""
    m = re.search(r"(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?", text or "")
    if not m:
        return None
    month, day = int(m.group(1)), int(m.group(2))
    if m.group(3):
        year = int(m.group(3))
        year += 2000 if year < 100 else 0
    else:
        year = start_year if month >= 7 else start_year + 1
    try:
        return dt.date(year, month, day)
    except ValueError:
        return None


def agenda_lessons(rows, today, days=None):
    """Read the next two distinct lessons per course, or a diagnostic date window."""
    header_at = next((i for i, r in enumerate(rows)
                      if r and str(r[0]).strip() == "Course" and "Lesson ID" in r), None)
    if header_at is None:
        raise ValueError("Agenda header row (Course, Lesson ID, ...) not found")
    header = [str(h).strip() for h in rows[header_at]]
    col = {h: i for i, h in enumerate(header) if h}
    for need in ("Course", "Lesson ID", "Lesson", "Meetings", "First meeting", "Last meeting"):
        if need not in col:
            raise ValueError("Agenda column missing: " + need)

    def cell(row, name):
        i = col.get(name)
        return str(row[i]).strip() if i is not None and i < len(row) and row[i] is not None else ""

    start_year = school_year_start(today)
    end = today + dt.timedelta(days=days) if days is not None else None
    out = []
    for row in rows[header_at + 1:]:
        course = cell(row, "Course")
        if not course or course.lower() not in COURSE_TABS:
            continue
        try:
            meetings = int(float(cell(row, "Meetings") or 0))
        except ValueError:
            meetings = 0
        first = parse_meeting(cell(row, "First meeting"), start_year)
        last = parse_meeting(cell(row, "Last meeting"), start_year) or first
        lesson_id = cell(row, "Lesson ID")
        title = cell(row, "Lesson override") or cell(row, "Lesson")
        if meetings <= 0 or not first or last < today or (end and first > end):
            continue
        if end is None and (first <= today or not lesson_id or not title
                            or re.match(r"\[EMPTY|no class", title, re.I)
                            or norm(title) in {"forensics catch up flex", "catch up flex"}):
            continue
        student_deck = DECK_ID.search(cell(row, "_studentURL"))
        teacher_deck = DECK_ID.search(cell(row, "_teacherURL"))
        match = student_deck or teacher_deck
        out.append({
            "course": course,
            "lesson_id": lesson_id,
            "lesson": title,
            "first": first.isoformat(),
            "last": last.isoformat(),
            "first_label": cell(row, "First meeting"),
            "deck_id": match.group(1) if match else "",
            "teacher_fallback": bool(teacher_deck and not student_deck),
        })
    if end is not None:
        return out
    scoped = []
    seen = {course: set() for course in COURSE_TABS}
    for lesson in sorted(out, key=lambda row: row["first"]):
        keys = seen[lesson["course"].lower()]
        key = lesson["lesson_id"]
        if len(keys) < 2 and key not in keys:
            keys.add(key)
            scoped.append(lesson)
    return scoped


# ---------------------------------------------------------------- codes

def cycle_number(name):
    m = re.search(r"\bcycle\s*0*(\d+)", name, re.I)
    return int(m.group(1)) if m else None


def uses_lesson_host(lesson):
    n = cycle_number(lesson["lesson"])
    return lesson["course"].lower() == "biology" and n is not None and n >= LESSON_HOST_FIRST_CYCLE


def deck_texts(raw):
    """All text in a native deck: shapes, table cells and grouped elements."""
    pres = response_bindings.resource(raw)
    texts = []

    def text_of(t):
        return "".join(te.get("textRun", {}).get("content", "")
                       for te in (t or {}).get("textElements", []))

    def walk(elements):
        for el in elements or []:
            if "shape" in el:
                texts.append(text_of(el["shape"].get("text")))
            for row in el.get("table", {}).get("tableRows", []):
                for c in row.get("tableCells", []):
                    texts.append(text_of(c.get("text")))
            walk(el.get("elementGroup", {}).get("children"))

    for slide in pres.get("slides", []):
        walk(slide.get("pageElements"))
    return pres, texts


def deck_codes(raw):
    pres, texts = deck_texts(raw)
    codes = {}
    for t in texts:
        if "[[MARKER-INVENTORY:" in t:
            continue
        for m in MARKER.finditer(t):
            codes.setdefault(m.group(0), m.group(1))
    return pres, codes


def question_list_codes(paths):
    codes = {}
    for p in paths:
        data = read_json(p)
        if not isinstance(data, dict):
            raise ValueError("%s is not a question list object" % os.path.basename(p))
        for code, info in data.items():
            kind = (info or {}).get("kind", "") if isinstance(info, dict) else ""
            scored = kind == "scored" or code.startswith("NOTES:")
            codes[code] = "NOTES" if scored else (kind or code.split(":")[0])
    return codes


def question_list_files(qdir, cycle):
    pat = re.compile(r"^c0*%d(?:[a-z]|-.*)?\.json$" % cycle, re.I)
    return sorted(p for p in glob.glob(os.path.join(qdir, "*.json"))
                  if pat.match(os.path.basename(p)))


def check_codes(lesson, decks_dir, questions_dir):
    """-> (failures, advisories, detail)"""
    fails, notes, detail = [], [], {}
    if uses_lesson_host(lesson):
        n = cycle_number(lesson["lesson"])
        detail["source"] = "Lesson Host question list c%02d" % n
        if not questions_dir:
            return ["NOT READ: the Lesson Host question lists were not supplied"], notes, detail
        files = question_list_files(questions_dir, n)
        if not files:
            return ["NOT READ: no Lesson Host question list for Cycle %02d" % n], notes, detail
        codes = question_list_codes(files)
        detail["files"] = [os.path.basename(f) for f in files]
    else:
        teacher_fallback = lesson.get("teacher_fallback", False)
        detail["source"] = "teacher deck (diagnostic only)" if teacher_fallback else "deck"
        if teacher_fallback:
            fails.append("ROUTE: verify the Schoology student attachment; teacher deck evidence does not verify it")
        if not lesson["deck_id"]:
            return ["NOT READ: the Agenda row links no deck"], notes, detail
        detail["deck_id"] = lesson["deck_id"]
        path = os.path.join(decks_dir or "", lesson["deck_id"] + ".json")
        if not decks_dir or not os.path.exists(path):
            return fails + ["NOT READ: the deck could not be read (not found, no access or not exported)"], notes, detail
        raw = read_json(path)
        pres, codes = deck_codes(raw)
        problems, _notes, _found, _grading = live_deck_check.check(lesson["deck_id"], pres, None)
        notes += ["deck: " + p for p in problems]
    scored = sorted(c for c, k in codes.items() if k == "NOTES")
    detail["scored_codes"] = len(scored)
    detail["other_codes"] = len(codes) - len(scored)
    if not scored:
        fails.append("CODES: no scored response codes in the %s" % detail["source"])
    return fails, notes, detail


# ---------------------------------------------------------------- CSV

def norm(text):
    text = text.lower().replace("&", " and ")
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text).split())


def split_column(col):
    """'Cycle 09 · Cell Membrane_F' -> ('cycle', 9, 'cell membrane', 'F')."""
    name = col.strip()
    kind = ""
    m = re.search(r"_([FS])$", name)
    if m:
        kind, name = m.group(1), name[:m.start()]
    m = re.match(r"^(cycle|wk|week)\s*0*(\d+)[a-z]?\s*[·:\-–—]?\s*(.*)$", name, re.I)
    if m:
        return m.group(1).lower(), int(m.group(2)), norm(m.group(3)), kind
    return "", None, norm(name), kind


def lesson_topic(name):
    parts = re.split(r"\s+·\s+", name, maxsplit=1)
    topic = parts[1] if len(parts) == 2 and cycle_number(parts[0]) is not None else name
    return norm(topic)


PART_NUMBER = re.compile(r"\bpart\s+(\d+|i|ii|iii|iv|v|vi|vii|viii|ix|x)\b")
ROMAN_PART = {"i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5,
              "vi": 6, "vii": 7, "viii": 8, "ix": 9, "x": 10}


def canonical_parts(topic):
    """Normalize explicit part labels without treating a generic topic as a part."""
    def replace(match):
        part = match.group(1)
        number = int(part) if part.isdigit() else ROMAN_PART[part]
        return f"part {number}"

    return PART_NUMBER.sub(replace, topic)


def matching_columns(lesson, header):
    n = cycle_number(lesson["lesson"])
    topic = canonical_parts(lesson_topic(lesson["lesson"]))
    out = []
    for col in header[5:]:  # first five are email, unique_user_id, names, section
        if not str(col).strip():
            continue
        prefix, num, ctopic, _kind = split_column(str(col))
        if n is not None:
            if prefix == "cycle" and num == n:
                out.append(col)
            continue
        if not ctopic or not topic:
            continue
        ctopic = canonical_parts(ctopic)
        if set(PART_NUMBER.findall(ctopic)) != set(PART_NUMBER.findall(topic)):
            continue
        short, long_ = sorted((ctopic, topic), key=len)
        if ctopic == topic or (len(short) >= 5 and f" {short} " in f" {long_} "):
            out.append(col)
    return out


def points_row(rows):
    """The tab's Points row (column A reads "Points"), or None."""
    for row in rows[1:]:
        if row and str(row[0]).strip().lower() == POINTS_ROW_LABEL:
            return row
    return None


def positive_number(value):
    try:
        return float(str(value).strip()) > 0
    except ValueError:
        return False


def check_csv(lesson, csv_tabs):
    fails, detail = [], {}
    for tab in COURSE_TABS[lesson["course"].lower()]:
        rows = csv_tabs.get(tab)
        if rows is None:
            fails.append("NOT READ: Schoology CSV Upload tab %s was not read" % tab)
            continue
        header = [str(h) for h in (rows[0] if rows else [])]
        cols = matching_columns(lesson, header)
        detail[tab] = cols
        if not cols:
            fails.append("CSV COLUMN: no column in %s" % tab)
            continue
        prow = points_row(rows)
        if prow is None:
            fails.append("POINTS: no Points row in %s" % tab)
            continue
        if len(prow) > 1 and str(prow[1]).strip():
            fails.append("POINTS ROW: the Points row in %s has a unique_user_id, "
                         "so an import could read it as a student" % tab)
        missing = [c for c in cols
                   if not positive_number(prow[header.index(c)] if header.index(c) < len(prow) else "")]
        if missing:
            fails.append("POINTS: no points in the %s Points row for %s" % (tab, "; ".join(missing)))
    return fails, detail


# ---------------------------------------------------------------- report

def run(args):
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    rows = values_of(read_json(args.agenda))
    lessons = agenda_lessons(rows, today, args.days)
    csv_raw = read_json(args.csv_upload) if args.csv_upload else {}
    csv_tabs = {tab: values_of(v) for tab, v in csv_raw.items()}
    exempt = set(args.exempt or [])

    results = []
    for lesson in lessons:
        r = dict(lesson, failures=[], advisories=[], exempt=lesson["lesson_id"] in exempt)
        if not r["exempt"]:
            f, a, d = check_codes(lesson, args.decks, args.questions)
            r["failures"] += f
            r["advisories"] += a
            r["codes"] = d
            f, d = check_csv(lesson, csv_tabs)
            r["failures"] += f
            r["csv_columns"] = d
        results.append(r)
    end = (today + dt.timedelta(days=args.days)).isoformat() if args.days is not None else max(
        (r["last"] for r in results), default=today.isoformat())
    return {"today": today.isoformat(), "through": end, "lessons": results}


def brief_lines(report):
    failing = [r for r in report["lessons"] if r["failures"]]
    span = "%s to %s" % (report["today"], report["through"])
    if not report["lessons"]:
        return ["Two-week prep check (%s): the Agenda has no lessons meeting in this window." % span]
    if not failing:
        return ["Two-week prep check (%s): all %d lessons have scored response codes and "
                "a Schoology CSV Upload column with points." % (span, len(report["lessons"]))]
    lines = ["Two-week prep check (%s): %d of %d lessons not ready to collect and stage scores."
             % (span, len(failing), len(report["lessons"]))]
    for r in failing:
        why = "; ".join(f.split(": ", 1)[1] if ": " in f else f for f in r["failures"])
        lines.append("- %s %s, %s (first meets %s): %s"
                     % (r["course"], r["lesson_id"], r["lesson"], r["first_label"], why))
    return lines


def print_report(report):
    print("Two-week prep check, %s to %s\n" % (report["today"], report["through"]))
    for r in report["lessons"]:
        mark = "EXEMPT" if r["exempt"] else ("FAIL  " if r["failures"] else "OK    ")
        print("%s %-9s %-11s %s (%s)" % (mark, r["course"], r["lesson_id"], r["lesson"], r["first_label"]))
        codes = r.get("codes", {})
        if codes.get("deck_id"):
            print("         deck: %s" % codes["deck_id"])
        if "scored_codes" in codes:
            print("         codes: %d scored, %d other, from %s"
                  % (codes["scored_codes"], codes["other_codes"], codes["source"]))
        for tab, cols in r.get("csv_columns", {}).items():
            print("         %s: %s" % (tab, "; ".join(cols) if cols else "no column"))
        for f in r["failures"]:
            print("       ! " + f)
        for a in r["advisories"]:
            print("       - " + a)
    print("\nFor the Morning School Brief:")
    for line in brief_lines(report):
        print(line)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--agenda", required=True)
    ap.add_argument("--csv-upload")
    ap.add_argument("--decks")
    ap.add_argument("--questions")
    ap.add_argument("--today")
    ap.add_argument("--days", type=int)
    ap.add_argument("--exempt", action="append")
    ap.add_argument("--json", dest="json_out")
    args = ap.parse_args(argv)
    try:
        report = run(args)
    except (OSError, ValueError, KeyError) as exc:
        print("prep check could not read its inputs: %s" % exc, file=sys.stderr)
        return 2
    report["brief"] = brief_lines(report)
    print_report(report)
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=1)
    return 1 if any(r["failures"] for r in report["lessons"]) else 0


if __name__ == "__main__":
    sys.exit(main())
