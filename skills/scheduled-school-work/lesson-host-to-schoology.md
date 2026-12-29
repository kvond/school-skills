# Lesson Host grades into Schoology

The one route for Biology Lesson Host notes grades, Cycle 09 and every cycle after it. From Cycle 10 on, the day scores are parts of [one assignment per cycle](#one-assignment-per-cycle-from-cycle-10-on). It is part of the [intake and CSV staging](SKILL.md#schoology-submission-intake-and-csv-staging) section, step 2. Everything in that section still holds.

Why it exists (Katherine, December 3, 2026): "It doesn't look like they went in accurately at all yesterday" and "make sure that the biology lesson host hands over what the teacher page holds for any cycle ... however we agree to get it from the lesson host into Schoology."

## The rules

- **Score only days already taught.** A day the Agenda has not reached yet counts for nothing.
- **Not started by the end of the day it was taught gets 0** (Katherine, December 3, 2026: "if something was assigned and not done by the end of the day put 0s in right away all classes"). A student with no saved notes answer for a taught day gets 0, and a later answer replaces it. This replaces the earlier "not started stays blank" rule ([intake section](SKILL.md#schoology-submission-intake-and-csv-staging)).
- **Never lower a score already in Schoology.** Keep the higher one.
- **The existing Schoology API timer is the only score poster.** It writes a Posted log row for each posted batch; no grade goes into Schoology any other way, including typed by hand. An empty timer pass is verified by today's Last run date readback. A posted batch requires every intended gradebook cell read back and a Posted log row with the same Batch ID.
- **Every score goes to the CSV Upload and the Grading Checklist as soon as it is graded** ([intake section](SKILL.md#schoology-submission-intake-and-csv-staging), Katherine, December 3, 2026). From Cycle 10 on, a day score goes to its part column, and only the combined score is imported.
- **Change no scores while reading.** Reading the teacher page, the answers sheet or Schoology changes nothing.

## One assignment per cycle, from Cycle 10 on

From Cycle 10 on, each Biology cycle is one 100-point Formative Schoology assignment, `Cycle NN · <title>`, and every graded part of the cycle goes into it (Katherine, December 16, 2026: "From cycle 10 forward all assignments will be merged into 1 , and be worth 100 formative points"; "do it for ALL assignments moving forward in all classes"). The rule, for all classes, is [one assignment per lesson](one-assignment-per-lesson.md). For Biology:

- The notes part is 70 points, shared over the taught days' scored questions; the typed revisions are the other 30 ([70/30 split](one-assignment-per-lesson.md#how-the-parts-make-the-100), Katherine, December 21, 2026). Before that, each taught day was a 10-point part.
- Typed revisions and the end-of-cycle Revision Paper are parts too, not `_S` or `Cycle NN · Revision Paper` columns. Typed revisions are the `revision N` rows in `Biology answers`; the ones typed under a follow-up are written there too, for Cycle 10 since 2026-12-21 and for Cycle 09, which still scores in `_S`, since 2026-12-29 ([Cycle 10 typed revisions](../grading-manager/biology-revision-path.md#cycle-10-typed-revisions-december-21-2026)).
- The typed-revision points are added to the notes days' points in the one score (Katherine, December 18, 2026: "so I am combining notes and revision of notes into ONE score so I want to add notes AND revisions together for points"). A revision never replaces or re-scores a day score ([notes and revisions add](one-assignment-per-lesson.md#notes-and-revisions-add-into-one-score)).
- Cycle 09 keeps its day columns and the rest of this page as it was.

## Schoology columns

**One Schoology column per lesson day, Cycle 09 only** (Katherine, December 3, 2026: "one column per day - I started this with cycle 9"). From Cycle 10 on, [one assignment per cycle](#one-assignment-per-cycle-from-cycle-10-on) replaces this section, the Cycle 10 lines in it included.

- Names: `Cycle NN · <title> (Day 1)`, `(Day 2)`, `(Day 3)`, one for each day the cycle has.
- Each day scores on its own: that day's scored notes questions only.
- A day gets a score only once it has been taught.
- **No day columns yet: wait.** For the legacy Cycle 09 day assignments, hold Lesson Host scores until the exact day assignments exist; never put them in an `_F` or `_S` assignment instead. From Cycle 10, the one-per-lesson rule governs: do not create or import separate day, `_F`, `_S`, or Revision Paper columns; parts stay in CSV Upload and only the combined assignment score is posted ([one assignment per lesson](one-assignment-per-lesson.md)).
- **Who makes assignments:** UD Chrome's daily Schoology check creates only the assignments required by the Agenda under [schoology-interface §2](../schoology-interface/SKILL.md#2-the-daily-check-apply-the-changes). For Cycle 09, that includes each missing `Cycle NN · <title> (Day N)` assignment and any explicitly authorized legacy Revision Paper assignment. From Cycle 10 on, create only the one 100-point assignment named `Cycle NN · <title>`; never create a Schoology assignment for an internal part column. Typed revisions use an existing `_S` only for legacy separate-item work made before December 16, 2026; from Cycle 10 they add to the combined score, never `_S`. Reopen created assignments and their due dates.

For Cycle 09, points possible always come from the Schoology assignment itself, never from this page. From Cycle 10 on, each notes day is a 10-point part of the 100.

## The steps

From Cycle 10 on, step 3 writes each day score to its part column in the CSV Upload, and steps 5 and 6 stage and import only the combined `Cycle NN · <title>` score, as work comes in and again at the cycle's due date with its zeros ([one assignment per lesson](one-assignment-per-lesson.md#when-it-posts)).

1. **Students answer on Lesson Host.**
   - Who: students. Owner: biology-lesson-host.
   - Where: every save writes one row to the `Biology answers` sheet, tab `answers`, in Red Clay Drive. It is the same data the teacher page shows.
   - When: during and after class.

2. **Lesson Host keeps the list of scored questions per day.**
   - Who: biology-lesson-host, once per cycle, before that cycle is taught.
   - Where: the cycle's lesson page. Each scored notes question has a response code that starts `NOTES:` and a day.
   - When: before the cycle's first class. Until a cycle has this list, its Lesson Host grades are held.

3. **The morning sweep counts answers.**
   - Who: the sweep. Owner: school-system-map.
   - Where: reads `Biology answers`. Reads the Agenda for which days of the cycle have been taught.
   - How: for each student and each taught day, count first answers to that day's scored `NOTES:` questions, one per question. Revisions don't count here, and neither does a first answer that pastes the question back or says "idk" ([student-feedback, 2026-12-17](../student-feedback/SKILL.md#not-an-answer-2026-12-17)). A row with a blank Day takes its day from the scored-question list in step 2.
   - Day score = that day's points possible × answered ÷ that day's scored questions. Round it to the nearest tenth, never cut it off: 14.29 is 14.3 (Katherine, December 9, 2026, choosing "Round them": "1"). Challenge questions count only if answered: an unanswered one is left out of that day's total.
   - The morning sweep counts a lesson day taught on an earlier school day as ended, so a student has until the next morning's sweep to save a first answer (2026-12-10: the sweep moved from 2:15 p.m. to the morning, Katherine, December 9, 2026: "1 split"; it used to count a day taught that same day). A day taught today is not ended yet. A student with no first answer to any of that day's scored questions gets 0 for the day, including a student with no row in the sheet at all (taken from the section's roster in the CSV Upload). If the answers sheet can't be read, stage no zeros.
   - When: the one weekday intake sweep, in the Loop 2 cloud run at 6:30 a.m. on weekdays (Katherine, 2026-12-10)

4. **The higher score is kept.**
   - Who: Duet stages the score; the existing API timer applies the no-lowering rule when posting.
   - Where: the sweep compares with the value already in that `Schoology CSV Upload` column. The timer reads the staged column and current gradebook value.
   - How: keep the higher one, and leave out any row that would lower a score. An existing 0 is a placeholder and gets replaced. If the scales differ and it can't tell which is higher, hold that score. From Cycle 10 on, compare the cycle's combined score with the score Schoology holds; never compare the notes part with the revision part, which add.

5. **The sweep stages a Ready batch.**
   - Who: the sweep. Owner: school-system-map.
   - Where: one column in the `Schoology CSV Upload` sheet per Schoology assignment, titled with its exact name. One batch per section on the **Ready batches** tab of the Grading Checklist.
   - Check before `Ready`: the batch covers the whole section. Each student on the section's roster in the CSV Upload has a cell for each taught day, a score or a 0. A student the answers sheet shows with answers for a day but no cell is a gap (the December 8, 2026 sweep left three): stage that score when the student matches the roster for sure; otherwise hold only that student's cells, stage the rest, and count the holds in the receipt, with no names. Every Unique User ID must be a Schoology Unique User ID ([intake step 4](SKILL.md#schoology-submission-intake-and-csv-staging)).
   - When: same morning run. It writes the **Sweep receipts** row and updates **Last run date**.

6. **The existing Schoology API timer posts it.**
   - Who: `loop2PostReadyBatches`, the existing Red Clay Apps Script timer; Duet remains the sole grading, feedback and staging owner.
   - Where: the exact assignment and section in Schoology, with the batch's Posted log and Last run date receipts.
   - How: the timer posts only eligible validated Ready batches, does not lower a score or overwrite an excused cell, reads back posted cells, writes the matching Posted log Batch ID and updates batch status. An empty pass has no Posted log row and is verified through Last run date. See the [timer procedure](../../scripts/schoology-api/README.md#the-7-am-timer-and-the-3-pm-backup).
   - When: in its existing weekday 7 a.m. run and independent 3:00–3:30 p.m. backup. UD Chrome's 2:35 closure is browser-only; if a batch remains Ready after the backup, Duet reconciles it. No timer is added; the afternoon pass moved to about 3:00 p.m. on December 28, 2026 (Katherine, 2026-12-28: "keep same day zeros").

7. **Katherine looks it over.**
   - Who: Katherine, on the teacher page. Owner: biology-lesson-host. No step here reads from or writes to the Teaching Hub (Katherine, December 9, 2026).
   - When: after the timer's posted-batch receipts are verified.

## Why not a snapshot of the teacher page

The teacher page's Schoology tab is for looking, not importing. As of December 3, 2026:

- It counts all of a cycle's days, so after Day 2 a student who did everything gets 8.1 of 10.
- Its "already in Schoology" check uses test IDs, so it never keeps a higher score.
- Cycles 11 to 20 make no grade there.

On December 2, scores from that tab went into Schoology by hand, outside this route. 13 students who had not started got 0 typed by hand, and no Posted log row was written. Those zeros now come through this route. This route replaces that.

When biology-lesson-host releases a teacher page that counts only taught days and reads Schoology, this page can be updated to use it.
