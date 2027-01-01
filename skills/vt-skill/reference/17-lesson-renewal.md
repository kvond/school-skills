<!-- Part of vt-skill. Split from SKILL.md on 2026-10-19; updated with the October 17 learning-design requirements. -->

## 17. Lesson renewal standard (added 2026-10-16)

Katherine's specifications of October 16–20 for every lesson deck in Biology, Forensics and
A&P. They apply to **all teacher-owned lesson masters, including previously taught/older lessons**, as well as current and new lessons. Katherine's later November 3 direction explicitly reinstates the retrospective full-deck update sweep. §17.14 overrides the earlier stop in §17.13. Historical student work and original instructional substance remain protected. A deck is
not ready until §17.6 passes. When Katherine adds a specification, record it in the private central Skills
section's VT Decks Page with its date, source and acceptance check, then mirror
that text/version here. Read the Working Agreements (Project Manager skill, public repo
`kvond/ai-operations` (checked 2026-12-10)), Schedule and assigned skill Page first. Slack is
discussion/provenance, not the current skill home.
vt-skill (job B, C or G, `renewal.md`) reads this matching backup; GitHub is not a separate hidden
rule source. This October 27, 16:46 policy supersedes earlier Slack-first wording.
See §17.12 for retained historical consolidation and provenance.

**Later decision, November 3, 2026, supersedes the earlier same-day restriction:** The retrospective slide-renewal sweep is restored for Biology, Forensics and A&P. Update older lesson masters too using §17.7 and §17.14's preservation, workflow and verification gates. The authoritative private VT Decks Skills Page revision 11 must be synchronized
and verified separately; a GitHub commit is a versioned backup, not proof that
Page has been updated.

Never write to a deck Katherine is editing herself. The Photosynthesis reference deck
(`PRIVATE-ID`) is hers: read it, never write it.

### 17.1 Morphemes: a word-part slide at the start of each lesson

- **One new morpheme per lesson**, building across the course; earlier ones may recur.
  The breakdown goes near the start of the lesson, so it supports what follows.
- **The activity:** a vertical stack of individually movable, pale word-part cards,
  with a second column of distinct meaning targets. Leave enough room to drag a card
  without covering a neighbour. Below that, separate pale construction boxes for each
  word part, with plus signs between them; each word being built gets its own group.
  Never use a cramped line of underscores.
- **Directions, word for word, on two lines:**
  `Move each word-part card beside its meaning.`
  `Then combine the parts to build the two words asked for from this lesson.`
- **Questions** are short, concrete and connected to the lesson, at the students'
  level, for example "Make a word that names a process." and "Make a word that
  explains where that process takes place." Avoid abstract framing (process versus
  pigment) before students have the words.
- **Science must be right.** Verify word parts against a dictionary or science
  reference, and keep the sources outside the deck. Example correction: chloro- +
  -phyll builds chlorophyll (the green, light-absorbing substance); "where the
  process takes place" needs -plast and builds chloroplast.
- **Speaker notes hold the key and nothing else:** just the answers, e.g.
  `photosynthesis; chloroplast` plus the matching pairs. No "Answer key:" label, no
  sources, no directions.
- **Unscored.** No marker codes, counts, participation requirement or homework for
  morpheme activities.

### 17.2 Definitions: own words, then a mind map

- `Define these in your own words` comes **after** the morpheme activity, never
  before it. Keep a later practice or reveal slide where it already sits; do not move
  every vocabulary slide to the front. Reveal answers only after students attempt.
- **Mind map after the definition slide:** give the lesson's word list as movable
  word boxes, with room on the slide for students to arrange them and draw connecting
  lines. Unscored, like 17.1.

### 17.3 "Relates to me": every personal-connection page

