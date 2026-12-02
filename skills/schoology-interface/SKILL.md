---
name: schoology-interface
description: Step 1B of the lesson loop - get each lesson into Schoology and keep Schoology matched to the Agenda. Updates the Agenda from Katherine's end-of-day changes, runs a daily Agenda-to-Schoology check that applies the changes itself, creates each new lesson deck's Google Drive assignment so every student gets an editable copy, and sets due dates fourteen days after the lesson is first assigned. For School Claude, the only AI that writes the Agenda, in the Red Clay Chrome profile. Triggers - "Schoology", "put this lesson in Schoology", "Schoology assignment", "student copy", "due dates", "update the agenda", "the lesson moved", "daily Schoology check", "nightly Schoology check".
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

**Where it runs.** School Claude (the Claude in Chrome extension) in Katherine's Red Clay Chrome
profile. School Claude is the only AI that writes the Agenda (Katherine, 2026-12-01: "School
Claude might be the best agenda writer because I can connect it right to the agenda"); Dot reads
it. On the home laptop, Dot opens School Claude through Desktop Commander; at school, Katherine
uses it directly. One browser worker at a time. Never from a home account.

## 0. Sources, and the older rules this replaces

| Source | What it supplies |
|---|---|
| The Agenda, `Agenda 26-27 CLEAN` (`ai-ops/NAMES.md`) | Which lesson is taught in which week and on which dates, and each lesson's first-assigned date. It is the schedule (Grading and Roster 8a, Katherine 2026-11-08). |
| The lesson's teacher guide (`teacher-guide`) | The exact deck file ID for each lesson. |
| Schoology layout (Page *Move the Biology Course Map into Schoology*, 2026-11-14) | Marking period → week folder → dated lesson pages in Agenda order, each activity right after its lesson. Keep / Add / Update / Hold. |
| Assignment settings (VT Decks Page, *Markers, assessment and access*, 2026-11-09) | Collected unchecked for numeric grading; Submissions enabled for work students turn in. |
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

## 1. Update the Agenda from Katherine's end-of-day changes

When Katherine says at the end of the day what happened, for example "we didn't finish Cycle 9;
it moves to Week 11", update the Agenda when she tells you, before the next daily check:

1. Find the exact course tab and lesson rows for each section she named. A week is a scheduling
   container, not a lesson; two lessons in one week stay separate.
2. Change only the weeks and dates she gave. Keep formulas, links, formatting and every other
   lesson. Read the changed cells back.
3. If part of what she said is unclear (which section, which day), make the clear changes and
   put the unclear item in the daily report. Do not guess.

## 2. The daily check: apply the changes

The existing Dot task runs weekdays at 3 p.m. Eastern for explicitly approved student due-date changes only. It runs with no Ready grade batch; its saved scope controls and does not include assignment creation. Keep it enabled until the morning replacement passes the checks in §6.

For the proposed morning School Claude route, reconcile the Agenda once each school day, independently of grade pickup. Run it even when there is no Ready grade batch or the grade import stops early. Agenda reconciliation does not import grades. Use the following steps only within the saved task's authorization:

1. **Read the Agenda** for every current Biology, A&P and Forensics section: each lesson's week,
   teaching dates and first-assigned date.
2. **Read Schoology** for the same sections: week folders, lesson pages, assignments, due dates.
3. **Compare, lesson by lesson**, matching saved Schoology item IDs to the Agenda lesson. A
   similar title or a new date alone does not make a new item.
   - **Keep** — Schoology already matches.
   - **Add** — a lesson deck the Agenda schedules has no Schoology assignment yet (§3).
   - **Update** — the lesson moved: change the same saved item's week folder, title date and due
     date (§4). Never re-create an assignment that already has student work.
   - **Hold** — only when the match itself is unclear: two candidate items, the wrong section,
     no deck found for the lesson, or a blank or contradictory Agenda date.
4. **Apply every Add and Update.** No approval list. If something is wrong, students will tell
   Katherine and she will change it.
5. **Read back** each changed item: folder and position, title, due date, attachment. A second run
   the same day returns Keep for everything it just did.
6. **Report** one short list: what was added, what was updated, what is on hold and why. Course,
   section and lesson only; no student names, work or grades.
7. **Run receipt.** The weekday 3:00 p.m. due-date check hands in one receipt for each run as job
   `agenda_reconcile`, including a run with nothing to change, under
   [Run receipts](../scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job).

## 3. Create a lesson's assignment

For each lesson deck the Agenda schedules that Schoology does not have yet:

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

- **Fourteen calendar days after the lesson is first assigned** (Grading and Roster 8a,
  2026-11-08; Katherine 2026-11-23: "approximately 2 weeks after that").
- The first-assigned date comes from the Agenda for that exact section and lesson.
- If the Agenda moves a lesson before it was assigned, count from the new date. Once it has been
  assigned, moving a later class meeting does not restart the fourteen days.
- A deadline Katherine set herself stays.
- Set the date in Schoology. Infinite Campus copies it through the Schoology sync; do not change
  Infinite Campus directly.

## 5. Never

Change scores, grades or submissions; delete or re-create an assignment that has student work;
change sharing beyond the copy the Google Drive Assignments app makes; message students or
families; edit the deck itself (that is `vt-skill`).

## 6. Daily prompt for School Claude

For the proposed morning route, Dot gives School Claude this prompt separately from the grade-import prompt. A no-batch result or an early grade-import stop cannot skip this prompt. Before switching, verify a normal run with no Ready batch, an exact signed-in readback for the date handoff, and no second date writer. Until then, leave the existing weekday 3 p.m. Dot task enabled for its due-dates-only scope. A merged skill is not a running job.

```
Daily Schoology check. Read skills/schoology-interface/SKILL.md in kvond/optimized-system
and do §2 for every current Biology, A&P and Forensics section, using §3 for new assignments and
§4 for due dates. Apply every Add and Update without waiting for approval; read each change back.
Then post one short list: added, updated, on hold with the reason. Course, section and lesson
only; no student names, work or grades.
```
