<!-- Part of vt-skill. Moved verbatim from SKILL.md on 2026-11-23; section numbers unchanged. -->

> **History note, 2026-11-23 (Katherine).** The `.pptx`-only rule and the "find the live deck by its
> `.pptx` twin" rule below are history. Work in the native Google Slides file (vt-skill SKILL.md §2).
> Still current from this section: fetch scripts only from the repository, compare the deck before and
> after every pass, and match the design tokens. Scripts that take a `.pptx` run on an export of the
> native deck; never re-upload the export.

## 0. Prerequisites

- Work in the native Google Slides file (vt-skill SKILL.md §2). Export it as a `.pptx`
  only when a script needs one, and never re-upload the export.
- **Find the live deck by its `.pptx` twin** (rule added 2026-08-18). Drive holds
  65 live Google Slides files with `VT` in the name across about twenty cycles —
  two to four near-duplicates per cycle, some with identical names in different
  folders. The name alone does not tell you which one ships. The test that does:
  **the live deck is the Slides file that has a `.pptx` of the same name in the
  same folder.** `Cycle 05 — Photosynthesis (VT deck)` beside
  `Cycle 05 — Photosynthesis.pptx` is live; the other file of that same name,
  in a folder with no `.pptx`, is not. That test yields 24 decks in 19 folders,
  and it is also where you get the bytes to work on. Do not touch the other 41.
  - Match the *name*, not just the folder, or a folder holding two decks pairs
    wrongly.
  - **A second `.pptx` in a cycle folder is usually an EXTEND deck, not an
    orphan** (corrected 2026-08-18). §2 of the Teacher Manual says every cycle
    ships a **CORE** deck and that cycles **07, 12, 15 and 16** add an **EXTEND**
    deck for a faster class. So `Cycle 12 — The Process of Meiosis (VT deck,
    rebuilt).pptx` is Cycle 12's EXTEND deck and is a build target like any other.
    It currently has no Slides counterpart in the live folder, so it needs one
    made. Never write off a second deck as a duplicate without checking the
    CORE/EXTEND list.
  - Two cycles have no `.pptx` anywhere: **Cycle 01 (Lab Safety)**, which also has
    several competing variants and needs Katherine's eye before anything is built,
    and **`Cycle 13 — Genetics Continued _ Punnett (VT deck)`**. Export those two
    from Slides so every cycle ends with a `.pptx` source of truth.
- **Build a new deck from the reference build. Do not restyle the old deck.**
  See section 14. The old deck is a content source only.
- Get the scripts from the repository at run time. [Updated 2026-12-03: the deck scripts
  are in `kvond/school-skills` `scripts/` (`deck_lint.py`, `deck_link_check.py`,
  `drive_tidy_guard.py`, `live_deck_check.py`); that is the only copy. The rest of this
  bullet is history.] `kvond/answerable-skills`, folder
  `scripts/`, read on every machine through the `~/.claude/skills` symlink. That is the
  only copy. Do not fetch a script from Drive: the two Drive folders named
  `scripts (Do NOT Delete)` hold stale copies (their `deck_lint.py` is the 7 KB
  pre-2026-08-29 version; the repository holds the 57 KB two-tier rewrite), and a run
  that picked one up on 2026-09-03 reported one hard failure where the current linter
  reports ten. Do not write a script again from memory. (Decided 2026-08-29; the
  Drive IDs that this file carried before that date are stale and are being removed.)
- Check the deck before and after every pass. Compare the slide count, the slide
  order, the slide size, and the text of each shape. You must be able to name the
  reason for each difference.
- Match the design tokens in section 13. Do not invent a color, a size, or a
  position. Every deck must look like the reference build.
