# Schoology API: read turn-ins and grades, post grades

Katherine, 2026-12-18: "I was able to get an API key for Schoology!" then "build the apps script test".

- `SchoologyReadOnly.gs`: the copy of the live Apps Script project "Schoology API read-only test" in her Red Clay account (same account as Lesson Host, separate project so the key never sits in the student-facing web app). It signs Schoology API requests (two-legged OAuth 1.0, PLAINTEXT, fresh nonce and timestamp each request, 303 redirects re-signed by hand) and lists her sections. GET only; it refuses any other host than `api.schoology.com`.
- `test.cjs`: offline test with fake Apps Script services. Run `node test.cjs`. No network, no real key.
- `SchoologyGrades.gs` (Katherine, 2026-12-18: "let it read and post grades (remember I can fix these) build it"): reads a section's assignments, active students, turn-ins and grades, and posts computed scores with one `PUT sections/{id}/grades`. It never deletes, messages, excuses or changes an assignment, and writes no comment but the "feedback is ready" note below. Built-in rules: dry run unless `apply: true`; one assignment matched by exact title or id; score a number already rounded to the nearest tenth, 0 to points possible; one active student per Unique User ID (students who left are not active); a cell that is excused or already holds an equal or higher score is skipped; every posted cell is read back. It never computes a score: the run that stages the batch does, under grading-manager (ONE SCORE, zeros rule, C09 hold).
- `grades.test.cjs`: offline test for the grades file. Run `node grades.test.cjs`. `tests/test_schoology_api_js.py` runs both tests in CI.

## The "feedback is ready" note

Katherine, 2026-12-21: "yes a memo to them on schoology on the assignment that says feedback is ready for you to answer".

