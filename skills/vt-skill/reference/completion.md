<!-- Part of vt-skill. This was the `vt-deck-completion` skill, merged into vt-skill on 2026-11-23 and moved here verbatim (frontmatter removed, relative links adjusted). -->

> **Job D in vt-skill.** Do the shared steps in `../SKILL.md` §2 first. Where this file and SKILL.md disagree, SKILL.md and the What's new list are later. This file keeps its own section numbers; cite it as "completion §N".

# VT deck completion (Claude in Chrome, on trigger)

**Current consolidated routing, November 23, 2026.** The October account/machine description
below records the earlier environment. Verify actual signed-in feature availability. Native
Gemini retains its assigned school-browser owner; an authorized connected agent may perform
the other bounded checks. Use current checkpoint evidence and the entry's selective reads,
not historical claims of missing work, to select this pass. Do not add a schedule or send a
Slack report unless the current task separately authorizes it.

Katherine, 2026-10-20 (#vt-decks): an updated VT deck she found was only partly done:
no Gemini enhancement, white text boxes, and possibly no embedded codes. Gemini in
Slides and the school Drive are reachable only from the school computer, not her home
Mac. So this skill ran in **School Claude**; since 2026-12-03 it runs in Claude in
Chrome in her UD Chrome on Windows, signed in to her Red Clay account, when triggered: from the existing manual
school task (`ai-ops/workflow-contracts/school-lesson-review-and-code-repair.md`,
task `PRIVATE-ID`), or when Katherine asks on the deck she has open.
It adds no schedule of its own.

**Later November 3 policy supersedes the earlier restriction:** This completion
pass is also available for **older teacher-owned lesson masters** during the
full retrospective update. Do not alter distributed student work or historical
grading records; coordinate with the main renew-lesson-slides pilot and revision
gates. Previously taught material is not archival merely because it is old. Use the current VT Questions Teaching Notes for lesson identity
and source links; the Master Agenda is legacy compatibility data. See VT
§§17.7, 17.13 for what-if/conflict-case selection and reversible archiving.

It holds no new standard. Read the current vt-skill §16.2 (enhance), §16.3 (codes),
§7 (marker strings), §13 (design tokens), §17 (lesson renewal), and the #vt-decks
standards post fresh each run. Use §17.7 comparison pictures and §17.10 clear wording
when assessing the result. This is a bounded §16 completion pass, not full renewal
or classroom release; report unmet renewal checks separately.

## 1. Identify the deck

- Exact file ID, course, week/cycle, from the current `VT Questions Teaching
  Notes` lesson record and matching native deck, or the deck Katherine has
  explicitly opened. Use the legacy Agenda only for still-live dependencies.
  An older lesson master is eligible for this pass under §17.14. An obsolete
  duplicate with an already verified native successor is not the edit target.
- Confirm the account is `her Red Clay school account`.
- Reconcile the current Chrome-session handoff and exact deck writer claim before
  writing. Check saved receipts so earlier completed edits are not repeated; an
  unresolved overlapping claim stays on hold.
- If Katherine is editing the deck right now (revision changed in the last minutes),
  report only; do not write.
- Work in the native Google Slides file. No PowerPoint round trip; no re-upload (it
  drops codes and links and changes the ID).

## 2. Find what is missing (read only)

One row per slide:

| Check | Missing when |
|---|---|
| Restore (§16.1) | A&P or Forensics deck lacks the original's slides/pictures. Stop: restore is owned by School ChatGPT (`/restore-vt-slides`). Report it; do not enhance an unrestored deck. |
| Enhance (§16.2) | An eligible information slide has no verified native-Enhance receipt and preservation checks; layout alone leaves this check Open |
| Textboxes | A student response or Concept Bank box is plain white with no fill or border, where §13 and the deck's own finished slides use the writing-box tokens (fill `F2F6F9`, border `CCCCCC`) or the yellow Workflow A answer box |
| Codes (§16.3) | A scored response object governed by current Prompt 00 lacks its required code, a code is duplicated, NOTES/DRAFT do not pair by question ID, or the slide-one `[[MARKER-INVENTORY:CYCLE]]` counts disagree with the codes found |
| Markers (§7) | A marker string is not character-for-character intact |

Not eligible for enhancement, ever: answer slides, response/diagnostic slides, Concept
Bank, slides 1–2, and any slide carrying a protected marker. Do not repeat an already
verified native enhancement. Font runs such as `Inter` and a redesigned layout may target
inspection, but neither proves that native Enhance ran. Reuse the exact slide's native
Enhance receipt and source/readback preservation evidence (dated update row 22); if that
evidence is unavailable, keep Enhance Open rather than certify it from appearance.

Morpheme, own-words definition and movable mind-map practice in §17.1–17.2 stays
unscored: add no marker codes or participation counts. Personal-connection responses
retain the §17.3 Notes treatment. A student textbox alone does not establish that it
is scored work.

## 3. Finish, in order

1. **Enhance** each eligible slide that still needs it with Gemini (`/vt-gemini-enhance`).
   Inspect the result; fill any empty visual placeholder; keep the deck's style.
   Enhanced textboxes get no gray. Answer textbox colours stay unchanged.
2. **Textboxes.** Give each plain-white student box the token fill and border the deck
   already uses for that box type. Change fill and border only; never the text,
   position or size, and never an answer box's colour.
3. **Codes.** Run the §16.3 prompt (read the syntax fresh from Agenda tab Feedback
   Prompts, Prompt 00) only for its scored response objects. Keep existing valid codes
   and stable IDs; place the required code inside its matching response object, add
   no duplicates, and reconcile the inventory. Preserve the unscored practice above;
   a conflicting existing code or unclear object binding is a finding to reconcile,
   not permission to guess or silently remove it.
4. **Markers.** If the enhance pass broke a marker string, restore the exact string.
   Fix the deck, never the prompt.

Before each write, re-read the slide's revision; stop that write if it changed.

## 4. Verify

- Re-read every changed slide and render it.
- Each scored response object has its required code exactly once inside the matching
  object; NOTES/DRAFT pair by question ID; inventory counts and object mappings match.
  Unscored practice remains unscored and personal-connection Notes remain bound to
  their response areas.
- Run the post-enhancement check: the live check
  ([`scripts/live_deck_check.py`](../../../scripts/live_deck_check.py)), then
  [`scripts/deck_lint.py`](../../../scripts/deck_lint.py) on an export (§11). Same file ID
  before and after. (The September write-up, `docs/curriculum/post_enhancement_check.md`,
  stays in `kvond/optimized-system` as history.)

## 5. Report

In the request thread (or #work-que for a triggered run): deck link; slides enhanced;
textboxes fixed; codes added and inventory before/after; checks passed; anything still
open with the one next step. A restore gap goes to #kathy only if it needs Katherine.
No student names, work or grades.

Report the verified deck revision, exact changed/checked slides and remaining
renewal checks. A repository skill update does not prove the school task's saved
prompt was wired or a native deck pass executed; record that task-side readback
separately.

Never: change grades, sharing, schedules or the Agenda; delete or trash a slide or file;
send or publish.
