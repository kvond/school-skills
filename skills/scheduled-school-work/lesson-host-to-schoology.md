# Lesson Host grades into Schoology

The one route for Biology Lesson Host notes grades, Cycle 09 and every cycle after it. From Cycle 10 on, the day scores are parts of [one assignment per cycle](#one-assignment-per-cycle-from-cycle-10-on). It is part of the [intake and CSV staging](SKILL.md#schoology-submission-intake-and-csv-staging) section, step 2. Everything in that section still holds.

Why it exists (Katherine, December 3, 2026): "It doesn't look like they went in accurately at all yesterday" and "make sure that the biology lesson host hands over what the teacher page holds for any cycle ... however we agree to get it from the lesson host into Schoology."

## The rules

- **Score only days already taught.** A day the Agenda has not reached yet counts for nothing.
- **Not started by the end of the day it was taught gets 0** (Katherine, December 3, 2026: "if something was assigned and not done by the end of the day put 0s in right away all classes"). A student with no saved notes answer for a taught day gets 0, and a later answer replaces it. This replaces the earlier "not started stays blank" rule ([intake section](SKILL.md#schoology-submission-intake-and-csv-staging)).
- **Never lower a score already in Schoology.** Keep the higher one.
- **Every import writes a Posted log row.** No grade goes into Schoology any other way, including typed by hand.
- **Every score goes to the CSV Upload and the Grading Checklist as soon as it is graded** ([intake section](SKILL.md#schoology-submission-intake-and-csv-staging), Katherine, December 3, 2026).
- **Change no scores while reading.** Reading the teacher page, the answers sheet or Schoology changes nothing.

## One assignment per cycle, from Cycle 10 on

Katherine, December 16, 2026: "From cycle 10 forward all assignments will be merged into 1 , and be worth 100 formative points"; "also update relevant skills in github". This replaces, for Cycle 10 and every later cycle, the day columns below, Cycle 10's 10-point day columns (December 5) and the separate `_F`, `_S`, lab and Revision Paper columns. Cycle 09 keeps its day columns.

- **One Schoology assignment per cycle:** `Cycle NN · <title>` (Cycle 10 is `Cycle 10 · Enzymes`), worth 100 points, in the Formative grading category, in every Biology section that has the cycle. Its due date is the cycle's last class day on the Agenda. Its link is the cycle's Lesson Host student page.
- **Every graded part of the cycle goes into it:** each taught day's Lesson Host notes, labs and activities, the cycle's typed revisions and its end-of-cycle Revision Paper. No separate Schoology column is added for any part.
- **How the parts make the 100** (default until Katherine answers, December 16, 2026): each part counts by its own points. Each taught day's notes is worth 10, scored as in step 3 below; a lab or activity keeps the points it was set up with. Score = points earned ÷ points possible on the required parts × 100, rounded to the nearest tenth. Extra credit, such as the Revision Paper, adds earned points only, and the score stops at 100.
- **Where the parts are kept:** one private column per part on the Grading Checklist's Biology tab. The Schoology CSV Upload gets one column, titled with the assignment's exact Schoology name, for the combined score.
- **It posts once, on the due date.** The Loop 2 cloud run stages the combined score from the parts on the due date; UD Chrome imports it. A student with nothing done gets 0 that day, upgradable if the work comes in within 2 weeks (Katherine, December 16, 2026: "always give zeros on the same day it is due. zeros can be upgraded if they turn the work in within 2 weeks"). Later work and revisions raise it; never lower it.
- **Separate items made before December 16:** Cycle 10's `_F`, `_S`, Virtual Enzyme Lab and any day columns keep their scores until the combined score is posted and read back. Their scores are parts. Then each old item is set so it no longer counts in the grade, by its own Schoology setting if it has one, otherwise by unpublishing it. Never delete an assignment or a score without Katherine's yes.
- **Not in force yet:** Katherine said that later every other Biology assignment will be summative. Change nothing for it until she says so.

## Schoology columns

**One Schoology column per lesson day, Cycle 09 only** (Katherine, December 3, 2026: "one column per day - I started this with cycle 9"). From Cycle 10 on, [one assignment per cycle](#one-assignment-per-cycle-from-cycle-10-on) replaces this section, the Cycle 10 lines in it included.

- Names: `Cycle NN · <title> (Day 1)`, `(Day 2)`, `(Day 3)`, one for each day the cycle has.
- Each day scores on its own: that day's scored notes questions only.
- A day gets a score only once it has been taught.
- **No day columns yet: wait.** If a cycle's Schoology gradebook has no day columns, hold its Lesson Host scores until the day columns exist. Never put them in the cycle's single `_F` or `_S` column instead (Katherine, December 3, 2026, on Cycle 10, which had only `Enzymes_F` and `_S`: "Wait for day columns"). Typed revisions are different: since December 10, 2026 they go in the cycle's `_S` column ([Katherine's December 10 decision](../grading-manager/biology-revision-path.md#katherines-decision-december-10-2026)).
- **Who makes the columns: the daily check in the morning Chrome run** ([schoology-interface §2](../schoology-interface/SKILL.md#2-the-daily-check-apply-the-changes)), the same step that already adds Schoology assignments for scheduled decks. For a Lesson Host cycle the Agenda schedules, each column the cycle needs and Schoology does not have yet is an **Add**: each day's `Cycle NN · <title> (Day N)` column, at the points Katherine sets for that cycle's day columns: 10 points each for Cycle 10 (Katherine, December 5, 2026: "10 ok"); for a later cycle whose points she has not set, the day columns are a Hold and the report says so; and the cycle's extra credit `Cycle NN · Revision Paper` column for its end-of-cycle growth paper, worth 10 points unless Katherine sets otherwise. Since December 10, 2026 no per-day typed-revision column is added: typed revisions score in the cycle's existing `_S` column, which is never re-created. Per-day `· Typed revisions` columns already made stay as they are ([biology revision path](../grading-manager/biology-revision-path.md)). Each new column is read back and counted with the other Adds. A column that already has student scores is never re-created. A batch held for a missing column goes ahead at the next import once the column exists. (Named December 4, 2026, closing the Grading Manager's open item.)

Points possible always come from the Schoology assignment itself, never from this page.

## The steps

From Cycle 10 on, step 3 writes each day score to the Grading Checklist's Biology tab as a part, and steps 5 and 6 stage and import only the combined `Cycle NN · <title>` score, on the cycle's due date ([one assignment per cycle](#one-assignment-per-cycle-from-cycle-10-on)).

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
   - How: for each student and each taught day, count first answers to that day's scored `NOTES:` questions, one per question. Revisions don't count here. A row with a blank Day takes its day from the scored-question list in step 2.
   - Day score = that day's points possible × answered ÷ that day's scored questions. Round it to the nearest tenth, never cut it off: 14.29 is 14.3 (Katherine, December 9, 2026, choosing "Round them": "1"). Challenge questions count only if answered: an unanswered one is left out of that day's total.
   - The morning sweep counts a lesson day taught on an earlier school day as ended, so a student has until the next morning's sweep to save a first answer (2026-12-10: the sweep moved from 2:15 p.m. to the morning, Katherine, December 9, 2026: "1 split"; it used to count a day taught that same day). A day taught today is not ended yet. A student with no first answer to any of that day's scored questions gets 0 for the day, including a student with no row in the sheet at all (taken from the section's roster in the CSV Upload). If the answers sheet can't be read, stage no zeros.
   - When: the one weekday intake sweep, in the Loop 2 cloud run at 6:30 a.m. on weekdays (Katherine, 2026-12-10)

4. **The higher score is kept.**
   - Who: the sweep, then the AI that runs the import. Owner: school-system-map.
   - Where: the sweep compares with the value already in that `Schoology CSV Upload` column. At import, Preview shows Schoology's current score.
   - How: keep the higher one, and leave out any row that would lower a score. An existing 0 is a placeholder and gets replaced. If the scales differ and it can't tell which is higher, hold that score.

5. **The sweep stages a Ready batch.**
   - Who: the sweep. Owner: school-system-map.
   - Where: one column in the `Schoology CSV Upload` sheet per Schoology assignment, titled with its exact name. One batch per section on the **Ready batches** tab of the Grading Checklist.
   - Check before `Ready`: the batch covers the whole section. Each student on the section's roster in the CSV Upload has a cell for each taught day, a score or a 0. A student the answers sheet shows with answers for a day but no cell is a gap (the December 8, 2026 sweep left three): stage that score when the student matches the roster for sure; otherwise hold only that student's cells, stage the rest, and count the holds in the receipt, with no names. Every Unique User ID must be a Schoology Unique User ID ([intake step 4](SKILL.md#schoology-submission-intake-and-csv-staging)).
   - When: same morning run. It writes the **Sweep receipts** row and updates **Last run date**.

6. **Claude in Chrome imports it.**
   - Who: the AI that runs the morning Chrome run. Owner: school-system-map.
   - Where: for now, UD Chrome, on her work computer, signed in to Red Clay Schoology (Katherine, December 10, 2026).
   - How: Gradebook → Import, map Unique User ID and the exact assignment, check each Preview row against the score Schoology holds now (a higher one, even typed by hand, comes out of the file), Confirm, then read the gradebook back. Write one **Posted log** row and set the batch's Status.
   - When: on school days, in the short Chrome run when Katherine sends `run loop2` in her Claude Duet main chat, after the 6:30 a.m. Loop 2 cloud run has finished its rows, with no Go tap ([schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-run)).

7. **Katherine looks it over.**
   - Who: Katherine, on the teacher page. Owner: biology-lesson-host. No step here reads from or writes to the Teaching Hub (Katherine, December 9, 2026).
   - When: any time after the import.

## Why not a snapshot of the teacher page

The teacher page's Schoology tab is for looking, not importing. As of December 3, 2026:

- It counts all of a cycle's days, so after Day 2 a student who did everything gets 8.1 of 10.
- Its "already in Schoology" check uses test IDs, so it never keeps a higher score.
- Cycles 11 to 20 make no grade there.

On December 2, scores from that tab went into Schoology by hand, outside this route. 13 students who had not started got 0 typed by hand, and no Posted log row was written. Those zeros now come through this route. This route replaces that.

When biology-lesson-host releases a teacher page that counts only taught days and reads Schoology, this page can be updated to use it.
