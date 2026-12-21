#!/usr/bin/env python3
"""Biology Lesson Host: first-answer day scores and typed-revision completion.

Two separate tables from one export of the private `Biology answers` sheet,
tab `answers`:

1. FIRST-ANSWER DAY SCORES, exactly as lesson-host-to-schoology.md step 3 says:
   for each student and each taught day, count first answers to that day's
   scored NOTES: questions, one per question. Revisions never count. A day the
   Agenda has not reached counts for nothing. A student with no first answer
   for a taught day gets 0 (Katherine, December 3, 2026: "if something was
   assigned and not done by the end of the day put 0s in right away"); a later
   answer replaces it under the higher-score rule. A student with no row at
   all in the export is not in these tables: the sweep gives that student 0
   from the section's roster in the CSV Upload. A challenge question counts only if the
   student answered it. Day score = points possible x answered / questions.
   Points possible are passed in from the Schoology assignment; there is no
   default. These scores never wait for a revision. An answer that pastes
   the question back, or only says "idk" or the like, is not an answer and
   counts as not answered, here and for typed revisions (Katherine,
   2026-12-17: "idk counts as a no answer"; student-feedback,
   not-an-answer-2026-12-17).

2. TYPED-REVISION COMPLETION, per student per taught day: which scored
   conceptual responses have a saved student revision. A revision is the
   student's own saved text: a `revision N` row in `Biology answers`, or a
   count of inline revisions (saved under a Cycle 09 follow-up) supplied by an
   authorized reader. A follow-up or feedback text is never a revision, and
   paper revisions (Revision Papers scanned into SCANS) are never read here.
   Typed revisions score in one extra credit Schoology column per lesson day,
   a day after that day's first answers (Katherine, December 3, 2026; see
   ../biology-revision-path.md). A day is scored only when BOTH
   --revision-points and --revision-column name it, as DAY=VALUE read from
   that day's typed-revision Schoology assignment. Revision score = revision
   points x revised conceptual questions / that day's conceptual questions,
   counting a challenge question only if the student answered it. Every
   other taught day carries counts only and is marked held.

3. CYCLE `_S` REVISION COMPLETION, per student per cycle (Katherine,
   December 10, 2026: "whatever revisions they do for all questions are a
   completion score for _S"). This replaces the per-day typed-revision
   columns for Biology from that date. One score per student in the cycle's
   existing `_S` revision assignment, titled `<topic> (Revision)` in
   Schoology. Given with --cycle-revision-points and --cycle-revision-column
   (both, never with the per-day arguments). Score = points possible x
   questions revised ÷ questions in scope over every taught day of the
   cycle, counting a challenge question only if the student answered it and
   each question once. Scope is every scored NOTES: question, or the
   --conceptual list when the page offers a revision box only on those. A
   student with no typed revision stays blank, never 0. See
   ../../student-feedback/SKILL.md#biology-on-site-2026-12-10.

Where the column names come from: the Lesson Host writes the answers sheet
with the header ANSWERS_HEAD in kvond/lesson-host
release/Code-golive-2026-11-23-answers-v3.gs (lines 762 to 765), and the
Version values `first answer`, `first answer, saved again` and `revision N`
(lines 1007 to 1012), as vt-lesson-site's Cycle 09 section records
(checked 2026-12-03). The question list is the Lesson Host's own
`questions/<unit>.json`: {response code: {day, page, kind, q}}.

Privacy: the export and both output tables hold student IDs and scores. Run
this only where the private school data already lives, write the output only
to approved private school storage, and never commit either to GitHub. The
script refuses to write its tables inside a git working tree. The inline
revision file may hold three columns and nothing else: Unique User ID,
Response code, Inline revisions (a count). It never takes revision text or
Protected JSON.

Read only. Standard library only. No network.

Example (fictional paths):
  python3 revision_scores.py --answers answers.csv --questions c09.json \
    --unit c09 --taught-day "Day 1" --taught-day "Day 2" \
    --points "Day 1=10" --points "Day 2=10" \
    --conceptual rubric.json --inline-revisions inline-counts.csv \
    --revision-points "Day 1=10" \
    --revision-column "Day 1=Cycle 99 · Fictional Cells (Day 1) · Typed revisions" \
    --out-dir /private/school/storage/run-2026-12-03
  Day 1's typed revisions are scored a day after its first answers; Day 2
  stays held until the next run names it.

Since 2026-12-10, Biology's cycle `_S` score instead (fictional title):
  python3 revision_scores.py --answers answers.csv --questions c99.json \
    --unit c99 --taught-day "Day 1" --taught-day "Day 2" \
    --points "Day 1=10" --points "Day 2=10" \
    --cycle-revision-points 10 \
    --cycle-revision-column "Fictional Cells_S (Revision)" \
    --out-dir /private/school/storage/run-2026-12-10

From Cycle 10, the 70/30 split's revision part (Katherine, 2026-12-21): 30
points out of the answers the student gave, since each answered question in
scope gets a follow-up to revise under. The column is the cycle's revision
part column in the CSV Upload, never imported (fictional title):
    --cycle-revision-points 30 --cycle-revision-of answered \
    --cycle-revision-column "Revisions (part of Cycle 99 · Fictional)" \
    --conceptual rubric.json
Revisions typed under a follow-up are `revision N` rows like a page revision
once the Lesson Host writes them there (kvond/lesson-host
release/c10-followup-revisions, 2026-12-21).
"""
import argparse
import csv
import json
import os
import re
import sys
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path

