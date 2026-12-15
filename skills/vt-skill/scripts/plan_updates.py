#!/usr/bin/env python3
"""Select a deck's unchecked requirements; never write a completion receipt."""
import argparse
import datetime as dt
import json
import re
from pathlib import Path


# Section 21 is repeated on every review, even for an unchanged deck.
RECURRING_ROWS = {31}


def course_name(value):
    aliases = {"biology": "Biology", "bio": "Biology", "forensics": "Forensics",
               "a&p": "A&P", "anatomy": "A&P", "anatomy and physiology": "A&P"}
    try:
        return aliases[value.strip().lower()]
    except (KeyError, AttributeError):
        raise ValueError("Course must be Biology, Forensics or A&P")


def read_index(path):
    rows = []
    for line in Path(path).read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or not cells[0].isdigit():
            continue
        if len(cells) != 6:
            raise ValueError("Expected six columns in update row " + cells[0])
        rows.append(dict(row=int(cells[0]), added=cells[1], courses=cells[2],
                         check=cells[3], read=cells[4], executor=cells[5]))
    if not rows or [r["row"] for r in rows] != list(range(1, len(rows) + 1)):
        raise ValueError("Update rows must be unique and consecutive; never renumber receipts")
    return rows


def applies(row, course):
    return "All" in row["courses"] or course in row["courses"]


def plan(rows, deck_id, course, current_revision, receipt=None):
    course = course_name(course)
    applicable = [r for r in rows if applies(r, course)]
    result = dict(deck_id=deck_id, course=course, current_revision=current_revision,
                  job="full_check", reason="No verified baseline receipt", pending=applicable,
                  baseline_required=True, may_mark_complete=False)
    if receipt is None:
        return result
    if receipt.get("schema_version") != 1:
        raise ValueError("Unsupported receipt schema")
    if receipt.get("deck_id") != deck_id or course_name(receipt.get("course")) != course:
        raise ValueError("Receipt belongs to another deck or course")
    through = receipt.get("through_row")
    if type(through) is not int or not 0 <= through <= len(rows):
        raise ValueError("Receipt through_row is outside this index")
    try:
        checked_at = dt.datetime.fromisoformat(receipt["checked_at"].replace("Z", "+00:00"))
        if checked_at.utcoffset() is None:
            raise ValueError("Timezone missing")
    except (KeyError, ValueError, AttributeError):
        raise ValueError("Receipt checked_at must be an ISO timestamp")
    checked = receipt.get("rows", {})
    if not isinstance(checked, dict):
        raise ValueError("Receipt rows must be an object")
    open_rows = []
    for key, entry in checked.items():
        if not re.fullmatch(r"[1-9][0-9]*", key) or int(key) > through:
            raise ValueError("Receipt row exceeds its checked range")
        if not isinstance(entry, dict) or entry.get("status") not in {"verified", "open", "not_applicable"}:
            raise ValueError("Invalid row status")
        if not isinstance(entry.get("reason"), str) or not entry["reason"].strip():
            raise ValueError("Each row needs its check result or exclusion reason")
        if not isinstance(entry.get("deck_revision"), str) or not entry["deck_revision"]:
            raise ValueError("Each row needs the native revision actually checked")
        if entry["deck_revision"] != receipt.get("deck_revision"):
            reconciliation = entry.get("reconciliation_evidence")
            if (entry.get("reconciled_at_revision") != receipt.get("deck_revision") or
                    not isinstance(reconciliation, list) or not reconciliation or
                    not all(isinstance(x, str) and x.strip() for x in reconciliation)):
                raise ValueError("Older row evidence needs explicit reconciliation at the checkpoint revision")
        evidence = entry.get("evidence")
        if not isinstance(evidence, list) or not evidence or not all(isinstance(x, str) and x.strip() for x in evidence):
            raise ValueError("Each recorded row needs private slide/object evidence or an exclusion reason")
        if entry["status"] == "open":
            open_rows.append(int(key))
    declared_open = receipt.get("open_rows")
    if not isinstance(declared_open, list) or any(type(x) is not int for x in declared_open) or len(set(declared_open)) != len(declared_open) or sorted(declared_open) != sorted(open_rows):
        raise ValueError("open_rows must match the per-row open checks")
    if receipt.get("baseline_verified") is not True:
        return result
    baseline = receipt.get("baseline_evidence")
    if not isinstance(baseline, list) or not baseline or not all(isinstance(x, str) and x.strip() for x in baseline):
        raise ValueError("Verified baseline requires private evidence for the earlier requirements")
    missing = [n for n in range(1, through + 1) if str(n) not in checked]
    if missing:
        raise ValueError("Verified baseline receipt omits applicable rows: " + str(missing))
    if not current_revision or not receipt.get("deck_revision"):
        raise ValueError("Current and checked native revisions are required for catch-up")
    if receipt["deck_revision"] != current_revision:
        result.update(job="reconcile_revision", reason="Deck changed since verification; compare saved versions and invalidate affected checks", baseline_required=False)
        return result
    pending_ids = {r["row"] for r in applicable if r["row"] > through} | set(open_rows) | RECURRING_ROWS
    result.update(job="catch_up", reason="Verified baseline at this saved native revision",
                  baseline_required=False, checked_at=receipt["checked_at"],
                  through_row=through, pending=[r for r in applicable if r["row"] in pending_ids])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deck-id", required=True)
    parser.add_argument("--course", required=True)
    parser.add_argument("--current-revision", required=True)
    parser.add_argument("--receipt", type=Path, help="Private JSON file; never commit deck receipts")
    parser.add_argument("--index", type=Path, default=Path(__file__).resolve().parents[1] / "reference/whats-new.md")
    args = parser.parse_args()
    try:
        receipt = json.loads(args.receipt.read_text()) if args.receipt else None
        result = plan(read_index(args.index), args.deck_id, args.course, args.current_revision, receipt)
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
