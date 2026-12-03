<!-- Historical vt-post-import procedure preserved during consolidation on 2026-11-23. -->

> **Job I in [vt-skill](../SKILL.md).** Use only for an explicitly identified legacy import
> transaction. Read current shared safeguards and verify exact native IDs, ownership, source
> revision and actual import state first. August deck counts, credentials, staging paths,
> outstanding-work statements and script observations below are historical evidence, not
> today's queue or completion proof. An ordinary renewal request does not authorize re-import,
> object deletion or recreating inherited response fields. Current receipts and course-scoped
> rules govern; preserve current teacher and student work.


# Post-import sweep — the live Biology decks

Claude Code imports the finished `.pptx` decks into their live Google Slides
files one at a time, over hours. This skill does the work that has to happen
*after* an import lands, on whichever decks are ready, and leaves the rest alone.

It is safe to run at any point during an import and safe to run twice. A deck
that has already been swept drops out of the list on its own.

## Why the work cannot go in the `.pptx`

It mostly can, and where it can it should — the sweep scripts do that, and the
import carries it in. This skill exists for the cases where the `.pptx` is
already imported and the change still has to be made, which happens whenever an
edit lands after a deck was staged. On 30 August three decks imported from a
staging copy that predated two edits, and this is what repaired them.

## Access

The live decks belong to `her Red Clay school account`, and the Slides
API connection is **kvond12**, which has editing rights on them. In Composio the
account slug is `googleslides_katha-rusine`. The school account itself is not
connected, and the `answerableteaching` account cannot see these files.

