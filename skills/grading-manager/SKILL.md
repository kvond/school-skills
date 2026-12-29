---
name: grading-manager
description: The Loop 2 entry point for any authorized AI. It answers "I have this piece of student work at this stage. What happens next, who owns it, and how do I know it happened?" for Schoology slide Notes, Biology Lesson Host first answers and inline revisions, paper revisions and completion work, and links each stage to the rule that governs it.
---

# Grading Manager

Use this skill whenever you hold a piece of student work and need its next step in Loop 2: take in work, give feedback, revise, grade. The School System Map stays Katherine's overview of the whole system; this skill is the routing guide. It restates no rule. Each stage links to the skill that governs it.

The stages live in one data file, [stages.json](stages.json). [STAGES.md](STAGES.md) is the readable copy, generated from it. The script [grading_manager.py](scripts/grading_manager.py) answers from the same file:

```sh
python3 skills/grading-manager/scripts/grading_manager.py next notes --verified notes.ready
python3 skills/grading-manager/scripts/grading_manager.py waiting-on-katherine
python3 skills/grading-manager/scripts/grading_manager.py check
python3 skills/grading-manager/scripts/grading_manager.py render
```

`next` prints the next stage's owner, action, destination, evidence and what to reopen. With `--verified none` it gives the first stage. It exits `3` on a stage that is not established, so no AI proceeds on it, and `2` on an unknown kind or stage.

## Run Loop 2 for a course, section and assignment

Katherine starts a grading run with this prompt (December 3, 2026):

> Run Loop 2 for [course, section, assignment]. Start from the GitHub school skills. Use Grading Manager if it's on main; otherwise use intake and CSV staging. Start at the last verified step and follow the route for this type of work. Don't ask me to upload a CSV or switch grade writers. If you can prepare but can't post, hand off the batch to the authorized Schoology writer. Call it posted only after gradebook readback. Tell me what landed, link to it, and tell me if anything actually needs me.

**Score turn-ins as they come in** (Katherine, December 19, 2026: "always score as things come in don't hold til the due date just don't score anything 2 weeks from due date"). Score and stage work the run it arrives, even before its due date, and post it at the next Schoology step. Give no zero before the due date. Don't score work turned in more than 2 weeks after its due date, except Blood Spatter ([when it posts](../scheduled-school-work/one-assignment-per-lesson.md#when-it-posts)).

**Post without waiting for her go** (Katherine, main chat, December 21, 2026 2:26 PM: "I don't know how to say this more stronglyy than I already have - don't hold any posting on my go - I review after"). No run waits for her go: Duet grades and stages validated batches Ready; the existing API timer is the only score poster, in its 7 a.m. window and approximate 3:00–3:30 p.m. backup. The 2:35 closure does browser-only work, records turn-ins and syncs grades; it does not post or take over Ready batches. Each run then reports, and she reviews afterward. Never hold a validated batch for her go. A score held for another reason (share done unclear, no baseline, no column) stays held.

Do it in five steps.

1. **Decide the kind of work** from the course and the assignment name, using each kind's `matches` line in [STAGES.md](STAGES.md). Check in this order. A Biology cycle from Cycle 09 on is `lesson_host_first_answers`, even when its Schoology name ends `_F` or `_S`: Cycle 09 scores into its `Cycle NN · <title> (Day N)` columns, and from Cycle 10 on every part of the cycle scores into its one 100-point `Cycle NN · <title>` assignment. Since 2026-12-16 every new lesson in every class is one such assignment: score each part by its own kind below, into its part column, and stage only the combined score ([one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md), Katherine, 2026-12-16). Grade it in two passes on one count, notes then revisions, with the growth report as the follow-up paper ([how the combined lesson is graded](../scheduled-school-work/one-assignment-per-lesson.md#how-the-combined-lesson-is-graded)). Any other name ending `_F` or `_S` is `notes`. A typed revision on the Lesson Host, on the page or under a follow-up, is `lesson_host_inline_revisions`. A returned Revision Paper is `paper_revisions`. Everything else is `completion`, as [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) says.

2. **Find the latest stage whose evidence you can see** for that exact section, assignment and student. Reopen from the end and stop at the first one that shows it: the Schoology gradebook cell, the Posted log row and the batch's Status in Ready batches, the Schoology CSV Upload column, the Submission audit row, the Schoology assignment's submissions list, the Schoology Notifications page. For Lesson Host work, read `Biology answers`, tab `answers`, in place of the last two; for paper work, read SCANS and the student's folder. A notification or a submission alone verifies no stage yet: use `--verified none`. Never take a stage as done from memory, a chat message or another run's report.

