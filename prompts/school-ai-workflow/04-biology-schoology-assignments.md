# Build or update Biology Schoology assignments from the full lesson

> **Retired 2026-12-03. Kept as history; do not run.** This prompt was written for School Claude, which no longer runs school jobs (Katherine, 2026-12-03). Schoology assignments and due dates are now made in the afternoon Chrome run in her UD Chrome on Windows: see [schoology-interface](../../skills/schoology-interface/SKILL.md) §2, §3 and §6.
>
> 2026-12-09: the Chrome run moved to the morning. It starts right after the 7:30 a.m. sweep (Katherine, December 9, 2026: "1 split"). The line above is kept as history.

Setup sheet row 4 of the School AI Workflow Plan 2026-27.

**Goes to:** School Claude, the Claude extension in your Red Clay Chrome profile.
**When:** after each change list you approve, no clock.
**Waits on:** Pilot 1 passing, and your yes for each lesson it posts or unpublishes.
**Status:** written November 28, 2026. Not installed, not scheduled, never run.

Your rule, November 20: Biology assignments have to be made from the full lesson, like Cycles 08
and 09; Schoology was made to link them after AI divided the lessons. On November 23 you added
that each cycle's lesson page on the class lesson site goes into Schoology as one assignment, and
on November 28 that Cycle 10 "should have a biology lesson host link not a slides link". This
prompt follows all three.

```
Build or update Biology Schoology assignments from the full lesson.

Dot gives you, for each lesson on the approved change list: the full lesson's name, the Biology
section or sections, the week folder from the Agenda, and the student address of that cycle's
page on the Lesson Host class site. Work only on the lessons on that list. If any of those four
is missing for a lesson, hold that lesson and say what is missing.

For each lesson:
1. Look for an existing assignment for that full lesson in that exact section first. If one
   exists, update it; never make a second one.
2. Make or keep one Notes assignment for the whole lesson, never one graded assignment per day.
   Its name is the lesson's Notes column name in Schoology CSV Upload, for example
   "Cycle 08: Cells & Organelles Notes".
3. Its link is the cycle's Lesson Host student address from the deployment Schoology uses, as
   the vt-lesson-site and lesson-site-release skills describe. Never use a Slides link, a day
   deck link or a googleusercontent.com preview address.
4. Place it in the week folder the Agenda gives, in Agenda order.
5. If the lesson already has a summative Turn In assignment, keep it as it is. Make a new one
   only when Katherine names it.
6. Save, reopen and read back: name, folder and position, and that the link opens the right
   lesson page.

Posting an assignment, and unpublishing an old assignment page it replaces, each need
Katherine's yes for that lesson. Ask before each one, naming the lesson and the section.

Never change scores, grades or submissions. Never delete or re-create an assignment that has
student work. Never change sharing. Don't edit the Agenda in this job; Agenda edits follow schoology-interface §1.

Report to Katherine: each lesson with kept, added, updated or held, and the reason for any hold.
Course, section and lesson only; no student names, work or grades.
```

[The plan's November 20 template linked each day deck inside the one assignment. Your November 23
lesson-site rule and November 28 Cycle 10 words replace those day-deck links with the one Lesson
Host link, so the day decks are not linked here.]

[The schoology-interface skill, also November 23, has a nightly run that applies changes with no
approval list and has School Claude update the Agenda. This plan keeps Dot as the only Agenda
writer and has School Claude post Biology only after your approved change list. For Biology the
lesson-site rule already says posting needs your yes for each lesson, so this prompt follows it;
the two documents still disagree for A&P and Forensics, and for who saves the Agenda.]
