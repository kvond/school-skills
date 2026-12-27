# Known fixes for Loop 2

Problems that have already happened in Loop 2 (take in work, give feedback, revise, grade), the fix that resolved each, and one check the next AI runs to make sure it has not come back. Newest first.

Every entry here was seen in a pull request, a skill or a dated record. Nothing is imagined. Counts only: no student names, IDs, scores or private links. Individual student problems never go here; they go to the private records listed in [Where an individual problem goes](SKILL.md#where-an-individual-problem-goes).

An entry whose fix is still in an open pull request says so. Until that pull request merges, the fix is proposed, not live.

## Posted scores left the posting records behind

- **Date:** seen December 18 to 21, 2026 (overnight reviews of December 19, 20 and 21); records caught up December 22, 2026.
- **What went wrong:** Scores posted from Katherine's messages, in the Chrome gradebook and through the Schoology API, left their records half done: 11 batches from December 21 had no **Posted log** rows, the **Ready batches** rows for two December 19 batches were written over by later batches, two more read a bare `Posted`, 14 **Submission audit** rows still read `Ready` days after posting, some Posted at cells had turned into date numbers, and the **Posted** tab showed #REF! because typed rows sat under its list. The rules already said to write these records; nothing caught a run that skipped them.
- **What fixed it:** The records were caught up from the Runs rows on December 22, 2026, and the Posted tab's counts became formulas, so it never needs a refresh. The existing API timer writes the gradebook readback, Posted log, batch Status and Submission audit receipts for its own posts; the 2:15 browser closure ends by reconciling missing receipts from the run that posted them, without posting scores ([intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), [Close the records](../schoology-interface/SKILL.md#6-the-afternoon-chrome-closure), step 8). Proposed in this pull request; pending merge.
- **How the next AI checks:** Reopen **Ready batches**, the **Posted log** and **Submission audit**. Every Ready batches Status that starts `Posted` has a time and a Posted log row with the same Batch ID; no Submission audit Status reads `Ready (batch <id>)` for a batch that has settled; every Posted log Posted at cell is text; the Posted tab's row 11 shows postings, not #REF!. The latest closure's Runs row counts `Records closed`.

## A cycle had no Schoology day columns for its Lesson Host scores

- **Date:** seen and decided December 3, 2026.
- **What went wrong:** Cycle 10's gradebook had only its single notes column and its single summative column, so the Lesson Host route had no day column to put day scores in. Putting them in the single column would have mixed days.
- **What fixed it:** Katherine, December 3, 2026: "Wait for day columns." Lesson Host scores for a cycle with no day columns are held until the columns exist. Merged December 3, 2026 in [PR #25](https://github.com/kvond/school-skills/pull/25), in the [Schoology columns](../scheduled-school-work/lesson-host-to-schoology.md#schoology-columns) section of the Lesson Host route.
- **How the next AI checks:** Before staging any Lesson Host score, reopen that section's Schoology gradebook and find a column named like `Cycle NN · <title> (Day N)` for each day being scored. If none exists, the cycle's **Ready batches** row must read `Held: <reason>` naming the missing day column, and the CSV Upload must have no Lesson Host score in the cycle's single `_F` or `_S` column. Since December 16, 2026 this check is for Cycle 09 only: from Cycle 10 on, look instead for the cycle's one 100-point `Cycle NN · <title>` assignment ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md)).

## A run started from her message typed scores straight into the gradebook