Deck IDs come from [`docs/decks_live_ids.csv`](https://github.com/kvond/ai-operations/blob/main/docs/decks_live_ids.csv) in the private `kvond/ai-operations` (moved from `kvond/optimized-system` 2026-12-03) — `key`, `doc_id`,
`import_file`, `new_slides`. Never work from deck names.

## How to tell an imported deck from one that has not been done

Google assigns new object IDs to imported slides. A deck that has never been
imported has slides whose `objectId` is `p1`, `p2`, `p3`… — plain `p` followed by
digits. An imported deck's slides look like `g3f8adb8b078_3_146`.

    imported = not all(s['objectId'][1:].isdigit() and s['objectId'][0]=='p'
                       for s in slides)

Slide count matching `new_slides` in the CSV is corroboration, not proof — a deck
can have the right count and the wrong content.

### A deck can be half-imported, and that is the dangerous state

The import is two steps in the live file — append the whole finished deck, then
delete the old block. Between them the file holds **both** decks: roughly double
the slide count, two Day 3 dividers, two sets of response slides.

Checking only for imported-style object IDs says "imported" during that window,
and the first checklist a scan finds belongs to the *old* deck, the one about to
be deleted. On 30 August this skill edited a slide in exactly that state. It was
harmless only because Claude Code deleted that slide moments later.

**A deck is ready when both hold:**

    n_slides == new_slides            from docs/decks_live_ids.csv
    no slide objectId matches ^p\d+$   nothing original left

The count alone is not enough and the ID pattern alone is not enough. A
half-imported deck fails both, which is what makes the pair reliable. Report such
a deck as **in progress** and leave it entirely alone.

### Decks imported after 30 August need no divider work

The staging folder was refreshed on 30 August, so every deck imported after that
carries the links already — built into the `.pptx` and converted on import.
Verified on Cycle 07a: all three divider links resolve to the right slides, and
read back teal rather than the theme hyperlink blue.

So the divider job is a repair for the decks staged before that refresh — 03, 04
and 05 — and nothing else. A later deck should show no checklist and working
links, and drop straight out of the list. If one does not, the staging folder has
gone stale again; check it before editing any live file.

## The work, per ready deck

### 1. The Day 3 divider

Some decks carry a checklist on the Day 3 divider that tells the student to go
and find her own response slides:

    ☐ Reopen this deck to your response slides — your first answers are already there.
    ☐ On each, open the slide's Notes and copy the revision prompt you find there.
    ☐ Run it in the class AI. Read what it pushes you to reconsider.
    ☐ Write your revised answer in the "Your revised answer" area…

Katherine's decision, 30 August: delete it, and put links to the revision slides
in its place. One line per slide — `Slide 15 — Critical Aspect 1 · <aspect>` —
with the number and dash in bold ink and the label a teal underlined internal
link to that slide.

**Do it by replacing the text inside the existing box.** Do not create a shape.
An earlier attempt to build Concept Bank cells through this API produced shapes
that came back `NOT_RENDERED`, because `shadow` is read-only on a created shape.
`deleteText` + `insertText` + `updateTextStyle` on a box that already exists has
none of that problem.

    deleteText     objectId=<box>  textRange=ALL
    insertText     objectId=<box>  insertionIndex=0  text=<the lines>
    updateTextStyle  per range, fields="bold,underline,fontFamily,fontSize,
                     foregroundColor,link"  style.link={"pageObjectId": <target>}

Teal is `{"red":0.007843138,"green":0.5019608,"blue":0.5647059}`; ink is
`0.06666667` on all three channels. 16pt Arial.

**Not every deck has the checklist.** Cycles 02, 06, 12 and 16a–16d word that
slide differently and must be left alone. Detect the block, never assume it.

### 2. Verify before reporting

Read the box back with `presentations.pages.get` and confirm every line carries
a `link.pageObjectId` matching the slide it names. A `batchUpdate` returning
`successful` means the request was accepted, not that the link points where you
meant.

## Which slides are the revision slides

The slides whose first text run starts `Your answer` or `What if?`. Most decks
have three; Cycle 16a has five and 16b–16d have four. Strip the leading
`Your answer — ` from the label so the line reads as the aspect.

## Report

One row per deck: slide count, imported or not, checklist present or not, number
of revision slides, and what was done. Then the three lists — fixed this pass,
already done, still waiting on the import.

## What this skill does NOT do

- **It does not import.** That is Claude Code, from `prompts/import_24_decks.md`.
- **It does not embed the grading markers.** `NOTES`, `DRAFT`, `BANK` and the
  `MARKER-INVENTORY` line exist in Cycles 02 and 03 only, and the feedback
  prompts return nothing without them. That is a separate job and a larger one.
- **It does not add the teacher note**, which fails `deck_lint` on all 24, or the
  conflict case, which the fusion retrofit has to find in the content first.

Say which of those are outstanding when reporting, so the sweep is not mistaken
for the deck being finished.

## Known wrinkles

- Cycle 04's live divider carried a fifth checkbox, `☐ Don't forget to submit!`,
  that appears in no built file. Live decks and built files have drifted in
  places the offline sweep never saw. Report a difference; do not treat it as a
  failed import.
- LibreOffice renders these links blue, applying its theme hyperlink colour over
  the run colour. Google Slides reads back teal. Trust the read-back.
- A full 24-deck survey is about 13k tokens of response. Use a narrow `fields`
  selector — `slides(objectId,pageElements(objectId,shape(text(textElements(textRun(content))))))`
  — and process it in the workbench rather than inline.

### 3. The CRITICAL ASPECTS block on slide 1

Katherine, 30 August: "On slide 1 write Objectives (Critical aspects on each
one)", and, choosing a placement, "Their own block, verbatim."

[`scripts/critical_aspects_slide1.py`](https://github.com/kvond/optimized-system/blob/main/scripts/critical_aspects_slide1.py) (in `kvond/optimized-system`) does this in the `.pptx`, so any deck
imported after 30 August carries it already. This section is the retrofit for
a deck that was imported before that.

The aspects are read off the `Critical aspect:` labels the question slides
already carry - never written. Every deck has exactly two. Get them from the
built file rather than composing them:

    python3 -c "from pptx import Presentation; p=Presentation(F); ..."

The block is a new text box at the foot of slide 1, at the geometry the
script computed for that deck. Read `left`, `top`, `width`, `height` and the
text out of the built `.pptx` and mirror them - do not invent coordinates,
because the script restacks slide 1 on some decks and the live file has not
been restacked.

    createShape      TEXT_BOX, elementProperties.size + transform in EMU
    insertText       "CRITICAL ASPECTS\n1. <a>\n2. <b>"
    updateTextStyle  0-16    bold, 10pt Arial, grey 0.41960785
    updateTextStyle  17-len  12pt Arial, ink 0.06666667

**`endIndex` is the full string length, not one less.** Cycle 04 was written
with 97 against a 98-character string and the final "t" rendered at default
14pt, three times the size of its line.

**Creating a shape through this API is fine.** The `NOT_RENDERED` failure that
this skill warned about was `shadow`, which is read-only on a created shape -
not shape creation itself. Verified on Cycle 04 on 30 August: a `createShape`
TEXT_BOX with `insertText` and `updateTextStyle` renders correctly in the
thumbnail. Setting geometry and text styles is safe; setting shape properties
Google computes is not.

### Check whether the deck already has it, before adding anything

An import that runs *after* the staging folder was refreshed brings the change
in with it. Adding it again through the API produces two copies stacked a few
pixels apart, which is what happened to Cycles 11 through 16b on 30 August -
Claude Code reached them in the minutes between the refresh and the API pass.

Count slide 1's elements against the built file before you write:

    live count == built count   -> the import carried it; add nothing
    live count == built + 1     -> your own shape is the duplicate; delete it

    fields="slides(objectId,pageElements(objectId))"

Give every shape you create an id of the form `vtCritAspectsNN`, so a
duplicate can be removed by id with `deleteObject` and nothing of Katherine's
is ever at risk.

## When an edit lands after decks are already imported

This is now the standing pattern, and it happened twice in two days:

1. Apply the change to the 24 built files in `~/deck_work/IMPORT_FINAL/`,
   after copying them to a dated `_pre_<change>` folder.
2. Copy all 24 into `My Drive/ZZ import staging (delete)/` and verify with
   `cmp` that every file matches. Decks Claude Code has not yet reached pick
   the change up on import with no further work.
3. For decks already imported, either add it live through the API or add the
   deck to the re-import list in `prompts/import_24_decks.md`. Live editing is
   cheaper; re-import is right when the change touches many slides.

On 30 August, Cycles 02, 03 and 04 were already on the re-import list, so
they were left to the re-import and Cycles 05 through 10 were edited live.

## The live check, and the state on 30 August

`scripts/live_deck_check.py` reads a live deck through the Slides API and
checks it against the shipping standard. `deck_lint` cannot do this - it reads
the built `.pptx` files and is blind to anything done in Google Slides.

[`docs/live_baseline.json`](https://github.com/kvond/ai-operations/blob/main/docs/live_baseline.json) (private `kvond/ai-operations`) is the fingerprint of all 24 decks at the moment they
came back clean, 30 August 2026: slide count, every font, every font size, and
how many slides of each type are still detectable. A later run compares against
it, so a change neither of us anticipated still shows up.

**Calibrate against the builds, not against a reading of the standard.** The
first version flagged Calibri and 26pt titles and returned 24 failures, every
one false. Google resolves unstyled runs to Calibri on import, on every deck,
and the aspect-opening slides are legitimately 24pt and 26pt. A check that
cries wolf on all 24 teaches its reader to skip it.

### Final state, 30 August 2026

All 24 imported and clean. Cycles 02 and 03 were never re-imported, so they got
the slide 1 block through the API instead; Cycle 03's slide 1 header was also
still on Inter from its old layout and was set back to Arial. Cycle 03's live
file has not had the bottom-group scaling its built file received, so its block
sits at y=6600000 rather than the built 6547104.

**Still outstanding on all 24, and not this skill's job:** the grading markers
(`MARKER-INVENTORY`, `NOTES`, `DRAFT`, `OPTIONAL`, `BANK`), which exist in no
live deck, so the feedback prompts return nothing; the teacher note; and the
conflict case. All three must now be done without deleting slides - see the
`google_native` column and the rule above.
