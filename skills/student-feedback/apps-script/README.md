# Slides feedback on the API: one-lesson test in Apps Script

Candidate only (2026-12-04). Katherine picked Apps Script for the test, with the key in Script
Properties like Lesson Host, entered by her. Real 2:30 p.m. runs stay on the current route until
she says yes after the test.

[SlidesFeedbackTest.gs](SlidesFeedbackTest.gs) does in Apps Script what
[batch_feedback.py](../scripts/batch_feedback.py) does: same prompt, same model (Sonnet 5.5 at low
effort), same name blanking and the same checks. A test in
[tests/test_slides_feedback_gs.py](../../../tests/test_slides_feedback_gs.py) keeps the two the same.

## What it does

1. Reads one lesson's turned-in Google Slides decks (a Drive folder, or deck links).
2. Takes every answer slide: each `[[NOTES:...]]` or `[[DRAFT:...]]` slide, its aspect from the
   slide title, its question from the speaker notes `QUESTION:` line.
   Decks with no markers at all (the Forensics decks from Wk 13 on) are read against each other:
   a line that stands on the same slide in at least half the lesson's unmarked decks (and at least
   two) is the teacher's, and the rest of the slide is the student's answer. Every slide where some
   deck has an answer is an answer slide, coded `AUTO:<slide number>`, with the teacher's lines as
   its question. Lines such as "Next:", "Back to slide", "Name:", labels and boilerplate are skipped.
   A lone unmarked deck is read by its labels instead: each slide with a box reading "Your answer",
   "Your answers", "Your first claim", "Your first answer" or "Your revised answer" is an answer
   slide; a box after the label counts as the question only when it ends with "?" or is a
   capital-letter heading that is not the last box.
3. Sends them to Claude as one half-price batch. What reaches the API: course, lesson, aspect
   names, questions, codes and answers, with the student's name blanked. Never the name,
   deck link or any ID; papers are numbered p0001, p0002...
   Each paper gets its own reply format with one revision-question field for every slide the
   student answered, so no answered slide is left without a question.
4. Before the checks, tidies two small slips: an evidence quote that is a near-copy of the
   student's words, or runs over 25 words, is replaced by the matching run of the student's exact
   words (at most 25); a question that starts like a question but ends in "." gets its "?".
   Anything that still fails is marked `needs you`.
5. Checks back every 30 minutes by itself. When the batch is done it writes a private sheet in
   Katherine's Drive (`Slides feedback test (private) <lesson>`): one row per paper with the
   levels, the student text, one revision question per answered slide, the teacher-only notes
   and the real cost, plus a Summary tab. It emails her the totals only (counts and cost, no
   student names), then stops checking.

Nothing goes to students, Schoology, the Grading Checklist or a print packet.

## Setup (Katherine)

1. Open [a new Apps Script project](https://script.google.com/home/projects/create), delete the
   starter code, paste all of `SlidesFeedbackTest.gs`, and save.
2. Project Settings (gear on the left), Script Properties, add two:
   - `ANTHROPIC_API_KEY`: a key from the [Anthropic console](https://console.anthropic.com/settings/keys).
     A new key named "Slides feedback" keeps this cost on its own line in the console.
   - `DECKS`: the link to one lesson's folder of turned-in decks (or deck links, separated by spaces).
3. Back in the editor, choose `startSlidesFeedbackTest` and press Run. Allow access when asked
   (Drive, Slides, Sheets, outside requests, triggers, and email to yourself).

`estimateSlidesFeedbackTest` reads the decks and prints the estimated cost without sending
anything. `resetSlidesFeedbackTest` cancels an unfinished batch and forgets it.

## Limits

- One lesson at a time; more than 80 decks is refused.
- The student's name for blanking comes from the deck's owner or editors other than Katherine.
  The first name is blanked as in batch_feedback.py; the last name only where written as a name,
  so words like "moss" stay. When no name is found the row says `(name not found)`, the answers go
  unblanked (answer slides rarely hold a name) and a question taken from the slide before an
  answer is left out. Aspect names go as written; a deck whose aspect names hold the student's
  name is not sent.
- The lesson name is `LESSON`, else the folder's name; never a deck's file name, which can hold the
  student's name. Course is `COURSE`, else "Science". Every part of the student's name is blanked
  from the lesson, course and question text too.
- Failed papers are marked `needs you`; this test does not resend them to another model.
- When a check keeps failing (6 times in a row), the sheet stops being private, or the batch is 3
  days old, it stops checking and emails once. `resetSlidesFeedbackTest` cancels the batch first.
