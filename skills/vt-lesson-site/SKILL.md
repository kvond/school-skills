---
name: vt-lesson-site
description: "Turn a finished Biology VT cycle deck into the class lesson website (one self-contained HTML page per cycle, served by the Apps Script web app 'Lesson Host', named 'biology Lessons Class HTMLs' before 2026-11-23), and check, stage and release it. Covers the page model, the build order from the deck, Katherine's standing page rules (word-part cards first, critical aspects kept together, the redundancy scrape, pictures that match their task, no new terms, staged STOP releases, the Day 2 page for Day 1 misses, Day links on the lesson list), the test-copy workflow and the release gates. Use when you build, repair, reorder or review a lesson page, when you add a day, a sim link or a drawing page, or when you ask whether a lesson page is ready. Triggers - \"lesson html\", \"lesson site\", \"class site\", \"lesson page\", \"build the lesson website\", \"exec?lesson=\", \"importBundle\", \"cycle NN page\"."
---

# vt-lesson-site: VT lesson pages for the class site (Biology)

Katherine established this skill on 2026-11-20, while she worked through the
Cycle 09 page with her class site open. Every rule in §4 is hers, with the date
and her words. A rule added later gets the same treatment: her words, the date,
and the check that enforces it.

This skill sits downstream of `vt-skill` (deck finishing). The deck is the
source. Finish the deck to the `vt-skill` standard first; this skill decides how
that deck becomes pages students click through. It does not change the deck.

Tier colors, fonts, pictures and concept-map layout for pages are on the one-page
[`lesson-style`](../lesson-style/SKILL.md) (2026-12-03). Read it before building a page.

## 1. The system

| Part | What it is |
|---|---|
| Web app | Apps Script project `Lesson Host` (named `biology Lessons Class HTMLs` before 2026-11-23), Red Clay account, V8, deployed as the deploying user, domain access. `/exec` with no parameter shows the lesson list; `?lesson=c09` opens a lesson. |
| Lesson page | One self-contained HTML file per cycle (`lessons/c09.html`). Without the host it runs as a prototype with fictional students and saves to `localStorage`. |
| Bundle | A zip with `manifest.json`, `lessons/*.html` and `slides/*.jpg`. `importBundle` writes a new version folder in Drive and moves the CURRENT pointer. Slide images are stored as `slides__<lesson>__<name>.jpg`. |
| Manifest | `{"lessons":[{"id","title","days":[{"key","label"}]}]}`. `days` drives the Day links on the lesson list (`?lesson=c09&day=day-2`). Keys are `day-1` to `day-9` or `studio`. |
| Data sheet | Student answers, keyed by question code. Never open the roster sheet; test with fictional students only. |

A code change (Code.gs) needs the script editor in a Chrome profile signed in to
the Red Clay account, and a new deployment before it takes effect. A page or
manifest change needs a new bundle import. Both are release steps (§6).

## 2. The page model

`const LESSON = {unit, title, days:[d1, d2, d3, studio]}`. Each day has
`{id, n, title, ca, agenda, pages:[...]}` and each page is `{t, src, b:[blocks]}`.
`src` lists the deck slide numbers the page came from.

Block helpers: `T` text, `KEY` key-term panel, `IMG` slide image, `LINK` outside
resource, `Q` written answer, `SORT` tiles into bins, `FIB` fill in blanks, `CH`
choice, `DRAW` drawing over a background image, `MAP` the class concept map,
`TABLE` data table, `PHOTO` optional photo, `STOP` teacher release, `BANKB` the
Concept Bank page, `BANKLINK` a Concept Bank link for new terms. `DRAW` takes an
optional fifth argument `{stamps:[...]}` for parts placed with a tap (§4.12).

- Question codes: `NOTES:C09:...` are graded Notes; `P:...` are practice;
  `CHALLENGE:` and `OPTIONAL:` are ungraded. Saved answers are keyed by code, not
  page number, so pages can move without losing work. Never reuse or rename a
  code on a live lesson; a removed `NOTES:` code removes a graded item, so ask
  first.
- A `STOP` hides every later page until the teacher releases it.
- Drawing backgrounds are images named in `slides/`. A new picture gets a new
  name (`d1-18g`) so it never overwrites a slide another page uses.

## 3. Build order from the deck

1. Read the finished deck and its VT Questions Teaching Notes. List each day's
   critical aspects (CA) in order.
