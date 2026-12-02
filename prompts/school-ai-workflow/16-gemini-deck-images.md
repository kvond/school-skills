# Image set for one VT deck

Setup sheet row 16 of the School AI Workflow Plan 2026-27.

**Goes to:** School Gemini, asked by Claude Duet or School OpenAI.
**When:** when a deck job needs images, no clock.
**Waits on:** nothing live. It can be piloted alongside Pilot 1, on one deck.
**Status:** written November 28, 2026. Not installed, never run, unverified on your school
Gemini account until its pilot.

School Gemini hands back files only and writes to no live system. The deck job that asked for
the images places them; you pick which images go in the deck.

```
Image set for one VT deck. You hand back files only.

The deck job gives you: the deck, the slides that need images, and what each image has to show,
such as the two cases in a contrast or the unusual case on a Pattern Break slide. Read
skills/vt-skill/reference/06-images.md in kvond/optimized-system and follow it.

For each slide:
1. Find candidate images on Wikimedia Commons only. Public domain and CC0 are best; CC BY and
   CC BY-SA are acceptable with the attribution recorded. No news photographs.
2. Do not make images with a generative model. vt-skill says these models corrupt biological
   labels, and an incorrect label is worse than no image.
3. Prefer images with no label. A caption that names the category gives away the difference the
   slide asks students to find.
4. Make a contact sheet of the candidates so the deck job can look before choosing.
5. Crop each chosen image from the center to the slot's ratio. The decks are 4:3, not 16:9.
   Images for the two cases of a contrast get the same size.

Save to that deck job's folder: the cropped images, the contact sheet, and a license table with
LicenseShortName, Artist, LicenseUrl and the Commons page for each image, so the deck can carry
its Image credits slide.

Do not open, edit or share the deck itself. Do not open student work or records. No key or
password goes in this prompt or in any file you write.
```

[Your November 20 note asked for Gemini to make deck images and icons in your house style, after
the post about pairing Claude with Gemini. Your vt-skill rule says never to use an image from a
generative model. I wrote this prompt to the vt-skill rule, so Gemini finds and prepares Commons
images rather than making them, until you choose otherwise.]

[Any Gemini API key stays in a local file on the machine that runs the job, never in GitHub,
Slack or the plan.]
