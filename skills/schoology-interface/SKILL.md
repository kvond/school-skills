---
name: schoology-interface
description: Step 1B of the lesson loop - get each lesson into Schoology and keep Schoology matched to the Agenda. Claude Duet, the only agenda-notes writer, updates the Agenda from the notes Katherine dictates. The skill also runs a daily Agenda-to-Schoology check, creates each new lesson deck's Google Drive assignment, and preserves existing due dates. Claude Duet owns Loop 2 grading, feedback and score staging; the existing Schoology API timer is the only score poster in its weekday 7 a.m. and approximate 3:00–3:30 p.m. windows. UD Chrome handles browser-only work in the 2:35 p.m. closure. Triggers - "Schoology", "put this lesson in Schoology", "Schoology assignment", "student copy", "due dates", "update the agenda", "the lesson moved", "daily Schoology check", "nightly Schoology check".
---

# schoology-interface — lessons into Schoology, matched to the Agenda

Katherine asked for this skill on 2026-11-23, as step 1B between building lessons and the
submit-and-grade loop:

> "Every lesson deck that's made now needs an assignment in Schoology linked to a student copy
> that's editable... The due dates have to be added on there... approximately 2 weeks after
> that. And the only way to know it after that is you have to look at the agenda and see if I say
> we were doing cycle 9 and I moved it to week 10 or week 11. Those adjustments would be in the
> agenda, but they wouldn't have gotten back to Schoology yet."

And on the nightly run: "the nightly check on Schoology to just go through. If there's a mistake,
students will tell me and I'll change it."

**Where it runs.** Claude Duet owns Loop 2 grading, feedback and score staging: it reads work, scores it, stages feedback and marks validated score batches Ready. The existing Schoology Apps Script timer is the only score poster; it posts eligible Ready batches in its weekday 7 a.m. window and existing approximate 3:00–3:30 p.m. backup. UD Chrome runs the separate 2:35 p.m. browser closure (§6) for browser-only work and never scores, imports or posts grades; it stages only that day's due-date zeros (§6 step 2; Katherine, 2026-12-28: "keep same day zeros"). Do not add, alter or replay a timer, apart from the one reinstall that moves the afternoon pass to about 3:00 p.m., done only when Katherine asks for it in her main chat ([timer README](../../scripts/schoology-api/README.md#the-7-am-timer-and-the-3-pm-backup)). Use only the signed-in Red Clay Chrome profile for browser work; a schedule entry does not prove browser access.

**Current ownership; historical trigger requests are not current configuration.** The existing Apps Script timer is the only score poster, not an unbuilt plan. Duet owns grading, feedback and score staging; the 2:35 p.m. UD Chrome closure handles browser-only steps, not Ready batches. Katherine reports the Dec 22 API posting/readback and Dec 23–25 timer checks as independently verified through the private Grading Checklist. This repository does not verify every live trigger, feedback route or Lesson Host release. Reconcile private state before retrying, and keep one browser worker and one score writer per batch.


## Executor portability (Katherine, December 4, 2026)

Katherine's current ownership is specific: Claude Duet grades and stages feedback, the existing Schoology API timer posts eligible staged scores, and UD Chrome runs the 2:35 p.m. browser closure. The [portable schedule](https://github.com/kvond/ai-operations/blob/main/schedule/README.md) provides portability context; its older Chrome posting and post-import sync instructions are superseded by this timer-only procedure. Do not treat provider portability as permission to change owners or routes. Reconcile the existing owner and private state before a retry. Do not add, replace or replay a timer, create a second importer, use a different account/profile as a fallback, or bypass an unavailable browser integration.

## 0. Sources, and the older rules this replaces

