<!-- Part of vt-skill. Moved verbatim from SKILL.md on 2026-11-23; section numbers unchanged. -->

## 11. Checks before delivery

Include the [§21 instructional quality review](21-instructional-quality.md) on the saved lesson. Report visuals, simulations and conceptual sequencing separately. A link opening alone leaves operation and task fit unverified.

1. Make a text dump with `markitdown`. Check the content, the order, and that no
   placeholder text is left.
2. Compare the text against the source deck. Name the reason for each difference.
3. Count the marker strings. See section 7. Each count must equal the number of
   slides of that type.
4. Read the `markers present:` line from `deck_lint.py`, and read its `notes`
   block even when the last line says `clean`. See §3c.
5. Render the slides you changed. Look at each one. Find text that overflows, shapes
   that touch, images over a writing box, and text that a border cuts.
6. Compare the slide count to the page count of the render. The two must be equal.
7. Run `validate.py out.pptx --original src.pptx`.
8. Run `python3 scripts/deck_link_check.py out.pptx`.
   Also complete the learning-design, pacing and release checks in §17.6–17.9;
   marker and link scripts cannot establish those outcomes.
9. Run [`scripts/deck_lint.py`](../../../scripts/deck_lint.py) from a `kvond/school-skills`
   clone. It is the last gate: zero HARD
   findings or the deck does not ship; read the ADVISORY block and the `markers present:`
   line either way (§3c). `deck_link_check.py` is beside it at
   [`scripts/deck_link_check.py`](../../../scripts/deck_link_check.py)
   and needs network access; `deck_lint.py` does not. Never write the linter again.
   (Both moved from `kvond/optimized-system` to this repository on 2026-12-03; run
   these copies, not the old ones.)
   (Rewritten 2026-09-03. The Drive IDs formerly listed here — `1-TenYZr2…`,
   `1eh8cG3J…`, `1PR5_74Xi…` — do resolve from the answerableteaching Drive, which is
   why a stale copy was run that morning; they are not to be used. The old note about
   an ignorable `#EFDF85` warning described the pre-2026-08-29 linter, which reported
   it as a warning; the current linter reports it as ADVISORY A-TIER-COLOR and accepts
   `111111` or `EFDF85`.)

**Checks added 2026-08-29.**

- **The teacher note slide is present** and carries all seven declarations, §2.0a.
  Six is a fail. The two that go missing most often are which simultaneity the
  cycle works on and the visibility rung.
- **The visibility-ladder slide is present**, sits immediately after the teacher
  note, and still carries `do not project` (§2.0b). Then confirm the two numbers
  that the slide must not move: the diagnostic count, and every slide-type marker
  count from check 3. Both must read exactly what they read before the slide went
  in. A marker count that rose by one means a move name was written plainly
  somewhere on the slide.
- **Every "slide N" reference in the deck still points where it says.** Inserting
  anything in the front block moves the rest of the deck down by one. Grep the
  slide text AND the speaker notes for `[Ss]lide \d+` and check each hit against
  the render.
- **The What if is individual and written.** Not group work, whatever the
  coordination structure above it did, and its question names what changes and
  what is held.
- **The Concept Bank asks for a relation**, not only for definitions. §3b.
- **Every conditional slide type present has a stated reason** in the teacher
  note's slide-type map, and every one left out has a reason too.
- **Every Critical Aspect question carries a difference in its own text** — a
  comparison, a choice between named alternatives, or a stated change condition.
  A question that names the aspect and waits for the Contrast Set on the next
  slide is structurally the polar bear question and the room will go quiet before
  the contrast arrives. This is mechanically checkable.
- **Every VT comparison has useful case pictures.** Inspect each slide asking
  students to discern differences or contrasts; add missing pictures and verify
  the visible comparison in the saved render. Follow §6 and §17.7 for sources,
  neutral labels and preserved response space. Text and image counts alone do not
  establish this check.

[Only the teacher note slide's presence is a hard failure. The other four are
advisory: they are reported and they do not stop a deck shipping. Most decks will
not carry a coordination structure the first time this runs, and that is not yet a
defect. A linter that fails every deck gets ignored inside a week.]

**Concept Bank checks (added 2026-08-18).** Confirm that the slide is present,
that it sits immediately before the Day 3 divider, that every definition cell is
empty, that the term count is fourteen or fewer per slide and that there are at
most two slides, that the terms run in order of
first appearance, and that both source links match the ones on the Bellringer.
Render the slide. A full grid is the densest slide in the deck, so text overflow
appears there first. Then confirm that the diagnostic count from
`extract_and_grade.py` equals the count from `deck_lint.py`, and that neither
counts the Concept Bank. A disagreement of one means the section 7.1 exclusion is
in one file and not the other. A Concept Bank counted by both means a tier label
survived the clone.

You must render the slides and look at them. A slide can pass every text check and
still ship with a fault. The What if slide of Cycle 02 shipped with the last line
cut by a box border. The text checks did not find it.
