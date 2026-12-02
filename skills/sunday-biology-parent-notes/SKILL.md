---
name: sunday-biology-parent-notes
description: Weekly Biology parent notes in I-Tracker Pro for students on Katherine's current Biology roster. Covers the Sunday sweep, status check and draft-only run, the guardian check and automatic post (Katherine, 2026-12-01), and on-demand runs when she asks midweek. Holds the content rules (Schoology current grade, skull/fire/seedling missing lists, due date plus 14 days, individual Revision Paper and growth links), what counts as missing work, and where guardians come from. Read Current Working Agreements first. Triggers - "parent notes", "Biology parent notes", "Sunday parent notes", "Friday parent notes", "notes to parents", "I-Tracker notes", "missed lesson notes", "notes for Biology families".
---

# Sunday Biology Parent Notes

Katherine's weekly Biology parent notes, written in I-Tracker Pro. This file is the skill.
It moved here from the school operations runbook on 2026-11-25. Read it only from
GitHub `main` (Katherine, 2026-11-28).
The procedure in §3 is Katherine's workflow of 2026-11-22
([PR 114](https://github.com/kvond/optimized-system/pull/114)), aligned to the saved task in
[PR 126](https://github.com/kvond/optimized-system/pull/126). §0, §1, §2, §4 and §5 settle the
source conflicts School Claude reported on 2026-11-25. They add no new rule: each one
restates a decision Katherine already made and says which source wins. Steps 8 to 10 of §3
changed on 2026-12-01, when Katherine decided that the notes post automatically, with no
preview, after a guardian check.

**Who runs it.** The saved Sunday task (Dot), which is the same task as the earlier Friday
Biology parent notes, renamed. School Claude runs it on demand from Katherine's manual parent
prompt in the signed-in school browser (§4). One worker at a time.

**Scope.** Students currently on Katherine's Biology roster. I-Tracker Pro only, not email or
Gmail. No other course, channel or audience.

## 0. Sources, and the older rules this replaces

| Source | What it supplies now |
|---|---|
| This skill | Timing, holds, the guardian check, posting, content rules and guardians. It governs Biology parent notes. |
| Current Working Agreements (private Page) | How Katherine and Dot work. Read it first. |
| Grading and Roster (private Page; backup in `ai-ops/workflow-contracts/school-operations-runbook.md`) | What a complete sweep covers (intake rule 2), new students (roster rule 1), and late work accepted (2026-11-06). |
| Grade destination, 2026-11-19 (`ai-ops/HANDOFF.md`) | Schoology is the one grade destination. Infinite Campus fills from the Schoology sync. |
| The Friday Parent Notes snapshot, `reference/pages/2026-11-13/friday-parent-notes.md` (the Page it was copied from no longer exists) | Superseded for this routine: its Friday afternoon timing, its Infinite Campus grade check and its line ruling out teacher review. Its content rules (instructions 3 and 4) are carried into §1. Do not run from the snapshot. |
| School Operations Schedule (private Page) | Its Sunday afternoon row, with the Infinite Campus check, is older than this skill. Check the saved task's actual time; follow this skill for what to do. |
| Friday iTracker missed-lesson notices (`ai-ops/workflow-contracts/school-friday-itracker-notices.md`, 2026-10-13) | A separate, older routine; the ownership table lists it as hand-triggered. It adds no rules to Biology parent notes. Where the two differ, this skill governs for Biology: the note shows the current grade (Katherine asked for it, so the older line against unrequested overall grades does not apply), missing work goes in the skull/fire/seedling lists rather than a "three most recent" list, and the cadence is Sunday. Its evidence bar agrees with §1 and still applies: a blank, a zero, a low grade or a partial source list does not prove a missed lesson. |

## 1. What goes in a note

1. **Current grade.** Put the current grade in the note: the student's current course grade as
   Schoology shows it, read after the run has verified that the sweep's scores posted (§3,
   step 4). Not Infinite Campus. If scores the sweep found have not posted, the grade is not
   current yet: hold that note.
2. **Missing work.** List it under skull / too late, fire / get it done soon and seedling /
   still workable. Use actual due dates and the most recently due eligible work. Never list
   future or not-yet-due work.
3. **The reminder window.** Due date plus 14 calendar days, America/New_York. The cutoff date
   is the last eligible day. Before drafting or sending a reminder, apply Katherine's latest
   dated cancellation and any earlier marking-period cutoff. Later dates are closed. A closed
   assignment may stay under
   skull / too late but is not offered as an actionable grading or extra-credit opportunity.
   This is a parent reminder window only. It never limits accepting or grading submitted
   lesson Notes and Revisions (Katherine, 2026-11-06).
4. **Due dates.** Take them from the Master Agenda (`Agenda 26-27 CLEAN`) and Schoology. If
   they conflict, including an assignment posted in Schoology after its own listed due date,
   settle the date from the Master Agenda. If it stays unsettled, leave that lesson off the
   missing lists, say so in the report, and leave the date for the nightly Schoology check
   (`skills/schoology-interface/`). Do not guess.
5. **Extra-credit links.** Keep extra credit separate and use Katherine's approved wording: 10
   formative extra-credit points for each of the two eligible current-work opportunities.
   From the Grading Checklist, link the latest individual Revision Paper, Growth of Concepts
   and Growth of Writing for the eligible student and lesson, not a class packet or older
   versions. Include an unreturned Revision Paper for weekend follow-up within the window,
   after reconciling scan receipts. Include only growth outputs actually generated. Say the
   links are there in case the student loses the handout, and that parents can see growth in
   scientific understanding. Verify that each individual link belongs to this student and is
   accessible to the intended recipients with existing permissions. If access is unverified,
   leave out the link and report it privately. Do not change sharing or claim a handout was
   given without confirmation.
6. **Nothing else private.** No disciplinary labels, guessed explanations or other private
   data Katherine did not ask for.

### What counts as missing

A lesson is missing only when a completed sweep checked every turn-in route for that student
and lesson through its cutoff and found no work. These are not missing work:

- a zero or blank in Schoology, a Schoology "Received 0/N" submission count, or a low course
  grade. Biology work also arrives as saved Drive copies, through older Turn-in Forms and on
  paper, so a Schoology count alone is not coverage, and a scored assignment proves work
  arrived;
- work turned in and awaiting grading;
- work not yet due, exempt work, and unreadable or unmatched files;
- work due before the student enrolled (Grading and Roster, roster rule 1);
- a lesson whose due date is unsettled (item 4).

The turn-in routes are the ones the Grading and Roster intake covers: Schoology turn-ins for
each current section; saved copies in school Drive, including the 🌿 Biology folder of
`📤 TurnIt in Folders`, 📥 UNSORTED submissions and wrong folders; the lesson's Turn-in Form
where one exists (`📤 Turn it in_Google Forms`); and returned Revision Paper scans. Record which
routes, lessons and sections were checked, and the cutoff. If a route cannot be checked, the
sweep is incomplete for the students it covers: hold them, and name the route and the access
that would open it.

## 2. Guardians

1. During the draft step, open each student's SIS Contacts in I-Tracker Pro. Reading SIS
   Contacts is part of drafting and changes nothing.
2. Name only guardians listed there. Recipients on earlier notes, Katherine's or another
   teacher's, are not a guardian source, even when they look current.
3. Never guess, use a household label or substitute an emergency contact.
4. If a guardian cannot be verified, or has no usable contact listed, hold that note and say
   why.

## 3. The Sunday run

All times America/New_York. This documentation changes no saved task, schedule or school
record; check the saved task's actual time before relying on the times here.

**Sunday 2:30 a.m. — sweep and Schoology CSV Upload**

1. Check new Schoology submissions and returned Revision Paper scans since the last verified sweep, across every turn-in route in §1.
2. Prepare only verified scores in the existing Schoology CSV Upload under the established scoring rules. Record the number of new verified scores, including zero. Then hand this sweep's run receipt to the Hub as in [Scheduled school work, intake step 5](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), so the School Work status reads this run. The receipt holds aggregate counts only, never student details, and it is not a grade upload.
3. Schoology posting is handled separately: Dot opens School Claude through Desktop Commander to post Ready batches ([school_claude_handoff](https://github.com/kvond/ai-operations/blob/main/ai-ops/architecture/overview.md#operational-handoffs)). Do not upload or post grades in the parent-note workflow. A Ready batch is not proof that scores posted.

**Sunday 9 a.m.: draft, then automatic post**

4. Verify the sweep was completed and recheck Schoology for expected posted scores. A missing or incomplete sweep is not a zero. If the completed sweep verified zero new scores, no upload is needed. Draft only for students whose applicable scores are verified posted or whose completed sweep verified no updates. Hold any student whose verification is missing. Never list turned-in work awaiting grading as missing.
5. Draft under §1, using Schoology for any grade shown. Verify intended guardians in each student's SIS Contacts in I-Tracker Pro (§2). Never guess, use a household label or substitute an emergency contact. Hold the note if guardians cannot be verified.

**Automatic post, right after the draft**

6. Post the notes automatically. Katherine decided on December 1, 2026 that the Sunday Biology parent notes post automatically, with no preview and no wait for her approval. Do not show her the drafts first. Run steps 7 and 8 for each drafted note in this run, post every note that passes, and hold only the notes that fail a check.
7. Check each note immediately before posting it, in this order. Any check that fails holds that note: do not post it, list it for Katherine with the reason, and go on to post the rest.
   - Recheck the student for new work since the draft and for a note already saved this week. If new work changes the note, redraft it under §1 and check it again. If a note already exists, do not duplicate it.
   - Confirm the identity. The exact student, course, section, assignment and marking period the note names must match the student's records in Schoology and I-Tracker Pro.
   - Read the student's current grade and assignment status in Schoology now, and compare every grade and status statement in the note with it. If they differ, redraft the note from what Schoology shows and compare again. Hold the note if the two still cannot be reconciled, or if Schoology's grade is unavailable or changes while you check.
   - Confirm the student is still on Katherine's current Biology roster.
   - Run the guardian check, which is required for every note. Reopen the student's SIS Contacts in I-Tracker Pro, the guardian source in §2. Confirm that every guardian the note will go to is listed there for this student, under the same name, with a usable contact. The guardians you verified while drafting (step 5) are what you check, not the proof; the proof is SIS Contacts as it reads now. Hold the note if any guardian does not match, is no longer listed, or cannot be checked because SIS Contacts will not open or reads unclearly.
   - Last, check the final note independently of how it was drafted. Read it fresh, as if someone else wrote it, against Schoology, the missing-work rules and the content rules in §1. Hold it if any statement is wrong, or if anything in it falls outside §1 and would need a new judgment about what to tell a family.
8. Select only the guardians who passed the check under SIS Contacts and save. Then read back the posted record: reopen the note and confirm the saved text, student and recipients match the checked note, and record the note as posted and verified, failed, or unverified. If the save is uncertain, stop work on that note, record it as unverified, list it for Katherine, and go on with the rest; do not retry automatically. A draft is not a sent note.
9. Report counts and reasons for holds privately (§5), including each note held at a step 7 check and each note that failed or stayed unverified at read-back. Keep student and family details out of Slack and GitHub.

No grade changes, guardian record changes, sharing changes or schedule changes. Do not use Canvas, and do not query Infinite Campus to compose a note.

**Copy-ready prompt**

Backup of the saved task's prompt as aligned in PR 126. The saved task reads this skill
first, so §1, §2 and §4 apply without changing the saved prompt. The text below includes the
automatic post of December 1, 2026. Until the saved task's own prompt is changed to match, the
saved task still stops at its older review step.

```text
SUNDAY BIOLOGY PARENT NOTES
Current Biology roster only, through I-Tracker Pro, not email or Gmail. All times America/New_York. Read Current Working Agreements and this skill first.

2:30 a.m. Check new Schoology submissions and returned Revision Paper scans since the last verified sweep. Prepare only verified scores in the existing Schoology CSV Upload under the established scoring rules, and record the number of new verified scores, including zero. Schoology posting is handled separately. Do not upload or post grades in this workflow.

9 a.m. Draft. Verify the sweep was completed and recheck expected scores against Schoology. A missing or incomplete sweep is not a zero. If the completed sweep verified zero new scores, there is no upload to wait for. Draft only for students with verified posted grades or verified no updates. Hold students whose verification is missing. Work that is turned in and awaiting grading is not missing work. Use Schoology for any grade in the note. Keep the existing content rules: skull/too late, fire/get it done soon and seedling/still workable; separate individual Revision Paper, Growth of Concepts and Growth of Writing links; due date plus 14 calendar days; Katherine's approved credit wording. Name the intended guardians only after verifying them in the student's SIS Contacts in I-Tracker Pro. Never guess, use a household label or substitute an emergency contact. If a guardian can't be verified, hold that note and say why.

Automatic post. Katherine decided on December 1, 2026 that these notes post automatically, with no preview and no wait for her approval. Immediately before posting each note, recheck the student for new work since the draft and for a note already saved this week. If new work changes a note, redraft it and check it again. Do not duplicate a saved note. Confirm the exact student, course, section, assignment and marking period against Schoology and I-Tracker Pro. Read the student's current grade and assignment status in Schoology and reconcile every grade and status statement in the note with it; redraft if they differ, and hold the note if they still cannot be reconciled or the grade is unavailable or changing. Guardian check, required for every note: confirm the student is still on the current Biology roster, reopen the student's SIS Contacts in I-Tracker Pro, and confirm that every guardian the note will go to is listed there for this student, under the same name, with a usable contact. Last, check the final note independently, read fresh against Schoology and the content rules, and hold it if any statement is wrong or anything in it would need a new judgment. If any check fails, do not post that note; hold it and list it for Katherine with the reason, and post the rest. Select only the guardians who passed the check under SIS Contacts, save, then read back the posted record: reopen the note, confirm the saved text, student and recipients match the checked note, and record it as posted and verified, failed, or unverified. If a save is uncertain, stop work on that note, record it as unverified, list it for Katherine, and go on with the rest; do not retry automatically.

Report. Send Katherine one short private result, never Slack: notes drafted, posted and reopened, and held, with the reason for each hold. Keep student and family details out of Slack and GitHub. Do not change grades, guardian records, sharing or schedules.
```

## 4. On-demand runs

Katherine may ask for notes outside Sunday, for example through School Claude's manual parent
prompt. Run the same steps now, in order. Do not stop because the last Sunday sweep is old and
ask whether to run one.

1. Set the sweep cutoff to the start of this run. Find the latest completed sweep in the
   Grading Checklist's Submission audit. Reuse only the sections, lessons, routes and time
   intervals it actually checked.
2. For each lesson in the reminder window, run the sweep checks yourself now, across every
   turn-in route in §1. For previously checked routes, check for submissions after the recorded
   cutoff through this run's cutoff. For any gap in earlier coverage or a route with no record,
   check the uncovered interval as well. Record the coverage where the Grading and Roster
   intake records it, in the existing Submission audit. Leave the Schoology CSV Upload and
   grade posting to their owners.
3. Draft under §1 and §2 and §3 steps 4 and 5, and show Katherine every exact draft and intended
   guardian privately for review. Students whose newly found work is not yet scored and posted
   are held as awaiting grading, never listed as missing.
4. Save nothing in I-Tracker Pro in this run. The automatic post in §3 steps 6 to 8 is for the
   Sunday run only (Katherine, 2026-12-01). An on-demand note is sent only in a separate later
   action after Katherine explicitly approves the exact note and guardians. That send rechecks
   and saves as §3 steps 7 and 8 do, including the guardian check. If new work changes a note,
   show it to her again and wait for fresh approval.
5. If a lesson's window closes before the next Sunday run, give that date in the report.

## 5. Report

One short private result to Katherine, never Slack or GitHub:

- sweep coverage: the cutoff, and the lessons, sections and routes checked, plus anything
  unchecked;
- notes drafted, posted and verified at read-back, failed or unverified, and held, including any
  held at a step 7 check; for
  an on-demand run, notes shown for review and approved;
- holds grouped by reason, with a line for a student only where the reason differs;
- each scheduled phase also hands in one run receipt under
  [Run receipts](../scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job): the
  2:30 a.m. phase as job `sunday_notes_prep` (its intake sweep hands in its own sweep receipt as
  well), the 4 a.m. check as `sunday_notes_0400` and the 9 a.m. run as `sunday_notes_0900`. Counts
  only in the receipt; the private result keeps the notes, students and guardians. On-demand runs
  hand in none;
- only decisions Katherine actually needs to make. Which grade to show, where guardians come
  from and which cadence applies are settled in §0 to §2; do not hand them back as conflicts.

## 6. Check fix and verify

Apply the Current Working Agreements check fix and verify loop to each batch. Completion
evidence is the privately recorded eligible Biology coverage; the 2:30 a.m. completed-sweep
count and the 9 a.m. verified draft-only run (or, on demand, the
recorded sweep coverage, the drafts and Katherine's approval of each exact note and guardian
before any send); reconciled due-date cutoffs and returns; the step 7
checks of each note: new work and duplicate notes, identity, the Schoology grade and status
reconcile, the guardian check against SIS Contacts and the independent final check; only
guardians who passed the check selected; and the read-back of the posted record. Prepared
text is not sent. Verify the next actual Sunday run does not repeat the repaired failure,
duplicate a note or revive closed opportunities.