3. **Act only on a stage you own.** Run `next` with the stage you found. If the owner is you, do the action and nothing past it. If it is another worker, prepare what you are allowed to and hand it over. Duet stages validated batches Ready; the existing Schoology API timer is the only score poster, in its 7 a.m. weekday run and 3:00–3:30 p.m. backup. The 2:35 p.m. UD Chrome closure handles browser-only work and never takes over a Ready batch ([schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-closure)). Never ask Katherine to upload, attach or map a CSV, approve a preview or switch grade writers, and never type a score into a gradebook cell. A stage owned by the Lesson Host timer needs nothing from you but a count.

4. **Write the receipt the stage names, then read it back.** Each stage lists its receipt: a Submission audit row, a Ready batches row, a Sweep receipts row, today's Last run date row or a Posted log row. A timer pass with no Ready batches is verified by its entry read back in today's Last run date row. A posted batch requires both every intended gradebook cell read back and a matching Posted log row with the same Batch ID; a timer Runs receipt or Last run date entry alone is not posting proof. Call a score posted only after both checks.

5. **Report once:** what landed, by course, section and assignment, with counts; a link to the section gradebook; and only what actually needs Katherine. A stage of hers goes in the Morning School Brief as `waiting-on-katherine` words it, and only when a live record shows it is due. No student names, IDs or scores in shared places.

## What counts as proof

Katherine's words: a Schoology notification points to work; the assignment confirms the submission; the gradebook confirms the score. A CSV marked Ready is not a posted grade.

In the same way, a staged score is not a posted score, a receipt row is not a posting, and a feedback suggestion is not a student revision. First-answer credit never waits for a revision. Typed Lesson Host revisions and paper revisions are separate kinds with separate scores.

## Resume after an interruption

A run starts at the last step whose result it can read back at the destination, never from its own memory or a report. Before any retry, check the key the rules already use for that step.

- **Turn-in:** the Submission audit `Turned in` row for that section, student and exact assignment. Several notifications for one student and assignment are one row ([schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-closure)). A resumed or catch-up grading run still reads the last verified turn-in evidence before it scores or enters zeros; the browser closure records Schoology Notifications for Duet and never scores them.
- **Staging:** the CSV Upload cell for that student and exact column, and the batch's Batch ID in Ready batches. Keep the higher score. A batch with a settled Status is never set back to `Ready`, and only rows whose Status is exactly `Ready` are waiting ([intake steps 4 to 7](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)).
- **Sweep:** one Sweep receipts row per run and one Last run date row per date; a later run the same day updates that row. Do not rerun a sweep to produce a receipt ([run receipts](../scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job)).
- **Posting:** the existing API timer is the only Ready-batch score writer; its weekday 7 a.m. run has a 3:00–3:30 p.m. backup. Read the gradebook and posting records after an interruption; report discrepancies to Duet for reconciliation, without importing scores or creating or changing posting receipts. Never resend an uncertain batch. A posted timer batch is complete only when its intended gradebook cells read back and its matching Posted log row is present.
- **Lesson Host feedback:** one follow-up per saved answer, keyed by its Receipt key in `C09 Feedback`. Never write a second feedback for a response that already has a posted follow-up, and never open Protected JSON ([Cycle 09 section](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision)).
- **Paper feedback:** reuse a matching verified report version before writing another, and resume a failed filing from the saved file, not a new assessment ([student-feedback](../student-feedback/SKILL.md), section 5 of 6).
- **Scans:** one receipt per scan file and version. A scan already registered is never processed or credited again.

