# First answers and later revision observations

`answer_history.py` is a pure, append-only planner for the existing Grading Checklist's **Slides answer history** tab. It never contacts a service, grades an answer, inserts a slide or answer box, overwrites a baseline, or infers conceptual growth. Real inputs, history readbacks and plans stay private and outside Git.

## Worker order and release gate

Before the first grading of a verified `_F` turn-in, read the exact native answer fields with the actual assigned template and reviewed bindings. Read the student's source revision before and after extraction; hold a drifting, unavailable or ambiguous answer. Preserve the complete raw field text, including whitespace and newlines. Do not use `answers.py`'s shortened display output or the cleaned text of a response inspector as a raw snapshot. A field genuinely read as blank is different from an unreadable/missing field.

Prepare a `first` plan during that first grading event, append its literal string cells to the existing tab, and read back the event key, baseline hash and exact row hash. Only then may revision feedback encourage editing that answer. A failed or unverified capture holds revision feedback/comparison for that answer; other verified answers proceed. An answer already graded without a verified saved baseline cannot be reconstructed later from today's editable copy. Hold it and report the gap; do not label late capture as an earlier answer.

On a later verified `_S`, read the existing history freshly and prepare a `comparison` observation against the saved first row. Read the student's current answer on its original slide, or its already-existing DRAFT partner if the assigned binding verifies that partner. No new boxes or slides are needed. The same Drive file ID is valid; a changed native revision can contain the revision. A genuinely later verified `_S` can also be unchanged. A second reading/grading of `_F` is not `_S`.

The original snapshot stays immutable. Comparison rows include both exact texts and one mechanical label: `text changed`, `unchanged`, or `filled blank`, always requiring conceptual review. Filling a blank is completion, not established conceptual growth. A reviewer must evaluate the science and hold an uncertain comparison; these labels never change grades or establish growth. The planner does not implement that judgment step.

Before applying a plan, re-read the intended tab and reconcile its event/baseline keys with the plan's history input. If history changed, replan; concurrent appends are not a transaction. Append only absent events and read back every exact planned row. After an uncertain write, reconcile the readback before any retry. A replay of the same event is skipped; a conflicting first baseline is held rather than replaced. Different text attributed to the same native file, revision, slide and response selectors is held against both saved and pending rows, even if a different submission ID or read time is supplied. Existing contradictory history must be reconciled before planning. Fresh before/after revision evidence and verified timing are required attestations, not proof inferred by this planner from a filename, box label or changed modification time.

## Fixed tab contract

The tab has these exact 26 columns in this order:

```text
Event key | Entry type | Baseline key | Baseline hash | Student key | Course | Section | Assignment pair | Question code | Slide | Prompt | First answer | Revised answer | What changed | Source file | Source revision | Source read at | Template binding | Native selectors | Answer hash | First graded at | Compared at | Evidence status | Review status | Source evidence | Feedback
```

**Prompt and Feedback are always filled** (Katherine, 2026-12-17: "yes I'd rather you put in both places"). Prompt is the question text as it reads on the slide, never left blank or replaced by a note that it wasn't copied. Feedback is the Slides comment text exactly as posted for that question, the same text Submission audit keeps in its Comment text; pass it as the item's optional `feedback` string, or write it into that row's Feedback cell right after the comment posts and read that cell back (the plan's `readback_row_sha256` covers the row as appended, before Feedback was added). Feedback is left out of the baseline hash and the comparison key, so adding it never changes a saved baseline. A row with no comment (a verified blank, for example) leaves Feedback empty.

The baseline key hashes student key, course, section, the verified first/revision assignment pair's key and IDs, and the full canonical question code. Source revision is evidence, not part of that identity. `NOTES:FW14:CA2-Q` and `NOTES:FW15:CA2-Q` stay distinct; so do different response categories. A DRAFT field maps to a NOTES identity only through its explicit verified same-cycle/same-ID partner binding. Native slide and object/table selectors and assigned-template ID/revision/checksum remain in the row. All supplied binding, selector, source and timing metadata is retained in JSON cells.

`cells` in the plan use `userEnteredValue.stringValue`, including answers beginning with `=`, `+`, `-` or `@`. Apply literal strings (`RAW` if using the Sheets values API), never `USER_ENTERED` or formula values. Nothing is truncated. Any cell above the conservative 50,000 UTF-16-unit limit holds that answer; preserve the full private input and resolve storage separately.

