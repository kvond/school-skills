---
name: vt-skill
description: Build, renew, complete, inspect and repaginate Biology, Forensics and Anatomy & Physiology teacher lesson decks. Use one course-aware workflow with dated updates and verified per-deck checkpoints, including partial completion, fusion design and coordinated batches.
---

# vt-skill — VT lesson decks

One skill for every job on a VT lesson deck. Katherine merged the deck skills into it on
2026-11-23 so an agent reads only what its job needs and skips what an older deck already has.
**Pick the job in §1 before reading anything else.**

Current skills live on GitHub main (Katherine's November 23 source-home decision). Read the
Working Agreements in the Project Manager skill (public repo `kvond/ai-operations` (checked 2026-12-10),
`skills/project-manager/`) and the [System Map](https://github.com/kvond/ai-operations/blob/main/SYSTEM_MAP.md) (`SYSTEM_MAP.md` in `kvond/ai-operations`) as applicable. Use this skill as the consolidated deck entry
point. Current explicit teacher instructions and their scope govern older procedural copies. The latest retained
snapshot of the earlier VT Decks Page is
[`reference/pages/2026-11-21/vt-decks.md`](https://github.com/kvond/ai-operations/blob/main/reference/pages/2026-11-21/vt-decks.md) (public `kvond/ai-operations` (checked 2026-12-10)). Its
**Always read**, **Degrees of freedom** and **Reasoning and instructional acceptance** sections
supply the shared safeguards below. Historical source-home statements do not require a new
Slack post or rewriting a retired Page. Record dated improvements in this skill and its
[What's new list](reference/whats-new.md), under the repository's review policy.

Katherine established this skill on 2026-08-06, on Cycle 2. Its dated revision history is in
[`reference/00-revision-history.md`](reference/00-revision-history.md); rules added since
2026-10-15 are rows in the [What's new list](reference/whats-new.md).

## 1. Pick the job

| The deck... | Job | Read, in this order | Where it runs |
|---|---|---|---|
| doesn't exist yet | **A. New deck** | §2; [`authoring.md`](reference/authoring.md); the standard (§5); the applicable current baseline and every What's new row; write the checkpoint (§3) | authorized agent |
| exists, with a verified checkpoint bound to this exact deck | **B. Catch up** | §2; §3: new, open and invalidated rows plus recurring row 31 | authorized agent; native Gemini follows its assigned school-browser owner |
| exists, with no verified baseline/checkpoint, or Katherine asks for a full audit | **C. Full check** | §2; §3; the applicable current baseline (§5), *Full checklist audit* in the [VT Decks snapshot](https://github.com/kvond/ai-operations/blob/main/reference/pages/2026-11-21/vt-decks.md#full-checklist-audit), and [`renewal.md`](reference/renewal.md) | same as B |
| was only partly updated: no Gemini enhancement, plain white writing boxes, missing or unpaired codes | **D. Complete** | §2; [`completion.md`](reference/completion.md) | native Gemini: Claude in Chrome in her UD Chrome on Windows, signed in to her Red Clay account, on her message; other bounded checks: authorized agent |
| was just taught, with slides added or moved, so slide numbers are off | **E. Repaginate** | §2; [`repaginate.md`](reference/repaginate.md) | authorized agent |
| needs a fusion slide or a teacher note slide diagnosed | **F. Fusion diagnosis** | [`fusion-retrofit.md`](reference/fusion-retrofit.md); §18 | diagnosis alone proposes; insert only within existing task authorization |
| is one of many decks in a sweep | **G. Batch** | [`renewal.md`](reference/renewal.md) *Batch*; then B or C for each deck | one writer per deck |
| needs a yes/no on "is this deck ready?" | **H. Ready check** | §2; [§11](reference/11-checks-before-delivery.md); §17.6; then B or C for the rows not yet checked | authorized agent |
| needs an explicit repair of a verified historical import | **I. Legacy import repair** | §2; [`post-import-history.md`](reference/post-import-history.md), only for the established import transaction | assigned import owner; otherwise report current state |

Restoring an A&P or Forensics original into its VT deck (§16.1) belongs to School ChatGPT
(`/restore-vt-slides`); every job reports a restore gap and does not restore. Building the class
lesson pages is `vt-lesson-site`; putting them live is `lesson-site-release`. Classroom release and any Schoology writes retain their existing owner and authorization;
consolidating deck skills creates neither a release nor a schedule. Getting each lesson into Schoology and
keeping it matched to the Agenda is `schoology-interface` (added 2026-11-23).

## 2. Shared steps for every job

These were repeated, in different words, in each of the merged skills. They are written once
here. The job files preserve detailed modes and historical provenance. Follow the latest dated
instruction within its actual course and task scope, not whichever older statement sounds
stricter. The incremental routing and checkpoint rules here supersede older instructions to
reread the whole standard on every bounded catch-up.

1. **Bind the lesson.** Find the lesson's teacher guide in its week or cycle folder (an older
   lesson without one: its `VT Questions Teaching Notes` doc). It names the exact native Google
   Slides file ID, course, cycle or week and lesson title (§17.13). A week is a scheduling
   container, not a lesson: two lessons in one week stay separate. Use `Agenda 26-27 CLEAN` only
   for a caller that still depends on it. If the supplied link and the guide disagree, stop and
   name both file IDs. New files for the lesson are saved in that week or cycle folder; QA and
   synthetic test copies go in `QA ONLY - never distribute` (§4c).
2. **One writer.** Check existing writer claims and saved receipts before writing, so finished
   work is not repeated and two agents never write one deck. An unresolved overlapping claim
   stays on hold.
3. **Katherine editing now.** If the deck's revision changed in the last few minutes, prepare
   and propose only. The protected Photosynthesis deck is read-only unless she gives permission
   for that deck.
4. **Native Google Slides.** Work in the native Google Slides file. No PowerPoint round trip and
   no re-upload: it drops codes and links and changes the file ID. Scripts that take a `.pptx`
   (`deck_lint.py`, `deck_link_check.py`, `validate.py`) run on an export of the native deck.
   [`deck_lint.py`](../../scripts/deck_lint.py) and [`deck_link_check.py`](../../scripts/deck_link_check.py)
   are in this repository's `scripts/` (moved from `kvond/optimized-system` 2026-12-03).
   The `.pptx`-only and build-from-the-reference-deck rules in §0 and §14 are history
   (Katherine, 2026-11-23).
5. **Revision guard.** Re-read the slide's revision immediately before each write. If it
   changed, drop that write, re-read and recompute.
6. **Preserve.** Every VT build, renewal or catch-up keeps every original slide of the
   teacher's deck, in its order and with its own text and pictures: fill in around it and
   delineate the critical aspects with added slides and labels. Never delete, merge or replace
   an original slide to make room for VT work; if an original seems wrong, propose the change
   instead (Katherine, 2026-12-02: "do not take out a single original slide. Fill in around
   it, delineate the critical aspects" ... "That's always going to be true for everyone
   moving forward."). Keep originals, media, student copies, codes unrelated to the change, response
   bindings and grades unchanged. Remove only fields or duplicates covered by the exact existing
   authorization; the paper default alone does not identify obsolete inherited DRAFT fields.
   Source retirement remains separately governed by §16.5 and §17.13 and is not implied by a
   deck catch-up. No step moves, renames or trashes a current lesson deck, and a name without
   `LIVE` does not make a deck old ([§4c item 7](reference/04-organization.md), Katherine,
   2026-11-30).
7. **Read back.** Save before/after slide and object evidence. Read back and render every changed slide. [`deck_lint.py`](../../scripts/deck_lint.py), fetched from this
   repository's `scripts/`, stays the last gate. Report exactly what was checked; a partial look
   is not a whole-deck pass. A Drive modified date or a successful API request never proves an
   update passed. Keep reviewed-deck, native Enhance, extraction and classroom-release evidence
   separate.
8. **Report.** Deck link; saved revision; what changed; each check as Verified, Open or Not
   applicable with its slide or object; remaining owner and next step. A ready deck is not a
   released lesson (§17.9).

9. **Review teaching quality every time.** For every lesson preflight, new build, renewal, catch-up or readiness check, follow the [§21 instructional quality review](reference/21-instructional-quality.md). Inspect visuals, operate each simulation against the student task and trace conceptual sequencing across the whole lesson. Include the [dialogue-before-explanation-and-writing standard](reference/21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01) in Conceptual sequencing. In job A, design to the entire current §21 review before building; apply all current preflight standards and relevant What's new rows, not just the new dialogue rule, and verify the completed deck before delivery. Record the three outcomes and any slide-specific fixes. A checkpoint never waives this review. A narrow repair alone leaves whole-lesson readiness unverified.

## 3. Catch up from the last-checked line

Katherine, 2026-11-23: "If it's an older deck that's already done, rather than have the agent
read the whole skill list and check for all of it, have it jump down to just the final things
that have been added and then check an older slide set for those things."

**The last-checked line.** The first lines of the lesson's teacher guide, above its title, hold
one line per exact native deck, linked to a private evidence record. Use the existing teacher
guide or VT Questions Teaching Notes; do not create a competing status spreadsheet:

```
Deck last checked: <deck title> [deck ID: <native-id>] — through row 24, on 2026-11-23. Open: none. Revision: <saved-revision>. Evidence: <private-receipt-link>.
```

If the lesson has no teacher guide, keep the line in its existing
`VT Questions Teaching Notes`. Retain the receipt when a verified guide is later added;
this status record does not replace, retire or rewrite the teaching notes.

**Catch up (job B).**

The optional [read-only planner](scripts/plan_updates.py) selects pending rows from a private
receipt. It cannot inspect a deck, verify a check, write a receipt or establish release.

1. Read the line and its [receipt](reference/check-receipts.md). Confirm the exact native deck ID,
   baseline evidence and saved revision. A title, copied guide, file modified time or unverified
   'done' claim is not a checkpoint. Open the [What's new list](reference/whats-new.md).
2. Always include recurring row 31, even at an unchanged revision. Check the rows numbered after the checkpoint, its open rows, and earlier checks whose
   evidence is invalidated by established subsequent edits. Compare current source changes
   with the receipt; recheck affected requirements without discarding unrelated verified work.
   A revision change alone calls for reconciliation, not an automatic full rebuild. Skip a row
   whose course column excludes this deck (record it Not applicable with a reason).
3. A row is a pointer, not the rule. Read its specific linked section before changing anything;
   a reference to one subsection is not an instruction to load the entire file. Apply current
   replacements, without first recreating a superseded opening or response arrangement.
4. Check each row on the saved deck, slide by slide, and record Verified, Open or Not applicable
   with exact slide/object evidence and the saved revision. No-op verification is valid; an
   unperformed render, interaction, binding or access check stays Open. Make the smallest change that closes each gap (§17.11).
5. After saved readback, update that deck's receipt and line: highest row actually checked,
   today's date, saved revision, evidence link and every row still open. A missing row or Open
   row never becomes Verified by advancing the number. Change no lesson content or unrelated
   teacher-guide material during this status update. An uncertain save must be reconciled
   before any retry.

**No verified baseline (job C).** Audit the applicable current baseline in §5 as well as every
row from row 1 under *Full checklist audit* in the VT Decks snapshot (linked in §1), then write the evidence and line. The
list begins with October additions and does not replace earlier core-question, response,
teacher-note, marker, image or delivery requirements. Do not infer a baseline from a date.
Katherine's November 10 rule asks for the complete current requirements in every
requested lesson audit; her November 23 decision narrows that only for a deck that already has a
verified baseline and checkpoint, because its receipt establishes which earlier checks passed. A full audit she asks
for is still a full audit.

**Adding a row.** Whenever a deck requirement is added or substantively updated in the current
GitHub skill, add a row at the bottom of the What's new list: the next number, the
known source date (or explicitly 'original date not recorded; indexed <date>'), a few words saying what to check, and a link to the rule. Never renumber,
reorder or re-date a row. A row that changes an earlier one says "replaces row N". Rules for
teacher guides, worksheets and Schoology belong in those skills, not in this list.

## 4. Course scope

Use one skill for all three courses. Biology's reference examples and specific opening do not
become defaults for Forensics or Anatomy. The course blocks, §§16–20 and each dated row state
what applies; earlier plans for three separate forks are historical. Biology and Forensics keep their distinct §17.11 sequences. For original-first native
Anatomy work, apply §16.1 and §17, not the historical `.pptx`-only, filename-twin,
shortened-rebuild or Cycle 02 4:3 defaults. Concept maps are Biology only (row 15).

## 5. Where the standard lives

Open only the file a step needs. Section numbers are unchanged from before the split, so every
`§N` reference elsewhere still points to the right file.

The one-page visual rules (tier colors, fonts, pictures, concept maps) are in
[`lesson-style`](../lesson-style/SKILL.md) (2026-12-03). §13 keeps the full deck token table.

| § | File | What it holds |
|---|---|---|
| 0 | [`00-prerequisites.md`](reference/00-prerequisites.md) | Scripts, before/after comparison (the `.pptx` rules there are history) |
| 1 | [`01-words.md`](reference/01-words.md) | The 5 core questions and the 4 conditional slide types |
| 2 | [`02-slide-order.md`](reference/02-slide-order.md) | Slide order, teacher note slide, renumbering |
| 3 | [`03-response-slides.md`](reference/03-response-slides.md) | Response slides and the revision prompt |
| 3b | [`03b-concept-bank.md`](reference/03b-concept-bank.md) | Concept Bank slide |
| 3c | [`03c-marker-fault.md`](reference/03c-marker-fault.md) | The marker fault and the `markers present:` line |
| 4, 4b, 4c | [`04-organization.md`](reference/04-organization.md) | Organization and clarity; activity guides retired; where new school files are saved; current lesson decks and the Lesson Host's live files are never moved (items 7 and 8) |
| 5 | [`05-missing-slide-types.md`](reference/05-missing-slide-types.md) | Completing a deck with slide types missing; brackets |
| 6 | [`06-images.md`](reference/06-images.md) | Images |
| 7 | [`07-icons-and-marker-strings.md`](reference/07-icons-and-marker-strings.md) | Icons and marker strings |
| 8 | [`08-links-slide.md`](reference/08-links-slide.md) | The links slide and link test |
| 9 | [`09-distribution-and-closing-checklist.md`](reference/09-distribution-and-closing-checklist.md) | Distribution and the closing checklist |
| 10 | [`10-what-the-deck-feeds.md`](reference/10-what-the-deck-feeds.md) | What the finished deck feeds |
| 11 | [`11-checks-before-delivery.md`](reference/11-checks-before-delivery.md) | Checks before delivery |
| 12 | [`12-licenses.md`](reference/12-licenses.md) | Licenses |
| 13 | [`13-design-tokens.md`](reference/13-design-tokens.md) | Design tokens |
| 14 | [`14-build-new-history.md`](reference/14-build-new-history.md) | History: rebuilding from the reference deck |
| 15 | [`15-course-scope.md`](reference/15-course-scope.md) | Course scope |
| 16 | [`16-restore-enhance-codes-agenda.md`](reference/16-restore-enhance-codes-agenda.md) | Restore, Gemini enhance, codes, legacy Agenda links, proposing `~delete` moves for the drive tidy |
| 17 | [`17-lesson-renewal.md`](reference/17-lesson-renewal.md) | Lesson renewal standard |
| 18 | [`18-dynamic-fusion.md`](reference/18-dynamic-fusion.md) | Dynamic fusion |
| 19 | [`19-fiddle-sims.md`](reference/19-fiddle-sims.md) | Fiddle sims, the Biology opening, finding activities |
| 20 | [`20-phenomenon-why.md`](reference/20-phenomenon-why.md) | Phenomenon, the Why and the concept map |
| 21 | [`21-instructional-quality.md`](reference/21-instructional-quality.md) | Visuals, simulations and conceptual sequencing on every preflight |
| — | [`whats-new.md`](reference/whats-new.md) | The dated What's new list |
| — | [`check-receipts.md`](reference/check-receipts.md) | Exact-deck checkpoints and private per-row evidence |
| I | [`post-import-history.md`](reference/post-import-history.md) | Explicit legacy import repair; historical facts require current verification |
| A | [`authoring.md`](reference/authoring.md) | Job A: the design walk for a new cycle (formerly `vt-deck-authoring`) |
| B, C, G | [`renewal.md`](reference/renewal.md) | Renewal, batch and retrospective queue (formerly `renew-lesson-slides`) |
| D | [`completion.md`](reference/completion.md) | Finishing a partly done deck (formerly `vt-deck-completion`) |
| E | [`repaginate.md`](reference/repaginate.md) | Repagination after teaching (formerly `repaginate-taught-lesson`) |
| F | [`fusion-retrofit.md`](reference/fusion-retrofit.md) | Fusion diagnosis and teacher note slide (formerly `vt-fusion-retrofit`) |

The old skill names remain as one-line pointers so saved tasks that name them still resolve.
`vt-post-import` also resolves here; its August import-specific procedure is retained in
[`post-import-history.md`](reference/post-import-history.md). Load it only for a verified legacy
import repair. Its historical counts, source IDs and missing-work claims are not current
completion evidence. Ordinary deck catch-up does not start an import or re-import.


