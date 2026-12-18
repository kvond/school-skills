---
name: lesson-style
description: One short page of Dr. V's visual rules for lessons - tier colors, fonts, pictures, concept maps, teacher guides, VT decks and prep lists - taken from her live decks and the Lesson Host on 2026-12-03. Read it before building or changing a VT deck, a Lesson Host page, a teacher guide or a prep list. Triggers - "style kit", "lesson style", "tier colors", "what font", "what pictures".
---

# Lesson style

The look of Dr. V's lessons, in one place.

Values were read from her live decks and the Lesson Host code on 2026-12-03.

Change a value only on her word.


## Tier colors

Decks and Lesson Host pages use **two different sets**. Use the set for what you're building.

**Decks** (label only, 12pt bold)

- Getting started: red `C0392B`
- Working on it: black `111111`
- Mastery: green `1E8449`

**Lesson Host pages** (one colored section per tier)

- Getting started: green, border `#2e9e5b`, fill `#e3f4e8`
- Working on it: yellow, border `#e0a100`, fill `#fff3d4`
- Mastery: purple, border `#6b4fc8`, fill `#ece6fd`
- Tier text: `#173650`


## Other colors

- **Decks:** teal `028090` headings, body `111111`, gray `666666`. Full table: [vt-skill §13](../vt-skill/reference/13-design-tokens.md).
- **Lesson Host:** bright pictures on pastel cards with colored borders. Card pairs in use (fill / border): `#eaf4ff`/`#3b6fb6`, `#fff5dc`/`#e0a100`, `#e9f7ee`/`#2e9e5b`, `#f3edff`/`#6b4fc8`, `#ffecef`/`#d0506b`.
- **Background text box:** fill `#fff8e1`, border `#f0a500`.


## Fonts

- **Decks:** Arial, every run.
- **Lesson Host headings:** Bricolage Grotesque.
- **Lesson Host body:** Atkinson Hyperlegible.


## Pictures

- **Biology Corner images first.** Her words (Dec 1): "don't use drawn pictures because they usually suck. Use biology corner images."

- **No drawn pictures.**

- **Real Wikimedia photos** where Biology Corner has none. Credit author, link and license under each one.

- **Gemini pictures are fine.** Her words: "the gemini pictures are pretty good I'm just limited to how many the account can make in a day."

- **Don't show the answer.** No picture of a result students are about to find.


## Concept maps

- **Linear, big cards.** One row of big cards, like Cycle 09 Day 1: lunch, small intestine, blood, cell, then a "?" card.

- **A "(draw)" box** under the cards.

- **Small side words** students cluster onto the cards.

- **No drag-everything.** Her words (Dec 2): "I know the idea of a concept map is that students are moving things around, but that overwhelms them."

- **Drawing counts.** Her words: "a little drawing is magic too."


## Teacher guides

- Short H1 sections.

- 3 to 5 few-word bullets each.

- Lots of white space.

- Essentials only. Her words: "stop handing me this overly bloated text."

- A TLDR at the top: critical aspect, what you're teaching, what you're teaching it with (Dec 2).

- For her VT decks: a colored box per critical aspect, then one table per day in slide order, each slide linked. Her words: "I need to visually quickly get to the information I need to teach and workthrough the slides" (Dec 18). Details: [teacher-guide](../teacher-guide/SKILL.md#visual-and-it-follows-the-slides-katherine-2026-12-18).


## Lessons

- **Page 1:** suggest a demo, like the Bubble Lab membrane demo, with the main points (Dec 2).

- **The why:** one phenomenon, whiteboarded, before the doing (Dec 2).


## VT decks

- **Keep every original slide.** Add VT around it.

- Her words (Dec 2): "do not take out a single original slide. Fill in around it, delineate the critical aspects."


## Prep lists

- **Get:** what to buy or bring.

- **Prep:** what to set up.

- No links. Her words (Dec 2): "just tell me the basics of what I need and what to prep, not links."


## Where the values came from

- Deck colors and fonts: live A&P Muscle Contraction and Muscular System decks (tier colors present, Arial on nearly every run), checked against vt-skill §13.
- Lesson Host colors: `kvond/lesson-host`, `release/c09-html-update/build.py` and `release/c10-html-update/build.py`.
- Lesson Host fonts: the Cycle 09 page, [`vt-lesson-site/reference/c09.html`](../vt-lesson-site/reference/c09.html).
