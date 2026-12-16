# Grading Manager open work

What is still open in Loop 2 after the Grading Manager was built on December 3, 2026. Each item says what is open, the next action, who owns it and what closes it. When an item closes, remove it here in the same pull request that closes it, and add a [known fix](known-fixes.md) if something had gone wrong.

Nothing here holds student details. Decisions are asked of Katherine one at a time, with a recommendation; they are listed here so the next AI does not ask again.

## Decisions only Katherine can make

Her December 3, 2026 answers on typed revisions and Revision Papers are recorded in [Katherine's decision, December 3, 2026](biology-revision-path.md#katherines-decision-december-3-2026) and in `ai-ops/DECISIONS.md` in kvond/ai-operations, and every stage in [stages.json](stages.json) is established. Three questions are open: the two below, then [Biology Schoology IDs](#biology-schoology-ids), which waits only on UD Chrome's import. [Scoring a `_S` turn-in](#scoring-a-_s-turn-in) was answered December 9, 2026.

1. **How a lesson's parts make its 100 points.** Since December 16, 2026 each new lesson in every class is one 100-point Formative assignment ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md)). Recommended, and used until she answers: each part keeps its own points (10 per Biology notes day), score = earned ÷ possible × 100 to the tenth, extra credit adds points up to 100, staged for the due date (its zero included) in the first Loop 2 run after that day's classes end. Asked December 16, 2026. This replaces the question on day-column points for Cycle 11 on.
2. **Where students turn in a part that needs its own Schoology turn-in** (a second Google copy, a lab file, a `_S` revision turn-in), now that each lesson has one assignment. Until she answers, such a part is held and the run names it. Ask after decision 1.

Answered December 5, 2026 and removed from this list: where decisions are asked (whichever AI she is talking to reads the Waiting on you tab of the Grading Checklist, Decision 3 in `ai-ops/DECISIONS.md`). The December 5 answer that the two briefs post to the Hub once the Claude Duet account closes ("6 hub") no longer holds: the after-school brief is off, and the morning brief writes nothing to the Hub (Katherine, December 9, 2026: "no hub row needed in morning brief").

### Biology Schoology IDs

- **Open:** until December 9, 2026 the `Biology IDS` tab of the Schoology CSV Upload held student numbers in its `unique_user_id` column, not Schoology Unique User IDs, so School Claude's December 9, 2026 Biology import found no student and the three Biology batches were held ([intake step 4](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)). The A2 Forensics, A3 Forensics and B3 A&P tabs hold Schoology IDs (checked December 9, 2026). The student numbers are the official Infinite Campus numbers; Katherine checked them against her roster on December 9, 2026, so they are kept.
- **Decided (Katherine, December 9, 2026: "Yes, copy them"):** copy each Biology student's Schoology ID from the Biology gradebook and keep the student numbers in a column of their own.
- **Done December 9, 2026:** Katherine uploaded the Biology gradebook export, and a helper filled the tab from it: all 25 students matched by student number and last name, `unique_user_id` read back as Schoology IDs, student numbers kept in the `student_number (not an assignment; never import)` column.
- **Next action:** UD Chrome imports the three Biology batches held on December 8, 2026, in [the one-time Biology ID check](../schoology-interface/SKILL.md#6-the-afternoon-chrome-run) at the start of its next morning Chrome run.
- **Owner:** UD Chrome; then the next GitHub helper removes the one-time step and this item once UD Chrome's run report shows those batches imported.
- **Closed when:** every Biology row's ID is a Schoology Unique User ID and a held Biology batch imports with every student found.

### Scoring a `_S` turn-in

Answered Katherine, December 9, 2026, choosing "Score the revision, keep the higher score": "1". A changed `_S` revision is scored in its own `_S` column with the same Notes rule as that lesson's `_F`, on the `_S` column's points possible, and the higher of that score and any score already in that column stays; the `_F` score is unchanged. The rule is in `notes.staged`; the cloud run grades Drive copies and [schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-run) covers turn-ins with no Drive copy. On December 15, 2026 Katherine said, "the first grading could add their answers to a spreadsheet for comparison rather than find and insert slides". Under [the first-grading answer-history procedure](../scheduled-school-work/SKILL.md#slides-first-grading-history-2026-12-15), native Slides revisions are compared with exact dated answers captured at first grading in the Grading Checklist's Slides answer history tab. A changed answer in the same Drive file is eligible; unchanged file ID alone is no longer a hold. A genuinely unchanged duplicate remains held without a second grade; a later verified unchanged observation may still be recorded. Missing or uncertain baselines hold the comparison, never prompt historical backfill or added revision boxes/slides.

## The closing Claude account

### No school job may depend on the closing Claude account

- **Open:** the Claude account that runs Claude Duet, Katherine's main chat, was expected to close about December 5, 2026. On December 7, 2026 it was still running her main chat and school routines, so no close date is known now. Whenever it closes, any routine, wake-up or saved task held in that account stops with it. Two school jobs also post into that account: the Morning School Brief (Operating Map step 1.9) in her main chat, and, until Katherine dropped it on December 9, 2026, the after-school brief (step 1.10) in her main chat. The Morning School Brief writes nothing to the Hub (Katherine, December 9, 2026: "no hub row needed in morning brief"), so where it posts after that account closes is not decided.
- **Checked:** at about 9:30 p.m. Eastern on December 4, 2026, that account held no recurring routine for a school job. It held only Claude Duet's own morning brief and check-ins, though whether the 4:27 a.m. Morning School Brief is that morning brief was not checked, an hourly watch for a data-export email that ends December 6, and two one-time runs that night: a report-only nightly maintenance and the morning report.
- **Next action:** each AI that may run school jobs keeps its one standing wake-up, under "Each AI checks" on the [School System Map](https://github.com/kvond/ai-operations/blob/main/SYSTEM_MAP.md), in its own account. Add no school routine to the closing account. Whether each such AI already holds its wake-up was not checked.
- **Owner:** each AI that may run school jobs.
- **Closed when:** after the account has closed, the next school day's Morning School Brief has posted in its new place, and its morning sweep and Chrome run have receipts in the Grading Checklist.

## Work other owners can do now

### Make Cycle 09 inline revisions countable

- **Open:** an inline revision is saved only inside Protected JSON, which no AI opens, so no AI can count it.
- **Next action:** an AI with access to kvond/lesson-host opens a pull request with the change in [Proposed Lesson Host change for inline revisions](biology-revision-path.md#proposed-lesson-host-change-for-inline-revisions), with its tests on fictional students only.
- **Owner:** an authorized AI prepares it; Katherine's yes releases it under [lesson-site-release](../lesson-site-release/SKILL.md#5-go-live-only-with-a-release-prompt). Nothing goes live without her.
- **Closed when:** the change is live and a `Biology answers` row with Version `revision 1` appears for an inline revision.

### Who makes a cycle's Schoology columns

- **Open:** replaced December 16, 2026 for Cycle 10 and later: a cycle needs only its one 100-point `Cycle NN · <title>` assignment ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md)). The day-column wait below is Cycle 09's history. a Lesson Host cycle waits until its `Cycle NN · <title> (Day N)` columns exist ([PR #25](https://github.com/kvond/school-skills/pull/25)). Cycle 10 has only its `_F` and `_S` columns. Since December 3, 2026, each lesson day also needs an extra credit typed-revision column, `Cycle NN · <title> (Day N) · Typed revisions`, and each lesson with a Revision Paper needs an extra credit `<lesson> · Revision Paper` column, 10 points unless Katherine sets otherwise. Until a column exists, its batch is held as `Held: no typed-revision column` or `Held: no Revision Paper column`, and first-answer day scores go ahead. Since December 10, 2026 Biology typed revisions score once per cycle in the cycle's existing `_S` column and the only Biology paper is the end-of-cycle growth paper, in `Cycle NN · Revision Paper` ([her decision](biology-revision-path.md#katherines-decision-december-10-2026)), so no per-day typed-revision column is needed.
- **Next action:** owner named on December 4, 2026 in [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md#schoology-columns): the daily check in the morning Chrome run adds each missing column as an Add. Since December 16, 2026, Cycle 10 and later need only one column each, the 100-point `Cycle NN · <title>` assignment ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md)); Katherine has a School Claude prompt that makes Cycle 10's. No day or Revision Paper column is made for Cycle 10.
- **Owner:** the AI running the morning Chrome run.
- **Closed when:** `Cycle 10 · Enzymes` exists in every Biology section with Cycle 10 and has been read back.

### The student line about Revision Paper points

- **Open:** [vt-lesson-site 4.15](../vt-lesson-site/SKILL.md#415-a-review-and-revision-page-ends-every-day-2026-11-20) has Lesson Host pages tell students, under each answer box and on each Review and revision page, "When you get your revision, it's 10 summative points". Whether each live page carries that line was not checked. Since December 3, 2026 the returned Revision Paper posts as extra credit. The Biology writing report's label, "10 pts summative extra credit", already says both.
- **Next action:** with the next Lesson Host release, change the line to match the writing report's label, and change 4.15 in the same kvond/school-skills pull request.
- **Owner:** an authorized AI prepares it in kvond/lesson-host; Katherine's yes releases it under [lesson-site-release](../lesson-site-release/SKILL.md#5-go-live-only-with-a-release-prompt).
- **Closed when:** the live line and 4.15 say the revision is extra credit.

### Retrying a batch marked `Not posted`

- **Open:** intake step 7 allows a retry after the gradebook is read, and also says a settled batch is never set back to `Ready`. No skill says whether the retry keeps the batch's ID or makes a new batch.
- **Next action:** until a skill says which, read the gradebook before any retry, never upload a row twice, and name the batch ID in the report. Settle the wording in [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging).
- **Owner:** the next AI that edits intake step 7.
- **Closed when:** intake step 7 says which.

### The Submission audit row for a scan

- **Open:** [schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-run) defines Row type `Turned in` and `Sweep run`, but no skill names the Row type for a scan read from SCANS. The Grading Manager uses the existing Source column, set to SCANS, and makes no new column.
- **Next action:** name the Row type in §6 step 2.
- **Owner:** the next AI that edits §6.
- **Closed when:** §6 names it.

### The Posted page

- **Open:** since [PR #23](https://github.com/kvond/school-skills/pull/23) merged on the evening of December 3, 2026, the posting steps in [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) (**Note when it was posted**, step 7 and the lines around them) tell runs to refresh or write the **Posted** tab, while `ai-ops/NAMES.md` in kvond/ai-operations says that page is built by formula and nobody types on it. The Grading Manager leaves the Posted page out of every receipt.
- **Next action:** open the Grading Checklist's Posted tab and see whether its counts are formulas, then correct whichever of the posting steps or NAMES.md is wrong, in a pull request in its own repository.
- **Owner:** the next AI that runs the morning Chrome run or edits the posting steps.
- **Closed when:** the posting steps and NAMES.md agree.

### The Lesson Host follow-up timer fix going live

- **Open:** [lesson-host PR #7](https://github.com/kvond/lesson-host/pull/7) stops follow-ups on days off and for days not yet taught. It is merged, but no one has verified that the rebuilt script is installed in the live Apps Script project.
- **Next action:** compare the live script with the merged build, as the [known fix](known-fixes.md#lesson-host-follow-ups-posted-on-days-off-and-for-days-not-yet-taught) says.
- **Owner:** an AI that can work in Katherine's UD Chrome; installing it is a release and waits for her yes.
- **Closed when:** the live script matches the merged build.

## Smaller gaps the stages already work around

- **Notes scoring arithmetic.** The `_F` and `_S` Notes completion arithmetic is kept in a private prompt; this skill only points to it through [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging).
- **Rounding a day score.** [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md) does not say how to round. `scripts/revision_scores.py` writes two decimal places so nothing is lost before staging.
- **Follow-ups after Cycle 09.** Cycle 10 and later have no follow-ups, because the AI feedback service in [vt-lesson-site 4.22](../vt-lesson-site/SKILL.md#422-code-lesson-host-answers-by-critical-aspect-2026-12-02) is not built.
- **Handed out is day-level.** Since the Grading Checklist was rebuilt on December 1, 2026, the Last run date Handed out mark says a day's printables went out, not which students got a page.
