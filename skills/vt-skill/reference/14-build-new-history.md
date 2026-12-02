<!-- Part of vt-skill. Moved verbatim from SKILL.md on 2026-11-23; section numbers unchanged. -->

> **History note, 2026-11-23 (Katherine).** This section is history. It belonged to the `.pptx`
> pipeline. Do not rebuild a deck from the reference build to renew it: work in the native Google Slides
> file and make the smallest change that closes each gap (§17.11). Kept to explain older decks.

## 14. Build new. Do not restyle the old deck.

Decided 2026-08-12, after two failed attempts to restyle Cycle 16 in place.

**The rule.** To bring an old deck to the standard, build a new deck from the
reference build. Read the old deck for its content. Copy none of its shapes.

### 14.1 Why

An old lecture deck carries formatting that a restyle pass cannot reliably find.
Cycle 16 held all of these, and each one needed a separate repair:

- Shape fills of bright green `00FF00` on 19 shapes.
- Dark bars filled with the theme color `schemeClr val="dk1"`. A check that reads
  `srgbClr` does not see a theme color at all, so the first two passes missed them.
- Title panels with a fill and a border, centered inside a small box.
- Titles at 32pt against the 16pt of the reference build.
- A title slide whose title is artwork, so a text dump reports the slide as empty.

Each repair found the next fault. That is the signature of the wrong method. A new
deck built from the reference has none of these, because every shape on it came
from the reference.

### 14.2 The method

1. Copy the reference build. It is now the template. It carries the page size, the
   fonts, the colors, the writing box, and the layout of every slide type.
2. List the slide types the new cycle needs. Use section 2 for the order.
3. For each slide the new cycle needs, **clone the matching slide from the
   template** and replace its text. Clone the Contrast Set slide to make a Contrast
   Set. Clone the 3-Tier slide to make a 3-Tier.
4. Delete every template slide you did not use.
5. Put in the images and the icons. See section 6 and section 7.
6. Run the checks in section 11.

The reference build carried no Concept Bank slide before 2026-08-18. Build the
Concept Bank on Cycle 02 first, to the geometry in section 13.3, and confirm it
with a render. Cycle 02 is then the clone source for every other deck, and no other
deck builds the grid by hand. Until that is done, step 3 has nothing to clone for
this slide type.

Cloning a slide keeps its fills, its type sizes, its colors, and its positions. You
then change only the words. The new deck cannot drift, because you never set a
color or a size by hand.

### 14.3 What to take from the old deck, and what to leave

**Take.** The science. The worked examples, such as THE DOG SAT and the codon
tables. The questions the teacher already wrote. The links. The teacher notes.
The order of ideas, where it is sound.

**Leave.** Every shape. Every fill. Every font size. Every position. Every border.
Every color. The title artwork.

If a sentence in the old deck is good, retype it into the cloned slide. Do not copy
the text box that holds it, because the box brings its formatting with it.

### 14.4 The one thing to check first

Open the old deck and render slide 1. A deck whose title is artwork reports as
empty in a text dump. Two builds wrote a teacher reference on top of the title
picture before anybody looked at a render. Look at the render, not the text dump.
