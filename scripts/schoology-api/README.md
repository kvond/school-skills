# Schoology API, read-only test

Katherine, 2026-12-18: "I was able to get an API key for Schoology!" then "build the apps script test".

- `SchoologyReadOnly.gs`: the copy of the live Apps Script project "Schoology API read-only test" in her Red Clay account (same account as Lesson Host, separate project so the key never sits in the student-facing web app). It signs Schoology API requests (two-legged OAuth 1.0, PLAINTEXT, fresh nonce and timestamp each request, 303 redirects re-signed by hand) and lists her sections. GET only; it refuses any other host than `api.schoology.com`.
- `test.cjs`: offline test with fake Apps Script services. Run `node test.cjs`. No network, no real key.

## Key and secret

The existing consumer key is on `redclayschools.schoology.com/api`. Katherine reveals the secret herself and pastes both into the project's Script Properties as `SCHOOLOGY_KEY` and `SCHOOLOGY_SECRET`. Never paste either into chat or GitHub. Never click Request NEW API Key or Revoke API Key: something else may already use the key.

The key acts as Katherine with all her Schoology permissions. Anything beyond read-only (grade imports, posting) needs her own yes and its own review before any write code is added.
