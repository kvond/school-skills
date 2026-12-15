# Per-deck check receipts

Use with [vt-skill §3](../SKILL.md#3-catch-up-from-the-last-checked-line) and the
[append-only update index](whats-new.md). Keep this evidence in the lesson's existing
private guide/notes or private work record. Do not commit live deck IDs, private evidence
links, student work or personal data to the skill repository.

## What the checkpoint proves

The readable line identifies one exact native teacher deck, the highest row actually checked,
the saved revision, check date, evidence link and every Open row. The check date is the date of
verification, not the deck's Drive modified time or the date a rule was introduced. A copied
guide or title match cannot transfer completion to another file.

A catch-up requires a verified applicable baseline plus a receipt for every row through the
checkpoint. Each row is **Verified**, **Open**, or **Not applicable** with a reason and evidence.
Rows after the checkpoint, Open rows and established invalidated rows remain pending.
Attempted work, an unavailable check or a claimed save does not become Verified.

For a deck with no reliable receipt, perform one complete current baseline audit and the
dated rows. Retain legitimate evidence from earlier runs, but do not infer a passed baseline
from a recent date. A small reference repair may record its own evidence without claiming
the entire deck passed renewal.

## Minimal machine-readable form

Use lower-case status values in JSON: `verified`, `open`, `not_applicable`.
This is an incomplete starting record, not a completed audit:

```json
{
  "schema_version": 1,
  "deck_id": "EXAMPLE_NATIVE_DECK_ID",
  "course": "Biology",
  "lesson_title": "Example lesson",
  "checked_at": "2026-11-23T15:00:00-05:00",
  "deck_revision": "EXAMPLE_SAVED_REVISION",
  "through_row": 0,
  "baseline_verified": false,
  "baseline_evidence": [],
  "rows": {},
  "open_rows": []
}
```

- `deck_id`: exact native teacher master, distinct from originals, daily decks, QA copies and
  student submissions. Keep separate receipts for distinct files.
- `course`: `Biology`, `Forensics`, or `A&P`.
- `checked_at` and `deck_revision`: actual saved version checked. The timestamp includes its
  timezone. A later date does not establish that every prior rule passed.
- `through_row`: highest index row actually checked, not the newest date. Every row from 1
  through this number has an entry in `rows`; any unfinished entry remains in `open_rows`.
- `baseline_verified`: true only after a complete applicable current-baseline audit with
  private evidence, including the earlier requirements predating row 1.
- `baseline_evidence`: private evidence references for that baseline; required when
  `baseline_verified` is true. A boolean alone cannot bypass the earlier requirements.
- `rows`: object keyed by row number as a string. Each entry has `status`, a brief `reason`,
  `evidence` (exact slide/object IDs and private render/readback or access evidence), and the
  checked `deck_revision`. A verified no-op records what was inspected. An excluded course or
  inapplicable operation records why; omission is not Not applicable.
- `open_rows`: exactly the row numbers whose recorded status is `open`. Give the unresolved
  item, owner and next action in that row's reason/evidence; a partial pass never closes it.

Each row's `deck_revision` must match the checkpoint revision. To retain a check from an
older version after comparing the affected objects, keep its original `deck_revision` and
add `reconciled_at_revision` matching the checkpoint plus `reconciliation_evidence` listing
the private saved comparison. Changing only the top-level revision cannot refresh old checks.

An existing private record may have more detail; do not replace useful history just to match
this minimal form. The readable line and JSON must agree. Baseline evidence, native Enhance,
interactive operations, extraction and classroom release are distinct claims.

[Row 31](21-instructional-quality.md) is due again for each preflight even at the same revision. Its private evidence must cover all three results for this review. A justified absence of simulations applies only to that part. Record unresolved findings or unverified tests as `open` and keep them in `open_rows`.

## Changes after the receipt

The optional [planner](../scripts/plan_updates.py) reads this JSON and the dated index:

```sh
python3 skills/vt-skill/scripts/plan_updates.py --deck-id NATIVE_ID --course Biology --current-revision SAVED_REVISION --receipt /private/path/deck-receipt.json
```

Omit `--receipt` for a new audit. The helper selects requirements only and never writes a
receipt or marks a deck complete. It validates deck/course identity and row evidence. Revision
drift produces a reconciliation result because the helper cannot determine which native
objects changed; inspect that change before accepting prior evidence or choosing scoped
rechecks. A conservative pending list is not a mandate to rewrite every slide.

Before writing, compare the current revision and source with the checked version when
available. Preserve teacher additions. If relevant objects or sequence changed, record which
earlier rows lost their evidence and recheck those rows alongside new rows. An unrelated
teacher edit need not invalidate the whole curriculum; an unknown or unavailable old source
cannot establish that all old evidence remains valid. Reconcile only what the evidence
supports and keep uncertain checks Open.

Use revision guards for writes. Re-read and recompute a stale patch; reconcile an uncertain
save before retrying. Save the row evidence, then update only the matching deck's line in its
existing guide/notes. A checkpoint is an audit record, not authorization to publish, change
grades, migrate DRAFT fields or edit a protected/actively edited deck.
