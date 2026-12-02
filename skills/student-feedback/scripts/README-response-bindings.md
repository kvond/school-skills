# Optional response-binding inspection

This is an extraction/comparison aid. It does not establish identity, assignment,
submission, teacher readiness, completion, independence, copied-text status,
writing quality or a grade. Prompt 1 and the teacher's current course rules keep
those decisions. `status: extracted` means only that a source-bound native field
was read; blank and unchanged fields produce empty `text`.

Use the **actual assigned template version** as the source. Today's different
teacher deck is not an acceptable substitute. Inputs must be full native Slides
resources: bare `{slides:[...]}`, the older `{content:{slides:[...]}}`, or the
current connector envelope containing `structuredContent.slides`. PDF/OCR,
PPTX conversion, native typing, access and cross-export checks are separate.

```sh
python3 skills/student-feedback/scripts/bound_answers.py copy.json --source assigned.json --json
python3 skills/student-feedback/scripts/bound_answers.py copy.json --source assigned.json --manifest bindings.json
python3 skills/student-feedback/scripts/bound_unique.py FictionalA=a.json FictionalB=b.json --source assigned.json --manifest bindings.json --json
python3 skills/student-feedback/scripts/bound_answers.py copy.json all
```

These are new, opt-in commands. Existing `answers.py` and `unique.py` are unchanged;
their output and callers keep their existing behavior. `all` is explicitly
full-slide inspection and intentionally prints non-answer text. The bound helpers
name full `CATEGORY:CYCLE:ID`, region selectors and review status. Their output is
not a replacement for the older candidate-text output. JSON is versioned
`schema_version: 1`, not a completion API. Exit codes are 0 for an
inspection without extraction errors/review bindings, 1 for unresolved/error or
review extraction, and 2 for invalid input/manifest. A no-source geometry result
always requires review and exits 1.

## Binding rules

The full marker identity includes category, cycle and question ID. Genuine
NOTES/DRAFT partners retain separate entries; repeated IDs in different cycles
cannot overwrite each other. A marker must be unique and remain at its source
object and slide. Missing student codes/inventory are diagnostics, not invented
denominators or an additional student readiness gate.

The recognized categories are NOTES, DRAFT, OPTIONAL, BANK and CHALLENGE.
CHALLENGE remains a distinct optional-work identity; it is never relabeled NOTES
or placed in a completion denominator by these read-only inspection tools.

Without an explicit manifest, source geometry accepts only:

- A marker in a recognized blank/known-placeholder writing surface (legacy
  inside-label format), using the actual assigned source to remove its placeholder.
- A marker label outside and above a unique recognized writing surface on the
  same slide, with at least 80% horizontal overlap of the smaller width and a
  vertical gap from -2 to 64pt. Parent group transforms and PT/EMU units are composed.

The recognized fill tokens are F2F6F9, F0F0F0, F2F2F2, EFEFEF, FFFF00 and FFF2CC.
Automatic candidates must be at least 40pt wide and 24pt high and axis aligned.
Explicitly non-rendered or inherited fills are not automatic writing surfaces.
Known page bounds must contain the full label and field; off-slide/clipped fields
and unknown page size require reviewed selectors. Occlusion by overlapping objects
is not inferred, so covered/overlapping layouts need visual source review.
These explicit limits produce review holds; they are not universal design rules.
No closest-field or whole-slide-text fallback exists. Side labels, multiple
candidate fields, multipart responses, tables, rotated labels and other layouts
need reviewed object bindings rather than a relaxed heuristic.

An explicit manifest requires the actual source and uses exact source selectors:

```json
{
  "schema_version": 1,
  "source_presentation_id": "FICTIONAL_TEMPLATE",
  "source_revision": "assigned-revision",
  "bindings": [{
    "marker": "[[NOTES:CQA:EXPLAIN]]",
    "slide_id": "fictional-slide",
    "marker_region": {"object_id": "fictional-label"},
    "response_regions": [{"object_id": "fictional-answer"}],
    "prompt_regions": [{"object_id": "fictional-question"}]
  }]
}
```

If supplied, source presentation ID, revision and `source_sha256` must match the
actual source. Every found marker must have a manifest entry. A multipart item
lists its response regions in order and remains one marker. Table cells require
explicit `object_id`, `row` and `column`; cell bounds are not inferred, and the
report labels their known geometry as table-container only. One response region
cannot belong to two codes. The manifest is a reviewed source declaration, not
proof that an arbitrary blank shape is pedagogically a response field.

## Output and limits

JSON reports retain full marker/category/cycle/ID, slide and object selectors,
exact field text, source field text, bounds, mapping method, source revision/hash,
review reasons, issues and source changes. `raw_text` remains available for
inspection; only the bound regions feed `text`. A changed nonempty source field
is review material because the helper cannot infer which substring is new work.
`found_markers` retains all parseable identities, including unbound/ambiguous
items. Do not substitute the shorter valid-binding count for a required coded
item count. Shared-field conflicts suppress attributed bindings for every owner;
the diagnostics retain the exact conflicting selectors for source review.

The source guard compares static text and styles, geometry, slides/order, images
and other source properties, excluding allowed response text, missing code-only
labels/inventory and ephemeral image download URLs. Unexpected supplied-content
changes produce an explicit source-change review; title/instruction/background/
hidden-strip text is never harvested as a neighboring answer.

Freeform annotations, overlays, unrecognized fields, merged-cell interpretation,
missing/recreated IDs, changed assigned versions and intentional source edits need
separate interpretation. This tool does not infer original timing from labels or
decide whether an attempt addresses the question. `bound_unique.py` retains all extracted
responses in JSON and separately lists lines not common to every supplied copy.
Shared wording is not a copied-text verdict and unique wording is not completion.

Before adoption, review this output change, native field manifests and fictional
positive/negative typing/readback in private QA copies. Keep the deployed workflow
and extraction acceptance unchanged until that review/evidence exists.
