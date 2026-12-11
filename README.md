# School skills

Skills and prompts for Dr. V's high school science classes (Biology, Anatomy & Physiology, Forensics).

- Each skill is one folder under `skills/` with a `SKILL.md`.
- `scripts/` holds the Thursday prep's [two-week prep check](scripts/two_week_prep_check.py) and the live deck check it reuses, plus the deck scripts the deck skills run: the [deck linter](scripts/deck_lint.py) (vt-skill's last gate), the [deck link check](scripts/deck_link_check.py) and the [Drive tidy guard](scripts/drive_tidy_guard.py) (drive-tidy). Four `.pptx` build scripts (`deck_apply_changes.py`, `vt_standard_sweep.py`, `critical_aspects_slide1.py`, `add_teacher_note.py`) and their helper `safe_output.py` moved on 2026-12-07. Their tests are in `tests/`. All moved from `kvond/optimized-system` (retired); these are the only maintained copies. The deck ID list and the `~delete` folder ID stay in the private `kvond/ai-operations`.
- The retired School Claude prompt copies in `prompts/school-ai-workflow/` are history, not startup instructions. For current timing and trigger intent, use the [school schedule](https://github.com/kvond/ai-operations/blob/main/schedule/README.md); a saved task still needs runtime readback. For the authorized Schoology run, follow [schoology-interface §6](skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run): school days right after the morning sweep, which runs at 7:30 a.m. or earlier when Katherine presses Run now, with no Go tap, or on Katherine's direct request. For now UD Chrome runs it: Claude in Chrome in her UD Chrome profile on her work computer, signed in to Red Clay Schoology (Katherine, December 10, 2026; see [`schedule/executors/school-claude.md`](https://github.com/kvond/ai-operations/blob/main/schedule/executors/school-claude.md)). Before that, from December 7, 2026, School Claude ran it in her signed-in school (Red Clay) Chrome on her Mac or Windows computer (Katherine, December 7, 2026: "for now school claude using school browser on either machine"). School Claude is paused (2026-12-10).
- No loop reads from, writes to or depends on the Teaching Hub (`kvond/school-workflow-hub`). Its job is to display Katherine's agenda (Katherine, December 9, 2026: "Its real job is to just make the agenda attractive for me to display"; "I think you should take the hub out of it"). The records are the Grading Checklist (with its Runs tab) and the CSV Upload sheet. The morning brief writes no Hub row (Katherine, December 9, 2026: "no hub row needed in morning brief"). The student standing rules moved out of the Hub repository to a Grading Checklist tab (below).
- No student information is kept here. This repository is public, so standing rules Katherine gives about one student are kept in the **Student standing rules** tab of the Grading Checklist in her school Drive (Katherine, December 7, 2026, keep them out of public repos; Katherine, December 9, 2026, approving the Grading Checklist tab; `ai-ops/privacy-rules/storage.md` in `kvond/ai-operations`). Private file IDs and links were removed; open those files by name in the school Drive.
- Some links point to files in a private repository. Those stay private.

## Skills

For Loop 2 grading (turned-in work, feedback, revisions and scores), start with [grading-manager](skills/grading-manager/SKILL.md).

| Skill | What it is for | Link |
|---|---|---|
| drive-tidy | The one way any file in Katherine's school Drive moves into ~delete or an archive folder. | [SKILL.md](skills/drive-tidy/SKILL.md) |
| github-maintenance | Review the monthly upkeep of the kvond GitHub account. | [SKILL.md](skills/github-maintenance/SKILL.md) |
| grading-manager | The Loop 2 entry point: for a piece of student work at a given stage, what happens next, who owns it, and how to verify it happened. | [SKILL.md](skills/grading-manager/SKILL.md) |
| how-i-teach | Dr. V's one page of teaching principles, read first by every lesson skill; the AP task verbs list. | [SKILL.md](skills/how-i-teach/SKILL.md) |
| improve-system | Run the School Operations Weekly Review on demand. | [SKILL.md](skills/improve-system/SKILL.md) |
| lesson-site-release | Go-lives and the daily check for the Biology Lesson Host, run in Claude in Chrome in Katherine's UD Chrome on Windows. | [SKILL.md](skills/lesson-site-release/SKILL.md) |
| lesson-style | One short page of visual rules for lessons: tier colors, fonts, pictures, concept maps, guides, prep lists. | [SKILL.md](skills/lesson-style/SKILL.md) |
| make-teaching-materials | Former name, renamed simplify-teaching-materials on 2026-11-23. | [SKILL.md](skills/make-teaching-materials/SKILL.md) |
| parent-notes | Biology parent notes in I-Tracker: Mon/Wed notes start on their own with no attendance step and end with her 2-week make-up line; Friday drafts start without a reply after verified posting and require approval before entry. | [SKILL.md](skills/parent-notes/SKILL.md) |
| renew-lesson-slides | On-demand compatibility alias: for existing deck renewal, use vt-skill B/C/G. | [SKILL.md](skills/renew-lesson-slides/SKILL.md) |
| repaginate-taught-lesson | On-demand compatibility alias: for repagination of a taught lesson, use vt-skill E. | [SKILL.md](skills/repaginate-taught-lesson/SKILL.md) |
| scheduled-school-work | Portable school-only instructions for the Morning School Brief, Two Week Lesson Preparation, and Schoology submission and CSV staging. | [SKILL.md](skills/scheduled-school-work/SKILL.md) |
| schoology-interface | Step 1B of the lesson loop - get each lesson into Schoology and keep Schoology matched to the Agenda. | [SKILL.md](skills/schoology-interface/SKILL.md) |
| simplify-teaching-materials | Create or revise Katherine's student worksheets, lab sheets, handouts, teacher notes and preparation materials using concise plain language  | [SKILL.md](skills/simplify-teaching-materials/SKILL.md) |
| ste | On demand: write or rewrite text in ASD-STE100 Simplified Technical English. | [SKILL.md](skills/ste/SKILL.md) |
| student-feedback | Write students' lesson feedback and science-writing reports for Biology, Forensics and A&P in Katherine's approved formats, and render them  | [SKILL.md](skills/student-feedback/SKILL.md) |
| sunday-biology-parent-notes | Former name, moved to parent-notes on 2026-12-02. | [SKILL.md](skills/sunday-biology-parent-notes/SKILL.md) |
| teacher-guide | Write a teacher guide Katherine can teach from for one lesson or unit, her own VT deck or an outside curriculum (Concord SageModeler, HHMI,  | [SKILL.md](skills/teacher-guide/SKILL.md) |
| vt-deck-authoring | Compatibility alias for the consolidated vt-skill; load vt-skill and select its A. | [SKILL.md](skills/vt-deck-authoring/SKILL.md) |
| vt-deck-completion | Compatibility alias for the consolidated vt-skill; load vt-skill and select its D. | [SKILL.md](skills/vt-deck-completion/SKILL.md) |
| vt-fusion-retrofit | Compatibility alias for the consolidated vt-skill; load vt-skill and select its F. | [SKILL.md](skills/vt-fusion-retrofit/SKILL.md) |
| vt-lesson-site | Turn a finished Biology VT cycle deck into the class lesson website (one self-contained HTML page per cycle, served by the Apps Script web a | [SKILL.md](skills/vt-lesson-site/SKILL.md) |
| vt-post-import | Compatibility alias for the consolidated vt-skill; load vt-skill and select its I. | [SKILL.md](skills/vt-post-import/SKILL.md) |
| vt-skill | Build, renew, complete, inspect and repaginate Biology, Forensics and Anatomy & Physiology teacher lesson decks. | [SKILL.md](skills/vt-skill/SKILL.md) |
| vt-teaching-notes | Former name, folded into teacher-guide on 2026-11-23. | [SKILL.md](skills/vt-teaching-notes/SKILL.md) |
| whole-class-records-and-teaching-notes | Preview the class growth summary after each lesson, its teacher-facing teaching note, and DTGSS across lessons from verified school records. | [SKILL.md](skills/whole-class-records-and-teaching-notes/SKILL.md) |
