# Biology revision path, traced

This page traces one piece of Biology work from a student's first answer on the Lesson Host to a verified score in Schoology, and then the student's typed revision on the same path. Use it when you hold Lesson Host work and need to know which parts of the path already run, which are held, and what to reopen to check. It links to the rules; it does not restate them.

Traced December 3, 2026 against `main` of kvond/school-skills (commit `b3c6055`), kvond/lesson-host (commit `5ca0506`) and the School Workflow Hub. Line numbers are from those commits. Open pull requests 23 and 25 in kvond/school-skills change nothing about revisions; pull request 25 adds that a cycle with no day columns in Schoology waits for them.

## Three kinds of revision, kept apart

A follow-up is the question the Lesson Host posts under a student's answer. It is a feedback suggestion, not a revision. A revision is the student's own new text, saved by the student.

| Kind | Where it is saved | What it earns under current rules | Rule |
|---|---|---|---|
| Typed revision under a Cycle 09 follow-up, called an inline revision | Only inside that follow-up's Protected JSON in `Cycle 09 feedback and revisions (private)`, tab `C09 Feedback` | Extra credit completion, in the lesson day's own typed-revision column, a day after that day's first answers. Not counted until the Lesson Host change below is released. | [vt-lesson-site 4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23) and the [Cycle 09 section](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision) |
| Typed revision on the page | A row in `Biology answers`, tab `answers`, with Version `revision N` | Extra credit completion, in the lesson day's own typed-revision column, `Cycle NN · <title> (Day N) · Typed revisions`, posted a day after that day's first answers. | [vt-lesson-site 4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23) |
| Paper or summative revision | Written on a printed Revision Paper, handed in, scanned into SCANS | Extra credit completion, 10 points by default, in the lesson's own Revision Paper column, `<lesson> · Revision Paper`, scored by the completion rule | [vt-lesson-site 4.15](../vt-lesson-site/SKILL.md#415-a-review-and-revision-page-ends-every-day-2026-11-20) and [4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23), [student-feedback](../student-feedback/SKILL.md), the [completion rule](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) |

Never count a follow-up, a page hint or a Revision Paper as a typed revision, and never let any revision change a first-answer day score.

## The chain

Status means: exists (runs today with its evidence), partly (the rule exists but a piece is missing), missing (no rule or no mechanism).