When saved evidence conflicts with a report, use [Failure diagnosis and recovery](../improve-system/SKILL.md#failure-diagnosis-and-recovery) before any rerun.

## What starts a Grading Manager run

Open this skill whenever one of these happens. Each starts at the item's last verified stage.

1. **Katherine's Loop 2 prompt,** "Run Loop 2 for [course, section, assignment]", sent to any authorized AI.
2. **The Loop 2 cloud run, on Sonnet 5.6, weekdays at 6:30 a.m. on its own** (her Scheduled task `loop 2 grading`; Katherine, December 10, 2026, later that night: "on its own at 6:30") (Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; ai-operations DECISIONS, "December 10, 2026: Loop 2 work moves to the cloud; UD Chrome does the Schoology step"), starting with its intake sweep under [intake and CSV staging](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging): every item it reads, scores, stages or holds. 
3. **The same cloud run's feedback part, right after its intake** (before December 10, 2026 UD Chrome's `loop2-feedback` shortcut, Katherine, December 9, 2026), under [Student feedback, 2026-12-09](../student-feedback/SKILL.md#feedback-run-2026-12-09). Its two paper jobs share one all-class packet (`paper.written`): the Google Slides job writes one revision question per answered slide, staged for UD Chrome to post as comments on the student's copy, and, when a new unit starts, one growth-and-writing paper per student for Forensics and A&P ([Student feedback, 2026-12-12](../student-feedback/SKILL.md#slides-comments-2026-12-12)), and the Biology Lesson Host job writes the follow-ups on the site and, at the end of each cycle, one growth-and-writing paper per student ([Student feedback, 2026-12-10](../student-feedback/SKILL.md#biology-on-site-2026-12-10)). Its scan growth check then takes each returned paper scan from `paper.growth_checked` through `paper.posted`. Biology follow-ups are staged on the Submission audit tab for UD Chrome to copy into the private follow-ups sheet.
4. **UD Chrome's [short Schoology closure](../schoology-interface/SKILL.md#6-the-afternoon-chrome-closure)** started when Katherine sends `run loop2` after the cloud run's rows are finished or by the scheduled 2:35 task; signed in to Red Clay Schoology, it performs browser-only work and records turn-ins for Duet. It does not score, stage, import or post grades, with one exception: right after its Notifications read it stages that day's due-date zeros in its Chrome tab of the CSV Upload ([schoology-interface §6](../schoology-interface/SKILL.md#6-the-afternoon-chrome-closure), step 2; Katherine, 2026-12-28: "keep same day zeros"). The existing Schoology API timer is the only score poster; the closure reads its receipts and leaves any Ready batch for the timer.
5. **The Morning School Brief,** which runs `waiting-on-katherine` and lists a stage of hers only when a live record shows it is due.
6. **Any authorized AI holding a piece of student work** that needs to know what happens next, who owns it, or whether a step really happened, including a run resuming after an interruption.

## Where an individual problem goes

A problem with one student's work is recorded in a private record that already exists. Write it there, read it back, and go on with the rest of the batch. Make no new tab, sheet, file or tracker for problems. Student names and IDs go only on the private checklist tabs (the problem itself on the **Submission audit** tab; the class tabs hold only links to each student's work and feedback); **Sweep receipts** hold counts, assignment names and column letters only; nothing about a student goes in GitHub or a post, except the student names the Morning School Brief puts on lines Katherine must act on ([its step 5](../scheduled-school-work/SKILL.md#morning-school-brief), her words of December 4, 2026). All tabs named here are in the private Grading Checklist. A reusable fix, with no student details, goes on [known-fixes.md](known-fixes.md) instead.

- **A held score,** meaning one that is not a number, is far over the points possible, is a duplicate, or sits on a scale that can't be compared: the batch's **Ready batches** Status reads `Held: <reason>`, the student's **Submission audit** row says why, and the **Sweep receipts** row counts it ([intake](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) steps 4, 5 and 7).
- **A file that can't be opened, or a submission with no file, link or text:** the student's **Submission audit** row names the hold and **Sweep receipts** counts it. If a whole source can't be opened, the receipt's Result is `partial` and its Notes name the source. Never guess at work you can't open.
- **A student, section, assignment or version that can't be verified:** hold the item, say on its **Submission audit** row what did not match, count it on **Sweep receipts**, and go on with the verified matches (intake steps 1 and 2).
- **A missing column in the Schoology CSV Upload:** not a hold. Add the column at the end of that section's tab, titled with the exact Schoology assignment name, and name it in the **Sweep receipts** Notes.
- **A Lesson Host cycle with no Schoology column for it:** the cycle's **Ready batches** row reads `Held: <reason>` naming the missing column (Cycle 09: its day column; Cycle 10 on: its one `Cycle NN · <title>` assignment). Never move day scores into the single `_F` or `_S` column.
- **A failed import, or one that stopped before Confirm:** a **Posted log** row with Rows posted `0` and the reason, and the batch's Status `Not posted: <reason>` or `Partly posted`. Read the gradebook before any retry and never upload a row twice (intake step 7).
- **An import that could not start,** because Chrome is not connected or Schoology shows a sign-in page: the batch stays `Ready`, the run's report says which, and the `exception.schoology_sign_in` handoff goes to Katherine.
- **A receipt that could not be written:** say so in the sweep's `Sweep run` row on **Submission audit** and in the run report. Do not rerun the sweep to make one.
- **A scan page that can't be matched to a student, lesson or original response:** hold the page in SCANS, do not file or score it, note it on its **Submission audit** row and count it on **Sweep receipts**. Only a page that can't be matched to a student goes to Katherine, as `exception.unmatched_scan_page`; record her answer in that row's Notes with its date and source.
- **A Lesson Host follow-up that can't be matched to its answer:** nothing to record. The Lesson Host posts nothing for that answer and offers no revision box; the sweep counts only rows in `C09 Feedback` ([Cycle 09 section](../vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision)).
- **Paper or Slides feedback that can't be matched,** because of an unclear identity, a missing or misplaced revision, or a file or version problem: the reason goes privately in the Teacher Notes of the teacher-only Growth record for that class and lesson, and no student page is printed for it ([student-feedback](../student-feedback/SKILL.md), parts 1 and 4).

## Individual students

Katherine's standing rules about one student are kept privately in the **Student standing rules** tab of the Grading Checklist, because this repository is public (Katherine, December 7, 2026; Katherine, December 9, 2026, approving the Grading Checklist tab). Read that tab before acting on any student's work. No student's name goes in this repository.

## Where a teacher handoff is sent

A teacher handoff is a stage Katherine owns. It exists only when she has something to do that no AI can do or verify for her. [STAGES.md](STAGES.md) lists each one with its action, when it is needed and the private file to open, named but never linked in GitHub; the live link is added from private records when the handoff is sent. The exceptions under "Only when it comes up" there arise only when something goes wrong.

1. **The Morning School Brief, by default.** Every waiting stage of hers goes in the brief, listed by `waiting-on-katherine`, and only when a live record shows it is due ([Morning School Brief](../scheduled-school-work/SKILL.md#morning-school-brief)).
2. **A decision only she can make** is recorded once on the **Waiting on you** tab of the Grading Checklist, and whichever authorized AI she is talking to asks it, one decision at a time, with the exact item, a direct link and multiple-choice options with a recommendation (Decision 3, December 5, 2026, in `ai-ops/DECISIONS.md` in kvond/ai-operations; Working Agreement 11 in the [Project Manager skill](https://github.com/kvond/ai-operations/blob/main/skills/project-manager/working-agreements.md)). The brief lists it as waiting; it is not asked again there.
3. **A text only when all three are true:** the action is time-sensitive, texting is authorized, and texting is enabled. Texting is not enabled: Katherine agreed on December 2, 2026 to drop the school-day texts (`ai-ops/DECISIONS.md` in kvond/ai-operations), so no handoff goes by text. Do not turn texts back on and do not make a schedule for any handoff.

These never go to her as a handoff: anything an AI can do or verify itself; a staged CSV or a `Ready` batch, since the existing API timer posts eligible batches without a Go tap and the browser closure handles remaining eligible work; pre-review of routine feedback, which is finished and print-ready without her ([vt-lesson-site 4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23)); a receipt or a missing receipt, which the job's owner looks into; a routine merge; and reviewing posted grades, which she does when she chooses.

## Open work and gaps

A stage marked not established stops the router until Katherine or the owning skill settles it. None is marked so since her December 3, 2026 answers on typed revisions and Revision Papers. Biology's typed revision path is in [biology-revision-path.md](biology-revision-path.md). Everything else still open, with its owner, is in [OPEN-WORK.md](OPEN-WORK.md).

## Related

- School System Map: Katherine's overview of the three loops, times and owners.
- [Project Manager skill](https://github.com/kvond/ai-operations/blob/main/skills/project-manager/SKILL.md) in the public kvond/ai-operations (checked 2026-12-10): the method this skill was built with, and its Working Agreements.
- [scheduled-school-work](../scheduled-school-work/SKILL.md): intake, CSV staging, import, receipts.
- [Lesson Host grades into Schoology](../scheduled-school-work/lesson-host-to-schoology.md): the Lesson Host day-column route.
- [schoology-interface](../schoology-interface/SKILL.md): the 2:35 p.m. browser closure and its timer handoff.
- [vt-lesson-site](../vt-lesson-site/SKILL.md): Lesson Host feedback, inline revision and the three revision grades in [4.19](../vt-lesson-site/SKILL.md#419-three-revision-grades-and-feedback-without-an-approval-step-2026-11-23).
- [student-feedback](../student-feedback/SKILL.md): feedback PDFs and Revision Papers.
- [improve-system](../improve-system/SKILL.md): failure diagnosis and the weekly review.
