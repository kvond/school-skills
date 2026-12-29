# Biology revision path, traced

This page traces one piece of Biology work from a student's first answer on the Lesson Host to a verified score in Schoology, and then the student's typed revision on the same path. Use it when you hold Lesson Host work and need to know which parts of the path already run, which are held, and what to reopen to check. It links to the rules; it does not restate them.

Traced December 3, 2026 against `main` of kvond/school-skills (commit `b3c6055`), kvond/lesson-host (commit `5ca0506`) and the School Workflow Hub. Line numbers are from those commits. Open pull requests 23 and 25 in kvond/school-skills change nothing about revisions; pull request 25 adds that a cycle with no day columns in Schoology waits for them.

## Three kinds of revision, kept apart

From Cycle 10 on, the destinations in this table are part columns of the cycle's one assignment ([Katherine's decision, December 16, 2026](#katherines-decision-december-16-2026)).

A follow-up is the question the Lesson Host posts under a student's answer. It is a feedback suggestion, not a revision. A revision is the student's own new text, saved by the student.

| Kind | Where it is saved | What it earns under current rules | Rule |
|---|---|---|---|
| Typed revision under a follow-up, called an inline revision | A row in `Biology answers`, tab `answers`, with Version `revision N`: Cycle 10 since 2026-12-21, [Cycle 09 since 2026-12-29](#cycle-09-typed-revisions-december-29-2026). Also in that cycle's private follow-up file, whose Protected JSON is never opened | Counted from those rows, each question once. Cycle 09 uses the existing `_S` score; Cycle 10+ uses the combined assignment's internal revision part, never a separate `_S` batch. A later cycle without such rows is held. | [vt-lesson-site 4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23) and the [Cycle 09 section](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision) |
| Typed revision on the page | A row in `Biology answers`, tab `answers`, with Version `revision N` | Completion points are one part of the score. For Cycle 09 and other pre-2026-12-16 separate-item lessons, use the existing `_S` score; from Cycle 10, write the revision part to CSV Upload and stage only the combined assignment score ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md#notes-and-revisions-add-into-one-score)). | [vt-lesson-site 4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23) |
| Paper or summative revision | Written on a printed Revision Paper, handed in, scanned into SCANS | Extra credit completion, 10 points by default, in the lesson's own Revision Paper column, `<lesson> · Revision Paper`, scored by the completion rule. Since 2026-12-10 the only Biology paper is the end-of-cycle growth paper, still extra credit. | [vt-lesson-site 4.15](../vt-lesson-site/SKILL.md#415-a-review-and-revision-page-ends-every-day-2026-11-20) and [4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23), [student-feedback](../student-feedback/SKILL.md), the [completion rule](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) |

Never count a follow-up, a page hint or a Revision Paper as a typed revision, and never let any revision change a first-answer day score.

## The chain

Status means: exists (runs today with its evidence), partly (the rule exists but a piece is missing), missing (no rule or no mechanism).

| Link | Status | Evidence | Owner | Reopen to verify |
|---|---|---|---|---|
| 1. A student's first Notes answers for a taught day become a separate Schoology score for that day. | Partly | The rule is written: count first answers per taught day, one per question, revisions never count, not started by the end of a taught day gets 0 (changed 2026-12-03), challenge questions count only if answered, one Schoology column per lesson day for Cycle 09 and older separate-item lessons (`skills/scheduled-school-work/lesson-host-to-schoology.md`). From Cycle 10, day points are part columns of the one combined assignment. Every save writes a `Biology answers` row with the header `ANSWERS_HEAD` and the Versions `first answer`, `first answer, saved again`, `revision N` (kvond/lesson-host `release/Code-golive-2026-11-23-answers-v3.gs` lines 762 to 765 and 1007 to 1012). The per-day question list with day and kind exists per cycle (kvond/lesson-host `lesson-site-backups/2026-12-01/serving-a7e56e33/questions/c09.json`). `scripts/revision_scores.py` computes the day score. The reader is verified: cloud runs open `Biology answers` through the Composio Google Sheets connection on her Red Clay account, verified December 3 and 4, 2026 (`skills/vt-lesson-site/SKILL.md`, **No access, no count**). | Claude Duet counts and stages; the existing Schoology API timer posts eligible batches. | `Biology answers` tab `answers`; applicable CSV Upload part/score column; Ready batches; then the exact section gradebook and Posted log by Batch ID. |
| 1a. First-answer credit does not wait for the revision. | Exists | "Revisions don't count here" (`lesson-host-to-schoology.md` line 40); "Count each required question once; revisions are not extra completed questions. Keep Notes and Revisions separate" (`skills/scheduled-school-work/SKILL.md` line 113); three grades kept separate (`skills/vt-lesson-site/SKILL.md` lines 323 to 327). The script produces day scores with or without any revision and its test proves it. | An AI | Run `scripts/revision_scores.py` with no revision input: every taught day still has its first-answer score. |
| 2. Each conceptual response gets a short, specific next step the student sees on the Lesson Host. | Exists for Cycle 09; missing for Cycle 10 and later | 36 Cycle 09 conceptual questions, 20 of them scored Notes questions, each have one authored follow-up (kvond/lesson-host `release/c09-conceptual-feedback/rubric.json`), 14 to 25 words, 34 of them two sentences, most pairing a focus with "Explain". They are specific to the question, not to what the student wrote (`REHEARSAL.md` line 8: "rule-based question-specific follow-ups, not personalized model inference"). The timer posts each one after 2:15 p.m. on a school day once its lesson day is taught (`server.in` lines 203 and 221) and the student sees it under the first answer as "Feedback: a follow-up question" with a revision box (`client.js` lines 26 and 28). An answer that already had feedback or a page revision is held with no follow-up (`server.in` line 123). Cycle 10 and later have no follow-ups: the live Cycle 10 page says feedback "comes after your teacher sends it" (kvond/lesson-host `lesson-site-backups/2026-11-24-live-v20261124085636/lessons/c10.html` line 308), and the AI feedback service that would code and answer later cycles is not built (`release/student-scores/README.md` line 42). | Lesson Host timer in Katherine's Red Clay account | Count rows under the header in `C09 Feedback`; never open Protected JSON. Katherine's Teacher View card "Cycle 09 feedback and revisions" shows posted, revised and held counts per section (`client.js` line 68). |
| 3. A saved student revision becomes a separate revision completion score. | Partly | **Since December 29, 2026 Cycle 09 inline revisions are countable `revision N` rows ([Cycle 09 typed revisions](#cycle-09-typed-revisions-december-29-2026)).** As traced December 3: Page revisions are countable rows (`Version` `revision N`). For Cycle 09 conceptual questions the page no longer offers its own revision box and shows the follow-up box instead (kvond/lesson-host `release/c09-conceptual-feedback/build.py` lines 25 and 27), so Cycle 09 typed revisions are inline. An inline revision is saved only in Protected JSON (`server.in` line 290); the follow-up file has three columns, Receipt key, Student index and Protected JSON (`server.in` line 8), and `skills/vt-lesson-site/SKILL.md` lines 253 to 255 say not to look for or count it. No AI-readable signal counts inline revisions today. No code computed a revision completion score until this branch: the Cycle 09 teacher page computes a value for a column it holds in `REV_COL`, titled with the cycle name and `Summative Revisions`, but leaves it out of its CSV because "Revisions go into Infinite Campus separately" (kvond/lesson-host `lesson-site-backups/2026-12-01/c09-question-list/serving-c09-1005ef2a.html` lines 1368 and 1376), a route retired November 19 and 28. `scripts/revision_scores.py` now counts typed revisions per student per day, one per question, and scores each lesson day it is given a typed-revision column for. | An AI counts. | `Biology answers` rows with Version `revision N`, inline revisions included for Cycle 09 and Cycle 10. |
| 4. The revision score is read back in Schoology. | Partly | `lh_revision.staged` through `lh_revision.posted` distinguishes legacy `_S` work from Cycle 10+ combined-assignment scores. No Cycle 10+ revision part is a separate Schoology assignment: only the combined score is posted. The existing timer's readback and receipt contract applies to posted batches. | Claude Duet stages; the API timer posts and records the Posted log; UD Chrome does not import. | The exact section gradebook assignment, matching Posted log Batch ID, and all intended cells read back. |

## How to run the counts

`scripts/revision_scores.py` reads a CSV export of `Biology answers` tab `answers`, the lesson's question list `questions/<unit>.json`, the taught days from the Agenda, and each taught day's points possible read from its Schoology assignment. It writes first-answer day scores and, separately, typed-revision scores per lesson day. In the per-day mode, a lesson day's typed revisions are scored only when both `--revision-points` and `--revision-column` name that day as `DAY=VALUE`; every other day stays marked `held: no typed-revision column given for this day`. Name a day only on the sweep a day after its first-answer scores were staged, and only once its typed-revision column exists in Schoology. Inline revision counts can be supplied only as a three-column file (Unique User ID, Response code, Inline revisions); the script refuses any file with text or other columns.

Since December 10, 2026, Biology passes `--cycle-revision-points` and `--cycle-revision-column` instead, and the script writes one more table, `cycle-s-revision-completion.csv`, with one score per student for the cycle; the per-day rows then carry counts only. For Cycle 09 or other lessons made before December 16 with separate Schoology items, the mapped target is the existing `_S` assignment and the default question denominator applies. From Cycle 10 on, pass `--cycle-revision-of answered` and the applicable rubric codes as `--conceptual`; the mapped target is the combined assignment's revision part column in CSV Upload, and only the combined assignment score is staged for the timer. It refuses the per-day pair and the cycle pair together.

Write the output only to approved private school storage. It holds student IDs and scores, so it never goes to GitHub, and the script refuses to write inside a git folder. Staging the day scores into `Schoology CSV Upload` and Ready batches stays the sweep's job under [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging); the higher score is kept there, as [the route](../scheduled-school-work/lesson-host-to-schoology.md#the-steps) step 4 says.

## Cycle 10 typed revisions, December 21, 2026

Katherine, December 21, 2026: "Start the fix", so that the revisions Biology students type on the Lesson Host count toward the 30 revision points of the [70/30 split](../scheduled-school-work/one-assignment-per-lesson.md#how-the-parts-make-the-100).

- **What was broken.** On Cycle 10 every typed revision is the one saved in the box under a follow-up: the page shows no other revision box for those questions. The Lesson Host saved it only in the private follow-up ledger, so `Biology answers` had no Cycle 10 revision rows and every Cycle 10 score was the notes share only.
- **The fix.** The Lesson Host now also writes each revision saved under a follow-up as a `revision N` row in `Biology answers`, the same as a page revision, and the owner-only `rebuildC10FollowupRevisionRows()` added rows for the revisions saved before ([kvond/lesson-host release/c10-followup-revisions](https://github.com/kvond/lesson-host/tree/main/release/c10-followup-revisions)). This is the [proposed change](#proposed-lesson-host-change-for-inline-revisions) below, built for Cycle 10. Cycle 09 got the same change on December 29 (next section).
- **How the run counts them.** Count `revision N` rows for unit `c10` like any typed revision: completion, each question once, never re-scoring a first answer. Run `scripts/revision_scores.py` with `--cycle-revision-points 30 --cycle-revision-of answered`, the cycle's revision part column as `--cycle-revision-column`, and the rubric codes of [lesson-host release/c10-conceptual-feedback/rubric.json](https://github.com/kvond/lesson-host/blob/main/release/c10-conceptual-feedback/rubric.json) as `--conceptual`. Revision points = 30 × questions revised ÷ questions answered in scope, since every answered question in scope gets a follow-up to revise under. Add those points to the notes points for the one `Cycle 10 · Enzymes` score, and keep the higher score only against what Schoology already holds.
- **Live check.** Before counting, check `Biology answers` has `c10` rows with Version `revision 1`. If a student says they revised and no row is there, the owner reruns `rebuildC10FollowupRevisionRows()`; a second run adds only what is missing.

## Cycle 09 typed revisions, December 29, 2026

Katherine, December 28, 2026: "This needs to be fixed". She approved the release on December 29, and it went live that day as Version 17 ([kvond/lesson-host release/c09-followup-revisions](https://github.com/kvond/lesson-host/tree/main/release/c09-followup-revisions)).

- **What changed.** Each revision saved under a Cycle 09 follow-up is now also a `revision N` row in `Biology answers`, as on Cycle 10. The owner's one-time `rebuildC09FollowupRevisionRows()` added the 20 saved before: `c09` rows with Version `revision 1` went from 1 to 21, and a second run added none.
- **The hold is lifted.** `Held: inline revisions not countable` no longer applies to Cycle 09. The next end-of-cycle run writes the held Cycle 09 growth-and-writing papers and stages the `_S` revision completion batch from the `revision N` rows, under [her December 10 decision](#katherines-decision-december-10-2026): existing `_S` assignment, default question denominator, higher score kept, and no typed revision stays blank, never 0.
- **Do not count twice.** Never also pass `--inline-revisions` for Cycle 09 or Cycle 10. Protected JSON is still never opened.
- **Live check.** Before counting, check `Biology answers` has `c09` rows with Version `revision 1`. If a student says they revised and no row is there, the owner reruns `rebuildC09FollowupRevisionRows()`; a second run adds only what is missing.

## Katherine's decision, December 16, 2026

From Cycle 10 on, every graded part of a Biology cycle goes into one Schoology assignment, `Cycle NN · <title>`, 100 points, Formative (Katherine, December 16, 2026: "From cycle 10 forward all assignments will be merged into 1 , and be worth 100 formative points"). The cycle's typed revisions and its Revision Paper are parts of that score, in part columns of the CSV Upload, not in a `_S` or `Cycle NN · Revision Paper` column. How the parts add up: [one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md). The cycle's typed-revision points are added to its notes days' points, never in place of them (Katherine, December 18, 2026: "so I am combining notes and revision of notes into ONE score so I want to add notes AND revisions together for points"; [notes and revisions add](../scheduled-school-work/one-assignment-per-lesson.md#notes-and-revisions-add-into-one-score)). The table above and the December 10 decision below still hold for Cycle 09.

## Katherine's decision, December 10, 2026

Her December 10 decision applied to the then-existing separate-item route: "but now whatever revisions they do for all wuestions are a completion score for _S then the only papers that need to be printed is the conceptual growth and writing growth ones"; she approved that the end-of-cycle growth papers score as extra credit, the way growth papers score now, so a student who skips one loses nothing. From Cycle 10 on, the December 16 one-assignment rule supersedes the separate `_S` destination.

This replaces the December 3 per-day typed-revision columns below for Biology:

1. **Legacy separate-item route only.** For Cycle 09 and other lessons made before December 16, one typed-revision score per student and cycle goes in its existing `_S` assignment. Every question counts, not only the one a paper would target. Score = points possible read from that `_S` assignment × questions revised ÷ questions in scope over taught days, counting a challenge question only if the student answered it and each question once. No typed revision stays blank, never 0. Run `scripts/revision_scores.py` with `--cycle-revision-points` and `--cycle-revision-column`. This is not the Cycle 10+ route.
2. **When.** Staged in the same first feedback run after the cycle's last taught day that writes the end-of-cycle growth papers ([student-feedback](../student-feedback/SKILL.md#biology-on-site-2026-12-10)), in its own batch. A later revision may raise it under the higher-score rule, never lower it. It never changes a first-answer day score.
3. **Mapping.** For a legacy separate-item lesson, the existing `_S` assignment title is the mapping; if it has no verified mapping, hold it as `Held: no _S mapping`. For Cycle 10+, use the one assignment's exact name and its revision part column in CSV Upload; never create or target a separate `_S` assignment. Add one line to Waiting on you when the mapping is not verified.
4. **Inline revisions.** Count them from their `revision N` rows: Cycle 10 since December 21 and Cycle 09 since [December 29, 2026](#cycle-09-typed-revisions-december-29-2026). A later cycle whose inline revisions have no such rows is held as `Held: inline revisions not countable`, so no student is scored low for revisions the AI cannot read.
5. **Papers.** The only printed Biology paper is the end-of-cycle conceptual growth and writing growth paper. For legacy separate-item lessons it scores as extra credit in the cycle's Revision Paper column; from Cycle 10 on it is part of the combined assignment rule. It is never routed to a Cycle 10+ `_S` assignment.

## Katherine's decision, December 3, 2026

Replaced for Biology typed revisions by [her December 10 decision](#katherines-decision-december-10-2026); kept as the record.

On December 3, 2026, in Executive, her Claude Duet main chat, Katherine answered the typed-revision question and the Revision Paper question in three messages:

- "lets grade per day for lesson host"
- "then paper extra credits as discussed"
- "revisions would be a day later"

What the Grading Manager does with them:

1. **Typed revisions score per lesson day.** Each lesson day gets its own extra credit typed-revision column beside its first-answer column. Score = points possible × that day's conceptual questions the student revised ÷ that day's conceptual questions, counting a challenge question only if the student answered it, and each question once. No typed revision yet stays blank, never 0.
2. **A day later.** A lesson day's typed-revision score is staged on the morning sweep the next school day after that day's first-answer scores were staged. It is its own batch, its own import and its own gradebook readback, and it never changes the first-answer score. A later revision may raise the score under the higher-score rule, never lower it.
3. **Revision Papers are extra credit.** A returned Revision Paper scores in the lesson's own extra credit column by the completion rule: estimate the share of the revision the student completed and multiply by the points possible, rounded. Completion, not correctness; a returned page with nothing written scores 0, and a scan that cannot be read is held. This follows the Biology writing report's existing label, "10 pts summative extra credit".

Defaults chosen where her words did not say, each of which she can change:

- **Column titles:** `Cycle NN · <title> (Day N) · Typed revisions` beside each day column, and `<lesson> · Revision Paper` for the paper. These are the names to give new assignments. Once an assignment exists, its exact Schoology title is the mapping, whatever it is called, as [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) says.
- **Points:** always read from the Schoology assignment. When the assignment is created, set it as extra credit worth 10 points, mirroring Notes completion out of 10 and the paper revision's 10 points in her November 20 and 23 words.
- **Missing column:** if the Schoology assignment does not exist yet, the batch is held as `Held: no typed-revision column` or `Held: no Revision Paper column` and the run says which day or lesson. Nothing is invented in its place.

Known effect: a lesson day has few conceptual questions, for example 6 on Cycle 09 Day 3, so one revision moves that day's score a lot. Cycle 09 typed revisions are inline and are countable since [December 29, 2026](#cycle-09-typed-revisions-december-29-2026).

## What is not established

1. **A countable inline revision.** Established: live for Cycle 10 since December 21, 2026 ([Cycle 10 typed revisions](#cycle-10-typed-revisions-december-21-2026)) and for Cycle 09 since December 29, 2026 ([Cycle 09 typed revisions](#cycle-09-typed-revisions-december-29-2026)).
2. **Rounding a day score.** Answered Katherine, December 9, 2026, choosing "Round them": "1": a day score is rounded to the nearest tenth when it is staged, never cut off. The script still writes two decimal places so nothing is lost before staging.
3. **Answer-specific next steps and later cycles.** Follow-ups are written per question, not per answer, and exist only for Cycle 09. Answer-specific follow-ups would need the AI feedback service of [4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23) and [4.22](../vt-lesson-site/SKILL.md#422-code-lesson-host-answers-by-critical-aspect-2026-12-02), which is not built.

## Proposed Lesson Host change for inline revisions

**Built and live:** Cycle 10 on December 21, 2026 and Cycle 09 on December 29, 2026. Kept as the record of the proposal; the text below describes the gap before those releases. What was built is in [kvond/lesson-host release/c09-followup-revisions](https://github.com/kvond/lesson-host/tree/main/release/c09-followup-revisions), where the repair function is named `rebuildC09FollowupRevisionRows()`.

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
