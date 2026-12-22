---
name: schoology-interface
description: Step 1B of the lesson loop - get each lesson into Schoology and keep Schoology matched to the Agenda. Updates the Agenda from Katherine's end-of-day changes, runs a daily Agenda-to-Schoology check that applies the changes itself, creates each new lesson deck's Google Drive assignment so every student gets an editable copy, keeps the due dates already set and moves one only when the Agenda moves its lesson. Schoology steps run in the short morning Chrome run, on school days when Katherine sends "run loop2" after the 6:30 a.m. Loop 2 cloud run has finished its rows, or from her message. Triggers - "Schoology", "put this lesson in Schoology", "Schoology assignment", "student copy", "due dates", "update the agenda", "the lesson moved", "daily Schoology check", "nightly Schoology check".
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

**Where it runs.** An AI runs this skill; the skill names no specific AI (Katherine, 2026-12-05: "school
claude does come back but not as school claude on the map - it should be AI"). This replaces her
2026-12-02 rule that everything runs on her main Claude account and her 2026-12-03 rule that School
Claude and Dot no longer run this skill. Every step that reads or changes Schoology runs in the **morning
Chrome run** (§6): for now, the Loop 2 helper, which drives her connected Chrome through Claude in Chrome (her UD Chrome on the work computer or her home Mac's Chrome, whichever is open and signed in to
Red Clay Schoology; Katherine, December 10, 2026: "I can access the ud claude and browser from my
work computer"). It starts on school days when Katherine sends `run loop2` in her Claude Duet main chat, after the 6:30 a.m. Loop 2 cloud run has finished its rows. The cloud run starts on its own at 6:30 a.m. on weekdays (Katherine, December 10, 2026, later that night: "on its own at 6:30"; this replaces her earlier "id rather manually rin them the  ask you" and that night's "Approve" to no 6:30 a.m. run). No
Go tap (Katherine, 2026-12-05: "there should be no need for a GO if school claude is handling it").
The AI that runs it must be able to work in that Chrome; her own message can also start it. Schoology API (Katherine, 2026-12-18: "I was able to get an API key for Schoology!" and "let it read
and post grades (remember I can fix these) build it"): her Apps Script project holds the key and the
grade code ([scripts/schoology-api](../../scripts/schoology-api/README.md)). It may read turn-ins and
grades and post a Ready score in place of the CSV import, with the same rules: claim the Runs tab first,
dry run before apply, keep any higher score, read every cell back. Nothing else (deleting, messaging,
comments). Katherine, 2026-12-18, picking API posting for `loop2 closure`: "Switch after merge".

**Superseded 2026-12-19.** Katherine moved posting off the Chrome run entirely: "approve", to taking grade posting
off the morning Chrome run and giving it to a scheduled Apps Script trigger at 6:30 a.m. and 2:30 p.m., so the
loop needs no computer open (her words that day: "read for work at 6:30 am and 2:30 pm, instant scores"). She then
approved folding the gradebook readback and the Posted log row into the same trigger, because they are the same
API reads and doing them twice risks two different answers about what posted. **One writer:** the trigger posts;
§6 does not. §6 keeps only what needs a browser or the work itself — the Infinite Campus sync press (step 6, since 2026-12-21), the Notifications read and scoring turn-ins
that exist only in Schoology with no Drive copy — and the CSV Import wizard stays as the fallback for a batch the
trigger could not post. The trigger function does not exist yet; until it does, §6 still posts, and this note says
which way it is going, not that it has arrived. Any assigned AI may write
the Agenda (§1), one at a time (Katherine, 2026-12-04, `ai-ops/DECISIONS.md`). One browser worker at a time.


## Executor portability (Katherine, December 4, 2026)

Katherine wants the school schedule to be runnable by an authorized AI, without requiring Claude Duet as the provider. Follow the [portable schedule](https://github.com/kvond/ai-operations/blob/main/schedule/README.md) for the current assignment and intended trigger. Provider-specific names below describe the last reported implementation; they do not grant another AI access or require a particular AI brand. For now the run is UD Chrome, on her work computer, signed in to Red Clay Schoology (Katherine, December 10, 2026); an eligible replacement uses that same signed-in Chrome profile, starts on school days when Katherine sends `run loop2`, after the 6:30 a.m. Loop 2 cloud run has finished its rows, with no Go tap, or from her direct request, and remains the sole browser/grade writer. Her current request or standing delegation can assign the executor; reconcile any active owner and old saved trigger before a replacement takes over. Do not create a second importer, use a different account/profile as a fallback, bypass an unavailable browser integration, or change the five-step procedure in section 6. There is no second importer: since December 10, 2026 the cloud run's Revision Paper batches are imported by this same run like every other Ready batch.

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

The check runs once each school day in the morning Chrome run (§6), after the import. Run it even when there is no Ready grade batch or the import stops early. It does not import grades. The old weekday 3 p.m. due-date task (Dot, then School Claude) is retired (Katherine, 2026-12-03). The rule stays: when the Agenda changes, the Schoology due date changes. The Teaching Hub is not part of this check (Katherine, December 9, 2026: "I think you should take the hub out of it").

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
  first-assigned date moved, so her spacing is kept. Once it has been assigned, moving a later class
  meeting does not move the due date.
- **The lesson left the Agenda's dates.** When a Schoology due date belongs to a lesson the Agenda
  no longer schedules on a date (moved to a flex or catch-up week, or to a later unit), Hold it and
  report it; do not guess a date.
- **New assignments only.** An assignment this skill creates (§3) gets the due date of that
  course's matching existing items, following her pattern above. With no pattern to follow, use
  fourteen calendar days after the lesson is first assigned (Grading and Roster 8a, 2026-11-08;
  Katherine 2026-11-23: "approximately 2 weeks after that").
- The first-assigned date comes from the Agenda for that exact section and lesson.
- A difference between an existing due date and fourteen days is not a reason to change it.
- **No due date: leave it without one** (Katherine, 2026-12-10: "missing leave without a date"). Never add a due date to an existing assignment that has none, past or future; count it as Keep.
- Set the date in Schoology. Infinite Campus copies it through the Schoology sync; do not change
  Infinite Campus directly.

## 5. Never

Change scores, grades or submissions, apart from the scores and end-of-day zeros in §6 steps 3 and 4; delete or re-create an assignment that has student work;
change sharing beyond the copy the Google Drive Assignments app makes; message students or
families; edit the deck itself (that is `vt-skill`).

<a id="6-the-afternoon-chrome-run"></a>

## 6. The morning Chrome run

Route each Ready batch and each turned-in item from its last verified stage in [Grading Manager](../grading-manager/SKILL.md), and call a score posted only after the gradebook readback it names.

**One-time catch-up from December 9, 2026.** Do these first, before the Import step below, in the next run after December 9, 2026. The ID check runs only while [Biology Schoology IDs](../grading-manager/OPEN-WORK.md#biology-schoology-ids) is open. Its step numbers are the ones this section had before December 10, 2026 (step 2 read Notifications, step 3 scored); since then the logging is step 5 below and every scoring part of this catch-up is done by the Loop 2 cloud run, not this Chrome run. The `Biology IDS` tab of the CSV Upload used to hold Infinite Campus student numbers in `unique_user_id`, which Schoology does not match. On December 9, 2026 a helper filled it from Katherine's Biology gradebook export (Katherine: "Yes, copy them", then she uploaded the export): `unique_user_id` holds each student's Schoology ID, and the student numbers moved to a column at the right end headed `student_number (not an assignment; never import)`.

- **Log and score the turn-ins the December 9 runs skipped.** Before anything else, do step 2 from the Source cutoff of the last Runs row that read Notifications before December 9, 2026 (the December 9 catch-up and 3:15 runs did not read it), and score what it logs under step 3, then import it in the Import step with the current-score check. At least one A2 Forensics turn-in from about 9 a.m. on December 9, 2026 was never logged or graded; log and score it first. Count what this finds in the report, with no names.
- **Check the IDs.** Read `unique_user_id` for every student row. When each is 32 hexadecimal characters in groups of 8-4-4-4-12, skip the copy below. When any row still holds a short number, copy that student's ID from the Biology section's gradebook export in Schoology, matched by student number (the export's `Username`), or by first and last name only when exactly one student fits. Keep the number in the `student_number (not an assignment; never import)` column first and read it back; never change or delete a student number. A row with no sure match stays held; count it, with no names.
- **Import the held Biology batches.** The Biology batches set to `Held: import blocked (Biology IDS ids not found in Schoology)` on December 8, 2026 are rebuilt from the tab with the Schoology IDs and rechecked ([scheduled-school-work](../scheduled-school-work/SKILL.md) intake step 4), then imported in the Import step like a Ready batch, with the current-score check. Their Status goes straight from that hold to `Posted <date time>` or a new `Held:` reason. This is the one exception to never setting a settled batch back to `Ready`, and it does not set them to `Ready`. A held row stays out of the file.
- **Score the held changed revisions.** Each `_S` turn-in held because it differs from its `_F` (Status `Held: revision differs …` or `Held: no _S scoring rule yet` on the Submission audit tab; one in A2 Forensics on December 9, 2026) is scored now under step 3's changed-revision rule (Katherine, December 9, 2026, choosing "Score the revision, keep the higher score": "1"), staged and imported in the Import step with the current-score check.
- **Rescore the approximate completion score.** The one completion score posted on December 9, 2026 as an approximate estimate (A3 Forensics, Case of the Missing Wife; Submission audit Notes `Approximate completion estimate`) is scored again now with that lesson's answer key in hand, so every part is counted: answered parts ÷ all parts × points possible, rounded to the nearest tenth (Katherine, December 9, 2026, choosing "Rescore it": "2"; tenth rule Katherine, December 9, 2026, approving "round to the nearest tenth" for completion scores). Import it only where it is higher than the score Schoology holds. With no answer key found, keep the posted score and list it under Needs Katherine.
- **Round the cut-off Biology day scores.** Lesson Host day scores imported before December 9, 2026 were cut off at one decimal, not rounded (a 14.29 shows as 14.2). For each Biology `Cycle NN · <title> (Day N)` cell in Schoology, recompute the day score from `Biology answers` as [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md) says, round it to the nearest tenth (Katherine, December 9, 2026, choosing "Round them": "1"), and stage and import it only where it is higher than the score Schoology holds now. A score Schoology holds that is the same or higher stays.
- **Report.** Write the counts in your Runs row and run report, with no names.

The `student_number (not an assignment; never import)` column is not an assignment. It never goes in an import file, and it is never mapped to a gradebook column.

**Since December 10, 2026 this is UD Chrome's one short run, and it scores only turn-ins that have no Drive copy** (Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "UD Chrome extension, one short run: import Ready batches into Schoology, read the gradebook back, mark them Posted. Add an extension step to list turn-ins only if some exist only in Schoology and not in Drive"; then "the district allows Red Clay student data in my UD Claude account" and "approve"; ai-operations [DECISIONS](https://github.com/kvond/ai-operations/blob/main/ai-ops/DECISIONS.md), "December 10, 2026: Loop 2 work moves to the cloud; UD Chrome does the Schoology step"). The Loop 2 cloud run (Scheduled task `loop 2 grading`, Sonnet 5.6, weekdays at 6:30 a.m. on its own) does intake, scoring, staging, Revision Papers and the scan growth check, and marks batches Ready ([scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)). This run starts when Katherine sends `run loop2` in her Claude Duet main chat, after the cloud run's Runs rows for today are finished: her main chat starts the Loop 2 helper, which drives her connected Chrome and posts each Ready batch through the Schoology API in her Apps Script project (since December 18, 2026, Katherine: "Switch after merge"); the fallback is attaching the CSV in Schoology's Import wizard by file upload. The side-panel fallback is pasting the `loop2 closure` prompt into the UD Chrome side panel, which cannot attach a file, so it stages its batch `Ready` and stops before the import. A Scheduled task is a cloud routine and cannot reach Chrome; if one is still open, wait and recheck every 5 minutes for up to 45 minutes, then import what is Ready and say what was still open. It runs in Claude in Chrome on either computer, signed in to Red Clay Schoology. **Use the Schoology tab that is already open.** Before opening any Schoology page, look through her open Chrome tabs for one on `redclayschools.schoology.com` and work in it; open a new tab only when none is open (Katherine, December 12, 2026: "you need to look for a tab with schology next time"). Red Clay Schoology is `redclayschools.schoology.com`; `redclay.schoology.com` and `app.schoology.com` showed a sign-in page on December 12, 2026 while she was signed in, so check the address before reporting a sign-in stop. Katherine chose not to ask the district whether Red Clay sign-ins are allowed in a personal Chrome profile (December 10, 2026); if a Red Clay page refuses or warns about the sign-in, stop at that step, say so, and bring her one decision. If Chrome is not connected or Schoology shows a sign-in page, stop and say which; never type a password. It does the steps below in order, with step 5's Notifications read done before step 2:

**Post without waiting for her go** (Katherine, December 21, 2026: "don't hold any posting on my go - I review after"): post, enter the day's zeros, add the student-folder shortcuts and press Sync Changes without asking her first, then report; she reviews afterward ([Grading Manager](../grading-manager/SKILL.md)).

1. **Import.** Since December 21, 2026 a timer posts the morning's Ready batches on its own in the 7 AM hour on weekdays, with no computer open (Katherine: "add the timer"; "its not needed if it runs at 2:15 and 6:30 or 7 am"), and runs again after this closure, about 2:20 to 2:50 PM, as a backup (Katherine, 2026-12-22: "Add it"; [the timer](../../scripts/schoology-api/README.md#the-7-am-timer-and-the-220-pm-backup)). This step posts only a batch still `Ready` that the timer left for it, after setting its Status to `Posting (Chrome <time>)` and reading that back so the timer can't send it too. Post each such batch through the Schoology API, as [Using it in a run](../../scripts/schoology-api/README.md#using-it-in-a-run)
   says: dry run, compare with the batch, then apply, and only read-back matches count. If the API can't be used for a batch,
   import its CSV with the Import wizard instead ([scheduled-school-work](../scheduled-school-work/SKILL.md) intake steps 6 and 7).
   Either way, set each batch's Status and write the Posted log.
2. **Zeros for undone work.** Step 4 below, unchanged: it is Schoology-side work.
3. **Due dates.** Do §2 for every current Biology, A&P and Forensics section.
4. **Copy the staged Biology follow-ups and post the staged Slides comments.** For each **Submission audit** row with Row type `Biology follow-up` and Status `Staged`, copy its follow-up text, exactly as written, into its row in the private Lesson Host follow-ups sheet (the sheet and its Status label are in [vt-lesson-site](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision)), read it back, and set the Submission audit row to `Copied <date time>`. Change no wording and judge nothing. This is the one step that is not Schoology: it stays in this Chrome only because that sheet must stay private to her Red Clay account, so the cloud cannot write it.
   **Post the staged Slides comments** (since December 12, 2026; [Student feedback, 2026-12-12](../student-feedback/SKILL.md#slides-comments-2026-12-12)). For each **Submission audit** row with Row type `Slides comment` and Status `Staged`, open the student's turned-in copy from its Drive link in Chrome signed in to her Red Clay account, check it is in `Schoology Google Drive Assignments` and owned by her, read the comments already on that slide, and add the staged text as a comment on the named answer box, exactly as written, unless the same text is already there, with or without the closing line. A staged text that lacks the current closing line, or ends with the older "A reply here won't be seen." line, is posted with the current line from student-feedback as its last line. Read it back and set the row to `Posted <date time>`. Never @-mention anyone, never change sharing, roles or slide content, and touch no other file. A copy that can't be opened, or a box that can't be found, is set to `Held: <reason>`. Apart from that line, change no wording and judge nothing. This is Drive, not Schoology: it is here because the cloud run cannot comment on a Slides file.
   **Then tell the student in Schoology** (Katherine, December 21, 2026: "yes a memo to them on schoology on the assignment that says feedback is ready for you to answer"). Once a copy's comments are posted, open that assignment's gradebook cell for the student, click the cell's comment icon and type `Feedback is ready for you to answer on slides 3, 8 and 9. Open your notes and answer each comment.`, naming every slide on that copy whose comment has no answer yet (`on slide 44 ... answer the comment.` for one). Leave Display to Student ticked, click outside the box, and read the note back. Replace an older feedback note; never overwrite any other comment, and change no score. Once `schoologyPostFeedbackNotes_` is in the live Apps Script project, use it instead ([README](../../scripts/schoology-api/README.md#the-feedback-is-ready-note)). Count the notes in the run's Runs row.
   **Biology Lesson Host follow-ups get the same note** (Katherine, December 21, 2026, to "Should I add it?" about the Biology note: "Yes, add it"). Students see a Lesson Host follow-up only when they open the lesson, so after the follow-ups go up, tell them in Schoology too. Open the Lesson Host Teacher View in this Chrome (the web app's `/exec`, [vt-lesson-site](../vt-lesson-site/SKILL.md)), open each cycle's lesson and its follow-up section, and list every follow-up marked Posted, not Revised, with its student, Day and Page. For each student, on that lesson's Schoology assignment (`Cycle 10 · Enzymes` for a one-assignment lesson; the `(Day N)` column for each Cycle 09 day), add the note naming every day and page whose follow-up has no answer yet: `Feedback is ready for you to answer on Day 2, pages 4 and 7. Open the lesson and answer each follow-up.` (`on Day 3, page 5. Open the lesson and answer the follow-up.` for one; several days joined with semicolons, `on Day 1, page 3; Day 2, pages 4 and 9.`). Where a day's follow-up has no page (Cycle 09's "Earlier question" rows), name just that day: `on Day 1. Open the lesson and answer each follow-up.` (Katherine, December 21, 2026: "Add Cycle 09 notes"). Add it the same way as the Slides note, or with `schoologyPostFeedbackNotes_` and `days` rows once it is in the live project. Same rules: replace an older feedback note, never overwrite any other comment, change no score, read it back, count the notes in the Runs row. Follow-ups that post after this read get their note on the next closure. Never open the private follow-up ledger or its Protected JSON.
   Follow [the December 15, 2026 first-grading answer-history procedure](../scheduled-school-work/SKILL.md#slides-first-grading-history-2026-12-15): native Slides baselines are saved and read back by the first grader before revision feedback invites editing; a held capture also holds that answer's revision feedback. This run posts only eligible staged comments and adds no slides or revision fields. Later comparison uses the stored baseline, including for an edited version of the same Drive copy.
5. **Turn-ins with no Drive copy.** Schoology's Google Drive assignments save each student's copy in her Red Clay Drive under `Schoology Google Drive Assignments` (one folder per course, one subfolder per assignment; checked December 10, 2026), and the cloud run reads those. Read [Schoology Notifications](https://redclayschools.schoology.com/home/notifications?from_popup) back to the last verified cutoff. For each turned-in item, verify the exact course section, assignment, student, submitted version and submission time, then:
   - **Shortcut in the student folder** (Katherine, main chat, December 21, 2026 11:41 AM: "make sure once something comes in from a student you make a shortcut to it in their student folder"). For every turn-in recorded, in every class, add one Google Drive shortcut (never a copy) to the turned-in file in that student's folder in her Red Clay Drive, skip it if one is already there, read it back, and count shortcuts in the Runs row. Use the same student and folder match as the [record sheets](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging): hold anything unclear, never create a folder, and skip students who left the class. A turn-in with no Drive file (a Schoology-only upload) gets no shortcut; count it as skipped.
   - **It has a Drive copy:** mark it on the **Submission audit** tab as turned in (Row type `Turned in`, Source `Drive copy, turned in per Schoology`, with Turned in at (NY)), so the cloud run knows that copy was submitted and never scores an untouched one. Score nothing.
   - **It has no Drive copy** (an uploaded file, for example): score it here, as below.
   For a turn-in with no Drive copy:
   - write its **Submission audit** row first: Row type `Turned in`, Source `Schoology only`, the exact assignment name and points possible as Schoology shows them, and Turned in at (NY);
   - open the work on screen and score it by the existing rules ([Grading Manager](../grading-manager/SKILL.md) kind for the assignment; completion is the share of the work done × points possible, rounded to the nearest tenth, a real attempt counts, correctness does not, turning work in alone never earns full points; when the share done can't be counted for sure, hold it as `Held: share done unclear`, never post an approximate score: Katherine, December 9, 2026, "Rescore it": "2"; notes `_F` and changed `_S` revisions keep their own rules). Never download the file;
   - write the score to both places, the CSV Upload cell and a **Ready batches** row ([scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), "Every score goes to two places"), then import it as step 1 does and read the gradebook back in this same run. Keep the higher score; never lower one.
   Note the new cutoff in the Runs row's Source cutoff. The scoring part stays only while it finds some (Katherine's condition: "only if some exist only in Schoology and not in Drive"): when five school days in a row find no turn-in without a Drive copy, the overnight review proposes removing it by pull request.
6. **Sync to Infinite Campus, the last gradebook step** (Katherine, 2026-12-21: "another thing that needs to happen is syncing grades between schoology and C should happen every time new grades go in"; "Add the sync step"). Schoology sends grades to Infinite Campus only when someone presses **Sync Changes**, and Schoology cannot schedule that press or let a script start it, so every `loop2 closure` ends with it, after steps 1 to 5 and after any score this run posted. Once the 6:30 a.m. and 2:30 p.m. posting trigger exists, it also carries the scores that trigger put in since the last sync, because Sync Changes sends every new or updated item.
   - For each current Biology, A&P and Forensics section, in the same Schoology tab: open the course, open the **Infinite Campus** app in the course's left menu, go to **Sync Grades** and press **Sync Changes** in the top right. Press nothing else there: no per-item sync, no setting, no Sync to SIS box.
   - Wait, then read each item's status back: Successful, Queued, Error or Not yet synced. Read a Queued item once more before leaving the course.
   - Write the counts for each course in the Runs row's What it did, for example `IC sync Biology: 31 Successful, 0 Error`. For an Error, note the assignment name and the error text Schoology shows on hover; no student names.
   - When a course shows no Infinite Campus app, or Sync Changes is missing or greyed out, change nothing and press nothing else: note it in the Runs row and tell Katherine in the run report, with one recommended next step.
   - Never open, type in or save anything in Infinite Campus itself (agreement 17). Each sync replaces the Infinite Campus score for a synced item with the Schoology score; that is the point, because Schoology is the one grade destination. Alpha marks and items with no grading category don't sync (Red Clay's Schoology Q&A; Schoology's Infinite Campus app guide).

7. **Close the records, before the report** (added December 22, 2026, from Katherine's December 2, 2026 rules as intake step 7 quotes them: "Write every import to the Posted log" and "Ready means waiting, and nothing else"). The December 19 to 21 overnight reviews found 11 posted batches with no Posted log rows, 2 Ready batches rows written over by later batches, and 14 Submission audit rows still reading `Ready` days after their batches posted. Every score that went into a gradebook since the last closure, by any route (the timer, the API, a CSV import, or a score typed in a gradebook cell, which step 3 of "Then, when it goes into Schoology" forbids but which still happens), must leave the same records. This step grants no new way into a gradebook. After step 6, read the Runs, Ready batches, Posted log and Submission audit tabs and fix what is missing, using the Runs row of the run that posted it as the source:
   - every Ready batches row whose Status starts `Posted` or `Partly posted` has a Posted log row with the same Batch ID; write any missing one after the last filled row, with Posted at as plain text from that Runs row (`<date> before <time>` when the minute wasn't recorded), and say in its Notes which Runs row it came from;
   - a Batch ID that the Posted log or a Runs row names but Ready batches no longer has is appended back to Ready batches from those rows, with its settled Status from them, never `Ready`, so the backup timer can't post it again;
   - a score typed with no Ready batch has a Posted log row with Batch ID `none`;
   - every settled Status reads `Posted <date time>`, not a bare `Posted`;
   - every Submission audit row whose Status still reads `Ready (batch <id>)` for a batch that has settled reads `Posted (batch <id>, <date time>)`, or that batch's other settled status;
   - every Posted log Posted at cell is text; a date number is rewritten as text with the same minute.
   Read each fix back and count the fixes in the Runs row's What it did (`Records closed: 3 Posted log rows, 5 Submission audit rows`). Change no score and open no gradebook for this step. The Posted tab needs nothing: it fills itself by formula ([scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), step 4 of "Then, when it goes into Schoology").

**Notifications.** Katherine's December 9, 2026 rule that every run reads Notifications back to the last verified cutoff before it scores or enters zeros (a turn-in from 9 a.m. that day was never graded, because two later runs skipped it) now applies to this run only: do step 5's Notifications read before step 2's zeros, never enter a zero past the time step 5's read has reached, and when Notifications can't be read, hold step 2 for that section and say so. The cloud run finds turn-ins in Drive instead.

   The Submission audit tab (made December 3, 2026) has these columns, in order: Logged at (NY),
   Row type (`Turned in` for these rows, `Sweep run` for the sweep's own row, `Roster` for the Friday roster check in step 6), CSV Upload tab,
   Section, Student, Unique User ID, Assignment (exact Schoology name), Points possible, Turned in
   at (NY), Source, Score in Schoology when logged, Status (for example `Scored in Chrome run`,
   `Held: <reason>`, `Waiting for sweep` or `Already scored in Schoology`), Notes. On a `Sweep run` row, Notes lists the cells cleaned
   (sheet and cell, with the bypass used) and any receipt write failure; leave the student columns
   blank. Student names and IDs stay on this tab and never go into
   receipts, posts or this repository.

Before December 10, 2026 this run scored all the work it logged (Katherine, December 7, 2026: "several students show work they turned into schoology with no grade"); since then it scores only step 5's turn-ins with no Drive copy, and the rest of that scoring lives in the cloud run, under [scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) and [Grading Manager](../grading-manager/SKILL.md), with every rule it had (completion share, `_S` changed revisions, rounding to the nearest tenth, no approximate scores, keep the higher score).

4. **Zeros for undone work** (Katherine, December 3, 2026: "Make sure if something was assigned
   and not done by the end of the day put 0s in right away all classes - remove missing and add 0
   otherwise they don't know what grades are doing"). **Zeros go in on the due date**
   (Katherine, December 16, 2026: "always give zeros on the same day it is due. zeros can be
   upgraded if they turn the work in within 2 weeks"). In every current Biology, A&P and Forensics
   section, take each native assignment in the current grading period whose Schoology due date is
   today or earlier. When this step runs before an assignment's due time on its due date, leave
   that one for the next run that day (the `loop2 closure` run after school) and never for the next
   morning. A zero stays open for 2 weeks: work turned in within 14 calendar days of the due date
   is scored and the higher score replaces the 0. Blood Spatter has no window: any Blood Spatter
   turn-in (A2 and A3 Blood Spatter Webquest and Week 14 Blood Spatter, every student) is scored
   whenever it comes in, and the higher score replaces the 0 (Katherine, 2026-12-18: "Im still
   accepting any work from blood spatter"). The Cycle 09 revision hold still stands: no
   Cycle 09 revision zeros before December 23, 2026 (Katherine, December 10, 2026: "no they can do
   revisions"). Skip the Lesson Host `(Day N)` columns; the morning sweep stages those. Skip too every one-per-lesson 100-point assignment made since 2026-12-16 (Biology `Cycle NN · <title>` from Cycle 10 on, and A&P and Forensics lessons): the cloud run stages its combined score as turn-ins arrive, and its zero at its due date ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md#when-it-posts)).
   Every student with no turn-in (in Schoology from Notifications in step 5, on the Submission audit tab, or a
   paper return in SCANS) and no score gets 0: write it in that column of the CSV
   Upload, make a Ready batch and import it as step 1 does, then read the gradebook back. Where a
   Missing mark is still on a cell that now shows 0, remove the mark. Leave alone any score, a
   turn-in waiting to be scored, Excused or Incomplete, and the other cases in
   [scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)
   ("Not done by the end of the day it was assigned"). Put the counts (zeros entered, Missing
   marks removed) in the Notes of the first Posted log row and in the report; no student names.
5. **Due dates.** Do §2 for every current Biology, A&P and Forensics section.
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
     scores for the new student in this step; step 4 starts with them on the next run, for work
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

Then write the run's Posted log rows (one per batch, or one `none` row when there is no batch),
with the due-date and turned-in counts in the Notes of the first row, and post one short report:
batches posted, turned-in items recorded, due dates added, updated and on hold with the reason,
each course's Infinite Campus sync counts (step 6), and on Fridays the roster counts.
Course, section and lesson only; no student names, work or grades.

A run started from Katherine's message is this same run. If any run scores work (the cloud run, or this run's step 5), it
first writes each score to the CSV Upload and a Ready batches row, then imports it; it never types a
score into a gradebook cell, and it notes the posting in the Posted log, the batch Status, the Submission audit row and today's Last run date row ([scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging),
"Every score goes to two places", Katherine, December 3, 2026).

Model: her main chat's model, for the whole run: it judges no growth and writes no papers; step 5's completion scores follow the counting rules above. It is `loop2 closure`: she sends "run loop2" or "loop2 closure" in her main chat, not a saved shortcut
([Scheduled shortcuts](https://github.com/kvond/ai-operations/blob/main/schedule/executors/school-claude.md#scheduled-shortcuts)
in `schedule/executors/school-claude.md`; `ai-ops/DECISIONS.md`, December 10, 2026). The cloud run, on Sonnet 5.6, does all scoring and judgment.

```
Morning Chrome run. In my UD Chrome, signed in to Red Clay Schoology, read skills/schoology-interface/SKILL.md §6 in
kvond/school-skills and do its six steps in order: post each Ready batch through the Schoology API (Import wizard if the API can't be used), read it back and write
the Posted log, enter 0 and remove Missing for work given out and not turned in, do §2 for every current
Biology, A&P and Forensics section, copy the staged Biology follow-ups into the private follow-ups sheet,
then read Notifications: mark each turned-in Drive copy on the Submission audit tab, and score, stage, import
and read back each turn-in with no Drive copy, logged with Source `Schoology only`. Last, in each course's Infinite Campus app
press Sync Changes, read each item's status back and log the counts in the Runs row. Never open Infinite Campus itself.
Never download a file. Post one short
list. Course, section and lesson only; no student names, work or grades.
```
