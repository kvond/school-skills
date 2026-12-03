<!-- Part of vt-skill. Moved verbatim from SKILL.md on 2026-11-23; section numbers unchanged. -->

## 8. The links slide

- List every hyperlink in the deck, in the order of the deck. Make the label a live
  hyperlink. Print the plain URL below it in small gray text. The URL then survives
  a print.
- Link to the page of the resource. Do not link to the home page. A home page makes
  the student search.
- Prefer the original source to a copy. Scribd, Studocu, and CourseSidekick are not
  sources. If you can find only these, use the credit line on Katherine's own copy.
- Every document that the product names must have a link that works.
- The Concept Bank repeats the two Bellringer source links (section 3b). List each
  of those two links one time on the links slide, not two times.
  `deck_link_check.py` reports both occurrences. That is not a defect.

**Link test.** Run [`deck_link_check.py`](../../../scripts/deck_link_check.py) (this repository's `scripts/`) on the finished deck for every build. The
script walks each hyperlink and reports the HTTP status.

```bash
python3 scripts/deck_link_check.py deck.pptx
```

Read the output with judgment. A `429` from YouTube is a rate limit, not a dead
link. A `URLError` on a bare domain is usually a typographical error. One example
is `biomanbiology.com`, which must be `biomanbio.com`. Correct the errors. Run the
script again until each line is clean or explained.
