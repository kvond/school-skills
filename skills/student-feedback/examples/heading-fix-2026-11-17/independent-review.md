# Independent review of the paper heading fix, November 17, 2026

Reviewer: an independent Claude worker that did not write this change. Nothing under review was edited.

Verdict: approve with changes. The changes asked for are small, and one of them is a question only Katherine can answer.

## What was reviewed

- The uncommitted change to `skills/student-feedback/scripts/render.py`.
- The new test file `skills/student-feedback/tests/test_paper_headings.py`.
- Everything in this folder: `heading-fix.patch`, `legacy-before-after.txt`, four fictional JSON packets and four PDFs.
- The approved specification: `reference/pages/2026-11-13/grading-and-roster.md`, item 7 "File and print", plus item 6 and the student-feedback `SKILL.md` for context.

## Checks that were run, with results

1. The patch matches the working tree. `heading-fix.patch` is exactly the working-tree diff of `render.py` plus the new test file as a new file. The blob hashes in its index lines match the working files (render.py `ad3c7cd`, test `72d7bab`). The patch does not include the fictional JSON fixtures that the tests read; those are separate files in this folder and must be committed with it.
2. The patch applies to `origin/main` (commit `7c92111`) in a fresh detached scratch worktree, with `git apply --check` passing. The patched `render.py` there is byte-identical to the working-tree file.
3. New tests in that worktree: without the fixture JSONs, 9 of 9 tests error (missing files, as expected). With the four fixture JSONs copied in, 9 of 9 pass.
4. `ai-ops/runtime/tests/test_student_feedback_skill.py`: 6 run, 1 failure, `test_skill_names_itself_and_its_source`, because `SKILL.md` lacks the phrase "no more than three per lesson". The same single failure occurs on an unmodified `origin/main` worktree, so it is pre-existing and not caused by this change.
5. Legacy byte identity, re-run independently with `RL_invariant=1` and reportlab 5.0.1: each of the four `examples/*.json` packets and `fictional-legacy-untyped.json` was rendered with the `origin/main` renderer and with the patched renderer. All five pairs are identical bytes, and the SHA-256 values agree with `legacy-before-after.txt`.
6. The four example PDFs, read with `pdftotext -layout`, regenerate byte for byte from their JSON packets with the patched renderer. Every heading string is exact:
   - Revision, 1 page: "TYPE: REVISION", "Revision assignment /10 pts | Summative", then lesson, "Avery Q.", "2026-11-16". No "Page 1 of 1". Section 5 "HOW I CAN IMPROVE MY RESPONSES NEXT TIME" is absent; the targeted question and writing lines remain.
   - Feedback, 2 pages: "TYPE: FEEDBACK", "Feedback assignment /100 pts | Formative extra credit", lesson, "Jordan T.", "2026-11-13", and "Page 1 of 2" and "Page 2 of 2".
   - Writing, 2 pages: "TYPE: WRITING", "Writing assignment /100 pts | Formative extra credit", lesson, "Riley M.", "2026-11-14", and "Page 1 of 2" and "Page 2 of 2".
   - The untyped legacy page has no TYPE heading and keeps section 5.
   - Each typed PDF's title metadata repeats the type, for example "2026-11-16 REVISION Fictional lesson Cycles of Matter Avery Q".
7. Adversarial typed packets, each rendered to an empty scratch folder:
   - Refused, with no PDF written: date "2026-02-30", date "", date "11/17/2026", date " 2026-11-16", date "2026-1-16", type "grade", type "Revisions", type as a list, name "Avery Quinn", name "Avery Q" without a period, name "Avery", name "Avery Qu.", a file name with parentheses, a file name with lowercase "revision", a file name with "REVISIONS", a blank lesson, and a missing lesson.
   - Accepted: type "Revision", "REVISION" and " revision ". This is by design (render.py:155, and the test at test_paper_headings.py:205). These are not refused as the review brief expected; see finding 3.
   - Accepted: name "Avery Quinn Q."; see finding 2.
8. Typed versions of the four existing repo examples (Revision and Feedback on both lesson layouts, Writing on both writing layouts) still fit their approved page counts with the taller typed top margin.
9. Privacy: all names are fictional initials-style labels (Jordan T., Riley M., Avery Q., Casey P., plus "Avery Quinlan" as a refusal case in the test). None of these names appears anywhere else in the repository. No URLs, Drive IDs or private identifiers appear in the new files or in the PDF metadata. The only long hex strings are the git blob hash and the standard PDF file IDs.

## Findings

1. Medium, needs Katherine's decision. render.py:363. On a typed Writing paper, the body of page 2 replaces the approved "10 pts summative extra credit" label with "Writing assignment /100 pts" and "Formative extra credit". `SKILL.md` line 104 still documents "10 pts summative extra credit" for that page. The replacement avoids a page whose heading and body disagree, but item 7 also says a heading does not authorize a new grade category or extra credit. This changes the stated points and category of the writing challenge, so it should not stand without her answer.
2. Low. render.py:176 to 177. The name check only requires that the last word be one letter and a period, so "Avery Quinn Q." passes and would print a fuller name than item 6 allows. Two-word first names make a stricter rule hard; the roster label check in item 6 remains the real safeguard. Recommend noting this limit in the docstring or the run instructions.
3. Low. render.py:155. The type word is matched without regard to case or surrounding spaces. It always prints the approved uppercase label, so nothing wrong reaches paper. If the lead intended a strict lowercase key, this needs a one-line change and a test change.
4. Low. render.py:304. A typed Revision page keeps the default footer "Conceptual feedback is not a grade." under a heading that says "Revision assignment /10 pts | Summative". The footer comes from the packet when one is given, so a caller can override it, but the default reads as a contradiction.
5. Information. The new tests are not run by any workflow; the only pytest job runs in `tools/github-maintenance`. `SKILL.md` does not yet describe the optional "type", "lesson" and "date" fields, which is consistent with "no live run switched" but means a later, separate change is needed before any run uses the headings.

## Requirement check

All item 7 heading requirements are met in the generated pages. Legacy output is unchanged byte for byte. Missing and invalid dates on typed packets are refused by tests and by the independent checks above. No live run, schedule or skill instruction was changed by this diff.
