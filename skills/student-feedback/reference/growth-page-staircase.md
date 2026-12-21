# Student growth page: the staircase format

Katherine, 2026-12-17, after seeing a mock of the new page: "that is so much better! remake". This is the format for each student's cumulative science and writing growth page, the one-page Doc filed in the student's folder and printed from one packet. It replaces the earlier growth-graph page. The detail (every unit, every aspect, the numbers) goes in the teacher-only DTGSS report, not on the student page.

Scope: Biology from 2026-12-17; every course from 2026-12-21, when one format for every student paper replaced the Forensics and A&P growth-graph table ([paper-template.md](paper-template.md)). `scripts/paper.py` works out the staircases from these rules.

## What the page reads

- Each unit's science-aspect levels and writing-aspect levels from the course's rating record, in unit order. A revised level reads `first → final`.
- A level still being checked (`?`) is skipped. A blank, "no …" or "record …" cell is not a level.
- Levels: Starting, Getting there, Got it, Going further. These are not grades, and the page says so.
- Answers in units not yet rated (on the Lesson Host or elsewhere) are mentioned in one small grey line, never rated on the page: "You also answered <units> on the Lesson Host. Those are not rated yet."
- Never estimate a level you did not read. A gap stays a gap.

## The three staircases

1. **Science ideas.** Per unit, the median of that unit's science-aspect levels, rounded down (sorted list, item `(n-1)//2`).
2. **Explaining.** The writing aspect for explaining.
3. **Using evidence.** The writing aspect for using evidence.

For each staircase:
- **Start** is the earliest rated unit, using first tries (the level before `→`).
- **Now** is the latest rated unit, using finals.
- If a final in the latest unit is above "now", add "One idea already went further" (unless now is already Going further).
- Caption:
  - same level: "<Level> from the start."
  - went up: "Started at <A>. Now at <B>."
  - went down: "Was at <A>. Latest unit: <B>."
  - only one unit rated: "<Level> in your first rated unit." (no start mark)
  - nothing rated: "Not rated yet."
- Drawn as four steps, with ★ on now and ○ on start. Legend: "★ = where you are now ○ → = where you started These are not grades."

## The sections, in order

1. **Title:** "<First>, here is how you have grown".
2. **Strongest thing.** The highest final level; ties go to the latest unit, then science before writing. Writing ties: explaining, then evidence, then reasoning, then words. Science ties: the first aspect. Wording: "Your strongest idea so far is <idea>. You reached <level> on it." For a writing aspect say "skill" instead of "idea". Name science ideas in plain student words, not aspect codes.
3. **Where you are now:** the three staircases.
4. **In your own words.** One quote, copied exactly from the student's own work in a rated unit, with "From your <unit> work". Only the student's own words; never a paraphrase, never AI- or Google-pasted text, never a question pasted back. If no quote is found, leave the section out and list that student in the run report.
5. **Your next step.** The lowest "now"; ties go Using evidence, then Explaining, then Science ideas. One fixed move with a sentence starter for that staircase.
   - Using evidence: "When you use a number or a result, say what it proves. Don’t just list it." Starter: "The evidence is ______, and it shows ______ because ______."
   - Explaining: "Explain the idea in your own words so someone new could follow it." Starter: "In my own words, ______ means ______. For example, ______."
   - Science ideas: "Pick one idea and explain how it works step by step." Starter: "This happens because ______, which leads to ______."
6. **Two reflection lines** to write on: "What I understand now that I didn't before" and "One thing I want to work on next".

## A student with no rated unit

- Title: "<First>, here is where your growth starts".
- Where you are now: the grey unrated-units line if there is one, then "None of your units has a rated record yet, so your staircases start when your first unit is rated."
- Next step: "Turn in your next unit's notes, then revise your answers on Day 3. That is how your staircases begin."
- No staircases, no quote, the two reflection lines as usual.

## Layout and filing

- One page per student, made with `scripts/paper.py` (type `growth`) as a .docx and converted to a Google Doc on upload, as [paper-template.md](paper-template.md) says.
- Title the Doc `YYYY-MM-DD STAIRCASE GROWTH <course> <First L>` and file it in the student's own folder. One packet Doc in `FILES`, each student starting on a new page.
- Share each Doc and the packet with both of Katherine's accounts, as the sharing rule says.
- Read back: the packet's PDF export has one page per student, in roster order, every title present; each page is in its own student's folder.
- When pages are remade, trash the old copies only after the new ones read back.
- Students who have left the class get no page.
- Nothing about the page changes a score. It goes on paper and in the student folder only; never post it to Schoology or send it to students or families.
- Tests and examples use fictional students only. No student page, quote or rating goes into this repository.