- `schoologyPostFeedbackNotes_(sectionId, assignmentTitle, rows, opts)` adds one grade comment, shown to the student, to each listed student's cell on that assignment: `Feedback is ready for you to answer on slides 3, 8 and 9. Open your notes and answer each comment.` `rows` is `[{school_uid, slides: [3, 8, 9]}]`. Dry run unless `{apply: true}`.
- Biology Lesson Host follow-ups get the same note by day and page (Katherine, 2026-12-21, to "Should I add it?": "Yes, add it"): give `rows` as `[{school_uid, days: [{day: 2, pages: [4, 7]}]}]` and the note reads `Feedback is ready for you to answer on Day 2, pages 4 and 7. Open the lesson and answer each follow-up.` Several days are joined with semicolons; `day` is a lesson day number or `'Challenge Studio'`. A day with no `pages` (a follow-up with no page, like Cycle 09's "Earlier question" rows) is named by the day alone, `on Day 1.` (Katherine, 2026-12-21: "Add Cycle 09 notes"). A row gives `slides` or `days`, never both. Name every day and page whose follow-up has no answer yet ([schoology-interface §6](../../skills/schoology-interface/SKILL.md#6-the-morning-chrome-run), step 4).
- It re-sends the score already in the cell, unchanged. A cell with no score yet, an excused or missing cell, or a cell that already holds any other comment is held, never written. An older note is replaced by the new one. Every note is read back.
- `schoologyPutGrades_` accepts a comment only in exactly one of those two wordings, shown to the student; any other comment text is refused.
- Until this file is copied into the live project, the run adds the same note by hand in the gradebook: click the cell, click its comment icon, type the note, leave Display to Student ticked, click outside the box, and read it back ([schoology-interface §6](../../skills/schoology-interface/SKILL.md#6-the-morning-chrome-run), step 4). First posted that way 2026-12-21 on six copies.

## Live project

"Schoology API read-only test" in her Red Clay Apps Script holds `Code.gs` (= `SchoologyReadOnly.gs`), `Grades.gs` (= `SchoologyGrades.gs`) and `Timer.gs` (= `SchoologyTimer.gs`, since 2026-12-21), plus `SchoologyComparison.gs` and `PilotIdLookup.gs`. Copy changes from here into those files and check the SHA-256 matches.

Tested live 2026-12-18 on one A2 Forensics score that was already in Schoology (Runs tab row 130): dry run skipped it as already held; a same-score write for that one student read back unchanged. Schoology answers a grade write with **207** and one `response_code` per grade (204 = written); the code reads those. After an independent review, the grade read was made to page through the whole section (and to read one student alone if the bulk read misses them), and a cell holding something that is not a number is held, never overwritten; a dry run the same afternoon read the same score correctly.

## The 7 AM timer and the 3 PM backup

Katherine, 2026-12-21, to "should I add a timer so Ready scores post to Schoology while your computer is closed?": "add the timer". She approved Google's permission popup the same morning ("both approved").

- `SchoologyTimer.gs` is `Timer.gs` in the live project. Five weekly triggers, Monday to Friday, run `loop2PostReadyBatches` once in the 7 AM hour, after the 6:30 grading run, on Google's servers as her Red Clay account, so no computer or Chrome needs to be open (Katherine, 2026-12-21: "its not needed if it runs at 2:15 and 6:30 or 7 am"; this replaced the hourly trigger from 9 AM that day). Five more weekly triggers run it again in the existing afternoon backup window after the 2:15 browser closure: eligible staged scores and earlier-due zeros Duet staged still post if that closure is stopped (Katherine, 2026-12-22, to "Add the 2:20 backup?": "Add it"). On 2026-12-28 it moved from about 2:20 to about 3:00 to 3:30 PM, so it runs after the 2:15 closure has staged that day's due-date zeros (Katherine, 2026-12-28: "keep same day zeros"). The closure does not post or take over grades. The live trigger moves only when, after this repository change merges, someone in her Red Clay Chrome pastes this `SchoologyTimer.gs` into the live `Timer.gs`, checks its SHA-256, runs `loop2InstallTimer` and reads back `loop2TimerStatus` (ten `loop2PostReadyBatches` CLOCK triggers; Apps Script does not report their hours) and the project's Triggers page, which should show five weekday entries in the 3 p.m. hour (owner: Katherine, or an AI in her Red Clay Chrome on her work computer when she asks for it in her main chat; Grading Checklist, Waiting on you). Until then the live backup still fires at about 2:20 to 2:50 PM. Apps Script picks the minute (`atHour(15)` with `nearMinute(15)`, about 3:00 to 3:30 PM). The Infinite Campus sync stays in the closure; scores posted by the later backup remain pending sync until an authorized browser closure. `timer.test.cjs` is its offline test.
- Each run reads the last 80 rows of the Grading Checklist's Ready batches. Nothing exactly `Ready`: it writes no scores or Posted log rows, but writes and reads back today's Last run date receipt. Otherwise it reads each batch's cells from the CSV Upload and posts only a batch it can read exactly: a known class tab, one column, the header equal to the batch's Assignment (or named after `CSV header:` in its note), raw numbers, no student twice, and as many scores as Row count. Anything else stays `Ready`; the timer's Runs row says why once, and Duet owns reconciliation. Chrome is not a score fallback.
- Before any other write it adds a Runs row (Job `schoology_api_post (timer)`, state `open`), then sets each batch to `Posting (timer <time>)`, reads that back, and posts with `schoologyPostScores_` (never lowers a score, skips excused cells, reads every cell back). Then it writes the Posted log row, the batch Status (`Posted <time> (timer)`, `Partly posted`, `Not posted: <reason>` or `Already in Schoology`), each Submission audit row of the batch whose score read back, and finishes its Runs row. Then it writes or extends today's **Last run date** row at the top of that tab, newest day first: it adds its line to row 2 when row 2 is today's, or inserts a new row 2 for today, and reads it back, also when nothing was Ready ("nothing Ready to post") (Katherine, 2026-12-22: "grading checklist doesn't show a 12-222 run"; "can we get some proof now?"; "its not the runs tab I check its the last run date tab and latest runs go at the TOP"). It leaves the Posted tab alone, which fills itself by formula.
- A batch that fails or is not confirmed is never sent again: its Status is no longer `Ready`. Read the gradebook before any retry.
- Run by hand from the editor: `loop2DryRun` (writes nothing), `loop2TimerStatus`, `loop2RemoveTimer` (stops it), `loop2InstallTimer`. Section ids are in `LOOP2_TIMER_`.
- First live run 2026-12-21 9:15 AM: 23 Case of the Missing Wife scores (A2 11 posted and 1 higher kept, A3 12 posted), all read back (Runs tab).

**Receipt contract.** If no batches are Ready, verify the timer pass by reading back its entry in today's **Last run date** row; no **Posted log** row is expected. For a batch it posts, require gradebook readback for every intended cell and a matching **Posted log** row with the same Batch ID. A timer **Runs** receipt or **Last run date** entry alone does not prove that scores posted. Katherine reports the Dec 22 API posting/readback and Dec 23–25 timer checks were independently verified through the private Grading Checklist; that report does not establish every live trigger, feedback route or Lesson Host release.

## Score-posting boundary

The existing Apps Script timer is the authorized score poster for eligible staged batches. The
2:15 browser closure does not take over a Ready batch, run a manual API apply, or use the CSV
Import wizard as a fallback. If a batch remains Ready after the timer's afternoon backup, leave it
Ready and hand the reconciliation to Duet; never resend an uncertain batch. A separate, explicit
authorization is required before any route other than the existing timer is used to post a score.

## Key and secret

The existing consumer key is on `redclayschools.schoology.com/api`. Katherine reveals the secret herself and pastes both into the project's Script Properties as `SCHOOLOGY_KEY` and `SCHOOLOGY_SECRET`. Never paste either into chat or GitHub. Never click Request NEW API Key or Revoke API Key: something else may already use the key.

The key acts as Katherine with all her Schoology permissions. She allowed reading and posting grades (2026-12-18). She allowed the "feedback is ready" note on 2026-12-21. Anything else (deleting, messaging, any other comment, changing assignments) needs her own yes and its own review before any code is added.

## Four-section comparison pilot (manual, staged)

Add `SchoologyComparison.gs` alongside the reviewed `SchoologyReadOnly.gs` in the **same private, school-owned test project** only after review and authorized access. Leave the existing section-list probe intact. The comparison probe itself stays manual: select it and Run.

**Current trigger ownership (one change requested, December 28, 2026).** The existing Apps Script timer posts eligible Ready score batches in its weekday 7 a.m. window and runs again in its afternoon backup window after the 2:15 browser closure: about 3:00–3:30 p.m. once the reinstall above is read back, and about 2:20–2:50 p.m. until then (Katherine, 2026-12-28: "keep same day zeros"). Claude Duet owns grading and feedback staging; UD Chrome performs browser-only work at 2:15, stages only that day's due-date zeros, and does not post a score. Apart from that one reinstall, this is documentation of existing behavior, not permission to install, alter or replay a trigger. The reported Dec 22 API posting/readback and Dec 23–25 timer checks do not verify other live triggers, the feedback route or Lesson Host release. No real credentials or browser baseline belong in GitHub, chat, or a public sheet.

In the project's private Script Properties, create `SCHOOLOGY_PILOT_SECTIONS`. Supply the four exact section bindings and one finished comparison window. Get the IDs and aggregate baseline independently from the authorized signed-in teacher route. This example is fictional; **do not run it with example values**.

```json
{
  "window": {"from": 1700000000, "until": 1700100000},
  "sections": {
    "biology": {"sectionId":"10", "assignmentId":"20", "gradeItemId":"30", "submissionSource":"native_dropbox"},
    "anatomy": {"sectionId":"11", "assignmentId":"21", "gradeItemId":"31", "submissionSource":"native_dropbox"},
    "forensicsA2": {"sectionId":"12", "assignmentId":"22", "gradeItemId":"32", "submissionSource":"drive"},
    "forensicsA3": {"sectionId":"13", "assignmentId":"23", "gradeItemId":"33", "submissionSource":"unknown"}
  }
}
```

- `from` is inclusive; `until` is exclusive. Use Unix seconds for both, and a completed window no longer than 31 days. Check the signed-in counts and run the probe close together.
- Per section choose exactly one assigned item. Confirm `native_dropbox` **only** for work turned in through the native Schoology Dropbox. Use `drive`, `lti`, or `unknown` when appropriate. The latter routes stay unverified, never zero. Native pilot results cannot establish parity for these other routes.
- Add an optional `baseline` object inside each section: `{"activeMemberCount":20,"submittedMemberCount":5,"latestSubmittedAt":1700004000}`. Active members excludes admins. Submission values count distinct native submitters in the window (including a submitter who has since unenrolled) and their latest real submission timestamp (Unix seconds, or `null` if the confirmed count is zero). If the browser cannot give a comparable timestamp or count, omit the baseline and report the comparison as still required.
- Select `testCompareFourSchoologySections` and Run. The private output gives each role, the configured course and item identifiers, aggregate counts and timestamps, and matched, mismatch, baseline required, or unverified. It contains no student names, identifiers, grades, or attachment contents. Keep the detailed output private.

The probe validates only the configured item's identifiers; other rows in the same section, such as a manually added grade column with `grade_item_id` 0, are skipped rather than failing the read (fixed 2026-12-19, after both sections holding one came back unverified). It validates assignment and grade-item IDs against the [grade items list](https://developers.schoology.com/api-documentation/rest-api-v1/assignment/), counts active non-admins from [enrollments](https://developers.schoology.com/api-documentation/rest-api-v1/enrollment/), and uses all revisions from [submissions](https://developers.schoology.com/api-documentation/rest-api-v1/submissions/) so a newer draft cannot hide an earlier submitted revision. It uses GET exclusively, never fetches attachments, caps pagination, refuses collection redirects, and withholds results on a failed or incomplete read. It reads no grade values and proves no write permission, grade posting, or API readiness for workflows not tested. Do not turn an unverified result into a grade or “no work.”

Offline fixtures: `node scripts/schoology-api/test.cjs` and `node scripts/schoology-api/comparison-test.cjs` (no network or actual records).
