# One format for every student paper

Katherine, 2026-12-21: "you keep changing the format for student response papers be consistent and attractive".

Every paper a student holds comes out of one renderer, [`scripts/paper.py`](../scripts/paper.py), from any AI and any run. Nobody writes a student paper by hand, in a Google Doc, in HTML or with another script.

The look is the staircase growth page she approved on 2026-12-17 ("that is so much better! remake").

## The four papers

| Paper | `type` | Title on the page | Doc title |
| --- | --- | --- | --- |
| Revision Paper | `revision` | `<First>, here is your feedback` | `YYYY-MM-DD REVISION <lesson> <First L>` |
| Growth-and-writing paper | `growth_writing` | `<First>, here is how your thinking changed` | `YYYY-MM-DD REVISION <unit> <First L>` |
| Growth page | `growth` | `<First>, here is how you have grown` | `YYYY-MM-DD STAIRCASE GROWTH <course> <First L>` |
| Copy Report | `copy_report` | `<First>, here is what I noticed` | `YYYY-MM-DD COPY REPORT <lesson> <First L>` |

`paper.py render` prints the Doc title. One fictional example of each is in [`examples/papers/`](../examples/papers/).

## The look

- Arial on Letter paper, 0.7 inch margins, one page per paper.
- A small grey line on top: section, course and paper, like `A2 FORENSICS · REVISION PAPER`.
- A big bold title with the student's first name.
- Blue section heads, short text, writing lines to write on.
- Levels are steps on a staircase, with a star on the step the student reached and a circle where they started. The step words are Starting, Getting there, Got it, Going further. The rating words in the teacher records (Beginning, Developing, Proficient, Extending) never go on a student paper.
- No points, no category, no page numbers, no "TYPE" line, no tables of counts.

## The sections, in order

- **Revision Paper:** Where you are now, What your answers show, One question to think about, What I understand now that I didn't before, One thing I want to work on next.
- **Growth-and-writing paper:** Where you are now (with where they started), What changed, One question to take further, then the same two reflection sections.
- **Growth page:** Your strongest thing, Where you are now (three staircases), In your own words, Your next step, then the two reflection sections. The rules for the staircases are in [growth-page-staircase.md](growth-page-staircase.md); `paper.py` works them out from the unit levels.
- **Copy Report:** What I noticed, What to do, Your response.

## Short and airy

`paper.py` refuses text over these limits, any dash, and a paper that won't fit on one page. When the text runs long it first gives less room to write, then refuses. Shorten the text and render again.

- What your answers show: 40 words. What changed: 45. The one question: 30. A quote: 20.
- One to three critical aspects per lesson, at most two lessons on one paper.
- Copy Report: one to four "noticed" lines of up to 35 words, one to three "to do" lines of up to 25.

## How a run makes a paper

1. Write the paper's JSON (the shape is in the examples) in private scratch outside any Git checkout.
2. `python3 skills/student-feedback/scripts/paper.py render paper.json "<Doc title>.docx"`.
3. Upload the `.docx` to the student's folder with the Google Drive connector's `create_file` (base64Content, `contentMimeType` `application/vnd.openxmlformats-officedocument.wordprocessingml.document`, no `disableConversionToGoogleType`). Drive turns it into a Google Doc; this was checked on 2026-12-21 with the sample, which came back four pages for four papers. Don't upload HTML: Drive drops its page breaks.
4. For the day's packet, `paper.py packet packet.docx a.json b.json ...` makes one file with each paper on its own page. Upload it the same way.
5. Read back: export the Doc as plain text and run `paper.py check exported.txt`. It must say OK. Export the packet as PDF too: its page count must equal the number of papers.
6. Share each Doc and the packet with both of Katherine's accounts, as the sharing rule says.

A paper that fails a check is held and counted in the run report, never filed in another format. An executor with no shell, such as UD Chrome, writes no paper: it leaves the paper for the Loop 2 cloud run and says so. A growth page with no quote leaves "In your own words" out; list that student in the run report.

## What changed on 2026-12-21

Before this, each run wrote its papers its own way: Google Docs typed by hand from the section lists, `render.py` PDFs, a growth-graph table for Forensics and A&P, and the staircase page for Biology. Headings, numbering, level words, points lines and lengths changed from run to run. `render.py` and `copy_report.py` stay in the repository for their tests, but no run uses them for a student paper.

Changing this format needs Katherine's yes. The style lives in one place, the top of `paper.py`.