# The columns this script reads from the `answers` tab (a subset of ANSWERS_HEAD).
ANSWER_COLUMNS = ("School year", "Unit", "Section", "Unique User ID", "Day",
                  "Response code", "Version", "Saved at", "Answer text")
# The only columns an inline revision count file may have.
INLINE_COLUMNS = ("Unique User ID", "Response code", "Inline revisions")

NOT_STARTED = "0: not started by the end of the taught day"
FIRST_RE = re.compile(r"^first answer(, saved again)?$")
REVISION_RE = re.compile(r"^revision [1-9][0-9]*$")

# Not an answer (Katherine, 2026-12-17: "idk counts as a no answer"):
# "idk" and the like, or the question pasted back with nothing else.
NO_ANSWER_WORDS = {"idk", "i dk", "i dont know", "i do not know", "dont know", "do not know",
                   "no idea", "i have no idea", "not sure", "im not sure", "i am not sure",
                   "dunno", "i dunno", "no clue"}


def _norm_words(text):
    text = str(text or "").lower()
    for mark in ("\u2019", "\u2018", "\u02bc", "`", "'"):
        text = text.replace(mark, "")
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text).split())


def not_an_answer(answer, *questions):
    """True when the answer is only "idk" and the like, or the question pasted back."""
    words = _norm_words(answer)
    if not words:
        return False  # a blank is blank, handled as no text
    if words in NO_ANSWER_WORDS:
        return True
    for question in questions:
        q = _norm_words(question)
        # A pasted question adds no word the question lacks, so a filled-in
        # blank or a "Yes, ..." answer keeps its credit.
        if (len(q) >= 12 and set(words.split()) <= set(q.split())
                and SequenceMatcher(None, words, q).ratio() >= 0.9):
            return True
    return False

HELD_REVISION = "held: no typed-revision column given for this day"
HELD_CYCLE = "held: the cycle score is given with --cycle-revision-points instead"

FIRST_HEADER = ["Unique User ID", "Section", "Unit", "Day", "Answered",
                "Scored questions", "Points possible", "Day score", "Status"]
REVISION_HEADER = ["Unique User ID", "Section", "Unit", "Day", "Conceptual questions",
                   "Conceptual answered", "Revised on page", "Revised inline", "Revised",
                   "Revision column", "Revision points possible", "Revision score", "Status"]
CYCLE_HEADER = ["Unique User ID", "Section", "Unit", "Taught days", "Questions in scope",
                "Answered in scope", "Revised on page", "Revised inline", "Revised", "Revision out of",
                "Revision column", "Revision points possible", "Revision score", "Status"]


class InputError(ValueError):
    """An input that cannot be used as given. Nothing is written."""


def _clean(value):
    # The Lesson Host writes every cell as text and puts a ' before text that
    # starts with = + - or @ (answerCell_), so drop one leading '.
    text = "" if value is None else str(value)
    return text[1:] if text.startswith("'") else text


def _natural(value):
    return [int(p) if p.isdigit() else p.casefold() for p in re.split(r"(\d+)", value)]