| Source | What it supplies |
|---|---|
| The Agenda, `Agenda 26-27 CLEAN` (`ai-ops/NAMES.md`) | Which lesson is taught in which week and on which dates, and each lesson's first-assigned date. It is the schedule (Grading and Roster 8a, Katherine 2026-11-08). |
| The lesson's teacher guide (`teacher-guide`) | The exact deck file ID for each lesson. |
| Schoology layout (retired Page *Move the Biology Course Map into Schoology*, 2026-11-14; dated snapshot [`reference/pages/2026-11-21/move-the-biology-course-map-into-schoology.md`](https://github.com/kvond/ai-operations/blob/main/reference/pages/2026-11-21/move-the-biology-course-map-into-schoology.md) in `kvond/ai-operations`) | Marking period → week folder → dated lesson pages in Agenda order, each activity right after its lesson. Keep / Add / Update / Hold. |
| Assignment settings (retired VT Decks Page, *Markers, assessment and access*, 2026-11-09; dated snapshot [`reference/pages/2026-11-21/vt-decks.md`](https://github.com/kvond/ai-operations/blob/main/reference/pages/2026-11-21/vt-decks.md#markers-assessment-and-access) in `kvond/ai-operations`) | Collected unchecked for numeric grading; Submissions enabled for work students turn in. |
| Schoology Help Center (below) | How a Google Drive assignment gives each student a copy. |

Katherine's 2026-11-23 instructions replace these older rules for Schoology:

- The Course Map page's "Do not set or change Schoology due dates; route deadlines to Infinite
  Campus." It was written before 2026-11-19, when Schoology became the one grade destination and
  Infinite Campus began filling from the Schoology sync. Due dates are now set in Schoology.
- Grading and Roster 8a's "not a new writer or recurring job" for date changes, and the School
  Operations Schedule's two proposed Schoology rows (an after-school check that waited for an
  approved change list, and an overnight link check). The daily check in §2 replaces both and
  applies its changes without an approval list.
- `/copy` links for new lessons (vt-skill §9). New lessons use a Google Drive assignment (§3).

The older Codex `school-assignment-setup` skill
(kept in handover.tar.gz in the Red Clay Drive folder "optimized-system repo archive 2026-12-01", under `mac-2026-10-15/codex/skills/school-assignment-setup/`) was built for Google Forms,
which are now historical. Its checks on lesson identity, the Schoology page and the student
material still apply in §3.

<a id="1-update-the-agenda-from-katherines-end-of-day-changes"></a>
## 1. Update the Agenda from the notes Katherine dictates

Katherine decides every Agenda change (Katherine, 2026-12-28: "me end of day") and dictates it to Claude Duet right after each class she teaches (Katherine, 2026-12-30: "Im going to give agenda notes right after I teach each class"), by 2:30 p.m. at the latest on school days (2026-12-28: "I say what moved, and it changes those dates on the agenda"). Change only what she says; the next 2:35 closure carries due-date changes into Schoology either way.

**Only Claude Duet writes agenda notes into the Agenda**, meaning what was taught or moved and its dates (Katherine, 2026-12-30: "lets mae it be duet - duet is basically running school now. keeping ai for certain categories is less mentally stressful for me"). If you are any other AI, UD Chrome included, make no such change: tell Katherine to give it to Claude Duet, and stop. Every other AI reads the Agenda. Claude Duet also writes the Agenda's Lab / prep cells, from Thursday prep's list, in that night's School Workflow Review (Katherine, 2026-12-30: "Move to Duet"); Thursday prep writes no Agenda cell ([scheduled-school-work](../scheduled-school-work/SKILL.md#buy--bring--mix-or-test--print-list)).

When Katherine dictates what happened (right after each class, by 2:30 p.m. on school days), for example "we didn't finish Cycle 9;
it moves to Week 11", update the Agenda when she tells you, before the next daily check. When a
lesson's class days change, record the section, lesson, and old and new first and last class days in
the Runs row; the due-date rule (§4) needs them:

1. Find the exact course tab and lesson rows for each section she named. A week is a scheduling
   container, not a lesson; two lessons in one week stay separate.
2. Change only the weeks and dates she gave. Keep formulas, links, formatting and every other
   lesson. Read the changed cells back.
3. If part of what she said is unclear (which section, which day), make the clear changes and
   put the unclear item in the daily report. Do not guess.

## 2. The daily check: apply the changes

The check runs once each school day in the 2:35 p.m. browser closure (§6), after the morning API timer pass. Run it even when there is no Ready grade batch or the afternoon timer pass is still pending. It does not import grades. The old weekday 3 p.m. due-date task (Dot, then School Claude) is retired (Katherine, 2026-12-03). The rule stays: when the Agenda changes, the Schoology due date changes. The Teaching Hub is not part of this check (Katherine, December 9, 2026: "I think you should take the hub out of it").

1. **Read the Agenda** for every current Biology, A&P and Forensics section: each lesson's week,
   teaching dates and first-assigned date.
2. **Read Schoology** for the same sections: week folders, lesson pages, assignments, due dates.
3. **Compare, lesson by lesson**, matching saved Schoology item IDs to the Agenda lesson. A
   similar title or a new date alone does not make a new item.
   - **Keep** — Schoology already matches.
   - **Add** — a lesson deck the Agenda schedules has no Schoology assignment yet (§3). A Lesson
     Host cycle's missing day or end-of-cycle Revision Paper column is an Add too (typed revisions
     use the cycle's existing `_S` column since 2026-12-10, so no typed-revision column is added)
     ([Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md#schoology-columns)).
     Since 2026-12-16 the only Add for a lesson in any class is its one 100-point Formative
     assignment (Biology from Cycle 10; A&P and Forensics from the first lesson not yet made on
     2026-12-16); no day, `_F`, `_S`, lab or Revision Paper column is added
     ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md)).
   - **Update** — the lesson moved: change the same saved item's week folder, title date and due
     date (§4). Never re-create an assignment that already has student work.
   - **Hold** — only when the match itself is unclear: two candidate items, the wrong section,
     no deck found for the lesson, a blank or contradictory Agenda date, or a Lesson Host
     day column whose points Katherine has not set yet (Cycle 09 only).
4. **Apply every Add and Update.** No approval list. If something is wrong, students will tell
   Katherine and she will change it.
5. **Read back** each changed item: folder and position, title, due date, attachment. A second run
   the same day returns Keep for everything it just did.
6. **Report** one short list: what was added, what was updated, what is on hold and why. Course,
   section and lesson only; no student names, work or grades.
7. **Record it.** Put the counts (added, updated, on hold) in the Notes of the run's first Posted
   log row in the Grading Checklist, including a run with nothing to change
   ([scheduled-school-work](../scheduled-school-work/SKILL.md) intake step 7). Counts only.

## 3. Create a lesson's assignment

For each lesson deck the Agenda schedules that Schoology does not have yet:

**Since 2026-12-16, one assignment per lesson in every class** ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md);
Katherine: "do it for ALL assignments moving forward in all classes"): 100 points, Formative,
titled with the lesson's name, due the lesson's last class day, carrying the lesson's student deck.
That replaces the category, points and title in steps 4 and 5 below. In A&P and Forensics the
lab and revision pages are slides in that one deck, so students turn in one copy (Katherine,
December 16, 2026: "Put them in the deck"); a lesson whose lab is still a separate file waits for
it to be added to the deck, and is named in the report.

1. **Place it.** Course, section, marking period and week folder from the Agenda; the lesson
   page in Agenda order, its activities right after it.
2. **Check first.** Look for an existing matching assignment in that exact section before
   creating one.
3. **Attach the deck as a Google Drive assignment.** Use Schoology's Google Drive Assignments app
   and attach the day's student deck from Katherine's Drive: the same file the old `/copy` link
   pointed to, named in the teacher guide. Katherine stays the owner. Each student clicks **My
   Document** to make their own editable copy, saved in their Drive and shared with her. One
   Google file per assignment. Katherine: "you just have to set it as editor, and then the
   students will get a copy when you hook it to a Google Drive assignment." Check the app's
   sharing option the first time and use the one that gives students their own editable copy.
4. **Settings.** Category and points as that course's existing lesson assignments. Collected
   unchecked; Submissions enabled where students turn work in. Follow the visibility of the other
   items already in that week's folder; if that is unclear, Hold and report.
5. **Title** is the Agenda lesson title with its teaching date (a date in the title marks the
   teaching day).
6. **Due date** per §4.
7. **Verify.** Save, reopen and check: the attachment opens the right student deck, not a teacher
   key or master; Submissions and numeric grade entry are available; the due date and folder
   position are right. Use the school's student preview or test account where available, and say
   when only staff access was tested.
8. **Other sections.** An attached Google file does not carry over when an assignment is copied
   to another course. Re-attach it in each section, then verify.

Schoology Help Center: [Using the Google Drive Assignments App](https://support.schoology.com/hc/en-us/articles/115008543287-Using-the-Google-Drive-Assignments-App);
[Google Drive Assignments App — Students](https://support.schoology.com/hc/en-us/articles/360002031653--Google-Drive-Assignments-App-Students).
Google's separate Assignments LTI is a different tool; do not switch to it without Katherine.

## 4. Due dates

**A due date already in Schoology stays** (Katherine, 2026-12-10: "fix 14 day rule"). Never reset an
existing due date to a rule-made date, whoever set it. Her own pattern stands, for example Forensics
Notes due at the end of the lesson and Paper a few days later, and Biology Notes 7 days and Revision
14 days after the cycle starts. The daily check (§2) moves a due date only when the Agenda moves the
lesson:

- **The lesson moved.** When the Agenda moves a lesson's first-assigned date before students were
  given it, move each of that lesson's due dates by the same number of calendar days the
  first-assigned date moved, so her spacing is kept.
- **The lesson wasn't finished** (Katherine, 2026-12-29, asked whether the due date should move when a
  lesson isn't finished and moves to another day: "Move the due date"). When the Agenda moves an
  assigned lesson's last class day for a section to a later date, its due date moves later too:
  - **Find the old last class day** in the recorded Agenda change (§1) or the item's saved Schoology
    title date. If several recorded changes haven't been applied yet, use the earliest one's old day
    and the latest one's new day. If neither source shows it and the due date doesn't match the
    Agenda, Hold; do not guess.
  - **One assignment per lesson:** if the due date equals the old last class day, change it to the new
    last class day. If it is any other date, Katherine set it: keep it. Before students are given the
    lesson, the due date follows the last class day either way, earlier or later, by this same check,
    in place of the shift above.
  - **Older separate items** due today or later: new due date = original due date + (new last class
    day − old last class day), so her spacing is kept.
  - **Once only.** Before changing Schoology, record the section, item, old and new last class day,
    and old and new due date in the Runs row. Then change the date and read it back. If that change is already recorded and the due date is
    already the new one, keep it.
  - Once work is given out, never move a due date earlier. If a 0 has already posted, still move a
    one-per-lesson due date and leave the 0; a later turn-in replaces it.
- **The lesson left the Agenda's dates.** When a Schoology due date belongs to a lesson the Agenda
  no longer schedules on a date (moved to a flex or catch-up week, or to a later unit), Hold it and
  report it; do not guess a date.
- **New one-assignment-per-lesson items.** For every new lesson assignment created under the
  December 16, 2026 rule in §3, use the lesson's last scheduled class day as its due date. This
  takes precedence over legacy course patterns and the fourteen-day fallback.
- **Other new assignments.** For a new assignment outside that one-per-lesson rule, use the due
  date of that course's matching existing items, following her pattern above. With no pattern to
  follow, use fourteen calendar days after the lesson is first assigned (Grading and Roster 8a,
  2026-11-08; Katherine 2026-11-23: "approximately 2 weeks after that").
- The first-assigned date comes from the Agenda for that exact section and lesson.
- A difference between an existing due date and fourteen days is not a reason to change it.
- **No due date: leave it without one** (Katherine, 2026-12-10: "missing leave without a date"). Never add a due date to an existing assignment that has none, past or future; count it as Keep.
- Set the date in Schoology. Infinite Campus copies it through the Schoology sync; do not change
  Infinite Campus directly.

## 5. Never

Change scores, grades or submissions; delete or re-create an assignment that has student work;
change sharing beyond the copy the Google Drive Assignments app makes; message students or
families; edit the deck itself (that is `vt-skill`).

<a id="6-the-afternoon-chrome-closure"></a>
<a id="6-the-afternoon-chrome-run"></a>
<a id="6-the-morning-chrome-run"></a>

## 6. The afternoon Chrome closure

Route each Ready batch and each turned-in item from its last verified stage in [Grading Manager](../grading-manager/SKILL.md), and call a score posted only after the gradebook readback it names.

**Historical catch-up plan from December 9, 2026 — not an instruction to execute.** Its status cannot be established from this public repository. Do not replay any score, ID correction, import or other live write from the historical list below. If a matching item appears unresolved in the private checklist, the current owner verifies its live state and decides whether any authorized work remains. The ID check originally ran only while [Biology Schoology IDs](../grading-manager/OPEN-WORK.md#biology-schoology-ids) was open. Its step numbers are from the version before December 10, 2026 (step 2 read Notifications, step 3 scored); the current procedure is below. The `Biology IDS` tab of the CSV Upload used to hold Infinite Campus student numbers in `unique_user_id`. The December 9 plan records that a helper filled the Schoology IDs from a gradebook export and moved student numbers to a non-import column; this note does not independently verify that change.

- **Log and score the turn-ins the December 9 runs skipped.** Before anything else, do step 2 from the Source cutoff of the last Runs row that read Notifications before December 9, 2026 (the December 9 catch-up and 3:15 runs did not read it), and score what it logs under step 3, then import it in the Import step with the current-score check. At least one A2 Forensics turn-in from about 9 a.m. on December 9, 2026 was never logged or graded; log and score it first. Count what this finds in the report, with no names.
- **Check the IDs.** Read `unique_user_id` for every student row. When each is 32 hexadecimal characters in groups of 8-4-4-4-12, skip the copy below. When any row still holds a short number, copy that student's ID from the Biology section's gradebook export in Schoology, matched by student number (the export's `Username`), or by first and last name only when exactly one student fits. Keep the number in the `student_number (not an assignment; never import)` column first and read it back; never change or delete a student number. A row with no sure match stays held; count it, with no names.
- **Import the held Biology batches.** The Biology batches set to `Held: import blocked (Biology IDS ids not found in Schoology)` on December 8, 2026 are rebuilt from the tab with the Schoology IDs and rechecked ([scheduled-school-work](../scheduled-school-work/SKILL.md) intake step 4), then imported in the Import step like a Ready batch, with the current-score check. Their Status goes straight from that hold to `Posted <date time>` or a new `Held:` reason. This is the one exception to never setting a settled batch back to `Ready`, and it does not set them to `Ready`. A held row stays out of the file.
- **Score the held changed revisions.** Each `_S` turn-in held because it differs from its `_F` (Status `Held: revision differs …` or `Held: no _S scoring rule yet` on the Submission audit tab; one in A2 Forensics on December 9, 2026) is scored now under step 3's changed-revision rule (Katherine, December 9, 2026, choosing "Score the revision, keep the higher score": "1"), staged and imported in the Import step with the current-score check.
- **Rescore the approximate completion score.** The one completion score posted on December 9, 2026 as an approximate estimate (A3 Forensics, Case of the Missing Wife; Submission audit Notes `Approximate completion estimate`) is scored again now with that lesson's answer key in hand, so every part is counted: answered parts ÷ all parts × points possible, rounded to the nearest tenth (Katherine, December 9, 2026, choosing "Rescore it": "2"; tenth rule Katherine, December 9, 2026, approving "round to the nearest tenth" for completion scores). Import it only where it is higher than the score Schoology holds. With no answer key found, keep the posted score and list it under Needs Katherine.
- **Round the cut-off Biology day scores.** Lesson Host day scores imported before December 9, 2026 were cut off at one decimal, not rounded (a 14.29 shows as 14.2). For each Biology `Cycle NN · <title> (Day N)` cell in Schoology, recompute the day score from `Biology answers` as [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md) says, round it to the nearest tenth (Katherine, December 9, 2026, choosing "Round them": "1"), and stage and import it only where it is higher than the score Schoology holds now. A score Schoology holds that is the same or higher stays.
- **Report.** Write the counts in your Runs row and run report, with no names.

The `student_number (not an assignment; never import)` column is not an assignment. It never goes in an import file, and it is never mapped to a gradebook column.

**Current ownership.** Claude Duet owns all grading, feedback decisions and score staging. It runs weekdays at 6:30 a.m., reads the approved Drive and Sheets sources, and marks validated score batches Ready ([scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)). The existing Schoology API timer is the only score poster: it posts eligible staged batches in its weekday 7 a.m. window and its existing approximate 3:00–3:30 p.m. backup window. UD Chrome's scheduled 2:35 p.m. closure is for browser-only work; it does not score, stage, import or post grades, with one exception: it stages that day's due-date zeros in its Chrome tab of the CSV Upload for the timer's afternoon pass (step 2; Katherine, 2026-12-28: "keep same day zeros"). The afternoon timer pass is independent of the browser closure, so there is no competing browser writer and no CSV Import fallback. If a batch remains Ready after the backup pass, leave it Ready and report it to Duet for reconciliation, except a zeros batch from step 2 that was marked Ready after the pass had run, which waits for the 7 a.m. pass; do not take over posting in Chrome. If Chrome is not connected or Schoology shows a sign-in page, stop and say which; never type a password. Use the Schoology tab already open at `redclayschools.schoology.com`; check the address before reporting a sign-in stop. The run does the steps below in order, with step 5's Notifications read done before step 2:

**Do browser-only work without waiting for her go** (Katherine, December 21, 2026: "don't hold any posting on my go - I review after"): record turn-ins, update due dates, add the student-folder shortcuts and press Sync Changes without asking her first, then report; the API timer posts staged scores and she reviews afterward ([Grading Manager](../grading-manager/SKILL.md)).

1. **Check timer receipts; never post scores.** The existing timer posts eligible Ready batches itself in the 7 a.m. hour and retries them in its existing approximate 3:00–3:30 p.m. backup window ([timer procedure and receipts](../../scripts/schoology-api/README.md#the-7-am-timer-and-the-3-pm-backup)). Do not set a batch to `Posting (Chrome ...)`, import a CSV, type a score or write the Posted log. At 2:35, a batch still `Ready` remains with the timer for its afternoon pass; if it is still Ready after that pass, leave it Ready and report the hold to Duet. The Chrome closure must not compete with the timer or retry its work.
   **Timer receipt:** a pass with no `Ready` batch is verified by reading back its entry in the current day's **Last run date** row; no **Posted log** row is expected. A batch the timer posts is verified only when every intended gradebook cell reads back and a matching **Posted log** row with the same Batch ID is present. The Last run date row or a `Runs` receipt alone never proves a posted score.
2. **Zeros for work due today** (Katherine, December 16, 2026: "always give zeros on the same day it is due. zeros can be upgraded if they turn the work in within 2 weeks"; Katherine, 2026-12-28: "keep same day zeros"). This is the closure's one staging step. As soon as step 5's Notifications read is done, before steps 3 to 8, take each assignment due today in a section whose classes have ended. **Check the Agenda first:** Katherine dictates what moved by 2:30 p.m., so first apply §4 to each one against that section's current Agenda. If §4 moves its due date later than today, make that §2 update now, read it back, and stage no zero for it. If §4 keeps the due date, the zero rule applies as usual; a due date that simply isn't a class day is not a move. If §4 or §2 holds the item, or the Agenda or the due-date readback fails, hold its zeros and list the hold in the Runs row; the 6:30 a.m. run stages no zero for it until the hold is cleared. For the rest, apply the zero rule in [scheduled-school-work](../scheduled-school-work/SKILL.md) ("Not done by the end of the day it was assigned"), reading every source its "Only from a checked source" line names. Write each validated 0 to the CSV Upload and its Ready batches row in this Chrome's Red Clay tabs, never through a connector, exactly as [scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) says ("Every score goes to two places": Unique User IDs, the Ready batches columns and Row count, the exact cell list, the check before Ready, a new row after the last filled row), one Ready batches row per class tab and assignment column, because the timer posts one tab and one column per batch, and mark each batch Ready. Never import them, type them in Schoology or write the Posted log: the timer's afternoon pass, about 3:00 to 3:30 p.m., posts them. After marking each batch Ready, and again before the report, read its Status back. If it still reads Ready and today's Last run date already shows an afternoon timer entry, the zeros post in the next 7 a.m. pass: write `zeros wait for the 7 a.m. pass` in the Runs row; that is not a hold. Hold a zero whose evidence can't be read, and say so. In the Runs row, count the zeros staged, with each Batch ID and the time it was marked Ready.
3. **Due dates.** Do §2 for every current Biology, A&P and Forensics section.
4. **Copy the staged Biology follow-ups and post the staged Slides comments.** For each **Submission audit** row with Row type `Biology follow-up` and Status `Staged`, copy its follow-up text, exactly as written, into its row in the private Lesson Host follow-ups sheet (the sheet and its Status label are in [vt-lesson-site](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision)), read it back, and set the Submission audit row to `Copied <date time>`. Change no wording and judge nothing. This is the one step that is not Schoology: it stays in this Chrome only because that sheet must stay private to her Red Clay account, so the cloud cannot write it.
   **Post the staged Slides comments** (since December 12, 2026; [Student feedback, 2026-12-12](../student-feedback/SKILL.md#slides-comments-2026-12-12)). For each **Submission audit** row with Row type `Slides comment` and Status `Staged`, open the student's turned-in copy from its Drive link in Chrome signed in to her Red Clay account, check it is in `Schoology Google Drive Assignments` and owned by her, read the comments already on that slide, and add the staged text as a comment on the named answer box, exactly as written, unless the same text is already there, with or without the closing line. A staged text that lacks the current closing line, or ends with the older "A reply here won't be seen." line, is posted with the current line from student-feedback as its last line. Read it back and set the row to `Posted <date time>`. Never @-mention anyone, never change sharing, roles or slide content, and touch no other file. A copy that can't be opened, or a box that can't be found, is set to `Held: <reason>`. Apart from that line, change no wording and judge nothing. This is Drive, not Schoology: it is here because the cloud run cannot comment on a Slides file.
   **Then tell the student in Schoology** (Katherine, December 21, 2026: "yes a memo to them on schoology on the assignment that says feedback is ready for you to answer"). Once a copy's comments are posted, open that assignment's gradebook cell for the student, click the cell's comment icon and type `Feedback is ready for you to answer on slides 3, 8 and 9. Open your notes and answer each comment.`, naming every slide on that copy whose comment has no answer yet (`on slide 44 ... answer the comment.` for one). Leave Display to Student ticked, click outside the box, and read the note back. Replace an older feedback note; never overwrite any other comment, and change no score. Once `schoologyPostFeedbackNotes_` is in the live Apps Script project, use it instead ([README](../../scripts/schoology-api/README.md#the-feedback-is-ready-note)). Count the notes in the run's Runs row.
   **Biology Lesson Host follow-ups get the same note** (Katherine, December 21, 2026, to "Should I add it?" about the Biology note: "Yes, add it"). Students see a Lesson Host follow-up only when they open the lesson, so after the follow-ups go up, tell them in Schoology too. Open the Lesson Host Teacher View in this Chrome (the web app's `/exec`, [vt-lesson-site](../vt-lesson-site/SKILL.md)), open each cycle's lesson and its follow-up section, and list every follow-up marked Posted, not Revised, with its student, Day and Page. For each student, on that lesson's Schoology assignment (`Cycle 10 · Enzymes` for a one-assignment lesson; the `(Day N)` column for each Cycle 09 day), add the note naming every day and page whose follow-up has no answer yet: `Feedback is ready for you to answer on Day 2, pages 4 and 7. Open the lesson and answer each follow-up.` (`on Day 3, page 5. Open the lesson and answer the follow-up.` for one; several days joined with semicolons, `on Day 1, page 3; Day 2, pages 4 and 9.`). Where a day's follow-up has no page (Cycle 09's "Earlier question" rows), name just that day: `on Day 1. Open the lesson and answer each follow-up.` (Katherine, December 21, 2026: "Add Cycle 09 notes"). Add it the same way as the Slides note, or with `schoologyPostFeedbackNotes_` and `days` rows once it is in the live project. Same rules: replace an older feedback note, never overwrite any other comment, change no score, read it back, count the notes in the Runs row. Follow-ups that post after this read get their note on the next closure. Never open the private follow-up ledger or its Protected JSON.
   Follow [the December 15, 2026 first-grading answer-history procedure](../scheduled-school-work/SKILL.md#slides-first-grading-history-2026-12-15): native Slides baselines are saved and read back by the first grader before revision feedback invites editing; a held capture also holds that answer's revision feedback. This run posts only eligible staged comments and adds no slides or revision fields. Later comparison uses the stored baseline, including for an edited version of the same Drive copy.
5. **Turn-ins with no Drive copy.** Schoology's Google Drive assignments save each student's copy in her Red Clay Drive under `Schoology Google Drive Assignments` (one folder per course, one subfolder per assignment; checked December 10, 2026), and the cloud run reads those. Read [Schoology Notifications](https://redclayschools.schoology.com/home/notifications?from_popup) back to the last verified cutoff. For each turned-in item, verify the exact course section, assignment, student, submitted version and submission time, then:
   - **Shortcut in the student folder** (Katherine, main chat, December 21, 2026 11:41 AM: "make sure once something comes in from a student you make a shortcut to it in their student folder"). For every turn-in recorded, in every class, add one Google Drive shortcut (never a copy) to the turned-in file in that student's folder in her Red Clay Drive, skip it if one is already there, read it back, and count shortcuts in the Runs row. Use the same student and folder match as the [record sheets](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging): hold anything unclear, never create a folder, and skip students who left the class. A turn-in with no Drive file (a Schoology-only upload) gets no shortcut; count it as skipped. Also add each shortcut the Loop 2 cloud run listed under Waiting on in its Runs row, by Submission audit row, because the cloud's Drive connector cannot make shortcuts (Katherine, 2026-12-28, asking whether shortcuts reach the student folders).
   - **It has a Drive copy:** mark it on the **Submission audit** tab as turned in (Row type `Turned in`, Source `Drive copy, turned in per Schoology`, with Turned in at (NY)), so the cloud run knows that copy was submitted and never scores an untouched one. Score nothing.
   - **It has no Drive copy** (an uploaded file, for example): record it as a verified turn-in and hand it to Duet for grading. Do not download, score, stage or post it in Chrome. If the work itself is not available to Duet through an approved source, leave the grade held and report the missing source; do not infer a score.
   For a turn-in with no Drive copy:
   - write its **Submission audit** row first: Row type `Turned in`, Source `Schoology only`, the exact assignment name and points possible as Schoology shows them, and Turned in at (NY);
   - include the private Submission audit reference in Duet's handoff and leave scoring, feedback and staging to Duet; do not download the file or enter a grade.
   Note the new cutoff in the Runs row's Source cutoff. The turn-in receipt and handoff step stays only while it finds some (Katherine's condition: "only if some exist only in Schoology and not in Drive"): when five school days in a row find no turn-in without a Drive copy, the School Workflow Review proposes removing it by pull request.
7. **Sync to Infinite Campus, the last gradebook step** (Katherine, 2026-12-21: "another thing that needs to happen is syncing grades between schoology and C should happen every time new grades go in"; "Add the sync step"). Schoology sends grades to Infinite Campus only when someone presses **Sync Changes**, and Schoology cannot schedule that press or let a script start it, so every `loop2 closure` ends with it, after the browser-only work. It carries scores the API timer posted since the last sync, because Sync Changes sends every new or updated item. The 3:00–3:30 backup runs after the 2:35 closure; do not claim a sync included a score that the timer posted afterward. Record that pending sync for the next authorized browser closure and report it to Duet.
   - For each current Biology, A&P and Forensics section, in the same Schoology tab: open the course, open the **Infinite Campus** app in the course's left menu, go to **Sync Grades** and press **Sync Changes** in the top right. Press nothing else there: no per-item sync, no setting, no Sync to SIS box.
   - Wait, then read each item's status back: Successful, Queued, Error or Not yet synced. Read a Queued item once more before leaving the course.
   - Write the counts for each course in the Runs row's What it did, for example `IC sync Biology: 31 Successful, 0 Error`. For an Error, note the assignment name and the error text Schoology shows on hover; no student names.
   - When a course shows no Infinite Campus app, or Sync Changes is missing or greyed out, change nothing and press nothing else: note it in the Runs row and tell Katherine in the run report, with one recommended next step.
   - Never open, type in or save anything in Infinite Campus itself (agreement 17). Each sync replaces the Infinite Campus score for a synced item with the Schoology score; that is the point, because Schoology is the one grade destination. Alpha marks and items with no grading category don't sync (Red Clay's Schoology Q&A; Schoology's Infinite Campus app guide).

8. **Check the records, before the report.** After step 7, read the Runs, Ready batches, Posted log and Submission audit tabs. Check matching Batch IDs, settled statuses, audit statuses and Posted at values against the posting run's records; report missing or inconsistent records to Duet for reconciliation. Do not append or change posting records, resend a batch, or change scores. The Posted tab fills itself by formula ([scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), step 4 of "Then, when it goes into Schoology").

**Notifications.** Katherine's December 9, 2026 rule that every run reads Notifications back to the last verified cutoff before it scores or enters zeros (a turn-in from 9 a.m. that day was never graded, because two later runs skipped it) now applies to this run only: do step 5's Notifications read before step 2's zeros, never enter a zero past the time step 5's read has reached, and when Notifications can't be read, hold step 2 for that section and say so. The cloud run finds turn-ins in Drive instead.

   The Submission audit tab (made December 3, 2026) has these columns, in order: Logged at (NY),
   Row type (`Turned in` for these rows, `Sweep run` for the sweep's own row, `Roster` for the Friday roster check in step 6), CSV Upload tab,
   Section, Student, Unique User ID, Assignment (exact Schoology name), Points possible, Turned in
   at (NY), Source, Score in Schoology when logged, Status (for example `Scored in Chrome run`,
   `Held: <reason>`, `Waiting for sweep` or `Already scored in Schoology`), Notes. On a `Sweep run` row, Notes lists the cells cleaned
   (sheet and cell, with the bypass used) and any receipt write failure; leave the student columns
   blank. Student names and IDs stay on this tab and never go into
   receipts, posts or this repository.

Before December 10, 2026 this run scored all the work it logged (Katherine, December 7, 2026: "several students show work they turned into schoology with no grade"). Current ownership is different: Duet performs all grading and score staging, and the existing API timer posts eligible staged batches; Chrome records Schoology-only turn-ins for Duet but does not score or stage them.

4. **Zeros for undone work:** step 2 above. This older list keeps its numbers so the roster check stays step 6.
5. **Due dates:** step 3 above.
6. **Roster check, Fridays only** (Katherine, December 10, 2026, approving "Friday step in the
   7:30 run: compare Schoology and IC enrollment with the Grading Checklist and CSV Upload, add new
   students, flag any who left, remove no one"). On a Friday, after step 5, and on the next
   school day when Friday has no school, do this for every current Biology, A&P and Forensics
   section:
   - **Read the roster in Schoology only.** Read the section's member list in Schoology, both
     the active members and the Inactive filter. Don't open Infinite Campus for a roster: Schoology
     holds the same roster (Katherine, December 16, 2026: "you don't need to read infinite campus -
     the same roster information is in schoology note it"). This holds for every roster, the B4
     Study Hall tab of her Rosters sheet included. A student on the Inactive list has left.
   - **Biology this year is the A-day section only** (Katherine, December 16, 2026: "I only have
     A day this year"). There is no B-day Biology section in 2026-27. A B-day Biology tab, file or
     student is from last year: never build a roster, a growth record or a report from it. Any job
     that lists a class's students (growth reports, printables, notes) takes them from this year's
     Schoology section, not from older Drive folders or records.
   - **Compare** them with the section's course tab in the Grading Checklist (`Student` column,
     `Last, First`) and its tab in the CSV Upload (`email`, `unique_user_id`, `first_name`,
     `last_name`, `section`). Match by Schoology ID where the tab has one, otherwise by first and
     last name only when exactly one student fits.
   - **Add a new student** who is on the Schoology roster and missing from a tab: one row on the
     Grading Checklist course tab, in alphabetical order, with the other cells blank, and one row
     on the CSV Upload tab with the email and Unique User ID from that section's gradebook export
     in Schoology (the ID format the tab already uses), first and last name and section. Read both
     rows back. When the ID can't be found for sure, add the row with `unique_user_id` blank and
     count it as held; a row with no ID never goes into an import file. Enter no zeros and no
     scores for the new student in this step; step 2 starts with them on the next run, for work
     given after the day they joined.
   - **Write one Submission audit row per student added, flagged or mismatched**, with Row type
     `Roster`, the CSV Upload tab, Section, Student, Unique User ID, Status (`Added`, `Held: no ID` or
     `Left: row kept`) and Notes. Names stay on that tab only.
   - **Flag a student who left**, one on a tab who is on Schoology's Inactive list or not in the
     section at all: a `Roster` row with Status `Left: row kept`, once per student. Remove no row,
     score or column, and enter no new zeros for that student until Katherine answers.
   - **Bring it to Katherine** as one **Waiting on you** row per section with any `Left` row:
     Item `Roster: <N> to check in <course, section>`, with no student names, and a Link to the Submission audit tab. Skip a section already open there.
   - **Log it.** Put the counts in the Runs row's What it did (sections checked, students added,
     held for an ID, flagged as left)
     and in the report, with no student names.

Do not write Posted log rows or batch statuses for scores, apart from marking step 2's zeros batches
Ready; the timer owns score posting and its receipts. Read those records back and report any missing or conflicting evidence to Duet. Finish
the closure's Runs row and post one short report: timer receipt status, turn-in handoffs, the
day's zeros staged in step 2 (count, Batch IDs, the time each was marked Ready, whether the afternoon pass took
them or they wait for 7 a.m., and any held), due dates added, updated and on hold with the reason, each course's Infinite Campus sync counts (step 7),
and on Fridays the roster counts. Course, section and lesson only; no student names, work or grades.

A run started from Katherine's message is this same browser-only run. Duet writes each score to
the CSV Upload and a Ready batches row; the existing timer posts eligible batches and records
the gradebook readback, Posted log, batch Status and Last run date. Chrome never scores,
imports or types a score into a gradebook cell, and stages only step 2's zeros for the day ([scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)).

Model: her main chat's model, for the whole run: it makes no grading or feedback decisions beyond step 2's zero rule, judges no growth and writes no papers. It is `loop2 closure`: she sends "run loop2" or "loop2 closure" in her main chat, not a saved shortcut
([Scheduled shortcuts](https://github.com/kvond/ai-operations/blob/main/schedule/executors/school-claude.md#scheduled-shortcuts)
in `schedule/executors/school-claude.md`; `ai-ops/DECISIONS.md`, December 10, 2026). The cloud run, on Sonnet 5.6, does all scoring and judgment.

```
Schoology closure. In my UD Chrome signed in to Red Clay Schoology, follow skills/schoology-interface/SKILL.md §6
in kvond/school-skills. This is browser-only work: record verified turn-ins, hand off Schoology-only
submissions to Duet, do due dates, Friday roster checks, copy staged Biology follow-ups, post staged
Slides comments, reconcile records, and press Sync Changes in each course's Infinite Campus app.
The existing Schoology API timer is the only score poster. Right after the Notifications read, stage
that day's due-date zeros in the CSV Upload tab, one Ready batches row per class tab and assignment
column, and mark each batch Ready (§6 step 2); otherwise do
not score, stage, import, type grades or write score receipts in Chrome. If the timer's afternoon backup has not run yet, leave eligible Ready
batches for it. Never open Infinite Campus itself or download a file. Post one short report with
counts only; no student names, work or grades.
```