| Link | Status | Evidence | Owner | Reopen to verify |
|---|---|---|---|---|
| 1. A student's first Notes answers for a taught day become a separate Schoology score for that day. | Partly | The rule is written: count first answers per taught day, one per question, revisions never count, not started by the end of a taught day gets 0 (changed 2026-12-03), challenge questions count only if answered, one Schoology column per lesson day (`skills/scheduled-school-work/lesson-host-to-schoology.md` lines 9, 10, 17, 23, 40, 41). Every save writes a `Biology answers` row with the header `ANSWERS_HEAD` and the Versions `first answer`, `first answer, saved again`, `revision N` (kvond/lesson-host `release/Code-golive-2026-11-23-answers-v3.gs` lines 762 to 765 and 1007 to 1012). The per-day question list with day and kind exists per cycle (kvond/lesson-host `lesson-site-backups/2026-12-01/serving-a7e56e33/questions/c09.json`). Missing until now: any code that computes the day score; each sweep worked it out from the written rule. `scripts/revision_scores.py` on this branch now computes it. Also missing: a verified reader, because cloud runs cannot open `Biology answers` (`skills/vt-lesson-site/SKILL.md` lines 256 to 261), and Katherine's System Map marks this route unproven. | Claude Duet: the 2:15 p.m. sweep counts and stages; the afternoon Chrome run imports at 2:30 p.m. on school days, with no Go tap since December 5, 2026. | `Biology answers` tab `answers` for the first-answer rows; the day's column in `Schoology CSV Upload`; the batch on Ready batches; the Posted log row; the exact section gradebook in Schoology. |
| 1a. First-answer credit does not wait for the revision. | Exists | "Revisions don't count here" (`lesson-host-to-schoology.md` line 40); "Count each required question once; revisions are not extra completed questions. Keep Notes and Revisions separate" (`skills/scheduled-school-work/SKILL.md` line 113); three grades kept separate (`skills/vt-lesson-site/SKILL.md` lines 323 to 327). The script produces day scores with or without any revision and its test proves it. | Claude Duet | Run `scripts/revision_scores.py` with no revision input: every taught day still has its first-answer score. |
| 2. Each conceptual response gets a short, specific next step the student sees on the Lesson Host. | Exists for Cycle 09; missing for Cycle 10 and later | 36 Cycle 09 conceptual questions, 20 of them scored Notes questions, each have one authored follow-up (kvond/lesson-host `release/c09-conceptual-feedback/rubric.json`), 14 to 25 words, 34 of them two sentences, most pairing a focus with "Explain". They are specific to the question, not to what the student wrote (`REHEARSAL.md` line 8: "rule-based question-specific follow-ups, not personalized model inference"). The timer posts each one after 2:15 p.m. on a school day once its lesson day is taught (`server.in` lines 203 and 221) and the student sees it under the first answer as "Feedback: a follow-up question" with a revision box (`client.js` lines 26 and 28). An answer that already had feedback or a page revision is held with no follow-up (`server.in` line 123). Cycle 10 and later have no follow-ups: the live Cycle 10 page says feedback "comes after your teacher sends it" (kvond/lesson-host `lesson-site-backups/2026-11-24-live-v20261124085636/lessons/c10.html` line 308), and the AI feedback service that would code and answer later cycles is not built (`release/student-scores/README.md` line 42). | Lesson Host timer in Katherine's Red Clay account | Count rows under the header in `C09 Feedback`; never open Protected JSON. Katherine's Teacher View card "Cycle 09 feedback and revisions" shows posted, revised and held counts per section (`client.js` line 68). |
| 3. A saved student revision becomes a separate revision completion score. | Partly | Page revisions are countable rows (`Version` `revision N`). For Cycle 09 conceptual questions the page no longer offers its own revision box and shows the follow-up box instead (kvond/lesson-host `release/c09-conceptual-feedback/build.py` lines 25 and 27), so Cycle 09 typed revisions are inline. An inline revision is saved only in Protected JSON (`server.in` line 290); the follow-up file has three columns, Receipt key, Student index and Protected JSON (`server.in` line 8), and `skills/vt-lesson-site/SKILL.md` lines 253 to 255 say not to look for or count it. No AI-readable signal counts inline revisions today. No code computed a revision completion score until this branch: the Cycle 09 teacher page computes a value for a column it holds in `REV_COL`, titled with the cycle name and `Summative Revisions`, but leaves it out of its CSV because "Revisions go into Infinite Campus separately" (kvond/lesson-host `lesson-site-backups/2026-12-01/c09-question-list/serving-c09-1005ef2a.html` lines 1368 and 1376), a route retired November 19 and 28. `scripts/revision_scores.py` now counts typed revisions per student per day, one per question, and scores each lesson day it is given a typed-revision column for. | Claude Duet counts. An authorized AI prepares the Lesson Host change for inline revisions (item 1 under What is not established); Katherine releases it. | `Biology answers` rows with Version `revision N`; for inline revisions, nothing an AI can reopen until the Lesson Host change is released. |
| 4. The revision score is read back in Schoology. | Partly | Katherine set one extra credit typed-revision column per lesson day on December 3, 2026 (see [her decision](#katherines-decision-december-3-2026)), and the Grading Manager stages `lh_revision.staged` through `lh_revision.posted` now route it. No such column exists in Schoology yet, and none has been read by any AI. The import and readback steps exist for any Ready batch (`skills/scheduled-school-work/SKILL.md` lines 124 to 127; `lesson-host-to-schoology.md` line 54), so once a column exists the same route applies. | Claude Duet: the sweep stages, the afternoon Chrome run imports at 2:30 p.m. on school days, with no Go tap since December 5, 2026. Who creates the column is in [OPEN-WORK](OPEN-WORK.md#who-makes-a-cycles-schoology-columns). | The exact section gradebook in Schoology, the typed-revision column; the Posted log row. |

## How to run the counts

`scripts/revision_scores.py` reads a CSV export of `Biology answers` tab `answers`, the lesson's question list `questions/<unit>.json`, the taught days from the Agenda, and each taught day's points possible read from its Schoology assignment. It writes first-answer day scores and, separately, typed-revision scores per lesson day. A lesson day's typed revisions are scored only when both `--revision-points` and `--revision-column` name that day as `DAY=VALUE`; every other day stays marked `held: no typed-revision column given for this day`. Name a day only on the sweep a day after its first-answer scores were staged, and only once its typed-revision column exists in Schoology. One column for a whole cycle is refused. Inline revision counts can be supplied only as a three-column file (Unique User ID, Response code, Inline revisions); the script refuses any file with text or other columns.

Write the output only to approved private school storage. It holds student IDs and scores, so it never goes to GitHub, and the script refuses to write inside a git folder. Staging the day scores into `Schoology CSV Upload` and Ready batches stays the sweep's job under [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging); the higher score is kept there, as [the route](../scheduled-school-work/lesson-host-to-schoology.md#the-steps) step 4 says.

## Katherine's decision, December 3, 2026

On December 3, 2026, in Executive, her Claude Duet main chat, Katherine answered the typed-revision question and the Revision Paper question in three messages:

- "lets grade per day for lesson host"
- "then paper extra credits as discussed"
- "revisions would be a day later"

What the Grading Manager does with them:

1. **Typed revisions score per lesson day.** Each lesson day gets its own extra credit typed-revision column beside its first-answer column. Score = points possible × that day's conceptual questions the student revised ÷ that day's conceptual questions, counting a challenge question only if the student answered it, and each question once. No typed revision yet stays blank, never 0.
2. **A day later.** A lesson day's typed-revision score is staged on the 2:15 p.m. sweep the next school day after that day's first-answer scores were staged. It is its own batch, its own import and its own gradebook readback, and it never changes the first-answer score. A later revision may raise the score under the higher-score rule, never lower it.
3. **Revision Papers are extra credit.** A returned Revision Paper scores in the lesson's own extra credit column by the completion rule: estimate the share of the revision the student completed and multiply by the points possible, rounded. Completion, not correctness; a returned page with nothing written scores 0, and a scan that cannot be read is held. This follows the Biology writing report's existing label, "10 pts summative extra credit".

Defaults chosen where her words did not say, each of which she can change:

- **Column titles:** `Cycle NN · <title> (Day N) · Typed revisions` beside each day column, and `<lesson> · Revision Paper` for the paper. These are the names to give new assignments. Once an assignment exists, its exact Schoology title is the mapping, whatever it is called, as [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) says.
- **Points:** always read from the Schoology assignment. When the assignment is created, set it as extra credit worth 10 points, mirroring Notes completion out of 10 and the paper revision's 10 points in her November 20 and 23 words.
- **Missing column:** if the Schoology assignment does not exist yet, the batch is held as `Held: no typed-revision column` or `Held: no Revision Paper column` and the run says which day or lesson. Nothing is invented in its place.

Known effect: a lesson day has few conceptual questions, for example 6 on Cycle 09 Day 3, so one revision moves that day's score a lot. Cycle 09 typed revisions are inline and are not counted until the Lesson Host change below is released.

## What is not established

1. **A countable inline revision.** Needs the Lesson Host change in [Proposed Lesson Host change for inline revisions](#proposed-lesson-host-change-for-inline-revisions): one `Biology answers` row per inline revision, written by the Lesson Host itself. No new column, tab or file. It is live only after Katherine's yes under [lesson-site-release](../lesson-site-release/SKILL.md#5-go-live-only-with-a-release-prompt).
2. **A reader for `Biology answers`.** Cloud runs cannot open it (`skills/vt-lesson-site/SKILL.md` lines 256 to 261). Until a reader is verified, the sweep holds Lesson Host and marks its Sweep receipts row `partial`, as that section says.
3. **Rounding a day score.** `lesson-host-to-schoology.md` does not say how to round a day score. The script writes two decimal places so nothing is lost before staging.
4. **Answer-specific next steps and later cycles.** Follow-ups are written per question, not per answer, and exist only for Cycle 09. Answer-specific follow-ups would need the AI feedback service of [4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23) and [4.22](../vt-lesson-site/SKILL.md#422-code-lesson-host-answers-by-critical-aspect-2026-12-02), which is not built.

## Proposed Lesson Host change for inline revisions

For a pull request in kvond/lesson-host. Not built, not released. Nothing here changes the live Lesson Host until Katherine says yes to a release under `skills/lesson-site-release/` in kvond/school-skills.

### The gap

A typed revision earns its own extra credit completion score (vt-lesson-site 4.19). On Cycle 09 conceptual questions the only typed revision a student can make is the inline one, in the box under the 2:15 follow-up: the page hides its own revision box for those questions (`release/c09-conceptual-feedback/build.py` line 27). The inline revision is saved only in the follow-up's Protected JSON:

- `classSaveC09ConceptRevision` (`release/c09-conceptual-feedback/server.in` line 272) sets `receipt.revision={text,at}` (line 290) and rewrites the ledger row.
- The ledger tab `C09 Feedback` has three columns, Receipt key, Student index and Protected JSON (line 8).
- vt-lesson-site's Cycle 09 section says no AI may open Protected JSON and not to look for inline revisions in `Biology answers`.

So no AI can count a Cycle 09 typed revision without breaking that rule, and the typed-revision completion score cannot be computed for Cycle 09.

### The change (recommended)

Have the Lesson Host itself write one row to `Biology answers`, tab `answers`, for each inline revision, the same way it already writes a row for each page revision. No new column, tab or file.

1. **Where:** `release/c09-conceptual-feedback/server.in`, function `classSaveC09ConceptRevision`, right after the ledger write `c09cfWrite_(sheet,item.row,...)` succeeds and while the script lock is still held.
2. **What it writes:** one row through the existing `appendAnswers_` (`release/Code-golive-2026-11-23-answers-v3.gs` line 929), cells in `ANSWERS_HEAD` order (lines 762 to 765), built the way `answerRows_` builds them (lines 980 to 1015):
   - School year from `schoolYear_`, Unit `c09`, Section, Unique User ID, Last name and First name from `whoami_()`.
   - Day, Page, Kind and Question text from `questionMap_('c09')` for the response code.
   - Version `revision 1`. Inline revisions are at most one per follow-up, and a question with a page revision never gets a follow-up (`c09cfExisting_`, line 123), so `revision 1` cannot collide with a page revision on the same question. Using the existing label means every current reader already treats it as a revision: `answerKey_`, the Hub's GROWTH reader and `scripts/revision_scores.py` in the Grading Manager.
   - Saved at: `receipt.revision.at`. Answer text: the revision text, through `answerCell_`.
   - `Feedback shown after this version`: blank. That column holds page hints, never the 2:15 follow-up.
   - Concept (auto-check) blank; Concept (teacher mark) and Saved for discussion as `answerRows_` sets them.
   - Writing level 0-3: the level the page computes for the revision text, if the client sends it and it is a whole number 0 to 3; otherwise blank (see Risks).
3. **If the sheet write fails:** catch the error, call `noteAnswersProblem_('c09', err)` and still return the saved revision, exactly as `classSave` does (Code.gs lines 732 and 733). The student never loses a revision because of the sheet.
4. **Repair:** add an owner-only `rebuildC09InlineRevisionRows()` in `server.in`. Run by the school owner from the editor, it reads the ledger inside the owner's own script (no AI opens it), and appends a `revision 1` row for any inline revision whose row is missing, matched with `answerKey_`. A second run adds nothing. This is needed because `rebuildAnswers` works from student records, which do not hold inline revisions.
5. **Client, optional:** in `release/c09-conceptual-feedback/client.js`, `bindC09ConceptBox`, pass the page's writing level for the revision text as a fourth argument to `classSaveC09ConceptRevision`, if the page has the writing-level function. The server validates it.
6. **After release only:** update the Inline revisions bullet in vt-lesson-site's Cycle 09 section, the `lh_revision.saved` stage in the Grading Manager, and `revision_scores.py` notes, in one kvond/school-skills pull request that records the release.

Privacy: the revision text is the student's own answer, and `Biology answers` is as private as the ledger (both owner-only in the Red Clay Drive). The ledger itself is unchanged, stays owner-private, and its header check still passes.

### Alternative

A teacher-only server function `classC09ConceptRevisionCounts()` that returns, for the signed-in teacher only, a count per student and response code with no text, and a Teacher View button that downloads exactly the three-column file `revision_scores.py` accepts (Unique User ID, Response code, Inline revisions). It leaves `Biology answers` and GROWTH untouched, but adds a download that someone must make each run in Katherine's Red Clay account, and the file is a new place student data sits. Not recommended.

### Risks to test

- **Newest-version readers.** The Hub's GROWTH page and the `release/student-scores` candidate take the newest version of each answer. A `revision 1` row with a blank writing level makes `scoreWriting_` leave that answer out (its comment: "a newest version with no level is left out"), and GROWTH's writing figure treats it as no level. Passing the page's writing level (step 5) avoids this; otherwise say so in the release note.
- **Concept marks.** `updateTeacherColumns_` already updates every row for the student, unit and code, so the new row gets the teacher's mark too.
- **First-answer counts.** No change: `revision 1` is never a first answer.

### Test plan, fictional fixtures only

Extend `release/c09-conceptual-feedback/test.cjs`, which already runs the answers-v3 Code.gs on the repository's fake Google services with fictional students `student01` and `student02`.

1. After `student01` saves an inline revision under a posted follow-up, `Biology answers` has exactly one new row: Unit `c09`, `student01`, the response code, Version `revision 1`, Answer text equal to the revision, Saved at equal to the ledger's revision time, `Feedback shown after this version` blank.
2. Saving the identical revision again adds no row. A different second revision is refused, as now, and adds no row.
3. If `appendAnswers_` throws, the revision is still saved and returned, and `ANSWERS_PROBLEM` names unit `c09`.
4. `student02`'s rows and the ledger header are unchanged; a teacher cannot save a revision; the ledger stays owner-private.
5. `rebuildC09InlineRevisionRows()` adds only the missing rows; a second run adds none.
6. With a writing level sent, the row carries it; with an invalid one, the cell is blank and the save succeeds.
7. Export the fake `answers` tab to CSV and run kvond/school-skills `skills/grading-manager/scripts/revision_scores.py` on it: first-answer day scores are unchanged, and the typed-revision table counts the inline revision once.

Then run `node release/c09-conceptual-feedback/test.cjs` and `node critical-aspects/check.cjs`, and the build in `REHEARSAL.md` with the pinned input.

### Why it needs Katherine's release

It changes the live Apps Script file `C09ConceptFeedback` (and, with step 5, the Cycle 09 page). vt-lesson-site section 6 and lesson-site-release section 5 allow a release only with her yes, run in Claude in Chrome in her UD Chrome signed in to her Red Clay account. Release it on a day when no Cycle 09 day is taught the next day; Cycle 09 Day 3 is set for Monday, December 7 in `schedule.json`. This account makes no release.