2. Lay out each day as runs of pages, one run per critical aspect (§4.2). Inside
   a run keep the beat order the deck uses: phenomenon or why, contrast cases,
   rule, pattern break, answer, activity, fusion. Carry through the deck's
   [anchoring case, driving question, bridges and return](../vt-skill/reference/20-phenomenon-why.md#202-the-biology-sequence).
   Keep the same case and question across Biology days. Keep the activities;
   use existing transition, recap and fusion spots rather than adding pages or
   response fields, codes or grades for this thread.
3. Put the word-part cards page before the page that combines the parts (§4.1).
4. Put a `STOP` where the class discusses before students go on (§4.6). Day 2
   and later days open with the Day 1 revisit page (§4.7).
5. Write each drawing page's directions and picture together (§4.4).
6. Add the sim or model link at the page where students use it, and again right
   before a later page that asks about something in that sim (§4.8).
7. Run every check in §5. Fix what fails in the test copy.
8. Stage the bundle and show Katherine the test copy (§6).

## 4. Standing rules (Katherine's)

### 4.1 Word-part cards before the page that combines them (2026-11-20)
Her words: "I need to see word roots that take each of those pieces and put them
on a separate card the way it was on the slide, so students move it around before
they come to this page two, where those ideas are put together."
Do: a `SORT` page with one card per word part beside its meaning, directly before
the word-roots page that builds the terms.

### 4.2 Critical aspects come together (2026-11-20)
Her words: "critical aspects come together and you don't introduce something
different in between." And, on moving a page: "it's a different concept than the
ones after it. So it's going backwards."
Do: every page that works on one critical aspect sits in one unbroken run. A page
about a different concept (another CA, another cycle's question, a vocabulary map,
a side model) goes before or after the run, never inside it. Order runs so the
lesson never steps back to an earlier concept after moving on.

### 4.3 Careful scraping for redundancies (2026-11-20)
Her words: "Make sure you put in the directions that there's careful scraping for
redundancies in this skill. It is really annoying."
Do: before staging, read every day page by page and remove repeats: the same
link on consecutive pages, the same picture used for two tasks, the same tracing
or question asked twice, the same terms defined twice, an optional question that
re-asks what a table already records. Keep a repeat only when it is a planned
retrieval (a Day 2 recall of Day 1, a revision page) and say so in the page text.

### 4.4 The picture matches the task (2026-11-20)
Her words: "you're asking them to do a route with glucose, but you still have salt
and no glucose on the diagram on that page. You need to change that diagram."
And on directions: "those directions have to be clear that you're asking them to
use a drawing, do a drawing in each one."
Do: every substance, panel and label a task names is in its picture, and the
picture shows nothing the task contradicts. A drawing background carries no
instruction text of its own (deck instructions such as "Use C" or "Move the arrow"
contradict the page). Directions name each panel and say what to draw in each.
No pointer arrows, "move the arrow" marks, link lines ("Open ... →") or empty
answer boxes from the deck in any picture, on reading pages as well as drawing
pages (her words, 2026-11-20: "that arrow is still there, and the other diagrams
also need the arrow to come off"). Arrows that are part of the science, such as
diffusion arrows in a diagram, stay. Crop or paint out the rest and save the
picture under a new name (`d2-07c`).

### 4.5 No new named activities or terms (2026-11-20)
Her words: "you add a new term. You call it activity as the screen door sort. And
then you give some directions that don't make any sense."
Do: titles, directions and feedback use only terms the lesson has introduced.
No invented activity names, analogies or labels. Cut directions that the control
itself makes obvious.

### 4.6 Staged releases with STOP (2026-11-20)
Her words: "I really like the releases you put in there with the stop, and then I
can open the rest of it."
Do: a `STOP` at each class discussion; later pages stay hidden until she releases.

### 4.7 Day 2 page for Day 1 misses (2026-11-20)
Her words: "on day 2, have a spot to talk about day 1 issues."
Do: Day 2 (and each later day) has an early `STOP` page, "Day 1: ideas to
revisit", where the class goes over the ideas students missed most.

### 4.8 Sims where they are used (2026-11-20)
Her words: "Page 6 is missing the link to the explore 4-way substances across the
membrane ... play with more extensively" and "right before that page, there should
be something where they go back to the PHET models and look at the one that
involves glucose."
Do: link the sim on the page that explores it, and add a short return-to-the-sim
page right before a task about something in that sim. Open each link before
staging and check the sim offers what the page asks for.

### 4.9 Days are visible on the lesson list (2026-11-20)
Her words: "in the membrane transport lesson should say day 1, and then I should
see all the rest of the links."
Do: give every lesson a `days` list in `manifest.json` so the list shows Day 1,
Day 2, Day 3 and the Challenge Studio as their own links.

### 4.10 A Concept Bank link wherever a new term is given (2026-11-20)
Her words: "I'm wondering if you linked that concept bank to every time there's a
new term given. So there should be a link where they can go write the definition
in, and then they can go back and use that concept bank to remind them up at the
top in their own words what those things make, which is brilliant for writing ...
Every day's lessons should work like that."
Do: every lesson day has a Concept Bank. On the page where a term is first given,
add `BANKLINK('Term', ...)`. It opens the bank with those terms highlighted, and
once a student has written a term it shows their own words on that page. The
Concept Bank button at the top of every page opens the whole bank. Every term in
a `BANKLINK` is in `BANK_TERMS`; keep existing term names exactly, because saved
definitions are keyed by the name.

### 4.11 Every lesson is built like Cycle 09 (2026-11-20)

At each hosted lesson preflight and readiness review, apply the [shared instructional quality questions](../vt-skill/reference/21-instructional-quality.md) to the actual student pages, including linked simulations and transitions across days. Report day and page for each finding. Keep staged and live evidence separate.
Her words: "you have all the day one, day two, day three, everything is right
there. So yeah, that's awesome. Leave it as it is and have them all be like that."
Do: one lesson page per cycle holds every day (Day 1, Day 2, Day 3 and the
Challenge Studio), each as its own section with its own Day link (§4.9). Each day
keeps the end-of-day check she approved and ends with its Resources and credits
page.

### 4.12 Stamps for parts students build (2026-11-20)
Her words: "when they select head, can they get a circle that's blue? And when
they select tail, can they get a two fatty tail graphic that they can add to the
head? That would make that be a less painful exercise."
Do: when a drawing asks students to build a structure from repeated parts, give
each part a stamp instead of a freehand pen:
`DRAW(id, bg, prompt, pens, {stamps:['head','tail']})`. A tap places the part; a
tail tapped just below a head hangs down from it, just above points up. Keep a
freehand `label` pen for writing. The directions say which button to choose and
where to tap.

### 4.13 One drawing job per page, with pictures of the molecules (2026-11-20)
Her words: "it's too complicated to do on one slide. And it's really not clear how
they're supposed to draw and label what you're asking them to ... the redraw has
to also be matching ... you might do that on more than one slide ... put a little
picture of an oxygen and salt and show how they go in. Why do they have
different routes?"
Do: a drawing page asks for one or two things to draw, in numbered steps that
name the pen. Split a longer task across pages. The picture shows a small drawing
of each molecule the task names, in its pen color, where it starts. The question
"why" comes on the same page as the drawing it is about. A redraw after
discussion uses the same picture as the first drawing, with every molecule shown.

### 4.14 Each cycle's closing what-if opens the next cycle (2026-11-20)
Her words: "I love the why that you added for cycle 10 on page 13. Make sure that
goes in the first pages for a concept map. For cycle 10." And: "I love the what
if question there at the end. That was really well done on day two."
Do: a day may close with a what-if question that opens the next cycle, like Cycle
09 Day 2's "What if? A question that opens Cycle 10". When the next cycle is
built, that question goes in its first pages, with the class concept map, and
students see their own answer to it. Record each one in `next-cycles.md` in this
skill's folder so the next build finds it.

### 4.15 A Review and revision page ends every day (2026-11-20)
Her words: "I think the review and revision page is absolutely brilliant, and you
should include that in all the days and in the skill as the write-up, because
this really helps students figure out what is being asked of them." And on the
answer boxes: "we're not adding revisions here. We are gonna print out revisions
that they write up ... when you get your revision, it's 10 summative points."
Do: each day's second-to-last page, before Resources and credits, is "Review and
revision: Day N" with `{ty:'revhub', day:'dN'}`, which lists that day's answers
and their status. The last teaching day's page covers the whole lesson. Under each
answer box and on the review page, the line reads "When you get your revision,
it's 10 summative points." Revisions are written on the printed feedback, not
added on the site. Since 2026-12-03 the returned Revision Paper posts to
Schoology as extra credit; see the dated update at the end of 4.19.

#### Cycle 09 Biology Lesson Host: feedback and inline revision

Replace the paper-only direction for eligible Cycle 09 conceptual writing. Every
saved conceptual written response gets its own question-specific follow-up,
posted by the Lesson Host's own timer (an Apps Script trigger). Since 2026-12-09
the Loop 2 Chrome worker (UD Chrome since 2026-12-10) writes each note in the private follow-ups sheet, in the morning
feedback run ([student-feedback, 2026-12-10](../student-feedback/SKILL.md#biology-on-site-2026-12-10)),
and the timer posts it; the fixed 2:15 p.m. line posts only when that mode is off. This is not a Schoology grade import.
For a qualified shared [run receipt](../scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job),
use job `lesson_host_dismissal_feedback`; keep counts only. Until shared delivery and readback are
verified, use the current private feedback evidence and do not flag a missing clock receipt.
Keep the first answer
unchanged. Show the follow-up below that answer only after posting is verified,
then offer a revision box there and save the revision separately. If earlier
feedback or a revision cannot be matched, hold it; do not say it was posted or
offer a revision box. Do not require this for mechanical tasks, such as recall,
links, or raw measurements. This exception changes no grading rules or other
courses' feedback and revisions. From Cycle 09 Day 2, each follow-up run also
codes the answer by critical aspect (§4.22). Since 2026-12-10 Biology Lesson Host lessons get no per-lesson
Revision Paper: the follow-up on the site is the revision question, and the only
paper is one growth-and-writing paper per student at the end of each cycle
(Katherine, 2026-12-10: "what I want is for biology kids to get revision questions
on the site"; steps in [student-feedback](../student-feedback/SKILL.md#biology-on-site-2026-12-10)
and [scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)).

**Where to count it (checked 2026-12-03).** Both files are in Katherine's Red
Clay Drive and open only in her Red Clay account. Find each by its exact name.
If more than one file has the name, or the tab or header differs from below,
treat that file as unverified.
- **Saved answers:** spreadsheet `Biology answers`, tab `answers` (its only
  tab). Rows are only added, one per saved first answer and per typed revision;
  only the Concept (teacher mark) and Saved for discussion cells change later.
  Version says which: `first answer`, `first answer, saved again` or
  `revision N`. Match on Unit, Section, Unique User ID, Response code, Version
  and Saved at. The column `Feedback shown after this version` holds the
  page's own hints shown at save time, not the 2:15 follow-ups, so never count
  it as posted feedback.
- **Posted 2:15 follow-ups:** spreadsheet `Cycle 09 feedback and revisions
  (private)`, tab `C09 Feedback`, columns Receipt key, Student index and
  Protected JSON. Each row under the header is one follow-up posted and read
  back. Count rows only. Never open or copy Protected JSON, and never share
  this file: the timer stops posting if anyone else can open it.
- **Inline revisions:** since 2026-12-29 a revision written in the box under a
  Cycle 09 follow-up is also a `revision N` row in `Biology answers`, as on
  Cycle 10 since 2026-12-21. Count it there, once per question
  ([Cycle 09 typed revisions](../grading-manager/biology-revision-path.md#cycle-09-typed-revisions-december-29-2026)).
- **No access, no count.** Cloud runs open `Biology answers` through the
  Composio Google Sheets connection on her Red Clay account (verified December
  3 and 4, 2026: the morning sweep counted its rows, and the December 4
  Biology Lesson Host paper run wrote papers from them). If `Biology answers`
  can't be opened or verified, hold Lesson Host. If only the follow-up file can't, leave its count blank. Either way,
  the receipt's Result is `partial` and Notes names the unchecked file, as
  [scheduled-school-work](../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)
  steps 2 and 5 say.

### 4.16 SageModeler: build the model after the lab, extend it at the close (2026-11-20)
Her words: "we want a Sage modeler option. If you could put one at the end of
their day 3, that would be pretty great. So that the regular ed students have a
chance to put it all together on a model."
Her follow-up the same day: "I want them to get used to using that model so we
can use it a lot and take it through more extensive work. Because we can get to
a dynamic model later."
Do: SageModeler is the course's modeling tool, so students build one model and
extend it, rather than starting over. In Cycle 09 Day 3:
- **After the lab ("Model it"):** students open the blank model at
  https://sagemodeler.concord.org/app/ (no sign-in is needed) and build the core
  from their lab evidence: Salt concentration outside the cell, Water moving into
  the cell, Water inside the cell. They set each link to increase or decrease
  themselves, press Simulate, keep the tab open and save a copy (Save, then
  Google Drive or Local File).
- **After the closing habitat page ("Put it all together"):** students add the
  habitat variable in front (Evaporation of the puddle), link it, simulate, and
  share the model (Share, Get link to shared view). Then a practice question for
  the link, an optional screenshot, and a practice question that explains the
  model one arrow at a time and compares it with the closing prediction.
The page never gives the direction of a link. Use static models for now; dynamic
models come later. The Challenge Studio's Concord simulations stay as they are.

### 4.17 Lab directions live in two places (2026-11-20)
Her words: "having it in both places is good. It's not redundant in this case. I
might come at it from two different places."
Do: every lab or station's directions, amounts, safety and what to do ahead go
both into the cycle's teacher guide and onto a "Lab directions" section of the
lesson site (`{id:'labs', ..., extension:true, ref:true}`, reached at `#labs`).
Its first page is the what-to-do-ahead table; then one page per station; then the
sources. Each station page in the lesson links to its directions page
(`#labs-pN`), and the stations overview page links to `#labs`. This is a stated
exception to §4.3: the two copies must say the same thing, so change both
together.

### 4.18 Grades go out as a CSV; each site page is a Schoology assignment (2026-11-23)
Her words: "scores go into CSV spreadsheet" and "the old assignment pages have to
be unpublished. then students get this link as an assignment so the column is
created in schoology for grading it." And: "there is no IC list."
Do: the site's completion scores leave only as the CSV on the teacher view's
Schoology tab; Dot folds it into the Grading Checklist's Schoology list. IC fills
from the Schoology sync, so there is no IC list and the site never posts to a
gradebook. Each cycle's lesson page is posted in Schoology as ONE assignment
(not one per day; the page splits itself into days), whose link is the site's student address from the Schoology
deployment, never a `googleusercontent.com` preview address, so Schoology makes
the grade column. The old assignment pages it replaces are unpublished. Posting
and unpublishing in Schoology still need her yes for that lesson. Canonical
record: the Grading and Roster Page, November 23 entry.
Update (2026-12-03): the teacher view's Schoology tab counts days not yet taught and
can't see Schoology, so grades now go in by [Lesson Host grades into
Schoology](../scheduled-school-work/lesson-host-to-schoology.md), built from the
same answers the teacher view shows. The tab stays for looking.

### 4.19 Three revision grades, and feedback without an approval step (2026-11-23)
Her words: "They could type it into their answers for extra credit, and then they
could also turn in a written one ... let's offer revisions ... as a separate
completion score or an extra credit completion score." "That's a summative
revision, and there's extra credit revisions, which are the secondary revision
and writing feedbacks." And: "I don't want to have to approve feedback. Remove
that step. I will review it myself."
Do: keep three grades separate. (1) Notes completion out of 10. (2) Extra-credit
revisions: revisions typed into answers on the site score as their own
extra-credit completion column in the CSV. (3) The summative revision: one more
thoughtful revision goes into the student's folder as a PDF, for her to print,
hand out and scan back; that grade is entered separately (10 summative points).
This updates 4.15: the site now takes typed revisions, for extra credit only; the
printed revision stays the summative one. AI feedback is written straight onto
the student's page with no teacher approval step; she reviews it afterward.

Update (2026-12-03): Katherine set how the two extra credit revision grades
post. Her words: "lets grade per day for lesson host", "then paper extra credits
as discussed" and "revisions would be a day later". Do: typed revisions score
per lesson day, in an extra credit column beside each day column titled
`Cycle NN · <title> (Day N) · Typed revisions`, staged on the sweep a day after
that day's first-answer scores, in their own batch, never changing the
first-answer score. A returned Revision Paper scores as extra credit by the
completion rule in the lesson's own `<lesson> · Revision Paper` column. Points
are read from each Schoology assignment; 10 when the column is created unless
she sets otherwise. The route, owners and proof are in the
[Grading Manager](../grading-manager/SKILL.md); the evidence and defaults are in
[Katherine's decision](../grading-manager/biology-revision-path.md#katherines-decision-december-3-2026).

Update (2026-12-10): for Biology this per-day rule is replaced. Her words:
"but now whatever revisions they do for all wuestions are a completion score for _S then the only papers that need to be printed is the conceptual growth and writing growth ones". Do: every typed revision a student makes on the site, for all
questions, counts toward one completion score per student and cycle in that
cycle's existing `_S` revision assignment (Cycle 09 only; from Cycle 10 the
revision part column of `Cycle NN · <title>`, see
[one assignment per lesson](../scheduled-school-work/one-assignment-per-lesson.md#where-the-parts-are-kept)). The only printed Biology papers are
the end-of-cycle conceptual growth and writing growth papers, scored as extra
credit (she approved, 2026-12-10). See
[Katherine's December 10 decision](../grading-manager/biology-revision-path.md#katherines-decision-december-10-2026).

### 4.20 Visual explanations between activities (2026-11-30)
Katherine's classroom feedback: "there is too much doing and not enough explanation"
and "in between should be more like normal slides image and text." She asked for
"colors against white like the slides" and said she taught the Bubble Lab first
to introduce membranes.

Do:
- Review **every day**, not just the opener. Start from what the teacher actually
  taught and check the Agenda for the next meeting. Keep the through-line from
  the phenomenon to the closing explanation.
- Teach before assigning another task. Give the teacher a picture to show and
  talk through without a response box or a paragraph competing for attention.
  Before each new activity, give students **two background screens**. Use
  the first to show the relevant example or phenomenon and the second to
  explain the one idea they need for the activity. Each should be a short,
  teacher-led visual explanation, not another student task. Exception:
  when adjacent screens are steps of the same activity and should follow
  one another, teach before the first step and do not interrupt that sequence.
  A phenomenon-building opener, such as an exploratory simulation, demo or
  lab designed to give students their first shared evidence, is itself the
  context. Start with it; do not add two preliminary screens just to satisfy
  the count. Later tasks that use its evidence still need two relevant
  teaching screens unless they directly continue the same activity.
  One clear idea and one clear visual on white at a time. A pair of cases can be one
  visual if it lets students see what stays the same and what changes. Keep
  suggested teaching moves and why they might help in a separate teacher
  guide, not in the lesson slides or student HTML. For Cycle 09, use the
  existing HTML-aligned guide: plain-language critical aspect, why it matters,
  and one example that varies just that aspect. Label teaching moves optional.
- Keep the Variation Theory storyline visible: return to the same phenomenon,
  isolate the difference you need students to notice, talk it through, then
  give students one clear next move. Keep the short, distinct titles of the
  existing VT moves visible so Katherine knows when to slow down for class
  discussion, including while students write. Keep a short Variation Theory
  label such as "Pattern break" only when it names the move students are
  making. Cut generic prefixes such as "Your answer" and "Activity"; use a
  short descriptive title, or no visible title if the task is self-explanatory.
  Don't add default page narration or unrelated model-answer disclosures.
  If several activities follow,
  find the missing teaching moment before adding anything. Extra pictures
  are welcome when they clarify a distinct idea; do not pile them on one screen.
- At first view, a student task shows only what a ninth grader needs to start.
  For Cycle 09, phrase directions at about a seventh-grade reading level:
  use familiar words, an action verb, and one clear move at a time.
  Delete repeated explanations, labels and directions. Move reference details
  to their source or an optional reveal. Keep essential directions, safety,
  accessibility, and existing saved responses. A pause isn't another question.
- If a lab or activity is already the source, use its illustrations where they
  explain the next move. Put simulations where students need them, with a
  clickable picture and a working fallback link. Use optional practice after
  the relevant experience and say when nothing needs to be turned in.
- Move or relabel classroom material without changing stable answer codes,
  completion rules, student saves, or feedback behavior. Treat a draft or
  preview as not live.
- Add a signed-in teacher source note on the cycle home page. Link and credit
  the source actually used; include useful alternative sources. Keep this
  note for links and credits, not teaching moves. Use Biology Corner
  selectively after Katherine has seen Cycle 09;
  do not add a worksheet just because one is available.

**Update, 2026-12-01 evening (Katherine, on Cycle 10).** These rules are for
every hosted lesson. Where they differ from the text above, they win, including
"two background screens", its exceptions, "on white" and "use Biology Corner
selectively". Her words: "on page 1, cycle 10, day 1, you should just put the
main points, bullet list, and I can just talk off of that"; "every time you give
students a job to do on a page, you have background information and colorful
pictures... And that has to be something that's true for all the hosted
lessons"; "This is not colorful, it's boring"; the three tiers "should have that
broken into 3 sections with 3 different colors. And that should be in the HTML
update notes."

- **Day 1, page 1: main points.** A short bullet list of the cycle's main
  points, in color, that the teacher can talk from. No response box.
- **Background before every job.** Any page that gives students a job (a
  question, sort, table, photo or model) comes after background information and
  colorful pictures on the ideas that job uses. Aim for two to three background
  screens before each activity. If a job uses an idea not taught yet, teach it
  first.
- **Colorful, not white.** Bright pictures on pastel cards with colored borders;
  background text in a colored box. Keep dark text on its own light background so
  it reads in dark mode.
- **Tiers in three colors.** Getting started, Working on it and Mastery show as
  three separate sections in three colors. This is a display change only; saves
  and codes stay the same.
- **Biology Corner.** biologycorner.com is a go-to source for background and
  pictures ("Biology Corner has plenty for you to pick up"). Write in your own
  words. Credit Biology Corner on the resources page.
- **Real pictures, not drawn ones (2026-12-02).** Her words: "don't use drawn
  pictures because they usually suck. Use biology corner images." Use Biology
  Corner's own images first. Where it has none that fits, use a real photo or
  published diagram from Wikimedia Commons (she picked "Real photos" for Cycle 10).
  Credit every picture under it: the author or site, a link to its page, and the
  license. Don't show a result students are about to discover (for example, use
  empty axes before a model that draws the curve).
- **Ideas go on the pages, with Accept or Reject (2026-12-03).** This replaces
  "ideas first" from 2026-12-02. Her words: "Instead of ideas coming to me first,
  could you put the ideas you have on the lesson host with an accept or reject
  option?" Build each idea (card, concept map, drawing, reorder, new page) into a
  private preview of the day's pages, with Accept and Reject on each change. She
  picked the private preview over the live Teacher View (2026-12-03): students
  never see it, and nothing goes live until she has picked and a release is
  approved. Don't send the ideas to her in chat first. Build only the accepted
  ones into the release.
- **The pattern for concept maps (2026-12-02).** Her
  Cycle 09 Day 1 map is the pattern she chose: five big cards in a row (the last a
  dashed "?" for the open question), a small sketch box under each card, a few
  side words to drop onto the cards, and a "(draw)" box at the bottom. A simple
  concept map, not drag-everything.
- **Keep each day's pages separate (2026-12-03).** Page numbers she gives belong
  to the day she names. Her words, on Cycle 09: "please make sure that you are
  working all in day 2 on the pages that I told you. I shouldn't have told you
  anything about day 1." Change nothing in another day, and report back by that
  day's page range.
- **Don't break a day being taught tomorrow.** Change a page in a way that could
  break it only after that day is taught. Saved codes and question text stay the
  same unless she says so.
- **These rules go in each release's HTML update notes** (the README of the
  release folder), so the release session sees them when it releases.

### 4.21 Deck pictures always go into the page (2026-11-28)
Her words, when asked whether to put missing deck pictures back into the lesson
pages: "yes put pictures in always".
Do: every teaching picture on a shown deck slide is on the lesson page built from
that deck. When a picture is missing, put it in without asking, on a test copy
first; releasing the page is still a live change and waits for her yes. A
screenshot of a model the page links to, a picture of a sheet the page asks
itself, and a blank panel are not teaching pictures. §4.4 still applies to every
picture that goes in.
Before calling a picture missing, compare by picture content against every
picture in the page file, not by whether the slide's section has an `IMG` block.
Pages also carry pictures inside a section's text, on sort tiles
(`tile_assets`), in sections labelled with another slide, and cropped
differently from the deck. The 2026-11-24 check missed all four and listed 24
pictures as missing when none were.

### 4.22 Code Lesson Host answers by critical aspect (2026-12-02)
Her words: "It would be interesting to code by critical aspect ... a list of
critical aspects would be informative. How could this update the lesson host and
feedbacking skills so that this coding is put in starting with day 2 of 09."
Do:
- **One tag file per lesson** in `kvond/lesson-host`, `critical-aspects/<unit>.json`:
  the lesson's critical aspects (names exactly from the deck's "Critical aspect"
  labels, as in student-feedback, plus any she names: Cycle 09 has CA3 Osmosis,
  her words "osmosis is clearly a third aspect") and one tag per response code: `aspect`,
  `focus`, `code`. Key tags by response code, never page number. A code's name is
  not its tag. Run `node critical-aspects/check.cjs` after every change. Cycle 09
  (from Day 2) and Cycle 10 are done; tag each later lesson before it is taught.
- **Tags never touch the page.** No visible change, no new saved code, question
  text unchanged. The served question list is rebuilt from the page at each
  release, so tags are not kept there.
- **The AI feedback service codes as it gives feedback** (§4.19): each tagged
  answer with `code: true`, newest version, from the lesson's `coding_starts` day.
  Codes: `discerned`, `partly`, `not yet`. Rate the relationship the aspect names,
  not vocabulary or length. A blank answer gets no code, never `not yet`. Codes
  are for her; the student sees the feedback and the scores below,
  never the code.
- **Where codes go:** the private Biology answers spreadsheet in the Red Clay
  Drive, tabs `Critical aspects` and `Critical aspect codes`. Exact columns:
  `critical-aspects/sheet-columns.json`. Append only. `Teacher code`, when she
  fills it, wins. Student words never go to GitHub.
- **Same scale as paper:** not yet = Beginning, partly = Developing, discerned =
  Proficient or Extending (student-feedback levels).
- **Students see scores, not codes** (her choice, 2026-12-02). The lesson home
  page shows a "Biology Concepts" card under "My progress across the lesson", for
  **this lesson** and **across lessons**: one cumulative critical-aspects score
  (discerned 1, partly ½, not yet 0, averaged over the newest version of each
  coded answer; `Teacher code` wins), with the student's mastery list of critical
  aspects under it, and one writing score (claim 1, + evidence 2, + reasoning 3,
  averaged over the newest version of each written answer). She gets a class view
  per concept. No answer text or evidence quotes on the student's card. Cycles 09,
  10 and 11 count from the start (her words, 2026-12-02: "include cycle 10 and
  09"); each later lesson counts once its steps below are done, and its writing
  score once step 4 has been released. Built in `kvond/lesson-host`
  `release/student-scores` (PR 5, being reworked as of 2026-12-02); run its
  `build.py` last on each page.

**Each later lesson, before it is taught.** Cycles 09 and 10 already have all of
it (tags, descriptions, writing level on the page). Cycle 11 was done 2026-12-02
in `kvond/lesson-host` PR 6; her answer on its two aspects was "yes for now", so
they may change. Do these as one pull request in `kvond/lesson-host`;
never merge your own, and nothing goes live until it is released on her
yes (`skills/lesson-site-release/`). Model for each step, per her rule (Katherine, 2026-12-22: "Claude thinks
Sonnet 5.6 can handle almost all of it with opus researved for complext
failures or architectural changes"; it replaces her 2026-12-02 order of Fable,
Opus, Sonnet, Haiku). Move a step to Opus only when it still fails after one
retry:

1. **Pick the aspects (Sonnet 5.6).** Start from the page's own day labels (`"ca":`
   in the lesson page, one per day) and the deck's "Critical aspect" labels;
   names must match the deck exactly. Two per lesson unless she names more. If
   the page and deck disagree, or a label is not an idea students must discern,
   ask her before tagging; otherwise propose the names in your report and write
   `(proposed <date>; Katherine to confirm)` in the README table.
2. **Write what each looks like (Sonnet 5.6).** For each aspect: `idea` (the
   relationship in one sentence) and `discerned`, `partly`, `not_yet` (what an
   answer at that level says, in plain words). Rate the relationship, not
   vocabulary or length.
3. **Tag every question (Sonnet 5.6).** One entry per response code on the served
   question list (`lesson-site-backups/<date>/serving-*/questions/<unit>.json`):
   `aspect`, `focus`, `code`. `code` is false for tables, links, word roots,
   recall, word cards, planning notes, Relates to me and bridges to the next
   cycle. Add `day_order` (the page's own day names) and `writing_evidence` (the
   lesson's own evidence words as one pattern, such as `checkpoint|tally|tumou?r`;
   no `/`, backtick, `$` or line break).
4. **Turn on the writing level (Sonnet 5.6 to build and check).** At the next
   release, after `tools/lesson-host/add-question-details.cjs`, run
   `tools/lesson-host/add-writing-level.cjs BUNDLE_ZIP OUT_DIR --units <unit>`,
   then `--check` on the new zip. It changes only the `writingLevel` stub and
   `saveMeta`, never question text or codes, and refuses to write if anything
   else would change. Only answers saved after the import get a level. Never
   release a bundle that changes a page taught tomorrow.
5. **Check (Sonnet 5.6).** Add the unit to `LISTS` in `critical-aspects/check.cjs`,
   run `node critical-aspects/check.cjs`, and re-read every `code: true` tag
   against its question.
6. **Copy rows (Haiku).** When the coding service runs, copy the lesson's aspect
   rows into the `Critical aspects` tab and append codes to `Critical aspect
   codes`, exact columns from `sheet-columns.json`. Copying only; no judging.

### 4.23 A demo on page 1; one phenomenon, whiteboarded, before the doing (2026-12-02)
From her Cycle 09 Day 1 reflection. Her words: "I did a demo of the membrane on the
bubble lab, just as it's written on day 1, and they really like those demos. So
that's something to think about for slide 1 in these lessons ... Slide 1 could be
a demo of some sort."

On the why, her words: "So the why, an interesting phenomenon ... there's something
implicitly interesting about building something with the drawing." Her correction
the same day: it is one phenomenon that she whiteboards before the doing, not a
phenomenon page before every doing page.

- **Page 1:** suggest a demo she could run, like the Bubble Lab membrane demo. It goes with the Day 1 main points in §4.20, not in place of them.
- **The why:** one interesting phenomenon, whiteboarded, before the doing.

### 4.24 Every question has an answer box, and typing stays until Save (2026-12-18)
From Cycle 10, in class. Her words: "the question showed up but now she has no text
box", then "yes make sure all the days have answer boxes", then "Day 2 deleted answers
on p 21", "Keep typing saved" and "add it to the skill".

- **A box for every question:** any page whose text asks students a question gets a
  `Q(...)` box under it, practice if it isn't scored, and the day's start page lists it.
  A question in a `T(...)` block alone is a fail.
- **Typing stays until Save:** moving to another page redraws the site, so the answer
  box code keeps what a student typed but hasn't saved (`window.__lhTyped`) and puts it
  back when they return. Saved answers are never changed by this. Cycle 10 has it from
  Dec 18 (lesson-host `release/c10-keep-typing`); every new cycle's page carries it.

### 4.25 A model that runs inside the Lesson Host needs no link (2026-12-18)

Her words: "p 11 works right out of lesson host no link needed" (Biology Cycle 10 Day 2 page 11, Enzyme Rate Model). A page whose model runs inside the Lesson Host needs no outside link; preflight, checks and briefs never flag it as a missing or broken link. Check it by running the model on the page.

## 5. Checks before staging

Run all of them on every day, including the Challenge Studio.

1. **Grouping (§4.2):** write one line per page: day, page, title, the CA it
   serves. Any page whose CA differs from the pages on both sides of it fails.
2. **Redundancy (§4.3):** list every link, image name, `DRAW` task, `KEY` term and
   question stem with its pages. Any item on two pages fails unless it is a
   stated retrieval.
3. **Picture and task (§4.4, §4.13):** open every `DRAW` background and every
   `IMG` picture, reading pages included, beside its prompt. Every named
   substance and panel is present and drawn; no instruction text, pointer
   arrows, link lines or empty answer boxes in the image; no slide-number
   references ("slides 7 and 12"). Each drawing page asks for one or two things.
4. **Terms (§4.5):** every term in titles, directions and feedback appears
   earlier in the lesson.
5. **Order:** word-part page before word-roots page; Day 1 revisit page on Day 2
   and later; `STOP` at each discussion; a Review and revision page before each
   day's Resources page (§4.15).
6. **Concept Bank (§4.10):** list each term's first appearance; each has a
   `BANKLINK` on that page and a box in `BANK_TERMS`.
7. **Codes:** no duplicate question codes; no `NOTES:` code removed or renamed
   without Katherine's yes.
8. **Next cycle (§4.14):** the closing what-if of the previous cycle is in this
   cycle's first pages, with the concept map.
9. **Model and labs (§4.16, §4.17):** the SageModeler build follows the lab, its
   extension follows the closing habitat page, and no page gives a link's
   direction; every station page links its Lab directions page, and those pages
   match the teacher guide.
10. **Mechanics:** every inline script parses (`new Function` over each
    `<script>`); the page opens in prototype mode; the `?day=` link lands on the
    right day.
11. **Throughline:** compare the deck and HTML across days. Where there is a real
    conceptual gap, the bridge says what the previous activity explains and
    which critical aspect is still needed. Closing fusion returns to the
    original observable case and driving question with specific evidence from
    at least two activities. Confirm the activities, responses, codes and
    grades were not changed to add this thread.

12. **Visual pass (§4.20):** on a phone and desktop, walk every day. Verify
    that each new task has two prior teaching screens unless it is itself a
    context-building opener or continues the same activity. Verify
    that contiguous steps of one activity stay together, first-view
    text is essential to the next move, and a student can tell what changes
    and what stays constant in each contrast. Confirm the short VT titles
    are visible, Cycle 09 directions are in plain language, and optional
    teaching moves and their reasons stay in the separate guide. Lab directions match when it is
    actually taught, and all links land where promised. Read answer codes and
    completion conditions back against the source, and verify the source note
    stays in teacher view.

13. **Deck pictures (§4.21):** take every picture of at least 4% of a shown
    slide out of the main and Challenge Studio decks, with the deck's crop, and
    find each one among all the pictures in the page file by content
    (`scripts/lesson_page_picture_check.py`). Look at any without a close match
    beside the page's nearest pictures before calling it missing.

14. **Question details (2026-12-01):** every bundle that will be staged or
    imported, including a one-lesson or incremental bundle that reuses
    pictures from an earlier version, goes through
    `tools/lesson-host/add-question-details.cjs` (in `kvond/lesson-host`) first. The tool makes each
    lesson page send its question details (Day, Page, Kind, Question) when a
    student saves, and adds `questions/<lesson>.json` from the page itself, so
    the private Biology answers sheet never gets blank Day, Page, Kind or
    Question cells. Then run it with `--check` on the zip that will be staged.
    A bundle the check refuses is not staged or imported. Every other entry in
    the zip stays byte for byte as it was. Background: on Dec 1 2026, 41 Cycle
    09 rows had blank cells because every Cycle 09 import that day left the
    question list out.
15. **Answer boxes (§4.24):** list every page whose text asks a question; each has
    a `Q(...)` box and shows on its day's start page. Type in a box, go to another
    page and back: the typing is still there.

Report what each check found and what changed, in a short list. Changes to
Katherine's own wording are suggestions in brackets, not edits.

## 6. Staging and release

- Work only in a test copy (a private preview page and a staged bundle folder).
  The live page and the data sheet are not touched while building.
- Show Katherine the test copy and the page order by title.
- Release needs her yes each time, in order: (1) paste Code.gs and give the
  existing deployment that Schoology uses a new version, when code changed
  (never a new deployment, which makes a new address); (2) import the new
  bundle that passed check 14 of §5. Both run in Claude in Chrome in her UD
  Chrome on Windows, signed in to her Red Clay account, started by her message,
  following `skills/lesson-site-release/` for the release itself and for the
  daily check (School Claude retired, Katherine, 2026-12-03).
- No sharing changes, no Schoology publishing, no writes to student-facing
  locations without her yes. Exception: AI feedback under §4.19 goes straight
  to the student's page; she reviews it afterward. Possible shared/copied-language
  flags stay teacher-only until she reviews them ([student feedback](../student-feedback/SKILL.md)).

## 7. Known fixes in the host (2026-11-19 to 20)

- Lock fix in Code.gs: release the script lock in a `finally`, so a failed save
  cannot block later saves.
- Day links: `index_()` adds one link per manifest day; the page reads the `day`
  parameter with `google.script.url.getLocation`, because the page's frame cannot
  see the top-level hash.