- **Date:** seen December 3, 2026.
- **What went wrong:** A run started from Katherine's message, not from the sweep, graded work and typed two scores straight into a Schoology gradebook cell. Nothing went to the CSV Upload or **Ready batches**, no **Posted log** row was written, and only sweeps updated the **Last run date** row.
- **What fixed it:** Every run that scores anything writes each score to the CSV Upload and a **Ready batches** row in the same run, before anything touches Schoology, and scores reach Schoology only by CSV import (Katherine, December 3, 2026: "as soon as something's graded, it should go in those two places"). Merged December 3, 2026 in [PR #23](https://github.com/kvond/school-skills/pull/23), at the top of [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging).
- **How the next AI checks:** Reopen the **Posted log** for the period being checked. Every row with Rows posted above `0` has a **Ready batches** row with the same Batch ID whose Created time is earlier than its Posted at time. A score in the Schoology gradebook with no matching CSV Upload cell and no Ready batches row was typed by hand: report it as this problem recurring.

## The Submission audit tab did not exist

- **Date:** seen and fixed December 3, 2026.
- **What went wrong:** The afternoon Chrome run and the sweep were told to write rows to a **Submission audit** tab that did not exist in the Grading Checklist, and no skill named its columns.
- **What fixed it:** The tab was made on December 3, 2026, and its columns are listed in order in [schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-run), step 2 ([PR #21](https://github.com/kvond/school-skills/pull/21)).
- **How the next AI checks:** Reopen the Grading Checklist. The **Submission audit** tab exists and its header row matches the column list in §6 step 2, in that order. After the latest Chrome run there are `Turned in` rows from it, and after the latest sweep there is one `Sweep run` row.

## Cycle 09 scores went into Schoology by hand from the teacher page

- **Date:** seen December 2, 2026; fixed December 3, 2026.
- **What went wrong:** Cycle 09 scores were typed into Schoology from the Lesson Host teacher page's Schoology tab, outside any route. That tab counts days not yet taught, so a student who had done every taught day showed 8.1 of 10 after Day 2. Its "already in Schoology" check used test IDs, so it never kept a higher score. 13 students who had not started got 0, and no **Posted log** row was written.
- **What fixed it:** One written route from the answers sheet into Schoology: taught days only, the higher score is kept, a **Ready batches** row, the Chrome import, and a **Posted log** row. See [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md) and its section [Why not a snapshot of the teacher page](../scheduled-school-work/lesson-host-to-schoology.md#why-not-a-snapshot-of-the-teacher-page) ([PR #19](https://github.com/kvond/school-skills/pull/19)).
- **How the next AI checks:** Open the latest Lesson Host **Ready batches** row and the Agenda. The batch names only `(Day N)` columns for days the Agenda shows as already taught, and in the CSV Upload every student with no saved first answer for a taught day shows 0 (Katherine, December 3, 2026). Its Batch ID has a **Posted log** row once posted.

## Skills still timed the import after an earlier sweep

- **Date:** seen and fixed December 3, 2026.
- **What went wrong:** The skills said the afternoon Chrome run starts after a 1:57 p.m. sweep, and the receipt rule still named a Sunday 2:30 a.m. sweep, while Katherine runs one sweep a day at 2:15 p.m.
- **What fixed it:** The sweep runs once each weekday at 2:15 p.m. (Katherine, December 3, 2026: "at 2:15, just one time"), and the Chrome run starts when she taps Go on that sweep's alert ([PR #16](https://github.com/kvond/school-skills/pull/16); intake steps 5 and 6 of [scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)). Changed December 5, 2026: the Chrome run now starts at 2:30 p.m. on school days with no Go tap (Katherine: "there should be no need for a GO if school claude is handling it").
- **How the next AI checks:** Search `skills/` and `prompts/` in this repository for `1:57` and `2:30 a.m.`. Any match outside a dated history line is this problem recurring. The last known leftover, the retired banner at the top of `prompts/school-ai-workflow/schoology-import-csv.md`, was changed to 2:15 p.m. in the pull request that added this page.

## Skills gave Schoology jobs to a retired worker

- **Date:** seen and fixed December 3, 2026.
- **What went wrong:** Skills and prompts named School Claude as the worker for reading Schoology, due dates and gradebook imports after it stopped running school jobs.
- **What fixed it:** No skill gives School Claude a job. Reading turned-in work, due dates and the import are one afternoon Chrome run by Claude Duet in Katherine's UD Chrome, started by her Go tap ([PR #15](https://github.com/kvond/school-skills/pull/15); [schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-run)). Changed December 5, 2026: skills name the runner as an AI, not a named worker, and School Claude may run it again as one of those AIs (Katherine: "school claude does come back but not as school claude on the map - it should be AI"); the run starts at 2:30 p.m. on school days with no Go tap.
- **How the next AI checks:** Search `skills/` for `School Claude`. Every match must be a dated history line, a quote of Katherine, her December 7, 2026 "for now" assignment of the 2:30 run to School Claude in her school (Red Clay) Chrome on either machine, which moved to UD Chrome on her work computer on December 10, 2026 (`UD Chrome` matches are current), or a Lesson Host label (Status `for School Claude`, School Claude mode) on a line that also names UD Chrome as the doer. A label line that gives the work to School Claude, or names no doer, fails. The **Posted by** cell of every **Posted log** row names the AI that ran the import and the Chrome it used.

## Written work sat at 0 or blank because no rule named it

- **Date:** seen and fixed December 3, 2026.
- **What went wrong:** The sweep had scoring rules only for Biology Lesson Host and for notes, so worksheets, case studies and other written work sat at 0 or blank in Schoology.
- **What fixed it:** Anything that is not Lesson Host or notes is a completion score that estimates how much of the work was done (Katherine, December 3, 2026: "anything not the lesson host or notes is a completion score"). See the completion paragraphs at the top of [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) ([PR #14](https://github.com/kvond/school-skills/pull/14)).
- **How the next AI checks:** Reopen the **Submission audit** tab. No `Turned in` row for an assignment whose name does not end in `_F` or `_S` still reads `Waiting for sweep` after a later sweep's `Sweep run` row. Each such item is either in a Ready batch or held with a named reason in that sweep's **Sweep receipts** Needs check detail.

## Lesson Host follow-ups posted on days off and for days not yet taught

- **Date:** seen and fixed in code December 3, 2026.
- **What went wrong:** The Cycle 09 follow-up timer posted on any weekday from 2:15 to 2:59 p.m., including holidays and snow days, and posted Day 2 and Day 3 follow-ups for answers students had saved before those days were taught.
- **What fixed it:** The timer posts only on a school day, and only for questions whose lesson day has been taught; an answer saved ahead waits for its day. Merged in the private Lesson Host repository, [lesson-host PR #7](https://github.com/kvond/lesson-host/pull/7). Going live needs the rebuilt script installed in the Red Clay Apps Script project; this page does not establish that it is live.
- **How the next AI checks:** In `kvond/lesson-host`, run `node release/c09-conceptual-feedback/test.cjs` and see it pass, then compare the live script with the merged build using the live version check kept next to the backups. If the live script is older, the problem can still happen; report the install as the open step.

## The sweep could not check Lesson Host feedback

- **Date:** seen December 2, 2026 (the 7:57 p.m. sweep); fixed December 3, 2026.
- **What went wrong:** The skill did not say which sheet holds saved Lesson Host answers and which holds posted follow-ups, so the sweep could not check them.
- **What fixed it:** The Cycle 09 section names both files, their tabs and what to count, and says the column `Feedback shown after this version` is the page's own save-time hints, never posted follow-ups. See [Cycle 09 Biology Lesson Host: feedback and inline revision](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision) ([PR #11](https://github.com/kvond/school-skills/pull/11)).
- **How the next AI checks:** Reopen the latest **Sweep receipts** row. Its Notes either count rows from `Biology answers`, tab `answers`, and from tab `C09 Feedback`, or name the file it could not open with Result `partial`. No count of posted follow-ups comes from the `Feedback shown after this version` column.

## Nothing recorded whether a staged batch reached Schoology

- **Date:** seen November 29, 2026 (read-only inspection recorded in the Hub repository); fixed December 2, 2026.
- **What went wrong:** Staged scores and an exported section CSV existed, but no batch was recorded as posted anywhere, and the old record that should have shown it read from a workbook that no longer existed. Ready also stayed on batches already in Schoology, and the sweep did not keep the **Last run date** row current.
- **What fixed it:** Every import, including one that fails or stops before Confirm, writes a **Posted log** row and sets the batch's Status in **Ready batches**; Ready means waiting and nothing else; each sweep writes a **Sweep receipts** row and keeps today's **Last run date** row ([PR #6](https://github.com/kvond/school-skills/pull/6); intake steps 5 and 7 of [scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)). Schoology is the one grade destination and no AI writes to Infinite Campus (Working Agreement 17).
- **How the next AI checks:** Reopen **Ready batches** and the **Posted log**. No row whose Status is exactly `Ready` has a Batch ID that also appears in the Posted log with Rows posted above `0`. Each school day with a Chrome run has at least one Posted log row, with Batch ID `none` when there was no batch.

## Small formatting differences held scores

- **Date:** seen and fixed December 2, 2026.
- **What went wrong:** A trailing period such as `85.` held a score, so it never reached a Ready batch.
- **What fixed it:** The sweep cleans small formatting differences itself, writes the cleaned number back, reads it back and notes the bypass in the receipt; it holds a score only when its meaning is unclear (Katherine, December 2, 2026). See step 4 of [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) ([PR #3](https://github.com/kvond/school-skills/pull/3)).
- **How the next AI checks:** Reopen the latest **Sweep receipts** row. Needs check detail lists no hold whose reason is a leading or trailing period, stray spaces, a trailing `%` or a cell number format; any such cleaning appears in Notes as a bypass with a count.

## A summative column was read as a feedback column

- **Date:** seen November 29, 2026; settled the same day.
- **What went wrong:** One report read an assignment ending in `_S` as Feedback while the Grading Checklist called it Revision, so the score component could have gone to the wrong column.
- **What fixed it:** Katherine, November 29, 2026: `_S` identifies the summative version of a lesson; the suffix alone never maps Revision, Feedback or extra credit (first recorded in the Hub's grading rules; this line is now the record, so no run reads the Hub, 2026-12-09). Points and columns come from the Schoology assignment itself ([intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), Points).
- **How the next AI checks:** For any batch into an `_S` column, the **Ready batches** Assignment cell carries the exact Schoology assignment name as read in that section, and the Submission audit row shows its points possible as read in Schoology, not inferred from the suffix.

## Adding an entry

When a Loop 2 problem is fixed, add one entry to this page in the same pull request as the fix. Put it at the top, under a short title, with these four fields:

1. **Date:** when it was seen and when it was fixed.
2. **What went wrong:** what happened, in counts only, with Katherine's date and words where she gave them.
3. **What fixed it:** the rule or code that fixed it, with a link to the pull request and the skill section.
4. **How the next AI checks:** one concrete check that names what to reopen and what it must show.

Individual student problems never go on this page. A held score, an unreadable file or an unmatched scan for one student goes to the private records in [Where an individual problem goes](SKILL.md#where-an-individual-problem-goes). Only the reusable fix, with no student details, comes here.
