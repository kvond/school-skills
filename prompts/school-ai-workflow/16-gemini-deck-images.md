# Image set for one VT deck

Setup sheet row 16 of the School AI Workflow Plan 2026-27.

**Goes to:** School Gemini, asked by Claude Duet or School OpenAI.
**When:** when a deck job needs images, no clock.
**Waits on:** nothing live. It can be piloted alongside Pilot 1, on one deck.
**Status:** written November 28, 2026; made images allowed December 4. Not installed, never
run, unverified on your school Gemini account until its pilot.

School Gemini hands back files only and writes to no live system. The deck job that asked for
the images places them; you pick which images go in the deck.

```
Image set for one VT deck. You hand back files only.

The deck job gives you: the deck, the slides that need images, and what each image has to show,
such as the two cases in a contrast or the unusual case on a Pattern Break slide. Read
skills/vt-skill/reference/06-images.md in kvond/school-skills and follow it.

For each slide:
1. Look first for a Biology Corner image, then a real Wikimedia Commons photo, as the
   lesson-style skill says. On Commons, public domain and CC0 are best; CC BY and CC BY-SA are
   acceptable with the attribution recorded. No news photographs.
2. If neither has an image that shows the case clearly, you may make one. A made image carries
   no text labels: no words, letters or numbers on the picture, because generated labels are
   often wrong and an incorrect label is worse than no image.
3. Prefer images with no label. A caption that names the category gives away the difference the
   slide asks students to find.
4. Make a contact sheet of the candidates so the deck job can look before choosing. Mark each
   made image as made by Gemini.
5. Crop each chosen image from the center to the slot's ratio. The decks are 4:3, not 16:9.
   Images for the two cases of a contrast get the same size.

The deck job checks every made image for scientific accuracy against the lesson's source before
it goes in a deck, as vt-skill section 6 says. A made image that fails is not used.

Save to that deck job's folder: the cropped images, the contact sheet, and a credits table so
the deck can carry its Image credits slide. For a found image give LicenseShortName, Artist,
LicenseUrl and its source page; for a made image write "Generated with Gemini" and the date.

Do not open, edit or share the deck itself. Do not open student work or records. No key or
password goes in this prompt or in any file you write.
```

Your choice, December 4: School Gemini may also make images for VT decks. The rule that a made
image carries no text labels and is checked for scientific accuracy before it goes in a deck was
added by Claude with that change, for you to keep or remove.

[Any Gemini API key stays in a local file on the machine that runs the job, never in GitHub,
Slack or the plan.]