def _when(value):
    text = _clean(value).strip()
    if not text:
        return None
    try:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def _pairs(values, name):
    """Parse repeated KEY=VALUE arguments into an ordered dict."""
    out = {}
    for raw in values or []:
        if "=" not in raw:
            raise InputError("%s needs DAY=VALUE, got %r" % (name, raw))
        key, value = raw.split("=", 1)
        key, value = key.strip(), value.strip()
        if not key or not value:
            raise InputError("%s needs DAY=VALUE, got %r" % (name, raw))
        if key in out:
            raise InputError("%s names %r twice" % (name, key))
        out[key] = value
    return out


def _positive(text, what):
    try:
        number = float(text)
    except (TypeError, ValueError):
        raise InputError("%s must be a number, got %r" % (what, text))
    if not number > 0:
        raise InputError("%s must be more than 0, got %r" % (what, text))
    return number


def fmt(number, decimals=2):
    """A score as text: rounded to `decimals` places, trailing zeros dropped."""
    text = ("%." + str(decimals) + "f") % round(number, decimals)
    return text.rstrip("0").rstrip(".") if "." in text else text


# ---------- reading the inputs ----------

def read_answers(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        header = [h.strip() for h in (reader.fieldnames or [])]
        missing = [c for c in ANSWER_COLUMNS if c not in header]
        if missing:
            raise InputError("The answers export is missing column(s): %s. Export the `answers` "
                             "tab of `Biology answers` with its header row." % ", ".join(missing))
        rows = []
        for i, raw in enumerate(reader):
            row = {k.strip(): v for k, v in raw.items() if k is not None}
            row = {c: _clean(row.get(c, "")) for c in ANSWER_COLUMNS}
            row["_order"] = i
            rows.append(row)
    return rows


def read_questions(path):
    """The Lesson Host question list: {code: {day, page, kind, q}}."""
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or not data:
        raise InputError("The question list must be the Lesson Host's {response code: {day, kind, ...}} object.")
    scored, checks = {}, []
    for code, info in data.items():
        if not isinstance(info, dict):
            raise InputError("Question %r has no details in the question list." % code)
        kind = str(info.get("kind", "")).strip().lower()
        notes = code.upper().startswith("NOTES:")
        is_scored = kind.startswith("scored")
        if notes != is_scored:
            checks.append("question list: %s is %s but its kind is %r; left out" %
                          (code, "a NOTES: code" if notes else "not a NOTES: code", kind))
            continue
        if not notes:
            continue
        day = str(info.get("day", "")).strip()
        if not day:
            checks.append("question list: %s has no day; left out" % code)
            continue
        scored[code] = {"day": day, "challenge": "challenge" in kind, "q": str(info.get("q", ""))}
    if not scored:
        raise InputError("The question list has no scored NOTES: questions. Until a cycle has its "
                         "scored-question list, its Lesson Host grades are held.")
    return scored, checks


def read_conceptual(path):
    """Conceptual response codes: a JSON object keyed by code (the shape of
    kvond/lesson-host release/c09-conceptual-feedback/rubric.json) or a JSON list."""
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if isinstance(data, dict):
        codes = list(data.keys())
    elif isinstance(data, list) and all(isinstance(x, str) for x in data):
        codes = list(data)
    else:
        raise InputError("The conceptual list must be a JSON object keyed by response code or a list of codes.")
    return set(c.strip() for c in codes if c.strip())


def read_inline(path):
    """Inline revision counts from an authorized reader: three columns, counts only."""
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        header = [h.strip() for h in (reader.fieldnames or []) if h is not None]
        if sorted(header) != sorted(INLINE_COLUMNS):
            raise InputError("The inline revision file must have exactly these columns: %s. It never "
                             "carries revision text, follow-up text or Protected JSON, and it never "
                             "carries paper revisions." % ", ".join(INLINE_COLUMNS))
        counts = {}
        for raw in reader:
            row = {k.strip(): (v or "").strip() for k, v in raw.items() if k is not None}
            if isinstance(raw.get(None), list) and any(x.strip() for x in raw[None]):
                raise InputError("The inline revision file has a row with extra cells.")
            sid, code, value = row["Unique User ID"], row["Response code"], row["Inline revisions"]
            if not sid or not code:
                raise InputError("The inline revision file has a row with no Unique User ID or Response code.")
            if not re.fullmatch(r"[0-9]+", value):
                raise InputError("Inline revisions must be a whole number, got %r" % value)
            if (sid, code) in counts:
                raise InputError("The inline revision file lists %s %s twice." % (sid, code))
            counts[(sid, code)] = int(value)
    return counts


# ---------- the two tables ----------

def compute(answers, scored, unit, taught_days, points, conceptual=None, inline=None,
            revision_points=None, revision_column=None, school_year=None, section=None,
            cutoff=None, decimals=2, question_checks=(), cycle_points=None, cycle_column=None,
            cycle_of="questions"):
    """Return {'first': [...], 'revision': [...], 'summary': {...}, 'checks': [...]}.

    `points` maps each taught day to its Schoology points possible (required).
    `revision_points` and `revision_column` are both None (every day held), or
    both a {day: value} mapping naming the same taught days. Days they do not
    name stay held. `cycle_points` and `cycle_column` (both or neither, and
    never with the per-day pair) score one `_S` column for the whole cycle
    (Katherine, December 10, 2026); the per-day rows then carry counts only.
    """
    checks = list(question_checks)
    taught = list(dict.fromkeys(d.strip() for d in taught_days if d and d.strip()))
    if not taught:
        raise InputError("Name at least one taught day (from the Agenda). Untaught days count for nothing.")
    listed_days = {q["day"] for q in scored.values()}
    for day in taught:
        if day not in listed_days:
            raise InputError("Taught day %r has no scored NOTES: questions on the question list." % day)
    if not isinstance(points, dict):
        raise InputError("Points possible are required for every taught day, from the Schoology assignment.")
    extra = [d for d in points if d not in taught]
    if extra:
        raise InputError("Points were given for day(s) not taught: %s" % ", ".join(extra))
    day_points = {}
    for day in taught:
        if day not in points:
            raise InputError("No points possible for %s. Read them from the Schoology assignment; "
                             "there is no default." % day)
        day_points[day] = _positive(points[day], "Points possible for %s" % day)

    # Revision points: both or neither.
    if (revision_points is None) != (revision_column is None):
        raise InputError("Give both --revision-points and --revision-column, or neither. "
                         "Without both, every typed-revision day stays held.")
    rev_points, rev_column = {}, {}
    if revision_points is not None:
        if not isinstance(revision_points, dict) or not isinstance(revision_column, dict):
            raise InputError("Typed revisions score one column per lesson day (Katherine, December 3, "
                             "2026). Give DAY=VALUE for each day to score.")
        if sorted(revision_points) != sorted(revision_column):
            raise InputError("Revision points and revision columns must name the same days.")
        untaught = [d for d in revision_points if d not in taught]
        if untaught:
            raise InputError("Revision points were given for day(s) not taught: %s" % ", ".join(untaught))
        for day in revision_points:
            rev_points[day] = _positive(revision_points[day], "Revision points for %s" % day)
            rev_column[day] = str(revision_column[day]).strip()
            if not rev_column[day]:
                raise InputError("The typed-revision column for %s is blank." % day)

    # The cycle `_S` score: both or neither, and never with the per-day pair.
    if (cycle_points is None) != (cycle_column is None):
        raise InputError("Give both --cycle-revision-points and --cycle-revision-column, or neither.")
    cyc_points = cyc_column = None
    if cycle_points is not None:
        if revision_points is not None:
            raise InputError("Score typed revisions either per lesson day or once for the cycle's _S "
                             "assignment, never both. Since December 10, 2026 Biology uses the cycle's _S.")
        cyc_points = _positive(cycle_points, "Cycle revision points")
        cyc_column = str(cycle_column).strip()
        if not cyc_column:
            raise InputError("The cycle's _S revision column is blank.")
    if cycle_of not in ("questions", "answered"):
        raise InputError("--cycle-revision-of is 'questions' or 'answered'.")

    # Rows for this unit and school year.
    unit_rows = [r for r in answers if r["Unit"].strip() == unit]
    if not unit_rows:
        raise InputError("The answers export has no rows for unit %r." % unit)
    years = sorted({r["School year"].strip() for r in unit_rows if r["School year"].strip()}, key=_natural)
    year = school_year or (years[-1] if years else "")
    rows = [r for r in unit_rows if r["School year"].strip() == year]
    if not rows:
        raise InputError("No rows for unit %r in school year %r." % (unit, year))
    if section:
        rows = [r for r in rows if r["Section"].strip() == section]
    if cutoff is not None:
        kept = []
        for r in rows:
            when = _when(r["Saved at"])
            if when is None:
                checks.append("row %d: Saved at is not a time; left out because a cutoff was given" % (r["_order"] + 2))
            elif when <= cutoff:
                kept.append(r)
        rows = kept

    students, newest = {}, {}
    first_answered = set()          # (sid, code)
    page_revised = set()            # (sid, code)
    unknown_versions = 0
    not_answers = 0
    first_not_answer = set()
    for r in rows:
        sid, code = r["Unique User ID"].strip(), r["Response code"].strip()
        if not sid or not code:
            continue
        when = _when(r["Saved at"]) or datetime.min.replace(tzinfo=timezone.utc)
        if sid not in newest or (when, r["_order"]) >= newest[sid]:
            newest[sid] = (when, r["_order"])
            students[sid] = r["Section"].strip()
        version = " ".join(r["Version"].strip().lower().split())
        has_text = bool(r["Answer text"].strip())
        if has_text and code in scored and not_an_answer(r["Answer text"], scored[code].get("q", "")):
            has_text = False
            not_answers += 1
            if FIRST_RE.match(version):
                first_not_answer.add((sid, code))
            checks.append("row %d: answer is \"idk\" or the question pasted back; counted as not answered" %
                          (r["_order"] + 2))
        if code in scored and r["Day"].strip() and r["Day"].strip() != scored[code]["day"]:
            checks.append("row %d: Day %r differs from the question list (%s); the list's day is used" %
                          (r["_order"] + 2, r["Day"].strip(), scored[code]["day"]))
        if FIRST_RE.match(version):
            if has_text and code in scored:
                first_answered.add((sid, code))
        elif REVISION_RE.match(version):
            if has_text and code in scored:
                page_revised.add((sid, code))
        else:
            # Not a student answer version the Lesson Host writes: never counted,
            # whatever it holds (a follow-up, feedback, a paper revision note).
            unknown_versions += 1
            checks.append("row %d: Version %r is not a Lesson Host answer version; not counted" %
                          (r["_order"] + 2, r["Version"].strip()))

    # A real answer typed after an "idk" or pasted question (the note asks for
    # one) is that question's first answer, not a revision: a later answer
    # replaces a 0 (lesson-host-to-schoology.md; Katherine, 2026-12-17).
    late = {p for p in page_revised if p in first_not_answer and p not in first_answered}
    for pair in sorted(late):
        first_answered.add(pair)
        page_revised.discard(pair)
        checks.append("a real answer saved after \"idk\" or a pasted question; counted as the first answer")

    # Revision scope: scored NOTES: questions that are conceptual.
    if conceptual is not None:
        scope = {c for c in scored if c in conceptual}
        scope_note = "conceptual list supplied"
    else:
        scope = set(scored)
        scope_note = "no conceptual list supplied; all scored NOTES: questions"

    inline_revised, inline_ignored = set(), 0
    for (sid, code), count in (inline or {}).items():
        if count <= 0:
            continue
        if code not in scope:
            inline_ignored += 1
            continue
        if sid not in students:
            checks.append("inline revisions for a student with no rows in this export; not counted")
            continue
        inline_revised.add((sid, code))

    for (sid, code) in sorted((page_revised | inline_revised) - first_answered):
        if scored[code]["day"] in taught:
            checks.append("a revision with no saved first answer for its question; not counted")

    first_table, revision_table, cycle_table, cycle_totals = [], [], [], {}
    for sid in sorted(students, key=lambda s: (_natural(students[s]), _natural(s))):
        sec = students[sid]
        for day in taught:
            codes = [c for c, q in scored.items() if q["day"] == day]
            core = [c for c in codes if not scored[c]["challenge"]]
            challenge = [c for c in codes if scored[c]["challenge"]]
            answered_core = [c for c in core if (sid, c) in first_answered]
            answered_challenge = [c for c in challenge if (sid, c) in first_answered]
            answered = len(answered_core) + len(answered_challenge)
            total = len(core) + len(answered_challenge)
            if answered == 0:
                score, status = fmt(0, decimals), NOT_STARTED
            else:
                score, status = fmt(day_points[day] * answered / total, decimals), "scored"
            first_table.append({"Unique User ID": sid, "Section": sec, "Unit": unit, "Day": day,
                                "Answered": answered, "Scored questions": total,
                                "Points possible": fmt(day_points[day], decimals),
                                "Day score": score, "Status": status})

            # Typed revisions on this day's conceptual questions.
            rev_core = [c for c in core if c in scope]
            rev_challenge_answered = [c for c in answered_challenge if c in scope]
            rev_questions = len(rev_core) + len(rev_challenge_answered)
            rev_answered = [c for c in codes if c in scope and (sid, c) in first_answered]
            on_page = {c for c in rev_answered if (sid, c) in page_revised}
            inline_codes = {c for c in rev_answered if (sid, c) in inline_revised}
            revised = on_page | inline_codes
            row = {"Unique User ID": sid, "Section": sec, "Unit": unit, "Day": day,
                   "Conceptual questions": rev_questions, "Conceptual answered": len(rev_answered),
                   "Revised on page": len(on_page), "Revised inline": len(inline_codes),
                   "Revised": len(revised)}
            if day in rev_points:
                row.update(_revision_score(len(revised), rev_questions, rev_points[day],
                                           rev_column[day], decimals))
            else:
                row.update({"Revision column": "", "Revision points possible": "",
                            "Revision score": "", "Status": HELD_CYCLE if cyc_points else HELD_REVISION})
            revision_table.append(row)
            totals = cycle_totals.setdefault(sid, [0, 0, 0, 0, 0])
            for i, n in enumerate((rev_questions, len(rev_answered), len(on_page),
                                   len(inline_codes), len(revised))):
                totals[i] += n
        if cyc_points is not None:
            q, a, page, inl, rev = cycle_totals[sid]
            row = {"Unique User ID": sid, "Section": sec, "Unit": unit,
                   "Taught days": len(taught), "Questions in scope": q, "Answered in scope": a,
                   "Revised on page": page, "Revised inline": inl, "Revised": rev}
            # From Cycle 10 (70/30 split, Katherine, 2026-12-21): the revision part is out of the answers
            # that got a follow-up to revise, which is every answered question in scope on a taught day.
            row["Revision out of"] = a if cycle_of == "answered" else q
            row.update(_revision_score(rev, row["Revision out of"], cyc_points, cyc_column, decimals))
            cycle_table.append(row)

    summary = {
        "unit": unit, "school_year": year, "section": section or "all",
        "taught_days": taught, "students": len(students),
        "first_answer_scores": sum(1 for r in first_table if r["Status"] == "scored"),
        "first_answer_zero_not_started": sum(1 for r in first_table if r["Status"] == NOT_STARTED),
        "revision_days_scored": [d for d in taught if d in rev_points],
        "revision_days_held": [d for d in taught if d not in rev_points],
        "cycle_s_scores": sum(1 for r in cycle_table if r["Status"] == "scored"),
        "revision_scope": scope_note,
        "cycle_revision_out_of": cycle_of if cyc_points is not None else "",
        "page_revisions_counted": len({p for p in page_revised if p in first_answered and p[1] in scope}),
        "inline_revisions_counted": len(inline_revised & first_answered),
        "inline_rows_outside_scope": inline_ignored,
        "rows_with_unknown_version": unknown_versions,
        "rows_not_an_answer": not_answers,
        "checks": len(checks),
    }
    return {"first": first_table, "revision": revision_table, "cycle": cycle_table,
            "summary": summary, "checks": checks}


def _revision_score(revised, questions, points, column, decimals):
    if revised == 0 or questions == 0:
        return {"Revision column": column, "Revision points possible": fmt(points, decimals),
                "Revision score": "", "Status": "blank: no typed revision yet"}
    return {"Revision column": column, "Revision points possible": fmt(points, decimals),
            "Revision score": fmt(points * revised / questions, decimals), "Status": "scored"}


# ---------- writing ----------

def inside_git(path):
    here = Path(path).resolve()
    for folder in [here] + list(here.parents):
        if (folder / ".git").exists():
            return True
    return False


def write_tables(result, out_dir):
    if inside_git(out_dir):
        raise InputError("Refusing to write student scores inside a git working tree (%s). Use approved "
                         "private school storage." % out_dir)
    os.makedirs(out_dir, exist_ok=True)
    tables = [("first-answer-day-scores.csv", FIRST_HEADER, result["first"]),
              ("typed-revision-completion.csv", REVISION_HEADER, result["revision"])]
    if result.get("cycle"):
        tables.append(("cycle-s-revision-completion.csv", CYCLE_HEADER, result["cycle"]))
    for name, header, rows in tables:
        with open(os.path.join(out_dir, name), "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=header)
            writer.writeheader()
            writer.writerows(rows)


def _parse_cutoff(text):
    if text is None:
        return None
    moment = _when(text)
    if moment is None:
        raise InputError("--cutoff must be an ISO time such as 2026-12-03T14:15:00-05:00")
    return moment


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--answers", required=True, help="CSV export of `Biology answers`, tab `answers`")
    p.add_argument("--questions", required=True, help="the lesson's question list, questions/<unit>.json")
    p.add_argument("--unit", required=True, help="the Unit value, for example c09")
    p.add_argument("--taught-day", action="append", required=True,
                   help="a day already taught, from the Agenda; repeat for each")
    p.add_argument("--points", action="append", required=True,
                   help='"DAY=POINTS" from that day\'s Schoology assignment; repeat for each taught day')
    p.add_argument("--conceptual", help="JSON object keyed by conceptual response code, or a JSON list")
    p.add_argument("--inline-revisions", help="CSV with exactly: Unique User ID, Response code, Inline revisions")
    p.add_argument("--revision-points", action="append",
                   help='"DAY=POINTS" from that day\'s typed-revision Schoology assignment; repeat per day to score')
    p.add_argument("--revision-column", action="append",
                   help='"DAY=COLUMN", the exact typed-revision Schoology column for that day; repeat per day')
    p.add_argument("--cycle-revision-points",
                   help="points possible read from the cycle's _S revision assignment (since 2026-12-10)")
    p.add_argument("--cycle-revision-of", choices=("questions", "answered"), default="questions",
                   help="cycle revision score out of every question in scope (Cycle 09 _S) or only the ones "
                        "the student answered, which got a follow-up (Cycle 10 on, 70/30 split)")
    p.add_argument("--cycle-revision-column",
                   help="the exact Schoology title of the cycle's _S revision assignment")
    p.add_argument("--school-year", help="default: the newest school year in the export for this unit")
    p.add_argument("--section", help="one Section value; default: every section")
    p.add_argument("--cutoff", help="count only rows saved at or before this ISO time")
    p.add_argument("--decimals", type=int, default=2, help="decimal places in scores (default 2)")
    p.add_argument("--out-dir", required=True, help="approved private school storage; never a git folder")
    args = p.parse_args(argv)
    try:
        scored, qchecks = read_questions(args.questions)
        rp = _revision_arg(args.revision_points, "--revision-points")
        rc = _revision_arg(args.revision_column, "--revision-column")
        result = compute(
            read_answers(args.answers), scored, args.unit, args.taught_day,
            _pairs(args.points, "--points"),
            conceptual=read_conceptual(args.conceptual) if args.conceptual else None,
            inline=read_inline(args.inline_revisions) if args.inline_revisions else None,
            revision_points=rp, revision_column=rc, school_year=args.school_year,
            section=args.section, cutoff=_parse_cutoff(args.cutoff), decimals=args.decimals,
            question_checks=qchecks, cycle_points=args.cycle_revision_points,
            cycle_column=args.cycle_revision_column, cycle_of=args.cycle_revision_of)
        write_tables(result, args.out_dir)
    except (InputError, OSError, json.JSONDecodeError) as err:
        print("HELD: %s" % err, file=sys.stderr)
        return 2
    # Counts only on screen: no student IDs or scores.
    print(json.dumps(result["summary"], indent=2))
    return 0


def _revision_arg(values, name):
    if not values:
        return None
    if all("=" in v for v in values):
        return _pairs(values, name)
    raise InputError("%s takes DAY=VALUE for each lesson day to score: typed revisions score one column "
                     "per lesson day (Katherine, December 3, 2026)." % name)


if __name__ == "__main__":
    sys.exit(main())
