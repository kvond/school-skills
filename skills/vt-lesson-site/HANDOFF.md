# Hand-off: building the rest of Katherine's Biology lesson sites

You are picking up work on Katherine von Duyke's Biology lesson web pages. Read
this page, then `SKILL.md` and `next-cycles.md` in this folder, then the repo's
`ai-ops/NAMES.md` and `ai-ops/privacy-rules/`. Write only the canonical names in
NAMES.md.

Lesson Host files moved 2026-12-02: `lesson-site-backups/`, `tools/lesson-host/`, `release/` and `scripts/lesson_host_live_check.py` are in the private repo `kvond/lesson-host` (the live check script once lesson-host PR #1 merges). Paths below are relative to that repo.

## What the skill is

`vt-lesson-site` builds, checks and stages one Variation Theory (VT) cycle's
class lesson web page. Each cycle becomes one page with Day 1, Day 2, Day 3 and
an optional Challenge Studio, served by Katherine's Apps Script web app
"Lesson Host" (named "biology Lessons Class HTMLs" before 2026-11-23) in her Red Clay school account. Section 4 of
SKILL.md holds her standing rules, in her own words, dated 2026-11-20; section 5
is the check list to run before anything is shown to her. Cycle 09 is the model:
every lesson is built like it (rule 4.11).

## Where things stand (2026-11-20)

- **Cycle 09, Cell Membrane & Transport:** a revised test copy is finished and
  under her review (Claude artifact "Cycle 09 Preview", version 14). Its page source is
  `reference/c09.html` in this folder, with `reference/manifest.json`: use it as
  the reference build. The slide pictures it names are in the staged bundle's
  `slides/` folder in Katherine's Claude project, not in this repo. Nothing in
  it is live.
  Day 3 now builds a SageModeler model after the osmosis lab and extends it at
  the close (rule 4.16). A Lab directions section is linked from each lab page
  (rule 4.17).
- **Cycle 09 teacher guide:** the lab prep update is written
  (`lesson-host-review/teacher-guide/c09-lab-prep-update.md`) but not yet in the
  Google Doc; Katherine is choosing who pastes it in.
- **Cycle 08:** only Day 1 and its Challenge Studio are live (lesson `c08-d1`).
  Days 2 and on are not built. Rebuild Cycle 08 to the Cycle 09 rules.
- **SageModeler through the year (plan, 2026-11-21):** `sagemodeler-progression.md`
  in this folder holds the cycle-by-cycle SageModeler progression and the file
  setup for starter models. Route decided 2026-11-21, her words: "lets use the
  link for now. Then they should be able to screen capture their model to turn
  in." Starters go out by share link; students turn in a screen capture in the
  lesson page's photo box. `sagemodeler-challenges-by-lesson.md` holds each
  lesson's student steps, skill and data. Nothing is built yet; each build step
  waits for her yes. Read both before building any cycle's model page.
- **Cycle 10, Enzymes (2026-11-22):** test copy finished and staged in the
  go-live bundle (`lesson-host-review/golive/bundle/`, zip
  `next-release-c08-c09-c10.zip`); not live. Backup and build sources:
  `lesson-site-backups/2026-11-22/c10-enzymes/`. Build later cycles the same
  way: copy `build-src/`, rewrite `dataA.js`, `dataB.js` and `seed.js`, and
  adjust the replacements in `splice10.py`.
- **Cycle 11, The Cell Cycle to Cancer (2026-11-22):** test copy finished
  (51 screens, 4 class days, studio, labs) and staged in the go-live bundle with
  Cycle 10's fixes; zip `next-release-c08-to-c11.zip` replaces
  `next-release-c08-c09-c10.zip`. Not live. Backup and build sources:
  `lesson-site-backups/2026-11-22/c11-cell-cycle/`.
- **Import limit:** solved in the staged script `Code-next-release.gs`, which
  stores the file list in numbered properties. Cycle 11 cannot be imported
  until that script is pasted in, because the record with Cycle 11 is about
  9,570 characters.
- **Asexual and Sexual Reproduction (Jan 27 to 29):** skipped. It has no
  renewed deck and no scoring codes; the agenda uses the Cycle 11 deck that
  week. Katherine, 2026-11-23: "skip 12 c for now". That week stays on the
  Cycle 11 page; do not build it unless she asks again.
- **Cycle 16a, Stem Cells and Differentiation (2026-11-22):** test copy
  finished (40 screens, 3 class days, studio, labs), built from the Cycle 11
  page by `splice16a.py`, and staged; zip `next-release-c08-to-c16a.zip`
  replaces `next-release-c08-to-c11.zip`. Not live. Backup and build sources:
  `lesson-site-backups/2026-11-22/c16a-stem-cells/` (its README lists the
  choices to check).
- **Cycle 13, Mendelian Genetics (2026-11-22):** test copy finished (37
  screens, 3 class days, studio, labs), built from the LIVE deck (no renewal
  draft exists) by `splice13.py` from the Cycle 16a page, and staged; zip
  `next-release-c08-to-c13.zip` replaces `next-release-c08-to-c16a.zip`. Not
  live. Backup: `lesson-site-backups/2026-11-22/c13-mendelian-genetics/`.
- **Cycle 14, DNA Structure and Replication (2026-11-22):** test copy finished
  (38 screens, 3 class days, studio, labs), built from the LIVE deck (no
  renewal draft exists) by `splice14.py` from the Cycle 13 page, and staged;
  zip `next-release-c08-to-c14.zip` replaces `next-release-c08-to-c13.zip`.
  Not live. Backup: `lesson-site-backups/2026-11-22/c14-dna-replication/`.
- **Cycle 12, The Process of Meiosis (2026-11-22):** test copy finished
  (37 screens, 3 class days, studio, labs), built from the LIVE deck (no
  renewal draft exists) by `splice12.py` from the Cycle 14 page, and staged;
  zip `next-release-c08-to-c12.zip` replaces `next-release-c08-to-c14.zip`.
  Not live. Backup: `lesson-site-backups/2026-11-22/c12-meiosis/`.
- **Cycle 15a, Genes and Chromosomes (2026-11-22):** test copy finished
  (36 screens, 3 class days, studio, labs), built from the renewal draft by
  `splice15a.py` from the Cycle 12 page, and staged; zip
  `next-release-c08-to-c15a.zip` replaces `next-release-c08-to-c12.zip`.
  Not live. Backup: `lesson-site-backups/2026-11-22/c15a-genes-chromosomes/`.
- **Cycle 15b, Protein Synthesis (2026-11-22):** test copy finished (35
  screens, 3 class days, studio, labs), built from the renewal draft by
  `splice15b.py` from the Cycle 15a page, and staged; zip
  `next-release-c08-to-c15b.zip` replaces `next-release-c08-to-c15a.zip`.
  Not live. Backup: `lesson-site-backups/2026-11-22/c15b-protein-synthesis/`.
- **Cycle 17, Darwin and Evidence of Evolution (2026-11-22):** test copy
  finished (36 screens, 3 class days, studio, activity directions), built
  from the renewal draft by `splice17.py` from the Cycle 15b page, and
  staged; zip `next-release-c08-to-c17.zip` replaces
  `next-release-c08-to-c15b.zip`. Not live. No SageModeler on the class days
  (her plan rests this cycle); an optional static model sits in the studio.
  Backup: `lesson-site-backups/2026-11-22/c17-darwin-evidence/`.
- **Cycle 18, Natural Selection and Adaptation (2026-11-22):** test copy
  finished (37 screens, 3 class days, studio, labs), built from the renewal
  draft by `splice18.py` from the Cycle 17 page, and staged; zip
  `next-release-c08-to-c18.zip` replaces `next-release-c08-to-c17.zip`. Not
  live. Day 3 is the dynamic peppered-moth SageModeler model; no starter yet.
  Backup: `lesson-site-backups/2026-11-22/c18-natural-selection/`.
- **Cycle 19, Speciation and Biodiversity (2026-11-22):** test copy
  finished (36 screens, 3 class days, studio, labs), built from the LIVE deck
  (no renewal draft exists) by `splice19.py` from the Cycle 18 page, and
  staged; zip `next-release-c08-to-c19.zip` replaces
  `next-release-c08-to-c18.zip`. Not live. Day 3 is the dynamic
  number-of-species SageModeler model; no starter yet.
  Backup: `lesson-site-backups/2026-11-22/c19-speciation/`.
- **Cycle 20, Human Impact Capstone (2026-11-22):** test copy finished (38
  screens, 3 class days, studio, labs), built from the renewal draft by
  `splice20.py` from the Cycle 19 page, and staged; zip
  `next-release-c08-to-c20.zip` replaces `next-release-c08-to-c19.zip`. Not
  live. Day 3 is the SageModeler capstone model; no starter yet.
  Backup: `lesson-site-backups/2026-11-22/c20-human-impact/`.
- **Where this stopped:** every Biology cycle in the agenda through Cycle 20
  has a test copy staged in `next-release-c08-to-c20.zip`, except
  Asexual and Sexual Reproduction (Jan 27 to 29), skipped because its only
  deck has no NOTES codes; Katherine said 2026-11-23 to skip it for now.
- **Go-live release prepared (2026-11-23):** Katherine asked for Cycles 10 to
  20 to go live. The zip is split into eight parts and uploaded with the new
  code (`Code-golive-2026-11-23.txt`, 677 lines, the import limit fix) to her
  private Red Clay folder "Lesson host go-live 2026-11-20". The School Claude
  prompt is `golive/school-claude-prompt-2026-11-23-c10-to-c20.md` in the
  project files (not in this repo, because it names her school account).
  Expected log: `Now serving v...-a113d4b7 (14 lesson(s), 185 file(s))` (answers v2 release).
  Blocker found the same day: the Apps Script project, its Nov 18 "Lesson host
  (fictional test)" folder and the Nov 18 data sheet are in her Drive trash;
  the prompt's Step 0 restores them, so pasting it is her yes to that. No
  import was run from here.
- **Biology answers sheet (2026-11-23):** Katherine said "Yes, add it" and
  asked that the questions and answers both be written. The release code
  (`PRIVATE-ID.txt`, 802 lines, replaces the 677-line
  file) makes each student save also add readable rows to a private sheet
  "Biology answers": the Teacher view's Spreadsheet export columns with
  "Question text" before "Answer text", one row per first answer and per
  revision, never overwritten, inside the same lock, and a failure there never
  blocks the student's save. The 14 lesson pages send the question details
  with each save. New zip sha `0e42b0c6...`; the prompt now has a Step 4b
  (`setupAnswers`) and names the roster only by role and its new name
  "Schoology CSV Upload". School Claude may read "Biology answers" only to
  draft feedback for her review. Tests: `tests/answers.test.cjs` in the
  project files, fictional students only. "Saved for discussion" stays blank
  in that sheet, because the script cannot know it at save time.
  Superseded the same day after she said "so fix it": the v2 release
  (`PRIVATE-ID.txt`, 878 lines, zip sha
  `a113d4b7...`, 185 import files) also carries a question list per lesson
  (`questions/<lesson>.json`), so the script fills the question text itself,
  even for a page opened before the update. "Concept (teacher mark)" and
  "Saved for discussion" now show the current mark and flag on every row for
  that student and response code, updated when she changes them in the Teacher
  view. Tests: 40 checks with fictional students.
- **Code handed to another Claude (2026-11-23):** Katherine chose to let a
  Claude on her other account write code for the Teacher view, using Concord
  Consortium's open-source dashboard code where it helps. The exact staged
  release is in `lesson-site-backups/2026-11-23/release-c08-to-c20-answers-v2/`
  and the rules for that Claude are in `lesson-site-backups/CODE-HANDOFF.md`.
  The thread that built the answers sheet makes no further code changes.
- **The script:** a two-line lock fix (saves took the script's lock twice) is
  tested on a copy but not applied to the live script.

## What the work needs

- **Read:** the finished VT deck and its "VT Questions Teaching Notes" doc for
  each cycle in Katherine's Red Clay Google Drive; the Master Agenda
  (`Agenda 26-27 CLEAN`); this repo.
- **Write:** a test copy and a staged bundle only. A Claude artifact or a file in
  the shared folder is fine. Skill changes go on a `claude/...` or `codex/...`
  branch with a draft pull request; never push to main.
- **Going live** needs Katherine's yes for each release and a session signed in to
  her Red Clay account (Claude in Chrome in her UD Chrome on Windows, signed in
  to her Red Clay account; School Claude retired 2026-12-03): paste the
  script, make a new deployment, import the bundle.

## Boundaries

- Fictional test students only. Do not open the class roster sheet.
- Do not deploy, change sharing, publish to Schoology, or write to any
  student-facing place without Katherine's yes.
- Her wording stays as she wrote it; your suggestions and challenges go in
  [brackets].
- Ask her one menu question at a time, with your recommendation.
- No new rubric criteria, scales or tallies; build only from her constructs.
- No parentheses in file names.
