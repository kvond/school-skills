# Schoology API: read turn-ins and grades, post grades

Katherine, 2026-12-18: "I was able to get an API key for Schoology!" then "build the apps script test".

- `SchoologyReadOnly.gs`: the copy of the live Apps Script project "Schoology API read-only test" in her Red Clay account (same account as Lesson Host, separate project so the key never sits in the student-facing web app). It signs Schoology API requests (two-legged OAuth 1.0, PLAINTEXT, fresh nonce and timestamp each request, 303 redirects re-signed by hand) and lists her sections. GET only; it refuses any other host than `api.schoology.com`.
- `test.cjs`: offline test with fake Apps Script services. Run `node test.cjs`. No network, no real key.
- `SchoologyGrades.gs` (Katherine, 2026-12-18: "let it read and post grades (remember I can fix these) build it"): reads a section's assignments, active students, turn-ins and grades, and posts computed scores with one `PUT sections/{id}/grades`. It never deletes, messages, comments, excuses or changes an assignment. Built-in rules: dry run unless `apply: true`; one assignment matched by exact title or id; score a number already rounded to the nearest tenth, 0 to points possible; one active student per Unique User ID (students who left are not active); a cell that is excused or already holds an equal or higher score is skipped; every posted cell is read back. It never computes a score: the run that stages the batch does, under grading-manager (ONE SCORE, zeros rule, C09 hold).
- `grades.test.cjs`: offline test for the grades file. Run `node grades.test.cjs`. `tests/test_schoology_api_js.py` runs both tests in CI.

## Live project

"Schoology API read-only test" in her Red Clay Apps Script holds `Code.gs` (= `SchoologyReadOnly.gs`) and `Grades.gs` (= `SchoologyGrades.gs`). Copy changes from here into those files and check the SHA-256 matches.

Tested live 2026-12-18 on one A2 Forensics score that was already in Schoology (Runs tab row 130): dry run skipped it as already held; a same-score write for that one student read back unchanged. Schoology answers a grade write with **207** and one `response_code` per grade (204 = written); the code reads those. After an independent review, the grade read was made to page through the whole section (and to read one student alone if the bulk read misses them), and a cell holding something that is not a number is held, never overwritten; a dry run the same afternoon read the same score correctly.

## Using it in a run

1. Claim the Runs tab row, as for any import.
2. Call `schoologyPostScores_(sectionId, assignmentTitle, [{school_uid, score}, ...])` (dry run) and compare the log with the Ready batch.
3. Call it again with `{apply: true}`. Only rows reading `posted, read back X` count as posted; log them in the Posted log and mark the Ready batch.

## Key and secret

The existing consumer key is on `redclayschools.schoology.com/api`. Katherine reveals the secret herself and pastes both into the project's Script Properties as `SCHOOLOGY_KEY` and `SCHOOLOGY_SECRET`. Never paste either into chat or GitHub. Never click Request NEW API Key or Revoke API Key: something else may already use the key.

The key acts as Katherine with all her Schoology permissions. She allowed reading and posting grades (2026-12-18). Anything else (deleting, messaging, comments, changing assignments) needs her own yes and its own review before any code is added.