History input is an actual verified tab readback, not a guessed empty history:

```json
{"tab":"Slides answer history","readback_verified":true,"headers":["the exact 26 headers above"],"rows":[]}
```

Rows with Entry type `comment reply` (2026-12-16) are a student's reply to a revision comment, appended by the run itself with Event key `reply:<file id>:<comment id>:<reply id>`, the question's Student key, Course, Section, Baseline key, Question code and Source file, and the reply in Revised answer. The planner checks they are well formed and unique, then leaves them out of baselines and comparisons.

Use the module's `HEADERS` list for the actual header array. Rows contain raw string values in that order; trailing empty cells may be omitted. Existing baseline/event hashes are validated. No history row is rewritten.

## Input schema

The private input is `{"schema_version":1,"items":[...]}`. Each item has this structure; identifiers and text here are fictional:

```json
{
  "mode":"first",
  "student_key":"fictional-student-001",
  "course":"Forensics", "section":"fictional-section",
  "assignment_pair":{"verified":true,"key":"fictional-pair","first_assignment_id":"fictional-F","revision_assignment_id":"fictional-S"},
  "question_code":"NOTES:FW14:CA2-Q", "response_code":"NOTES:FW14:CA2-Q",
  "slide_number":32, "prompt":"Explain which evidence supports the conclusion.",
  "raw_text":"The first exact answer.\n", "evidence_status":"available",
  "binding":{"verified":true,"canonical_code":"NOTES:FW14:CA2-Q","response_code":"NOTES:FW14:CA2-Q","template_file_id":"fictional-template","template_revision":"assigned-r1","template_sha256":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","template_slide_id":"assigned-slide-32"},
  "native_selectors":{"slide_id":"copy-slide-32","response_regions":[{"object_id":"copy-answer"}],"prompt_regions":[{"object_id":"copy-prompt"}]},
  "source":{"verified":true,"file_id":"fictional-copy","revision_before":"copy-r1","revision_after":"copy-r1","read_before":"2026-12-15T10:01:00Z","read_after":"2026-12-15T10:02:00Z","turn_in":{"verified":true,"kind":"_F","assignment_id":"fictional-F","submission_id":"fictional-submit-F","submitted_at":"2026-12-15T10:00:00Z","source_revision":"copy-r1"}},
  "timing":{"verified":true,"stage":"first_grading","prior_grading_exists":false,"feedback_or_revision_started":false,"grading_event_id":"fictional-grade-1","first_graded_at":"2026-12-15T10:03:00Z"}
}
```

`source.turn_in.source_revision` binds the version actually read to the verified turn-in; it is not invented from the `_F` filename. All timestamps need an explicit time zone. `read_before <= read_after <= first_graded_at`; turn-in precedes the source read. Timing verification must establish that this is the first grading, before feedback or revision editing starts. Missing proof means hold.

For a later item, use `mode: "comparison"`, a verified `_S` turn-in assigned to `revision_assignment_id`, and `timing: {"verified":true,"stage":"revision_review","compared_at":"..."}`. Its submission must follow the saved first grading, and comparison must follow its stable source read. Same file ID is allowed. Same native file, revision and field with different raw text is inconsistent and held. Supply `raw_text` from the later native field. If an existing DRAFT partner is used, set `response_code` to its full DRAFT code and `binding.paired_with` to the full canonical NOTES code; preserve the assigned template identity. Missing baselines are held, never backfilled. Baselines merely pending in the same plan cannot support a comparison until their sheet readback is verified.

## CLI and checks

```sh
python3 skills/student-feedback/scripts/answer_history.py \
  --input /PRIVATE/input.json --history /PRIVATE/history-readback.json \
  --out /PRIVATE/new-plan.json
```

Input, history and output paths must be outside every Git checkout, including symlink routes into one. The output must be new; existing files are never overwritten. It is created with mode `0600`. Stdout prints counts only. Exit 0 means all items planned or skipped, 1 means some items held (other verified appends remain usable), and 2 means invalid input/history/path or an output error. Private plans include row values, safe string cells, event keys and exact readback row hashes. Neither a plan nor an API success alone proves that a baseline has been saved: the worker must perform the sheet append/readback gate above.

Run fictional-only tests with `python3 -m pytest tests/test_answer_history.py`. This adds no extraction or completion semantics to existing answer tools.
