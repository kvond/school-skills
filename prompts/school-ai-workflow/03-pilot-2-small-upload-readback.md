# Pilot 2: a small authorized upload with readback

> **Retired 2026-12-03. Kept as history; do not run.** This prompt was written for School Claude, which no longer runs school jobs (Katherine, 2026-12-03). Schoology imports now run in the afternoon Chrome run in her UD Chrome on Windows: see [schoology-interface §6](../../skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run).
>
> 2026-12-09: the Chrome run moved to the morning. It starts right after the 7:30 a.m. sweep (Katherine, December 9, 2026: "1 split"). The line above is kept as history.

Setup sheet row 3 of the School AI Workflow Plan 2026-27.

**Goes to:** School Claude, the Claude extension in your Red Clay Chrome profile.
**When:** once, after you authorize it.
**Waits on:** Pilot 1 passing, Grades–IC paused (Setup sheet row 2), and your own yes that
names the rows to upload.
**Status:** written November 28, 2026. Not installed, not scheduled, never run.

This pilot shows that a save persists after a reload, that scores already in Schoology are
kept, that running the same batch twice posts nothing the second time, and that Infinite Campus
gets each score from the Schoology sync rather than from the Grades–IC job.

```
Pilot 2: a small authorized upload with readback.

Run this only when all three are true, and stop if any is not:
1. Pilot 1 passed on this same batch.
2. Dot has confirmed that the 5:45 a.m. Grades–IC job is paused.
3. Katherine has said yes to this upload in her own words, naming the batch and the rows.

You are the only Schoology writer for this batch. If you are blocked partway, stop; no other
account takes over the batch.

Before saving, read the section's Schoology gradebook again. Upload only the rows Katherine
named. Never replace a score that is already in Schoology; report it as already present instead.

For each row you save:
1. Save it.
2. Reload the gradebook page.
3. Read the saved score back, and record whether it matches the batch.

Then run the same rows again. Nothing should post the second time. If anything posts twice, or
any existing score changed, stop at once and tell Katherine exactly which row and what changed.

Do not open or change Infinite Campus. Dot checks there that each uploaded score arrived through
the Schoology sync, matches Schoology, and appears only once.

Report to Katherine: rows saved, rows read back and matching, rows already present, what the
second run posted, and any stop. Use batch row numbers, not student names.
```

[Whether School Claude saves through Schoology's gradebook import or by entering each score is
not settled; Pilot 1 should show which one can be limited to the named rows. If an import would
touch any row Katherine did not name, enter the named rows one at a time instead.]

**What would change the plan.** Any overwritten score or duplicate credit stops the plan until the
cause is found. If a score does not reach IC through the sync, Grades–IC stays paused and the sync
problem comes to you before anything else changes. If a rerun posts again, the batch needs a
posted marker that School Claude checks before saving.
