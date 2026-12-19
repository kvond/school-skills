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

Since Katherine's 2026-12-18 pick ("Switch after merge"), `loop2 closure` posts each Ready batch this way ([schoology-interface §6](../../skills/schoology-interface/SKILL.md#6-the-morning-chrome-run), step 1).

1. Claim the Runs tab row, as for any import.
2. Open the [project editor](https://script.google.com/home/projects/1BFHZoVLphYSoF8T59oovcdmjEvYCX9fr526aqv9I02kan9iPhOl9-7OI/edit) in her Chrome signed in to Red Clay. Never open its Settings page: it shows the key and secret in plain text.
3. Add a temporary file with one function that calls `schoologyPostScores_(sectionId, assignmentTitle, rows)`. `rows` is the batch's Unique User IDs and scores, `[{school_uid, score}, ...]`, copied from the verified CSV; one call per assignment column. `testListMySections` in `Code.gs` lists the section ids.
4. Run it (dry run) and compare the Execution log with the Ready batch. Stop on any row the batch doesn't expect.
5. Change the call to `{apply: true}` and run it once. Only rows reading `posted, read back X` count as posted; log them in the Posted log (Posted by `UD Chrome (Schoology API)`; rows reading `skipped: Schoology already holds X` count as `higher in Schoology` in its Notes) and mark the Ready batch. A row reading `NOT CONFIRMED` is never re-sent: read that gradebook cell first.
6. Delete the temporary file and check the project holds only `Code.gs` and `Grades.gs`.

If the project won't run, the key is refused, or an assignment isn't found by its exact title, import that batch with the CSV Import wizard instead and say why in the Posted log Notes. If an apply was already sent for the batch, first read its cells in the gradebook and import only the rows not yet posted, so nothing is sent twice.

## Key and secret

The existing consumer key is on `redclayschools.schoology.com/api`. Katherine reveals the secret herself and pastes both into the project's Script Properties as `SCHOOLOGY_KEY` and `SCHOOLOGY_SECRET`. Never paste either into chat or GitHub. Never click Request NEW API Key or Revoke API Key: something else may already use the key.

The key acts as Katherine with all her Schoology permissions. She allowed reading and posting grades (2026-12-18). Anything else (deleting, messaging, comments, changing assignments) needs her own yes and its own review before any code is added.
