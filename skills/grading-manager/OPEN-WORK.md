# Grading Manager open work

What is still open in Loop 2 after the Grading Manager was built on December 3, 2026. Each item says what is open, the next action, who owns it and what closes it. When an item closes, remove it here in the same pull request that closes it, and add a [known fix](known-fixes.md) if something had gone wrong.

Nothing here holds student details. Decisions are asked of Katherine one at a time, in Executive, her Claude Duet main chat, with a recommendation; they are listed here so the next AI does not ask again.

## Decisions only Katherine can make

None are open. Her December 3, 2026 answers on typed revisions and Revision Papers are recorded in [Katherine's decision, December 3, 2026](biology-revision-path.md#katherines-decision-december-3-2026), and every stage in [stages.json](stages.json) is now established. Recording her words in `ai-ops/DECISIONS.md` in kvond/ai-operations is tracked below.

## Work other owners can do now

### Make Cycle 09 inline revisions countable

- **Open:** an inline revision is saved only inside Protected JSON, which no AI opens, so no AI can count it.
- **Next action:** an AI with access to kvond/lesson-host opens a pull request with the change in [Proposed Lesson Host change for inline revisions](biology-revision-path.md#proposed-lesson-host-change-for-inline-revisions), with its tests on fictional students only.
- **Owner:** an authorized AI prepares it; Katherine's yes releases it under [lesson-site-release](../lesson-site-release/SKILL.md#5-go-live-only-with-a-release-prompt). Nothing goes live without her.
- **Closed when:** the change is live and a `Biology answers` row with Version `revision 1` appears for an inline revision.

### A reader for `Biology answers`

- **Open:** cloud runs cannot open `Biology answers`, so the sweep holds Lesson Host scores and marks its Sweep receipts row `partial` ([Cycle 09 section](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision)). Katherine's System Map marks this route unproven.
- **Next action:** verify one read of the tab from the afternoon Chrome run in her UD Chrome, record the receipt, and say in that skill section which run reads it.
- **Owner:** Claude Duet.
- **Closed when:** a Sweep receipts row counts `Biology answers` rows from a verified read.

### Who makes a cycle's Schoology columns

- **Open:** a Lesson Host cycle waits until its `Cycle NN · <title> (Day N)` columns exist (open [PR #25](https://github.com/kvond/school-skills/pull/25)), but no skill names who creates them. Cycle 10 has only its `_F` and `_S` columns. Since December 3, 2026, each lesson day also needs an extra credit typed-revision column, `Cycle NN · <title> (Day N) · Typed revisions`, and each lesson with a Revision Paper needs an extra credit `<lesson> · Revision Paper` column, 10 points unless Katherine sets otherwise. Until a column exists, its batch is held as `Held: no typed-revision column` or `Held: no Revision Paper column`, and first-answer day scores go ahead.
- **Next action:** name the owner in [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md) once PR 25 merges, for all three kinds of column. The afternoon Chrome run already creates assignments for scheduled decks ([schoology-interface §2](../schoology-interface/SKILL.md#2-the-daily-check-apply-the-changes)), so it is the likely owner.
- **Owner:** the next AI that edits that page; ask Katherine only if she has said otherwise.
- **Closed when:** the page names the owner and Cycle 10's day, typed-revision and Revision Paper columns exist.

### Record the December 3 revision decision in the decisions log

- **Open:** Katherine's three December 3, 2026 messages on typed revisions and Revision Papers are recorded in this skill, in [vt-lesson-site 4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23) and in the Grading Manager pull request, but not yet in `ai-ops/DECISIONS.md` in kvond/ai-operations.
- **Next action:** add one dated entry with her exact words and a link to [her decision](biology-revision-path.md#katherines-decision-december-3-2026), through a pull request there.
- **Owner:** an AI with write access to kvond/ai-operations.
- **Closed when:** that pull request merges.

### The student line about Revision Paper points

- **Open:** [vt-lesson-site 4.15](../vt-lesson-site/SKILL.md#415-a-review-and-revision-page-ends-every-day-2026-11-20) has Lesson Host pages tell students, under each answer box and on each Review and revision page, "When you get your revision, it's 10 summative points". Whether each live page carries that line was not checked. Since December 3, 2026 the returned Revision Paper posts as extra credit. The Biology writing report's label, "10 pts summative extra credit", already says both.
- **Next action:** with the next Lesson Host release, change the line to match the writing report's label, and change 4.15 in the same kvond/school-skills pull request.
- **Owner:** an authorized AI prepares it in kvond/lesson-host; Katherine's yes releases it under [lesson-site-release](../lesson-site-release/SKILL.md#5-go-live-only-with-a-release-prompt).
- **Closed when:** the live line and 4.15 say the revision is extra credit.

### Retrying a batch marked `Not posted`

- **Open:** intake step 7 allows a retry after the gradebook is read, and also says a settled batch is never set back to `Ready`. No skill says whether the retry keeps the batch's ID or makes a new batch.
- **Next action:** until a skill says which, read the gradebook before any retry, never upload a row twice, and name the batch ID in the report. Settle the wording in [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) after PR 23 merges.
- **Owner:** Claude Duet, as the import worker.
- **Closed when:** intake step 7 says which.

### The Submission audit row for a scan

- **Open:** [schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-run) defines Row type `Turned in` and `Sweep run`, but no skill names the Row type for a scan read from SCANS. The Grading Manager uses the existing Source column, set to SCANS, and makes no new column.
- **Next action:** name the Row type in §6 step 2.
- **Owner:** the next AI that edits §6.
- **Closed when:** §6 names it.

### The Posted page

- **Open:** open [PR #23](https://github.com/kvond/school-skills/pull/23) tells runs to refresh the Posted page, while `ai-ops/NAMES.md` in kvond/ai-operations says that page is built by formula and nobody types on it. The Grading Manager leaves the Posted page out of every receipt.
- **Next action:** the reviewer of PR 23 settles it against NAMES.md before merging.
- **Owner:** PR 23's reviewer.
- **Closed when:** PR 23 and NAMES.md agree.

### The Lesson Host follow-up timer fix going live

- **Open:** [lesson-host PR #7](https://github.com/kvond/lesson-host/pull/7) stops follow-ups on days off and for days not yet taught. It is merged, but no one has verified that the rebuilt script is installed in the live Apps Script project.
- **Next action:** compare the live script with the merged build, as the [known fix](known-fixes.md#lesson-host-follow-ups-posted-on-days-off-and-for-days-not-yet-taught) says.
- **Owner:** Claude Duet in Katherine's UD Chrome; installing it is a release and waits for her yes.
- **Closed when:** the live script matches the merged build.

### The Operating Map

- **Open:** `OPERATING_MAP.md` in kvond/ai-operations still gives Loop 2 steps to School Claude, which stopped running school jobs on December 3, 2026, and step 1.10 still lists the dropped school-day texts.
- **Next action:** point the Loop 2 rows at this skill, name Claude Duet as the worker, and remove the texts from step 1.10, in one pull request there.
- **Owner:** an AI with write access to kvond/ai-operations.
- **Closed when:** that pull request merges.

## Smaller gaps the stages already work around

- **Notes scoring arithmetic.** The `_F` and `_S` Notes completion arithmetic is kept in a private prompt; this skill only points to it through [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging).
- **Rounding a day score.** [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md) does not say how to round. `scripts/revision_scores.py` writes two decimal places so nothing is lost before staging.
- **Follow-ups after Cycle 09.** Cycle 10 and later have no follow-ups, because the AI feedback service in [vt-lesson-site 4.22](../vt-lesson-site/SKILL.md#422-code-lesson-host-answers-by-critical-aspect-2026-12-02) is not built.
- **Handed out is day-level.** Since the Grading Checklist was rebuilt on December 1, 2026, the Last run date Handed out mark says a day's printables went out, not which students got a page.
