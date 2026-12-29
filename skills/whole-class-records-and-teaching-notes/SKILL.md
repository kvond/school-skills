---
name: whole-class-records-and-teaching-notes
description: Preview the class growth summary after each lesson, its teacher-facing teaching note, and DTGSS across lessons from verified school records. Read-only, aggregate, and table-only. Use for one verified Biology section and completed lesson first.
---

# Whole-class records and teaching notes

This GitHub file is the skill. GitHub is the only maintained copy of Katherine's rules (`AGENTS.md` in `kvond/ai-operations`). Resolve the exact active roster, Agenda, Schoology assignment, approved school Drive source and rubric in the authorized school workspace. Do not use GitHub or Slack as a data source or destination for student records. This skill is separate from [VT Questions Teaching Notes](../vt-teaching-notes/SKILL.md), which explains a lesson deck's design before teaching, and [Student feedback and science-writing reports](../student-feedback/SKILL.md), which supplies the approved dimensions, levels and individual feedback procedure. It adds no rubric, numeric conversion, grades, or posting authority.

## Verify scope and evidence

1. Begin with one verified Biology section and one completed lesson. Match exact course, section, lesson, cutoff, full enrolled roster and applicable approved rubric. Stop the affected calculation if any required binding is unknown; report what was not checked. Do not count withdrawn students in the currently enrolled denominator.
2. Verify actual turn-ins in Schoology, then match the exact authorized school Drive copy or verified paper return by section, assignment and version. A Drive copy can exist before a turn-in. Google Forms are historical only, not a new-work intake route. Record source provenance and coverage only in the approved private school workspace. Deduplicate the same file/receipt and preserve earlier distinct accepted versions.
3. Distinguish no verified turn-in, an unknown turn-in, a submitted but unreadable file, an intentional blank among readable submissions, and submitted work not yet rated. None of those states is a zero or Beginning. Attendance is separate. Keep the historical accepted outcomes and official records unchanged.

## Class growth summary after each lesson

- Give confirmed turn-ins over the full enrolled roster as a count and percent. Label it confirmed to date when check coverage is incomplete. Do not label participation as growth.
- In separate concept and writing tables, show verified readable/rated counts and comparable-pair counts, with denominators. Use existing rubric dimensions and levels only. Do not present unrated work as a score or use it in a rated denominator. When there is a supported snapshot and no comparable baseline, label it a snapshot, not growth.
- Compare only compatible before/after records for the same student on the same approved rubric dimension, measure and scale, with known source versions and chronology. Exclude unresolved discrepancies from paired comparison rather than guessing a match. Show coverage and where evidence was unavailable. Suppress small cells or examples where a student could be identified; use generalized, non-identifying examples only when safe.
- End with one short teacher-facing teaching note: an observed class pattern, the aggregate evidence, and one possible question or contrast for the next lesson. Label it a suggestion. Do not revise a deck, lesson, Agenda, score, assessment, or feedback record.

## Automatic run in the Loop 2 cloud run

Katherine, 2026-12-28: "claude duet should automate this". The class growth summary runs on its own as job `class_growth_summary`, last in the 6:30 a.m. Loop 2 cloud run (Claude Duet), for each lesson that completed for a section since the last cutoff: its due date has passed and every turn-in the run can see is scored or held. Until the first summary is read back, it does one verified Biology section per run, as step 1 says; after that, every section with a completed lesson. Its first cutoff is 2026-12-28 00:00 Eastern.

- The cloud run never opens Schoology, so for step 2 above it takes verified turn-ins from the intake records (Submission audit and the scored CSV Upload rows) and the rated levels from the Growth record. A turn-in or level it cannot verify is unavailable, never a zero or no growth.
- It writes the summary and teaching note, aggregate only and with small cells suppressed, in its own Runs row and reads the row back. That row is the private report to Katherine; the School Workflow Review carries the teaching note to the Morning Brief. It writes nothing else: no deck, lesson, Agenda, score, chart, gradebook or feedback record.
- The first real summary is the pilot in the checks below. Until one is read back, the job is not called working.

## DTGSS across lessons

Keep participation and comparable-pair denominators separate. Show higher, same and lower approved levels for the comparable cohort, retaining unavailable and unassessed evidence as distinct from no growth. Keep whole-class participation visible even if growth can only be measured in a subset. Do not average unmatched lessons or compare cohorts as if they were a stable matched group. For formal reporting, use the existing approved measure only; this skill does not submit a report.

If the existing approved workflow calls for a top-ten view, keep it separate and label it selected, not representative. Use only an established selection rule, show fewer when fewer qualify, and withhold the view when identifiable or when the rule is unverified. Do not rank by arithmetic on ordinal levels. Keep manual rows, existing paused charts and the tabs that feed them untouched. The preview is table-only.

## Pilot and release checks

1. Start with fictional input. For example, eight enrolled students, five verified turn-ins, one submitted unreadable file, one submitted but not rated, and three rated records. The confirmed participation is 5/8 (62.5%). If two rated records have comparable baselines and one improved, the improvement rate is 1/2 (50%), not 1/8 or 1/5. A Drive-only copy is not added to the five. In real small cohorts, suppress potentially identifiable subgroups. An exact repeat should not add a row or change counts.
2. Preview one actual class only if Schoology (or, in the automatic run, the intake records named above), the matching school Drive copy or verified paper return, the enrolled roster, and the approved rubric are accessible. Keep raw records in authorized school systems; no student identifiers, individual grades, responses, or private links in the aggregate preview. Report privately to Katherine only. If inputs are incomplete, describe the gap and which outputs cannot be prepared. Do not write live reports or charts, change grades or gradebook entries, or submit anything formally.
3. The earlier [draft DTGSS preview in PR #97](https://github.com/kvond/optimized-system/pull/97) is fictional-only, Biology-only, and not the live path. Its unresolved comparison and chart-feed limitations are not accepted as policy. Do not schedule its script against real records. Saving this procedure or registering a recurring trigger is not proof of a successful run. Verify a real preview and its readback before describing the workflow as working.
