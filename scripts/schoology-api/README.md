# Schoology API, read-only test

Katherine, 2026-12-18: "I was able to get an API key for Schoology!" then "build the apps script test".

- `SchoologyReadOnly.gs`: the copy of the live Apps Script project "Schoology API read-only test" in her Red Clay account (same account as Lesson Host, separate project so the key never sits in the student-facing web app). It signs Schoology API requests (two-legged OAuth 1.0, PLAINTEXT, fresh nonce and timestamp each request, 303 redirects re-signed by hand) and lists her sections. GET only; it refuses any other host than `api.schoology.com`.
- `test.cjs`: offline test with fake Apps Script services. Run `node test.cjs`. No network, no real key.

## Key and secret

The existing consumer key is on `redclayschools.schoology.com/api`. Katherine reveals the secret herself and pastes both into the project's Script Properties as `SCHOOLOGY_KEY` and `SCHOOLOGY_SECRET`. Never paste either into chat or GitHub. Never click Request NEW API Key or Revoke API Key: something else may already use the key.

The key acts as Katherine with all her Schoology permissions. Anything beyond read-only (grade imports, posting) needs her own yes and its own review before any write code is added.

## Four-section comparison pilot (manual, staged)

Add `SchoologyComparison.gs` alongside the reviewed `SchoologyReadOnly.gs` in the **same private, school-owned test project** only after review and authorized access. Leave the existing section-list probe intact. Do not deploy a web app, add a trigger, or touch the Chrome writer. No real credentials or browser baseline belong in GitHub, chat, or a public sheet.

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

The probe validates assignment and grade-item IDs against the [grade items list](https://developers.schoology.com/api-documentation/rest-api-v1/assignment/), counts active non-admins from [enrollments](https://developers.schoology.com/api-documentation/rest-api-v1/enrollment/), and uses all revisions from [submissions](https://developers.schoology.com/api-documentation/rest-api-v1/submissions/) so a newer draft cannot hide an earlier submitted revision. It uses GET exclusively, never fetches attachments, caps pagination, refuses collection redirects, and withholds results on a failed or incomplete read. It reads no grade values and proves no write permission, grade posting, or API readiness for workflows not tested. Do not turn an unverified result into a grade or “no work.”

Offline fixtures: `node scripts/schoology-api/test.cjs` and `node scripts/schoology-api/comparison-test.cjs` (no network or actual records).
