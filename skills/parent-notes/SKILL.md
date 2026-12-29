---
name: parent-notes
description: Biology parent notes in I-Tracker Pro. A Mon/Wed note after each Biology class on what the student did, and a Friday letter on where their grades stand. An AI writes and enters the Mon/Wed notes from Katherine's UDEL Chrome without stopping for her yes on each note, and she checks them afterward; the Friday letter starts on its own and stops at drafts for her approval. Triggers - "parent notes", "notes home", "daily Biology note", "Friday parent notes", "Sunday parent notes", "I-Tracker notes", "notes for Biology families".
---

# Parent notes

Biology only. I-Tracker Pro only, not email.

**Owner:** an AI working in Katherine's signed-in UDEL Chrome; the skill names no specific AI (Katherine, 2026-12-05).
**No approval first for Mon/Wed notes (Katherine, 2026-12-03; confirmed 2026-12-04):** these notes go in without her yes on each one. She checks them after the run and deletes any bad note. Entering a note in I-Tracker sends it, so read each one back.
**Friday letter: drafts for her approval (Katherine, 2026-12-05):** the letter starts on its own, with no reply from her, and stops at drafts, because it goes out in her name. Nothing is entered in I-Tracker until she approves the drafts. No letter the week of December 5; the first letter's date is open because Friday, December 11 is a closed day.

