<!-- Part of vt-skill. Started 2026-11-23 on Katherine's instruction. -->

# What's new: deck rules by date

Use this with vt-skill SKILL.md §3. An older deck that already has a last-checked line is checked
against recurring row 31 on every review, rows after that checkpoint, its Open rows, and earlier checks whose evidence is
invalidated by established later edits. The checkpoint must match the exact native deck ID
and a verified baseline; see [receipt rules](check-receipts.md). A deck without that evidence
needs the applicable current baseline as well as every row. File modified time is not evidence.

Each row is a pointer, not the rule: read the linked section before changing anything. Section
numbers (§16–§21) are files in this folder; "Page" means the VT Decks Page (repository snapshot:
[`reference/pages/2026-11-21/vt-decks.md`](https://github.com/kvond/ai-operations/blob/main/reference/pages/2026-11-21/vt-decks.md) in the public `kvond/ai-operations` (checked 2026-12-10),
section named in italics). Known dates are the ones Katherine gave each rule; §17.1–17.10 carry
"October 16–20" because §17 records them as her specifications of those days.

Row numbers are the append-only checkpoint order, not chronological dates. A later-indexed
older requirement still needs checking after an earlier checkpoint. The source date describes
when the rule was given; an indexing date never claims that older decks passed it.

Rules for teacher guides, worksheets, lab sheets and Schoology are not deck rows. They live in
`teacher-guide`, `simplify-teaching-materials` and `schoology-interface`.

| Row | Added | Courses | Check on the saved deck | Read before changing anything | Where it runs |
|---|---|---|---|---|---|
| 1 | 2026-10-15 | All; where original integration applies | Original lesson content and pictures are retained in the native teacher master under §16.1's course-specific spine; Anatomy remains original-first. Biology is included when an original deck remains. | §16.1 | Report a restore gap only; School ChatGPT owns `/restore-vt-slides` |
| 2 | 2026-10-15 | All | Eligible information slides have native Gemini enhancement. Never answer, response or Concept Bank slides, slides 1–2, or a slide with a protected marker. | §16.2; Page: *Google Slides Gemini enhancement*; [`completion.md`](completion.md) §2–3 | Claude in Chrome in her UD Chrome on Windows, signed in to her Red Clay account, on her message (School Claude until 2026-12-03) |
| 3 | 2026-10-15 | All | Each scored response object carries its required code exactly once; NOTES/DRAFT pair by question ID; the slide-one inventory matches; student writing boxes use the deck's writing-box fill and border. | §16.3; §7; §13; [`completion.md`](completion.md) §2–3 | any |
| 4 | 2026-10-16 to 20 | All | A word-part slide near the start, movable practice, own-words definitions, then the mind map. All unscored. | §17.1–17.2; Page: *Retain morphemes and purposeful practice* | any |
| 5 | 2026-10-16 to 20 | All | Every "Relates to me" page. | §17.3 | any |
| 6 | 2026-10-16 to 20 | All | Every link opens; sharing is domain viewer. | §17.4–17.5 | any |
| 7 | 2026-10-16 to 20 (pictures 2026-10-20) | All | Visual reasoning; a picture for every contrast; a response mode for every response; every run of two or more writing slides reviewed; before/during/after-discernment titles. | §17.7 | any |
| 8 | 2026-10-16 to 20 | All | Provisional DAY 1 / DAY 2 / DAY 3 divisions pass the 90-minute activity-aware review. | §17.8 | any |
| 9 | 2026-10-16 to 20 | All | Clear student-facing wording on every slide type. | §17.10 | any |
| 10 | 2026-10-25 | All, by course | Audit first: a slide-by-slide defect list before edits; each course keeps its own sequence; paper revisions can be processed. | §17.11 | any |
| 11 | 2026-11-03 | All | What-ifs mostly live in teacher dialogue. A conflict case only where two taught aspects pull toward different answers; record its absence in the teacher guide rather than adding a token slide. Older lessons are in scope. | §17.7 *What-if dialogue and real conflict cases*; §17.13; §17.14 | any |
| 12 | 2026-11-06 | Biology | Meaningful what-ifs connect the organism to ecology and, where already taught, evolution; at least two per unit. | Page: *Biology* (November 6 Biology connections); overview *Connections across Biology* | any |
| 13 | 2026-11-08 | A&P | Realistic 90-minute daily decks with no concept-map slides; labs, identification and practice woven into the information. | Page: *Anatomy and Physiology* | any |
| 14 | 2026-11-09 | All | A plan-only slide is titled "Agenda" plus its topic; movable arrows where students trace or compare; the guided-notes preview appears at its consolidation points. | Page: *Common learning design* (Added November 9); *Teacher materials and pacing* (Added November 9) | any |
| 15 | 2026-11-09 | A&P, Forensics | No concept-map slides: concept maps are Biology only. | Page: *Common learning design* (November 9 course scope) | any |
| 16 | 2026-11-09 | All | The "Waiting? Finished?" challenge route is linked from each day's index. | Page: overview *A separate challenge route* (Updated November 9); *Part 2 Add Challenge Slides* | any |
| 17 | 2026-11-12 | Biology | Daily opening: day title 1, question index 2, bellringer fiddle sim 3, word roots 4, concept map 5, phenomenon and Why 6, separate what-if 7. Replaces the November 9 order. | §19; Page: *Daily decks and independent challenge work* | any |
| 18 | 2026-11-12 | All | Closing: a guided return to the functioning whole, then a what-if, before Relates to me. | §18; Page: *Closing dynamic fusion* | any |
| 19 | 2026-11-18 | Biology | Slide 6 has one picture, a phenomenon and an explicit Why; the map shows what it cannot explain yet; the lesson returns to the Why near the end. | §20; Page overview *Slide 6* (Updated November 18) | any |
| 20 | 2026-11-23 | All | Consolidated routing and reliable checkpoints: bind the existing guide/notes line to the exact native deck ID, saved revision and private per-row evidence. Organizational only; do not rewrite a deck to satisfy this row. | [Receipt rules](check-receipts.md); SKILL.md §3 | any |
| 21 | 2026-10-30; indexed 2026-11-23 | All; C08 details stay C08-scoped | Apply the approved information-slide clarity/layout standard while preserving essential terminology, useful visuals, existing owner edits and games/reveals. Review topic transitions; retain the actual case-led organelle route for C08 rather than copying it across courses. | Page: *Common learning design*, *Biology*, and *Ready is evidence, not announcement* (October 30 rollout) | any |
| 22 | 2026-11-07; indexed 2026-11-23 | All; only native Enhance work | After native Enhance, compare exact source links, image captions/context, object-to-code bindings and inventory with the pre-enhancement source. Restore only verified dropped properties; a static restyle does not prove native Enhance ran. | Page: *Google Slides Gemini enhancement* (November 7 C09 repair) | assigned native Enhance owner |
| 23 | 2026-11-11; indexed 2026-11-23 | All; when native text/group edits apply | Compose parent transforms before an absolute grouped-child edit; preserve native source bounds, implicit terminal newline, code styling and writing properties. Check autofit before text mutation. Verify the actual saved native result. | Page: *Markers, assessment and access* (November 11 clarification) | any |
| 24 | Original date not recorded; indexed 2026-11-23 | All | Verify actual writing regions, readable top-left typing, established bindings and current extraction behavior, including unscored/non-answer negative probes. Preserve source task/reveal behavior and inherited DRAFT fields until their exact authorized paper migration and feedback mapping are established. No new grading policy. | Page: *Markers, assessment and access* and *Ready is evidence, not announcement* | any; downstream owner for unsupported extraction |
| 25 | 2026-11-29 | Forensics: Blood Evidence Part 1 | Use the assigned ordinary response mode; do not apply the paired-revision default. | [§3 response mode](03-response-slides.md#follow-the-lessons-response-mode); §16.3 | any |
| 26 | 2026-11-29 | All, when adding a lab or activity | Use the lab or activity source for useful images and place them with the steps or evidence they explain. | [§17.7](17-lesson-renewal.md#177-visual-reasoning-response-mode-and-titles) | any |
| 27 | 2026-12-02 | All | Every original slide of the teacher's deck is still present, in its original order, with its own text and pictures; VT slides and critical-aspect labels are added around it. Nothing original was deleted, merged or replaced. | SKILL.md §2 step 6 (Katherine, 2026-12-02) | any |
| 28 | 2026-12-03 | All | Before each Build a Rule, two or three generalisation cases keep the critical aspect the same and change only surface details, on the Build a Rule slide or one picture slide right before it. The rule sentence, its marker and its binding are unchanged. | [Authoring §2a](authoring.md#2a-two-additions-to-each-aspects-block-2026-12-03); §2.1; §7 | any |
| 29 | 2026-12-03 | All | After each Pattern Break, an unscored "Always, sometimes or never?" check: two or three statements about the aspect, a choice and one example or counterexample each, answers in the teacher guide; no writing box, code or slide-type marker. | [Authoring §2a](authoring.md#2a-two-additions-to-each-aspects-block-2026-12-03); §2.1; §7 | any |
| 30 | 2026-12-04 | All | A generated picture is allowed only where Biology Corner and Commons had none; it carries no text labels, and its record names Gemini, the date and who checked it for scientific accuracy. Replaces §6's ban on generated images. | [§6](06-images.md) | any |
| 31 | 2026-12-15 | All | Every preflight, including catch-up at the same revision. Inspect visuals, test simulations against student directions and trace conceptual sequencing. Record all three results with slide evidence and fixes. | [§21](21-instructional-quality.md) | any |
| 32 | 2026-12-16 | A&P, Forensics | The lesson's lab and revision pages are slides inside its one student deck, each with an answer box students type in; no separate lab or revision file for students to turn in (Katherine: "Put them in the deck"). | [One assignment per lesson, turn-ins](../../scheduled-school-work/one-assignment-per-lesson.md#turn-ins) | any |
| 33 | 2027-01-01 | All | Dialogue-first design: map continuity, show the contrast before revealing its explanation, oral discussion before independent writing, space for class thinking, and prepare the next opening review from real anonymous responses when available. Apply the full §21 review during new builds and every preflight. Preserve original slides and bindings. | [§21 dialogue before explanation and writing](21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01) | any; use existing authorized teaching-note evidence |
| 34 | 2027-01-01 | All | Before each central reasoning question, verify that students have enough visible evidence, representations and established prerequisites to infer an explanation without being given the target answer. A dedicated class-discussion slide contains only the question and substantial uninterrupted blank space; facilitation directions are teacher-only. Keep student response boxes and bindings unchanged. | [§21 dialogue before explanation and writing](21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01) | any |
| 35 | 2027-01-01 | All | Student views contain only the essential evidence, labels and question or actual task directions; no redundant narration, coaching or repeated framing. Refer to a class demonstration as a demo, not a newly invented or assigned lab. Keep existing authorized labs, safety directions, original slides and response bindings intact. | [§21 dialogue before explanation and writing](21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01) | any |
| 36 | 2027-01-01 | All | Preflight reads actual teaching order: every recurrence has new evidence, a new inference, meaningful review/transfer or a required response. Flag redundant prompting, activities and explanations; strip optional teacher notes/hints from student views into the private guide. Preserve necessary information, existing mandatory VT types, originals, safety instructions and bindings. | [§21 dialogue before explanation and writing](21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01) | any |
| 37 | 2027-01-01 | All | Use genuine, student-friendly phenomena and relevance; Relates to me is placed where sufficient knowledge makes it meaningful, often earlier to motivate inquiry. No duplicate scored response or unauthorized reorder. **Replaces row 18's placement relative to Relates to me only;** preserve closing fusion and what-if. | [§21 dialogue before explanation and writing](21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01); [§17.3](17-lesson-renewal.md#173-relates-to-me-every-personal-connection-page); [§18](18-dynamic-fusion.md) | any |
| 38 | 2027-01-01 | All | A quiet pause to look at the evidence comes before each central discussion, with no talk or writing required. For each critical aspect, record where the lesson makes it noticeable through contrast, and where students show what they noticed before the reveal. | [§21 dialogue before explanation and writing](21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01) | any |

## Adding a row

Add new rows at the bottom with the next number, known source date and concise acceptance
check. If the original date is unknown, say so and give the indexing date rather than inventing
a date. A substantive correction gets a new row even when its source date is older than the
last row. Never renumber, reorder or re-date an existing row, because
every deck's last-checked line points at a row number. A row that changes an earlier rule says
"replaces row N" in its check column.
