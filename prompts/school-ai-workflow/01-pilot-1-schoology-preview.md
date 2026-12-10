# Pilot 1: Schoology CSV preview in one Biology section

> **Retired 2026-12-03. Kept as history; do not run.** This prompt was written for School Claude, which no longer runs school jobs (Katherine, 2026-12-03). Schoology imports now run in the afternoon Chrome run in her UD Chrome on Windows: see [schoology-interface §6](../../skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run).
>
> 2026-12-09: the Chrome run moved to the morning. It starts right after the 7:30 a.m. sweep (Katherine, December 9, 2026: "1 split"). The line above is kept as history.

Setup sheet row 1 of the School AI Workflow Plan 2026-27.

**Goes to:** School Claude, the Claude extension in your Red Clay Chrome profile.
**When:** once, when you start it.
**Waits on:** nothing. It is the first step in the install order.
**Status:** written November 28, 2026. Not installed, not scheduled, never run.

This pilot shows whether School Claude can work in a signed-in Red Clay Chrome at all, and
whether the names in Schoology CSV Upload match Schoology closely enough to upload. It saves
nothing. Paste the box below into School Claude when you are ready to run it.

```
Pilot 1: Schoology CSV preview in one Biology section. Nothing is saved.

Before anything else, check where you are running:
1. You are in the Chrome profile signed in to her Red Clay school account, not the
   personal Gmail profile.
2. This Claude extension is signed in to the Claude account Katherine chose for this job.
If either check fails, stop, save nothing, and tell Katherine which check failed.

Dot has frozen one batch in Schoology CSV Upload: one Biology section and one full-lesson
assignment, such as "Cycle 08: Cells & Organelles Notes", with a version and a submission
cutoff, marked Ready in the Grading Checklist. Use only that batch. If you cannot find exactly
one Ready batch, or its version, cutoff, section or assignment is missing, stop and say so.

Open that section's Schoology gradebook and compare it to the batch, row by row:
- matched: the student and the assignment are both found in Schoology;
- already present: Schoology already shows a score for that student and assignment;
- skipped: anything that does not match, with the reason (name not found, two possible
  students, assignment column not found, section mismatch).

Do not save, import, enter or change anything in Schoology. Do not open Infinite Campus.

Report to Katherine: the batch version, the section and assignment, the matched count, the
already-present count, and each skipped row by its row number in the batch with its reason.
Leave student names out of the report; they stay in Schoology and the CSV.
```

**What would change the plan.** If the extension cannot attach to the Red Clay profile, School
Claude stops being the Schoology writer and Dot does the upload from the school Chrome profile on
the home Mac, with no other browser job running. If more than a handful of rows skip on name or
assignment matching, the CSV mapping gets fixed before any upload.