No student data in this repository. Standing rules Katherine gives about one student are kept privately, as [Individual students](#individual-students) says. Exports and drafts stay in Red Clay Drive and the chat.

---

## Executor portability (Katherine, December 4, 2026)

Use the [portable GitHub schedule](https://github.com/kvond/ai-operations/blob/main/schedule/README.md) for intended timing and assignment. Any assigned AI with the already approved school and browser access may follow this skill; named AI products describe the last reported implementation. Katherine's current request or standing delegation may assign the executor. Reconcile the current owner before a handoff and keep one writer; do not create duplicate timed jobs or obtain new access through this rule. Mon/Wed notes start on their own at the scheduled time, with no reply from her; the AI finds that day's attendance itself ([section 1](#1-gather)). On Friday, the prompt may arrive while the 2:30 import is pending. Draft without waiting for a reply once the required posting is verified, then stop before entry until she approves the drafts.

## When

| Note | When |
|---|---|
| Daily lesson note | After each Biology class: Mon, Wed, about 2:50 PM, right after the 2:35 closure |
| Friday letter | Friday about 2:50 PM, right after the 2:35 closure; starts on its own once grade posting is verified, and stops at drafts for Katherine's approval |

The two are different (Katherine, 2026-12-04). The Mon/Wed note says what the student did or didn't do in class. The Friday letter never says the student was present; it says where their grades stand. It goes out in its standard form every Friday, even when Biology met that day ("even if they did, the Friday message can go out standard").

A Mon/Wed note starts on its own at the scheduled time, once Biology met. The AI finds that day's attendance itself, without asking her, and a student who was in class but did no work gets a note saying so in her words (Katherine, 2026-12-14: "can you change the schedule daily biology notes to back to finding attendance and then letting parents know there child was in class but chose not to work - that wording is important"). This replaces the December 8 rule of no attendance step and a make-up line on every note. The Friday letter needs no reply to begin drafting once the required posting is verified: the AI drafts the letters, keeps the drafts where drafts stay (Red Clay Drive), adds one row to the Waiting on you tab of the Grading Checklist, and enters nothing until she approves.

The Mon/Wed run posts nothing before it starts; its report comes at the end ([section 6](#6-report)). The Friday post starts "Your Friday parent notes:" and says where the grade-standing letters are: drafted and waiting for her approval, or not drafted yet and why. It asks nothing about attendance. Neither post names a student. If this week's Friday letters are already drafted or entered, the Friday run posts nothing and stops.

---

## 1. Gather

1. **Attendance (Mon/Wed note only; Katherine, 2026-12-14).** Find who was in that day's Biology class yourself, in her UDEL Chrome. Don't ask her. Read it in Infinite Campus, reached through ClassLink: that section's attendance for that date. **Read only:** change nothing in Infinite Campus, ever (Katherine, 2026-12-15, answering whether the notes run may read Biology attendance in Infinite Campus, read only: "Read it", then "Add it to the PRs"). This is the one read-only exception to the rule that no AI acts in Infinite Campus. Rosters come from Schoology, not Infinite Campus (Katherine, 2026-12-16; see [schoology-interface](../schoology-interface/SKILL.md)). If Infinite Campus shows a sign-in page or won't open, never type a password; attendance then counts as not confirmed. Attendance only matters for a student who did no work (section 2). The Friday letter needs no attendance.
2. **Daily scores:** the lesson site's teacher view, Export CSV. Read each student's answers too.
3. **Weekly grade:** the current course grade in Schoology. Check that the morning import posted first.
4. **Guardians:** each student's SIS Contacts in I-Tracker Pro (ClassLink > Data Service Center > I-Tracker Pro; the Add Note form lists them).

---

## 2. Draft

Every Biology student gets a note, whatever the score, except a student named in [Individual students](#individual-students).

### Mon/Wed note

- **Score:** what they did, as "X of Y", and whether it's complete.
- **In class, did nothing:** say it in her words, exactly: "[Name] was in class but chose not to work today." Use this only when the attendance record shows the student present (Katherine, 2026-12-14: "letting parents know there child was in class but chose not to work - that wording is important").
- **Absent:** no "chose not to work" line. Say they have up to 2 weeks to make up the work, and give the date.
- **Attendance not confirmed, did nothing:** hold that student's note and list it in the report. Never guess present or absent.
- **Feedback:** one line on each piece of new work, from their actual answers.
- **Next step:** what to open in Schoology and the due date.
- **Sign-off:** Dr. V.

### Friday letter

Grades only, no attendance or "present" line:

- current Schoology grade (marking period);
- missing work under too late, get it done soon, still workable;
- the window: due date plus 14 days. Never list work not yet due as missing.
- Sign-off: Dr. V.

### Narrative, in her feedback voice (Katherine, 2026-12-04)

Parents see the note as one run-on line: line breaks disappear, and symbols such as ★ ━ ▶ ✖ ✿ ➜ arrive as "?". So, in her words, "the text can only be written as narrative."

- Write short plain sentences in one paragraph. No layout, bars, symbol marks or emoji, and no links.
- Use the voice she uses when she gives students feedback: academic, friendly, warm, accurate and to the point, written for parents.
- **Written to the family, warm, in her first person (Katherine, 2026-12-04).** This holds for every note to families in any class, interim and danger-of-failing notes included. Open to the family ("Hi [Name]'s family,") and speak as Katherine: "I wanted to let you know...", "I'd love to help [Name]...". Never a flat status report about the student, and never written as if she were making a note to herself. Her words: "you wrote the parents interim note as if I was talking to myself not to them - I told you to use a warm voice to them".
- Plain punctuation only. Read back the first saved note each run before entering the rest.

### Scores

- Higher score wins. Never show or stage a lower one.
- A 0 is often a placeholder. A real score replaces it.
- A blank, a 0 or a low grade alone doesn't prove work is missing.
- Work turned in and waiting to be graded is not missing.

### Example (daily, did some)

> Hi [Name]'s family, I wanted to share how Monday's Biology class went. We started Cycle 09, Cell Membrane & Transport, and [Name] answered 3 of 7 Day 1 questions on our lesson site, so it isn't complete yet. [One line of feedback on what they wrote.] I'd love for [Name] to open "[Schoology assignment]" in Schoology and finish the other 4 by [date]. Thank you for your support! Dr. V

### Example (daily, in class, did nothing)

> Hi [Name]'s family, I wanted to share how Monday's Biology class went. We started Cycle 09, Cell Membrane & Transport. [Name] was in class but chose not to work today, so the 7 Day 1 questions on our lesson site are still open. I'd love for [Name] to open "[Schoology assignment]" in Schoology and finish them by [date], and I'm glad to help in class. Thank you for your support! Dr. V

### Example (Friday letter)

> Hi [Name]'s family, I wanted to let you know where [Name]'s Biology grade stands this week. [Name] has [grade]% in Schoology right now. The [assignment] was due [date] and is now too late for credit, but [Name] can still turn in the [assignment] until [last day], and I'd be glad to help in class. Thank you for your support! Dr. V

### Individual students

Katherine's standing rules about one student, including who gets no note, are kept privately in the **Student standing rules** tab of the Grading Checklist, because this repository is public (Katherine, December 7, 2026; Katherine, December 9, 2026, approving the Grading Checklist tab). Read that tab before acting on any student's work. No student's name goes in this repository.

---

## 3. Guardians

- Only guardians listed in SIS Contacts.
- Never guess, use a household label or an emergency contact.
- Earlier notes are not a guardian source.
- **No guardian on file: send the note to the student, don't hold it (Katherine, 2026-12-10).** Select only Self as the contact, and write the note to the student: open with the student's own name ("Hi [Name],") and say "you" and "your", in the same warm first person. Her words: "do't hold them send them to students - note that for the future skill".

---

## 4. Her check, afterward

Don't stop for her yes on each note. Ask her first only for open questions; attendance is not one (section 1). A student with no guardian on file is not one: the note goes to the student (section 3). After the run, she checks the saved notes and deletes any that are wrong. The Friday letter is the exception: she approves the drafts before any letter is entered.

---

## 5. Enter and check

Her UDEL Chrome is deviceId `0a895ba4-b816-42b5-967b-2e4e2e1edb10`, for these steps and the section 1 attendance, CSV export and SIS Contacts (from the saved tasks, December 7, 2026).

**Mon/Wed notes: re-read answers first (Katherine, 2026-12-15).** Right before entering the notes, re-read each student's Lesson Host answers. Work saved since the draft, overnight included, is acknowledged in that student's note and credited. A student who now has work is written up from that work, not with the "chose not to work" line. Her words: "did you read their answers in lesson host again? some might have worked last night - those have to be acknowledged".

For each note, in her UDEL Chrome (for the Friday letter, only the letters she approved, exactly as approved):

1. Check no note for this student was already saved today (or this week, for Friday).
2. Reopen SIS Contacts. Select only the guardians from section 3.
3. Paste the note text exactly. Save.
4. Reopen the note. Confirm text, student and recipients match.
5. Unsure it saved? Stop on that note and tell her. Don't retry.

---

## 6. Report

One short line to her: entered and checked, held (with why), so she knows what to look over. If Infinite Campus attendance couldn't be read, say so and end the report with one decision for her, the recommended next step. No student details in Slack or GitHub.

No grade, guardian record or sharing changes.

