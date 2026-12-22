# Slides feedback on the API: one-lesson test in Apps Script

Candidate only (2026-12-04). Katherine picked Apps Script for the test, with the key in Script
Properties like Lesson Host, entered by her. Real Revision Paper runs (the morning feedback run) stay on the current route until
she says yes after the test.

[SlidesFeedbackTest.gs](SlidesFeedbackTest.gs) does in Apps Script what
[batch_feedback.py](../scripts/batch_feedback.py) does: same prompt, same model (Sonnet 5.6 at low
effort), same name blanking and the same checks. A test in
[tests/test_slides_feedback_gs.py](../../../tests/test_slides_feedback_gs.py) keeps the two the same.

## What it does

1. Reads one lesson's turned-in Google Slides decks (a Drive folder, or deck links).
2. Takes every answer slide: each `[[NOTES:...]]` or `[[DRAFT:...]]` slide, its aspect from the
   slide title, its question from the speaker notes `QUESTION:` line.
   When a lesson has three or more decks with no markers at all (the Forensics decks from Wk 13
   on), they are read against each other. Only a slide that at least 8 in 10 of them have is read,
   never the first (title) slide, so a slide that lab partners added is not read. On it, a line
   that at least 8 in 10 of those decks have is the teacher's, and the rest of the slide is the
   student's answer. Every such slide where some deck has an answer is an answer slide, coded
   `AUTO:<slide number>`, with the teacher's lines as its question. Lines such as "Next:", "Back to slide", "Name:", fill-in blanks (`___`), labels and
   boilerplate are skipped. A line on any other slide is never sent; a deck with a line of its own
   on such a slide (a renamed slide title, an added slide) is not sent, and neither is a deck
   whose student name is not found. Every student's name in the lesson is blanked from the
   questions, lesson and course where it is written as a name; a name that is also a common word
   ("Will", "Do", "An") is left at the start of a sentence.
   One or two unmarked decks are read by their labels instead: each slide with a box reading "Your answer",
   "Your answers", "Your first claim", "Your first answer" or "Your revised answer" is an answer
   slide; a box after the label counts as the question only when it ends with "?" or is a
   capital-letter heading that is not the last box.
3. Sends them to Claude as one half-price batch. What reaches the API: course, lesson, aspect
   names, questions, codes and answers, with the student's name blanked. Never the name,
   deck link or any ID; papers are numbered p0001, p0002...
   The reply format has one revision-question field for every answer slide (left empty for a
   blank answer), so no answered slide is left without a question. Papers with the same slides
   share one format, which keeps the prompt cache.
4. Before the checks, tidies two small slips: an evidence quote that is the student's words in the
   same order, but for case, punctuation or a one-letter spelling slip, or that runs over 25 words,
   is replaced by the student's exact words there (at most 25); a question that starts like a
   question but ends in "." gets its "?" ("What you wrote...", "When you test it, ...", "When the stain
   dries, ..." and "If you get stuck, ..." are not questions; after a comma only a wh-word with a
   helping verb counts, so "..., what would change." gets one and "..., where the line stops." and
   "..., which is darker." do not). A statement that opens like a question ("What matters is the
   shape.") still gets a "?". A quote with a word added, missing or moved is left as written,
   and so is one word swapped for another (decrease for increase).
   Anything that still fails is marked `needs you`.
5. Checks back every 30 minutes by itself. When the batch is done it writes a private sheet in
   Katherine's Drive (`Slides feedback test (private) <lesson>`): one row per paper with the
   levels, the student text, one revision question per answered slide, the teacher-only notes
   and the real cost, plus a Summary tab. It emails her the totals only (counts and cost, no
   student names), then stops checking.
6. Writes one cost row in the Runs tab of the Grading Checklist (Katherine, 2026-12-21: "I'm
   trying to decide if the API runs are worth it"): job `slides_feedback_api`, Route
   `API: <model>, half-price batch`, and the real cost from the API's usage. Lesson, counts,
   tokens and cost only, no student names. A cancelled batch writes `unknown`. If the row cannot
   be written, the email says so and gives the cells to add.

Nothing goes to students, Schoology, scores or a print packet; the only Grading Checklist write
is that one Runs row.

## Setup (Katherine)

1. Open [a new Apps Script project](https://script.google.com/home/projects/create), delete the
   starter code, paste all of `SlidesFeedbackTest.gs`, and save.
2. Project Settings (gear on the left), Script Properties, add two:
   - `ANTHROPIC_API_KEY`: a key from the [Anthropic console](https://console.anthropic.com/settings/keys).
     A new key named "Slides feedback" keeps this cost on its own line in the console.
   - `DECKS`: the link to one lesson's folder of turned-in decks (or deck links, separated by spaces).
     For both sections in one run, give both sections' folders, separated by a space. Each
     folder's decks are read against each other, so slides that differ between sections don't
     hold decks back.
   - `ASPECTS`: the lesson's critical aspects, her exact names, separated by `|`. Needed when the
     decks name no critical aspects (the Forensics decks from Wk 13 on). When it is set, every
     paper in the lesson rates these aspects in this order. A slide labelled with one of them keeps
     it, and any other slide counts as evidence for whichever aspect it shows. Without it,
     `startSlidesFeedbackTest` refuses decks that name no aspects, and the estimate says so.
3. Back in the editor, choose `startSlidesFeedbackTest` and press Run. Allow access when asked
   (Drive, Slides, Sheets, outside requests, triggers, and email to yourself).

`estimateSlidesFeedbackTest` reads the decks and prints the estimated cost without sending
anything. `resetSlidesFeedbackTest` cancels an unfinished batch and forgets it.

## Limits

- One lesson at a time; more than 80 decks is refused.
- The student's name for blanking comes from the person the deck is shared with whose name is in the
  deck's file name (Schoology names each turned-in copy for its student), else from the deck's owner
  when that is not a teacher account. Teacher accounts are the account running the script and, with
  two or more decks, any account on more than half of them (Katherine's school and university
  accounts are on every copy), so neither is ever taken for the student, from whichever account the
  script runs, even when a file name holds the teacher's name ("... Dr. V Blood Lab"). The one
  exception is a lab partner who shared their copy with the others: an account whose name is in
  exactly one deck's file name and that owns at most one deck is not a teacher account, so each
  partner is found on their own deck.
  The first name is blanked as in batch_feedback.py; the last name only where written as a name,
  so words like "moss" stay. When no name is found the row says `(name not found)`, the answers go
  unblanked (answer slides rarely hold a name) and a question taken from the slide before an
  answer is left out. Aspect names go as written; a deck whose aspect names hold the student's
  name is not sent.
- The lesson name is `LESSON`, else the folder's name; never a deck's file name, which can hold the
  student's name. Course is `COURSE`, else "Science". Every part of the student's name is blanked
  from the lesson, course and question text too.
- Failed papers are marked `needs you`; this test does not resend them to another model.
- When decks are read against each other, a prompt line that more than 2 in 10 students typed
  over (with three or four decks, one student is enough) reads as the answer in the decks that left
  it as it was, and the question falls back to the slide title. An answer that 8 in 10 students
  typed word for word reads as the teacher's question, with every student's name blanked. A slide
  that more than 2 in 10 students deleted or renamed is not read, and a deck with a line of its
  own on it is not sent.
- When a check keeps failing (6 times in a row), the sheet stops being private, or the batch is 3
  days old, it stops checking and emails once. `resetSlidesFeedbackTest` cancels the batch first.
