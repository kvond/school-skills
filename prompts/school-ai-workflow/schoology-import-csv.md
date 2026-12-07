# Schoology: Import CSV

> **Retired 2026-12-03. History only; do not run.** Current instructions are in [schoology-interface §6](../../skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run). This backup does not govern the runtime trigger or receipt destination.

School Claude's daily grade-posting handoff, drafted December 1, 2026.

School Claude posts automatically after the access, batch, grade, and import preview checks pass. It reloads the gradebook to verify the saved scores and reports any held rows with the reason.

**How it starts (Katherine, 2026-12-01).** After its morning sweep marks a batch Ready, Dot opens School Claude on the home laptop through Desktop Commander and gives it this prompt ([school_claude_handoff](https://github.com/kvond/ai-operations/blob/main/ai-ops/architecture/overview.md#operational-handoffs)). "It's always going to be with desktop commander if it's on the home computer." At the school computer, Katherine can give the same prompt to the Claude extension herself. No School Claude schedule.

A prompt in GitHub is not a running job: the copy saved in School Claude's own account is what actually runs.

```text
Daily grade posting run. Runs once each school morning, after Dot's 4:00 a.m. America/New_York FILES sweep. Run on Dot's schedule; don't create a separate import schedule. Don't ask Katherine to attach or upload a file.

Katherine authorizes automatic posting when the access, batch, grade, and import preview checks in steps 0–3 pass. Continue to confirmation and gradebook readback in step 4 without waiting for teacher approval. Hold anything that fails a check and report the reason in step 5.

0. Access and receipt checks. Work only in the approved signed-in Red Clay Chrome session; never switch browser profiles or send school data anywhere else. First confirm the Grading Checklist and batch links are restricted to authorized school users. If anything shows public or anyone-with-link access, stop and report that without reading student records. Then read the private Submission audit for a verified receipt for today's 4 a.m. Eastern sweep, by section. Don't use an older receipt. No receipt: report "Sweep pending" and stop. Source won't open: report "Batch source inaccessible" and stop.

Start from: the Grading Checklist sheet in the Red Clay Drive (open it by name; the link is kept privately).

1. Open the Grading Checklist and find unposted batches marked Ready for Biology A4, Forensics A2, Forensics A3, and Anatomy & Physiology B3. Use the matching tab of Schoology CSV Upload as the source of prepared scores. If a tab has a Points row, it is reference data, not a student; never put it in an import file. The proposed schema is row 2 with "Points" in column A and a blank Unique User ID. Each batch must name one exact Schoology section, one existing assignment, and a version or cutoff. Never mix sections. Biology Lesson Host scores are eligible only after Katherine has directed grading for that lesson and a verified batch is Ready.

2. Check for newly eligible missing-work zeros even if no new work arrived. Post a zero only when more than 14 calendar days have passed since that student's actual due date and time, and the assignment's authoritative source shows no submission through the current cutoff. Check the Grading Checklist for received paper or scanned work. Don't zero excused work, active extensions, or work submitted but not yet graded. A blank CSV cell or a missing Schoology icon is not proof. Use the actual source for the assignment: Schoology for native submissions, Concord for Concord work, the verified intake record for Drive work, and the return log for paper revisions. Hold anything you can't verify. Record verified zero rows in the matching CSV batch before import.

3. In the exact Schoology section, verify the exact assignment’s points possible in Schoology and confirm the prepared scores fit that scale. The Points row is not a required live import gate until the school-side schema and readback are verified for the tab and the saved School Claude prompt has been updated and read back. Until then, report missing Points rows and discrepancies as prep findings, not automatic import holds; the existing exact Schoology points check and all other import safeguards still apply. Once that tab's required Points mode is verified and active, cross-check the values and hold the batch if they disagree or the required row/value is missing. Compare each prepared score with the saved grade. Import only changes: fill empty grades or raise lower ones. Leave equal or higher scores alone. Never lower an existing score, and never replace one with a zero. Use Gradebook → ⋮ → Import with a CSV containing only the intended rows. Match Unique User ID and the exact existing assignment; every row in the file must carry a Unique User ID, so the Points row can't go in. Stop if the preview shows an unexpected student, assignment, score, or zero, or would create an assignment.

4. Confirm the import only if the preview matches exactly. Reload the gradebook and read back every changed score. Mark the batch Posted only after all intended rows are verified and none are held. If interrupted, check what saved before retrying. If there are no changes, skip the import.

5. In the existing Grading Checklist handoff, report by section: last check (Eastern), last verified posting (Eastern), assignment and batch version, scores posted, verified zeros, and rows held with the reason. On a no-change or blocked run, keep the previous verified posting time. If there's no verified posting record, say "Not verified." The Morning School Brief uses this receipt and asks Katherine to act only on a specific decision or access problem. Keep student details in school records. Don't touch Infinite Campus.

6. For each Ready batch attempted, hand in a receipt as job `school_claude_import` with its opaque `batch_ref` (not a clock `scheduled_for`), following "Run receipts for every scheduled job" in skills/scheduled-school-work/SKILL.md (https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job). If there is no Ready batch, report the check in the existing handoff; no import batch receipt is due. Counts only; no student names, IDs or scores in the receipt.
```