Placement is flexible: use the personal connection after enough relevant information, often early enough to motivate inquiry. It does not have to close the lesson (Katherine, 2027-01-01; [§21](21-instructional-quality.md#dialogue-before-explanation-and-writing-2027-01-01)). Do not duplicate an assigned response or reorder protected originals without authority.

Every "Relates to me" / personal-connection page in every lesson, all of them per
deck, not a sample:

- A `PERSONAL CONNECTION` label and a clear `Relates to me` title.
- The relevant critical aspects or knowledge already made available at this point, in distinct pale cards with teal top borders and numbered badges, side by side or stacked, keeping type readable. Do not reveal a target explanation students have yet to discern.
- A separate pale green prompt panel: `Pick ONE. In your own words, how does it
  connect to you — your body, your food, your home, someone you know, or something you
  have wondered about?`
- A large, editable, pale response panel with a contrasting `YOUR RESPONSE` header
  strip and generous margins.
- Footer: `There is no right answer here. Write what is true for you.` No answer key.
- **Scored as Notes.** One response-bound `[[NOTES:CYCLE:ID]]` using the deck's
  existing stable ID. If the response has `[[OPTIONAL:CYCLE:ID]]`, convert it (e.g.
  `OPTIONAL:C05:OPT-RELATES` → `NOTES:C05:OPT-RELATES`), move it in the slide-one
  inventory from OPTIONAL to NOTES, and reconcile the counts. Never two codes for one
  response (§16.3).

### 17.4 Links: every link works before the deck is ready

Open every link on every slide and in the speaker notes: lesson material, videos,
interactives, `/copy` and form links. Fix or replace each broken one. A link that
cannot be fixed is listed for Katherine with its slide number. Run
`scripts/deck_link_check.py` as well, but it does not replace opening the links.

### 17.5 Sharing: AI duPont High School, viewer

Every lesson deck is shared with the AI duPont High School domain as **viewer**.
Check it, and set it if needed, without removing any existing access. Never make a
deck public, and never give edit access to the domain.

### 17.6 Renewal checks: a deck is ready when all of these pass

1. Introductory morpheme breakdown near the start; movable practice before own-words
   definitions, followed by the mind map (17.1, 17.2). Preserve a verified later
   practice/reveal placement; do not move all vocabulary work to the beginning.
2. Word parts, questions and keys are scientifically right; keys hold answers only.
3. Cards and boxes are editable and movable, at native size, with nothing clipped or
   colliding (render and look, §11 check 5).
4. Every "Relates to me" page matches 17.3; NOTES codes, inventory and counts
   reconcile; `deck_lint.py` is clean (§11 check 9).
5. Every link opens (17.4), and sharing is domain viewer (17.5).
6. Original content, media, unrelated codes, student work and grades are unchanged.
   Slide-number references still point where they say (§11).
7. A saved readback of the changed slides. Report exactly what was checked, never a
   whole-deck pass from a partial look.
8. Visual reasoning, comparison-picture coverage, response mode, consecutive-writing
   review and before/during/after-discernment titles pass 17.7 on every relevant
   slide. Verify the actual pictures in the saved render, not just their count.
9. Provisional day divisions pass the 90-minute activity-aware review in 17.8.
10. Report reviewed-deck readiness separately from classroom release. A lesson is
    not complete until the authorized VT-note resource and Schoology link checks in 17.9 are verified; legacy Agenda links also require checks where still used; a deferred release stays explicitly open.
11. Every slide type has the clear, course-appropriate student-facing wording
    review in 17.10. Record exact coverage and inspect saved renders of changed
    slides; a few improved core questions do not establish a whole-deck pass.

### 17.7 Visual reasoning, response mode and titles

These rules apply to initial lesson construction and the authorized full retrospective renovation of historical teacher-owned lesson masters in all three courses, not distributed student copies. The [initial-build additions](https://slack.example/private-thread)
and [renewal additions](https://slack.example/private-thread)
record Katherine's October 17 requirements.

- **Pictures for differences and contrasts (October 20):** in initial deck setup
  and renewal, inspect every VT slide that asks students to compare or discern a
  difference. If pictures illustrating that contrast are absent, add them. Retain
  useful existing pictures; decoration and icons do not count as comparison
  evidence. Put the cases side by side with comparable size, crop and placement
  so the intended feature is visible without introducing unrelated differences.
  Keep labels neutral until students attempt the question and preserve editable
  response space. Use the sourcing, attribution and visual checks in
  [§6](06-images.md). This is required even when the comparison is on a question
  slide. [Katherine's request](https://slack.example/private-thread).
- **Use the lab or activity as the image source (2026-11-29).** Whenever a lab
  or activity is added to lesson slides, open its actual source first and clip or
  reuse its approved photos, diagrams or screenshots. Put each useful image next
  to the exact step, setup or evidence it explains. Keep it legible, preserve
  attribution, and omit answer keys, completed results students are meant to find,
  and images that conflict with the verified setup. If the source has no usable
  image, report that gap rather than using decorative or mismatched stock photos.
- **Show the thinking.** Represent relationships visually, place comparison cases
  side by side, show change with sequence/arrows/before-and-after states, and make
  mechanisms visible. Reserve most text for questions, assertions, labels and
  response directions. Ask whether a student could recover the central
  relationship if most of the prose disappeared; if not, improve the representation
  before final QA. In Anatomy, each picture must have an intellectual job: locating,
  comparing, labeling, tracing or connecting structure to function when appropriate.
- **Choose the response mode on every student-response slide:** writing,
  annotation/manipulation of the representation, or a short combination. Prefer
  annotation/manipulation for noticing, locating, comparing, change/invariance,
  sequencing, connecting, tracing flow, selecting evidence, pattern/pattern-break,
  structure/function and mechanism. Use writing for explanation, justification,
  generalization, rule-building, synthesis and transfer when marks alone cannot
  express the thinking. An existing textbox is not a reason to retain that mode.
- **Review every run of two or more writing slides.** Deliberately retain writing
  when it best expresses the thinking; otherwise improve the sequence, for example
  mark/notice → connect/trace → write the rule/explanation. Do not change modes
  merely for variety.
- **Directions name the action and target.** Examples: circle the part that
  changes; box what stays the same; trace the flow of matter; connect structure to
  function; number the steps; mark where the pattern breaks; underline evidence
  and connect it to the claim. Prefer acting on the scientific representation
  itself over a detached response box. Avoid vague “annotate this” directions and
  directions that give away the answer.
- **Before discernment:** title the question, phenomenon or contrast without
  revealing the answer or conceptual assertion.
- **During discernment:** provide visual evidence and a meaningful student
  response. Do not reveal a conclusion merely to make every title a claim.
- **After discernment:** use an Alley-style sentence assertion naming the full
  conceptual takeaway, supported by the visual evidence. Explanation, synthesis and
  return slides use this form. On an annotated explanation slide, the title is the
  claim and annotations supply its evidence/reasoning. The final return crystallizes
  what the variation made visible rather than merely repeating an answer.

#### What-if dialogue and real conflict cases (Katherine clarification, 2026-11-03)

- **Conditional what-if:** Once students show they can coordinate the lesson's
  critical aspects, a teacher may change one condition while explicitly holding
  the relevant others stable, and ask what changes, why, and what remains true.
  This is primarily a responsive *spoken dialogue move*, not a new required
  student-response slide in every deck. Put it on a slide only when the actual
  concept, student work, or evidence sequence calls for one. A technical `WHATIF`
  response marker is not evidence of a pedagogically sound conditional question.
- **Genuine conflict case:** Within *one* situation, two critical aspects that
  the lesson has already taught point toward *different conclusions*. Students
  must recognize and coordinate both rather than dismiss one, and make an
  evidence-based resolution. A surprising example, disagreement about prior
  belief, or two competing guesses alone does not make a genuine conflict case.
  Katherine's Lezier snake story is the comparison reference; do not invent
  substitute story details.
- **Selective placement, not quota:** Conflict cases must arise from the actual
  subject matter and may properly be absent. The historical design explicitly
  included cycles without one. If a conflict case does belong, preserve enough
  instructional setup that both aspects are taught before the conflict, and
  request an individual written response when demonstrating coordination is
  important. Otherwise a timely oral what-if may do the work. Note the design
  decision (included or deliberately absent) in the VT Questions Teaching Notes.
  Never append a what-if or conflict slide merely because a keyword scan
  returned nothing. Keep the whole → aspect → contrast → pattern break →
  return logic and the separate purposes of prediction versus reconciliation.

Preserve existing response bindings, marker identities, student work and grading
policy. A visual response is not proof that the current text-reading pipeline can
assess it. Record any parser/response-evidence gap for review rather than dropping
an existing scored response, inventing codes or claiming ingestion from layout.
Morpheme, definition and mind-map practice remains unscored; personal-connection
Notes treatment remains governed by 17.3.

### 17.8 Provisional DAY 1 / DAY 2 / DAY 3 divisions

Place teacher-adjustable day dividers at coherent conceptual boundaries, not equal
slide counts. Each proposed day must plausibly fill a **90-minute class**, including
its linked labs, investigations, guided notes, manipulatives, videos, discussion and
other companion work.

Before placing a divider, inventory that stretch of slides and attached activities.
Review the load qualitatively: direct instruction, annotation/manipulation,
discussion, transitions/setup, substantial activity time, cleanup and synthesis.
Avoid a thin day of a few slides beside an overloaded day. Keep a question with its
response/reveal, a manipulation with the synthesis it supports, and mechanism
sequences intact. Introduce an activity before students do it and preserve time for
the activity and its immediate sense-making. Dividers are pacing recommendations
for Katherine to adjust; they do not authorize date or assignment-setting changes.

### 17.9 Finalization and classroom links

For NEW and ACTIVE lessons, use this order within authorized release scope:
current native deck + VT teacher-note readback → rendered/link/sharing checks →
verified lesson/resource links in the **VT Questions Teaching Notes** → matching
Schoology lesson/material links. `Agenda 26-27 CLEAN` is a *legacy administrative
carrier*, not the instructional source of truth. Existing Agenda, Forms, grading,
Schoology and automation callers must be inventoried and repointed before that
spreadsheet can be retired; until then preserve their links and assignments.
Do not turn a document title or week-number match into presumed link equivalence. Follow §16.4–16.5 for exact lesson/source identity, existing-link conflicts,
preserving originals and saved readback. Distinct lessons retain distinct sources
and Forms even when they share a week or folder.

Verify final destinations from the school account. Do not change dates, pacing,
grades or assignment settings during the link pass. Respect Katherine's current
Schoology handoff (the morning Chrome run, `schoology-interface` §6); prepare the exact reviewed targets and report
the remaining owner action rather than starting a competing writer. Pilot acceptance
and bulk-dispatch gates remain in `renewal.md` (formerly `renew-lesson-slides`) and
[issue #33](https://github.com/kvond/optimized-system/issues/33). A reviewed
draft, passing linter or completed plan is not a released lesson: keep any unverified
VT-notes/Schoology transition open, retain any still-used legacy Agenda callers, and archive no source before verified relinking.

### 17.10 Clear student-facing wording on every slide

Apply this during new-deck origination, finishing and the expressly authorized retrospective upgrade of older Biology, Forensics and A&P teacher-owned lesson masters. Katherine's [wording request](https://slack.example/private-thread)
and [all-slides, all-decks clarification](https://slack.example/private-thread)
cover every slide type, not just the 5 core questions. Her Body Tissues example
shows the desired outcome: necessary conditions in short sentences, followed by
one clear ask at a time.

- Inspect titles, explanations, case/data labels, directions, questions and
  response prompts. Use language suited to the course, topic and students; retain
  scientific terms students are learning and clarify an unfamiliar term when the
  task needs it. Leave wording that is already clear alone.
- State the situation and necessary conditions before the question. Name the cases
  and what changes or stays the same explicitly. Break stacked clauses and several
  embedded asks into short sentences or a short numbered sequence, preserving their
  order and relationships. Directions name the action and target.
- Preserve the scientific point and reasoning demand: prediction, comparison,
  explanation, justification, rule-building and transfer remain the same tasks.
  Keep variable/invariant conditions and the limits of a model or inference.
  Do not replace an explanation with a recall question, add grading criteria, or
  give students the conclusion they are meant to discern. A clearer question must
  remain neutral before discernment (17.7).
- For example, instead of “Which should allow faster diffusion? Explain which one
  condition changes,” state the actual comparison: “The barriers differ only in
  thickness. A is 1 unit thick. B is 2 units thick. [Keep the source's other stated
  conditions.] Which lets gas through faster? Then name the one difference.” The
  bracketed instruction is for the author, never text to paste into a deck. Do not
  copy example facts or proposed answers into an unrelated lesson.
- For an existing deck, read the current source before editing; Katherine may have
  already simplified it. Make object-precise changes only where needed. Preserve
  answer keys, teacher notes, media, response space, stable marker strings and
  response bindings. Keep source-original and student work intact. Record the
  slide/object ID, before/after wording and reason for each change; use a fresh
  revision guard, saved readback and changed-slide render QA.

For the authorized comprehensive batch including older decks, keep one writer per exact deck and independently review one concrete wording pilot per course before expansion. This narrow wording review
does not replace the full renewal pilot/Claude review or classroom-release gates.
Track decks and slides audited, edited, unchanged, deferred and unavailable
separately. Protected teacher-edited decks remain deferred; uncertain lesson/source
identity remains unresolved rather than being inferred from a title or week.

### 17.11 Audit-first, course-specific renewal and paper revisions (2026-10-25)

Source: Katherine's direct October 25 lesson-renewal instructions, consolidated
in her 14:11 UTC request for a systematic checklist and usable teaching outputs,
with the same-day follow-on scope, alignment and access clarifications below.
This dated clarification supplements §§17.1–17.10; it supersedes conflicting
digital-revision defaults only for explicitly authorized paper-revision lessons,
beginning with Biology C08. It does not retroactively change distributed copies,
C02–C07 assessments, student work, grades or delivery history.

**Audit before editing.** Read the actual source deck, companion resources and
teacher notes in order. First produce a slide/object-specific defect list covering
logic and transitions, scientific accuracy, completeness, text density, visual
evidence and editable response space. Audit NGSS alignment, needed vocabulary and
the expected reasoning demand before editing; preserve the intended demand rather
than substituting recall or inventing standards coverage. Distinguish a verified defect from an
unresolved teaching decision. Fix authorized defects rather than pasting audit
language, repair instructions or internal status into the teaching body. Keep the
existing one-writer claim and revision guards; this rule grants no new access,
publishing or grading authority.

**Course-specific sequence, not one template for all courses.**

- **Biology:** plan the opening lab/investigation for approximately 30 minutes
  within a 90-minute lesson, including realistic setup and cleanup. For C08 use
  case → organelle evidence → student noticing → huddle; the teacher records or
  consolidates ideas only after students offer them. For other Biology lessons,
  use the relevant biological evidence rather than forcing an organelle case.
  Keep the whole 90-minute plan explicit, including discussion, transitions and
  synthesis; the lab is not an additional 30 minutes outside that total.
- **Forensics:** write for grades 11–12. Build a 90-minute case sequence with an
  initial position/vote, evidence-based debate, further evidence and a revisit of
  the original position. Preserve uncertainty and alternative interpretations.
  Do not impose Biology's lab-first or organelle format.
  Carry prior knowledge into new cases, including evidence limitations, chain
  of custody and expert claims. Use visible evidence and purposeful comparison
  before explanation without imposing fixed dialogue roles; retain the existing
  lesson substance, morpheme work and usable teacher setup/safety/print guidance.
  [Captured course instructions](https://slack.example/private-thread).
  The later [staged crime-scene decision](https://slack.example/private-thread)
  supersedes that post's immediate fingerprinting plan, not the standing course
  rules. Fingerprinting stays preserved for later without an invented date;
  packet/assignment completion needs separate evidence.
- **Anatomy:** the original-source deck remains the backbone in its original
  order (§16.1). Map every original slide, image, diagram, video, table and linked
  activity to its retained location. VT questions and active review add to that
  source, never replace it with a shortened reconstruction. Counts alone do not
  establish coverage; inspect each original element.

**Rolling scope and observation material.** Prepare the coming two lessons first, then systematically update older lessons throughout all three courses, using verified lesson identities rather than filename guesses. Queue respiration
for its future place in that sequence; this clarification is not an instruction
to redo it immediately. Observation cases and images support classroom talk and
noticing. They are not automatically new student assignments or a generic
optional activity; preserve their actual instructional purpose and create no
submission or grading requirement without authorization.

**Support material serves the next question (clarified 2026-10-25, 22:52 UTC).**

Katherine's exact principles (2026-10-25, 23:46 UTC):

> You’re controlling when students encounter information so they have something concrete to think with when you ask the question.
> Don't proliferate activities that don't serve a purpose

Katherine's instruction to make this rule canonical refines the existing
pre-review requirement, not the course-specific sequences above. In Biology,
place the relevant clinic/case/organelle reference near its corresponding
reasoning question rather than collecting references into large standalone
blocks. Reference and noticing slides support looking and discussion; they are
not automatically extra activities, submitted answers or graded assignments.
The observed sequence is rough-ER reference → smooth-ER reference → prerequisite
review → reasoning question. Use that relationship, not those organelles, when
the next question concerns different content.

Immediately before every instructional question, place active, editable review
that rehearses precisely the prerequisites needed for that question. Students
notice, sort, label, compare, move or trace as appropriate; a passive summary,
a generic activity or review elsewhere in the deck is insufficient. Do not
manufacture extra assignments or reveal the reasoning answer. Retain existing
unscored practice and scored-response distinctions, with no new participation
marks. Acceptance: in the ordered native outline and saved render, identify each
question's relevant nearby support and immediately preceding prerequisite
review, and verify that reference/noticing slides gained no submission demand.
Inspect every actual answer slide for its existing response-bound embedded code
and reconcile the inventory under §16.3 and the paper-only override below;
do not add assessment codes to reference/review slides merely because they exist.

**Resources and teacher delivery.** Use readable 18-point icon/resource-link
labels and verify the actual target, including resources enhanced with Google's
tools. Enhancement is not evidence of accuracy, accessibility or useful placement.
The existing per-lesson teacher pack must explain purpose, background, teacher and
student actions, transitions, grouping plans and directly usable print links.
Put delivery guidance in the appropriate speaker notes and teacher pack, not
student-facing repair prose. Preserve §17.1's answer-only morpheme notes. Review
the pack against the final deck order; it must be usable to teach, not just an
audit or a list of links.

**Paper-only revision override and C08 processing gate.**

- For the authorized Biology lesson, remove digital second-answer boxes,
  revision-prompt speaker notes and paper-revision reminders from the deck.
  Preserve the original first-answer NOTES and BANK fields. Keep the revision
  questions/identities in the teacher pack and give each lesson its own separate
  Schoology paper-revision assignment; never borrow another lesson's assignment.
- For new C08, remove only the authorized DRAFT bindings
  `CA1-MASTERY`, `CA2-MASTERY`, `WHATIF`. Reconcile the one readable
  first-slide inventory shape to the actual retained codes, with
  `DRAFT=0 DRAFT_IDS=-`; do not leave an inventory only in speaker notes.
  The currently reviewed C08 counts are NOTES=17, OPTIONAL=1, BANK_TERMS=7;
  verify those counts and exact IDs against the saved source, not this prose alone.
- Preflight the actual downstream behavior before release: digital revision is
  not applicable (`None`), never a zero or three missing responses. Use the exact
  digital NOTES-only mapping and separate paper-revision mapping/evidence;
  verify that absence handling cannot generate a digital revision zero.
  A paper teaching-readiness role does not establish assessment compatibility.
- Verify a supported feedback path for the intended first-answer/paper evidence.
  The existing DRAFT-dependent feedback route is not automatically compatible.
  Do not fabricate DRAFT evidence, restore removed boxes to satisfy a parser,
  bypass a hold or claim end-to-end readiness from marker counts alone. Route an
  integration gap to the student-feedback owner; keep release status explicit.

**Access clarification (2026-10-25).** §17.5's default remains: preserve existing
access unless explicitly authorized otherwise. An explicit user grant to restrict
the exact lesson materials to district-only access permits removal of public
`ANYONE` access while preserving the owner and named collaborators; verify the
intended district viewer permission and read back the result. Do not infer that
grant from this checklist or remove other permissions. Purchased materials must
not be made public; use their authorized access and licensing conditions.

**Final evidence and usable outcome.** Re-read the final ordered native outline,
render the saved changed slides and inspect the whole instructional sequence.
Check scientific content, original-element coverage, density, visuals, editability,
speaker notes, teacher-pack usability, all links, intended-account access and
that the student-feedback route can read the answers (the Teaching Hub is not
checked; Katherine, 2026-12-09). Apply §17.9's existing Agenda/Schoology release order
and permissions. Report each defect as fixed with exact saved/render/readback
evidence, still open with its repair owner, or awaiting a specific user decision.
Do not report a plan, linter pass, partial sample or draft link as a released,
processable lesson.


### 17.12 October 27 visible consolidation — matching backup

The following two records mirror the posted Slack text, preserving its historical/current distinction. They extend the existing skill rather than silently discarding earlier applicable requirements or scoped overrides. Status statements inside the copied posts describe their publication time, not proof of current implementation, pinning, synchronization or deck readiness. This repository change alone establishes no release or schedule.

#### Historical record

Posted source: https://slack.example/private-thread

Canvas A — Original recorded VT standard (historical, not current)
This is the earliest complete #vt-decks standards post found, dated October 15, 2026, 02:20 EDT. It is reproduced verbatim below, not represented as the original August skill. GitHub states that the skill was established August 6, but the exact August 6 version was not retrieved. Do not label a reconstructed summary “the original skill.”

Source: https://slack.example/private-thread

Standards — VT Decks
• Six-stage pipeline: plan → VT inserts → interactive explorations → companion activities → reference extraction → Lesson Index update.
• Biology is the reference line. A&P has locked differences: 16:9, content-dependent critical aspects, Concept Bank slides, unit exam slide in the second deck of each unit.
• Yellow answer boxes for Workflow A. Marker strings intact.
• `(VT)` suffix only after Google Slides conversion.
• Review: check each slide targets its stated critical aspect before layout QA.
• Gemini enhance pass skips answer slides; no gray on enhanced textboxes; answer textbox colours unchanged.
• When the marker layer conflicts with the deck, fix the deck, never the prompt.
• Skills live in kvond/answerable-skills; vt-bio-skill is current.
Open
• Skill drift: installed vt-deck-finishing is superseded; single-file vs per-course skill decision pending.
• deck_lint.py and extract_and_grade.py match "What if?" differently.
End of verbatim historical record. Subsequent requirements and current locations are below. Historical open items are not current status determinations.

#### Current visible specification

Posted source: https://slack.example/private-thread

Canvas B — VT Decks: current consolidated working specification
Draft consolidation as of October 27, 2026. Applies to both new-deck origination and renewal of existing decks. This is a readable operational specification, not a claim that lessons have passed it.

Visibility and change control
Historical: this October draft treated a Slack canvas as the working specification. Skills now live only on GitHub `main`, and Slack is not a source (Katherine, 2026-11-28). Record durable approved changes in the skill on GitHub with date and source. Keep the historical original separate and unchanged. Display last synchronized version and outstanding differences honestly; none has been synchronized by this draft.

Each operations canvas should show purpose, current instructions, scope and exclusions, source links, owner/executor, actual schedule plus timezone, last verified run/result, and unresolved blockers. Mark an unverified schedule “unverified” and a suggested schedule “proposed.”

Audit before edits
Read the exact live source deck, companion resources and notes in order. Identify lesson/source IDs from the current Agenda, not filename similarity. Produce a slide/object-specific defect list for scientific accuracy, critical aspects, conceptual sequence, original-element coverage, text density, visible evidence, editable response space, vocabulary and reasoning demand. Distinguish defects from unresolved teaching choices. Preserve the protected teacher-edited Photosynthesis deck; one writer per exact deck, revision guards and existing ownership/handoff gates.

Common learning design
• Retain the six-stage pipeline: plan, VT inserts, interactive explorations, companion activities, reference extraction, Lesson Index update.
• Critical aspects drive order and visible evidence. Show relationships visually, comparisons side by side, changes as sequence/before–after/arrows, mechanisms as visible mechanisms. Pictures must do intellectual work, not decorate.
• Before discernment, title the question/phenomenon/contrast without revealing the answer. During discernment show evidence and an appropriate student action. After discernment use a sentence assertion supported by that same evidence. The return slide crystallizes what students can now see.
• Use short explicit conditions and one clear ask at a time on EVERY slide type without lowering scientific demand. Add useful comparison pictures where absent; placeholders and image counts do not pass.
• Choose writing, annotation/manipulation, or a short combination for every response. Direct the action and target: circle the difference, trace the pathway, connect structure to function. Avoid vague “annotate.” Review every run of 2+ writing slides, changing only when the thinking is better represented another way.
• Preserve the five core questions where applicable: Critical Aspect question, Contrast Set, Build a Rule, Pattern Break, 3-Tier Question. Conditional slide types belong only where content supports them, not by quota. Course-specific structures below override indiscriminate Biology templating.
Retain morphemes and purposeful practice
One new morpheme per lesson, with prior ones recurring. Begin with the word-part breakdown; use movable cards and separate, generously spaced construction boxes. Directions:
“Move each word-part card beside its meaning.”
“Then combine the parts to build the two words asked for from this lesson.”
Follow with own-words definitions and a movable-word mind map. Retain useful later practice/reveal placement. Verify scientific word parts; morpheme answer notes contain only the actual answers. Morpheme, definition and mind-map work stays unscored: no codes, participation marks or invented assignments.

Biology
Plan an approximately 30-minute opening lab/investigation INSIDE the 90-minute class, including setup/cleanup. For C08, use concrete clinic/case → relevant organelle image/evidence → student noticing → huddle, with teacher consolidation after students' ideas. Use other appropriate biological evidence for other lessons.

Keep the relevant clinic/case/organelle reference close to its corresponding reasoning question. Immediately before each instructional question, place active editable review of precisely its prerequisites: notice, sort, label, compare, move or trace. Do not cluster all review at the top, substitute a passive summary, or reveal the reasoning answer. References/noticing support classroom talk; they are not automatically assignments or graded submissions. “Don't proliferate activities that don't serve a purpose.”

Anatomy and Physiology
The verified native original source and its existing format/order are the backbone. Retain every original slide, image, diagram, video, table and linked activity; map each element to its retained location. Add VT questions and active review into that original, never substitute a shortened reconstruction. Preserve meaningful reference routes and show how original material supports the reasoning. Pictures need an explicit intellectual job such as locate, label, compare, trace, or connect structure and function. Preserve applicable Concept Bank and unit-exam requirements; verify them against source/course rather than imposing obsolete Biology dimensions.
The October 26 GitHub precedence explicitly overrides old PPTX-only, filename-twin, shortened-rebuild and Cycle 02 4:3 defaults for original-first native Anatomy.

Forensics
Write at grades 11–12 level. Plan a meaningful 90-minute case/evidence sequence: initial controversial question or case and tentative position/vote, debate, further evidence, then revisit the position. Preserve uncertainty, alternative interpretations and strong existing lesson material. Carry prior knowledge forward, including evidence limits, chain of custody and expert claims. Use visible evidence and purposeful comparison before explanation. Do not impose Biology's lab-first/organelle structure or fixed dialogue roles. Retain morphemes and practical setup, supplies, safety, print links and question progression.

Current-week correction, not a standing sequence change: October 25 staged crime-scene work superseded that morning's fingerprinting plan. Preserve fingerprinting for later with no invented date. Do not repeat the superseded “fingerprinting this week” plan.

Teacher materials and pacing
Plan coherent 90-minute days including investigations, labs, guided notes, discussion, transitions, cleanup and synthesis, not equal slide-count chunks. Keep questions with responses/reveals and activities with preparation and sense-making. Day dividers are provisional, teacher-adjustable.
Provide a separate usable teacher pack per lesson: purpose, conceptual background/critical aspects, question progression, teacher/student actions, grouping, transitions, setup, supplies, safety, and direct print links. Reconcile the pack against final deck order. Keep teacher-only/print links distinct from student /copy and turn-in links. Resource labels are readable (18-point per current standard). Do not paste repair instructions into teaching slides.

Markers, assessment and access
Preserve actual response-bound identities, inventory, student work and grading policy. Verify every actual answer slide, not reference/review slides just because they exist. Personal-connection pages follow the established NOTES rule and stable IDs, without a fabricated reflection answer key. Visual evidence is not proof that the parser can process it.
Keep the authorized Biology C08 paper-only exception scoped: retain original first-answer NOTES/BANK, remove only authorized DRAFT bindings, verify DRAFT=0 and downstream digital revision “not applicable,” not zero. Separate lesson-specific paper-revision mapping and supported feedback path; never recreate DRAFT to satisfy a parser or bypass a hold.
Verify intended-account/domain-viewer access and preserve collaborators. No new permission changes, public sharing, grades, publishing authority or student-data sharing is granted by this canvas.

Ready is evidence, not announcement
Inspect ordered native outline and saved render; verify all original elements, science, response editability, image usefulness, notes, print pack and every link. Check code bindings/inventory, current linter, slide references and actual downstream processability. Report full coverage vs partial sampling.
Reviewed deck readiness is separate from classroom release. Within existing authorization and ownership: deck QA → saved/render/link/access checks → Agenda live/student-copy links → Schoology material links; verify from school account. Keep dates, settings, grades and pacing unchanged in a link pass. A draft, plan or passing linter is not a released lesson.



**Cadence, December 3, 2026 (replaces "one behind"):** deck updates run two lessons ahead and one from the beginning (Katherine: "updating decks as you are working 2 lessons ahead and one from the beginning"). Both run inside Two Week Lesson Preparation; see [`scheduled-school-work`](../../scheduled-school-work/SKILL.md#two-week-lesson-preparation) step 1 and its past-lesson revision.

Schedule (historical): the existing renewal scope is two lessons ahead and one behind. A separate two-week preparation horizon belongs in #lesson-preflight. The consolidated timed tasks are under review; do not claim a new Thursday run is active yet.

Current instructions for Anatomy and Forensics are consolidated here. Preserve the old course-channel history. GitHub synchronization is pending; this post does not claim that backup has been updated.

**Schedule status correction, October 27 at 16:22 UTC:** the copied post's earlier pending-Thursday statement is historical. A short Thursday two-week preparation trigger has now been saved/enabled, alongside weekday 06:30 and 07:30 triggers; the Friday prompt points to the same private schedule Page. See the [dated schedule backup](https://github.com/kvond/ai-operations/blob/main/ai-ops/worker-registry/roles-and-schedules.md#october-27-1622-utc--current-saved-triggers). This is configuration, not a completed lesson run, replacement packet producer or deck readiness. The separate midnight update reported that task unavailable; no replacement is claimed.

### 17.13 Source transition and reversible retirement (2026-11-03)

- **Instructional authority:** The current per-lesson **VT Questions Teaching Notes**
  document, cross-checked against the live native Google Slides deck and its
  verified identifiers, takes over the role previously assigned to per-lesson
  agendas. Keep one note document per actual lesson, with accurate source deck
  link, lesson/course identity, critical aspects, the teaching sequence and
  links to resources/print materials. Do not replace the verified school calendar
  or course rotation with a note document that does not contain dates.
- **Superseded by §17.14:** Earlier restrictions on retrospective lesson-master edits no longer apply. Older teacher masters are in scope. Existing student work, grades, marker identities and release receipts remain protected.
- **Retire by move, not deletion:** A current lesson deck is never a predecessor;
  a newer draft or a name without `LIVE` does not change that ([§4c item 7](04-organization.md),
  Katherine, 2026-11-30). Obsolete teacher-owned predecessor decks and per-lesson
  Agenda documents go to `~delete` only by the drive-tidy skill
  ([`skills/drive-tidy/SKILL.md`](../../drive-tidy/SKILL.md)); list each one for it once an
  exact current native/notes replacement is identified and all relevant live
  callers are checked. This includes PowerPoint `.pptx` counterparts of
  verified native Google Slides updates. Do not list student copies, original
  source material needed for fidelity or licenses, unique slides, unmerged
  sources, or anything whose replacement is not verified. The drive tidy's log records each move with the old and new IDs, former folder,
  destination, matched replacement and blockers.
  No permanent trash/delete operation is authorized by this decision.
- **Transition gate:** Do not move the master `Agenda 26-27 CLEAN` spreadsheet
  until the code prompt, scheduled school brief, Schoology/Forms, deck lookup
  and other automation references have functioning replacements and readback.
  It may remain as a temporary compatibility source without regaining
  instructional authority. Clearly report every unconverted dependency.
- **Version control:** Change the central Skills Page when accessible and mirror
  it to this GitHub backup; record the sync as unverified until confirmed.
  Do not claim a GitHub write, draft plan or file move completes classroom
  release or migration.

### 17.14 Reinstated retrospective renewal of older lessons (later 2026-11-03 decision)

This subsection **supersedes all same-day instructions to stop editing previously taught lessons** in §§16–17 and related skills. Katherine explicitly reversed that policy: update older lessons now, too. Improve each verified *teacher lesson master* rather than moving an old lesson just because of age.

1. **All three courses, all lessons.** Reconcile the 71 Agenda-linked IDs, alternate native sources and per-lesson VT Questions Teaching Notes; classify current native teacher master, predecessor/original, obsolete duplicate, student copy, or inaccessible. Teaching notes are the pedagogical source of truth, while the master Agenda remains a temporary administrative compatibility source.
2. **Audit every slide before updating.** Inspect native slide order, render, teacher notes, original source and student-response fields. Fix verified content, scientific, sequencing, visualization, clarity, response-mode, morpheme/definition/mind-map, transition and teacher-delivery gaps, with appropriate course-specific Variation Theory progression. Do not indiscriminately add activities.
3. **Sharpened pedagogy:** A conditional what-if generally belongs in responsive dialogue, changes one condition and holds relevant others; it is not necessarily an additional slide. A genuine conflict case involves *two already-taught critical aspects within one situation* pointing to different conclusions, demanding coordination; a lesson may legitimately have none. Preserve existing strong cases. Record inclusion or intentional absence in the teacher notes and require individual written coordination where the content warrants it.
4. **Preserve live and historical work.** Update the verified native Google Slides teaching master using revision guards, or first create a clearly named new master when existing student submissions, live assignments or past grade records could be affected. Protect original images, cases, source slides, maps, laboratories, tables, external links, student copies and response IDs. Katherine's specifically protected Photosynthesis reference remains read-only absent distinct authorization.
5. **Distinct retirement policy:** Superseded, redundant PPTX or old native duplicates with a verified current replacement and no remaining active callers may still be proposed for reversible `~delete` through the drive-tidy skill; previously taught but unique lesson masters must be updated, not archived by age. Do not touch student copies, unmerged/licensed sources or anything without a proven replacement. A current lesson deck is never moved ([§4c item 7](04-organization.md), Katherine, 2026-11-30).
6. **Batch and release:** One writer per exact deck; one pilot per course before scaling, then all older decks. Prioritize next teaching lessons followed by older curriculum. For each deck verify revision, slide/image preservation, rendering, interactive elements, marker inventory, links, source notes, teacher pack and downstream processability. Log slide/object IDs changed, before/after reasoning and remaining blockers. Do not change dates, grades, assignment settings or student files. Keep linked VT notes in sync. The private central Skills Page must be synchronized and separately verified; a GitHub commit alone is not sufficient.

