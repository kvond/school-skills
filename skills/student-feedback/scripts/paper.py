"""One template and one renderer for every student paper (Katherine, 2026-12-21).

Katherine, 2026-12-21: "you keep changing the format for student response papers be
consistent and attractive". Every paper a student holds goes through this file, from any AI
and any run: the Revision Paper, the growth-and-writing paper, the staircase growth page and
the Copy Report. The look is the staircase growth page she approved on 2026-12-17 ("that is so
much better! remake"): Arial, big plain title, blue section heads, short text, lots of space.
The rules are in ../reference/paper-template.md.

Standard library only, so it runs in any session and in CI. Output is a .docx that Google Drive
turns into a Google Doc on upload (contentMimeType
application/vnd.openxmlformats-officedocument.wordprocessingml.document). HTML upload was tried
on 2026-12-21 and dropped: Drive ignores its page breaks and margins. Keep input JSON and output
outside any Git checkout; the renderer refuses to write its output inside one.

Usage:
    python3 paper.py render  paper.json  out.docx     # one paper; prints the Doc title
    python3 paper.py packet  out.docx  a.json b.json   # one packet, each paper on a new page
    python3 paper.py check   exported.txt              # read back a saved Doc's plain text
"""
import datetime
import html
import io
import json
import os
import re
import sys
import zipfile

# ---- The house style. Change it here only, with Katherine's yes. -------------------------
FONT = "Arial"
BODY_PT, KICKER_PT, TITLE_PT, HEAD_PT, QUOTE_PT, NOTE_PT, STEP_LABEL_PT = 13, 10, 22, 15, 14, 10, 9
INK, GREY, BLUE = "#000000", "#666666", "#2e6f9e"
STEP_NOW, STEP_OFF, STAR = "#2e6f9e", "#dce8f2", "#d99a00"
LINE = "_" * 68
MARGIN = 1008  # 0.7 in page margins, in twentieths of a point

LEVELS = ["Starting", "Getting there", "Got it", "Going further"]
# The rating scale in the skill maps onto the student words one to one.
LEVEL_ALIASES = {"beginning": 0, "starting": 0, "developing": 1, "getting there": 1,
                 "proficient": 2, "got it": 2, "extending": 3, "going further": 3}

TYPES = ("revision", "growth_writing", "growth", "copy_report")
KICKER_WORD = {"revision": "REVISION PAPER", "growth_writing": "GROWTH AND WRITING",
               "growth": "MY GROWTH", "copy_report": "COPY REPORT"}
FILE_WORD = {"revision": "REVISION", "growth_writing": "REVISION", "growth": "STAIRCASE GROWTH",
             "copy_report": "COPY REPORT"}

# Section heads, in order, for each paper. The readback check holds a Doc to these.
SECTIONS = {
    "revision": ["Where you are now", "What your answers show", "One question to think about",
                 "What I understand now that I didn't before", "One thing I want to work on next"],
    "growth_writing": ["Where you are now", "What changed", "One question to take further",
                       "What I understand now that I didn't before",
                       "One thing I want to work on next"],
    "growth": ["Your strongest thing", "Where you are now", "In your own words", "Your next step",
               "What I understand now that I didn't before", "One thing I want to work on next"],
    "copy_report": ["What I noticed", "What to do", "Your response"],
}
OPTIONAL = {"growth": {"In your own words"}, "revision": set(), "growth_writing": set(),
            "copy_report": set()}
TITLES = {"revision": "{first}, here is your feedback",
          "growth_writing": "{first}, here is how your thinking changed",
          "growth": "{first}, here is how you have grown",
          "copy_report": "{first}, here is what I noticed"}
NO_RATING_TITLE = "{first}, here is where your growth starts"

NOT_GRADES = "These are not grades."
HAND_BACK = "Write this yourself, then hand this page back to me. This is the part I read."
NOT_ACCUSING = ("This is not an accusation. It tells you what I noticed in your work, so you know "
                "I see it and can show me your own thinking.")
RULE_25 = ("The 25% rule: you may use AI or other sources to find information, but no more than "
           "25% of your words can come from them. The rest must be your own words.")
RESPOND = "Write one or two sentences in your own words, then hand this page back to me."
LEGEND = ("\u2605 = where you are now     \u25cb \u2192 = where you started     "
          "These are not grades.")

NEXT_STEPS = {  # growth-page-staircase.md, "Your next step"
    "Using evidence": ("When you use a number or a result, say what it proves. Don\u2019t just "
                       "list it.", "The evidence is ______, and it shows ______ because ______."),
    "Explaining": ("Explain the idea in your own words so someone new could follow it.",
                   "In my own words, ______ means ______. For example, ______."),
    "Science ideas": ("Pick one idea and explain how it works step by step.",
                      "This happens because ______, which leads to ______."),
}
NO_RATING_NEXT = ("Turn in your next unit's notes, then revise your answers on Day 3. That is "
                  "how your staircases begin.")
NO_RATING_NOW = ("None of your units has a rated record yet, so your staircases start when your "
                 "first unit is rated.")

# Words a student sees are short. Limits are words, not characters.
LIMITS = {"shows": 40, "changed": 45, "question": 30, "quote": 20, "seen": 35, "do": 25}
DASHES = re.compile("[\u2013\u2014]")
# Lines from the older hand-made formats. A saved Doc that still shows one fails the check.
# Each is matched at the start of a line only, so a lesson name can't trip it.
STALE = ["TYPE:", "Conceptual feedback is not a grade", "Earlier scale",
         "Your current understanding in this lesson", "1  YOUR GROWTH", "1 YOUR GROWTH",
         "1 WHAT I NOTICED", "Here is your science thinking and your science writing",
         "HOW YOU DID ON THIS ASSIGNMENT", "2  HOW YOU DID", "MY GROWTH RECORD",
         "A single report does not establish"]
# The old level words with a dot after them ("Beginning ●", "Proficient ○").
STALE_LEVELS = re.compile(r"(Beginning|Developing|Proficient|Extending)\s*[●○]")


class PaperError(ValueError):
    pass


# ---- Input checks -------------------------------------------------------------------------
def _words(text):
    return len(str(text).split())


def _text(spec, key, limit=None, required=True):
    if not isinstance(spec, dict):
        raise PaperError("expected an object holding %s" % key)
    value = spec.get(key)
    if value is None or (isinstance(value, str) and not value.strip()):
        if required:
            raise PaperError("%s is missing" % key)
        return ""
    if not isinstance(value, str):
        raise PaperError("%s must be text" % key)
    if DASHES.search(value):
        raise PaperError("%s has a dash; students' papers use no dashes" % key)
    if limit and _words(value) > limit:
        raise PaperError("%s has %d words; the limit is %d" % (key, _words(value), limit))
    return value.strip()


def level_index(level, where):
    key = str(level or "").strip().lower()
    if key not in LEVEL_ALIASES:
        raise PaperError("%s: %r is not a level (use %s)" % (where, level, ", ".join(LEVELS)))
    return LEVEL_ALIASES[key]


def _student(spec):
    s = spec.get("student") or {}
    if not isinstance(s, dict):
        raise PaperError("student needs first and last_initial")
    first, initial = str(s.get("first", "")).strip(), str(s.get("last_initial", "")).strip(". ")
    if not re.fullmatch(r"[^\W\d_][\w'\u2019 -]{0,30}", first) or not re.fullmatch(r"[A-Z]", initial):
        raise PaperError("student needs a first name and one capital last initial")
    return first, "%s %s." % (first, initial)


def _date(spec):
    raw = str(spec.get("date", ""))
    try:
        datetime.date.fromisoformat(raw)
    except ValueError:
        raise PaperError("date must be YYYY-MM-DD, got %r" % raw) from None
    return raw


def _quote(spec):
    q = spec.get("quote")
    if not q:
        return None
    if not isinstance(q, dict):
        raise PaperError("quote needs text and from")
    text = _text(q, "text", LIMITS["quote"]).strip('"\u201c\u201d')
    return {"text": text, "from": _text(q, "from", 12)}


def doc_title(spec):
    """The Doc title the skill files each paper under."""
    kind = spec["type"]
    _, short = _student(spec)
    first_l = short.rstrip(".")
    what = spec.get("course") if kind == "growth" else spec.get("lesson")
    return "%s %s %s %s" % (_date(spec), FILE_WORD[kind], what, first_l)


# ---- Building blocks ----------------------------------------------------------------------
# A paper is a list of blocks: ("p", text, style) or ("table", rows, widths). Each table cell is
# {"blocks": [...], "shade": "#rrggbb" or None}. write_docx() turns blocks into a .docx file.
def _p(text, size=BODY_PT, color=INK, bold=False, italic=False, top=0, bottom=4):
    return [("p", text, {"size": size, "color": color, "bold": bold, "italic": italic,
                         "top": top, "bottom": bottom})]


def _head(text, top=8):
    return _p(text, size=HEAD_PT, color=BLUE, bold=True, top=top)


def _lines(n):
    out = []
    for _ in range(n):
        out += _p(LINE, top=4, bottom=1)
    return out


def _kicker(spec):
    course = spec.get("course", "")
    if not course:
        raise PaperError("course is missing")
    section = spec.get("section")
    label = ("%s %s" % (section, course) if section else course).upper()
    return _p("%s \u00b7 %s" % (label, KICKER_WORD[spec["type"]]), size=KICKER_PT, color=GREY)


def _title(text):
    return _p(text, size=TITLE_PT, bold=True, bottom=2)


def _sub(text):
    return _p(text, size=NOTE_PT, color=GREY, bottom=6)


# Room to write, tightest last. The renderer takes the first one that fits one page.
FIT_LEVELS = [{"question": 3, "understand": 2, "next": 2, "step": 210},
              {"question": 2, "understand": 2, "next": 2, "step": 210},
              {"question": 2, "understand": 2, "next": 1, "step": 180},
              {"question": 2, "understand": 1, "next": 1, "step": 160},
              {"question": 2, "understand": 1, "next": 1, "step": 140}]
_FIT = dict(FIT_LEVELS[0])
STEP_W = 780       # one step, in twentieths of a point (0.5 in)
STAIR_W = 4 * STEP_W
COL_W = 3400       # one staircase column (about 2.36 in); three fit in 7.1 in


def _steps_table(now, start=None, name="level"):
    """Four steps, the step reached in blue with a star on it; a circle marks where they started."""
    now_i = level_index(now, name)
    start_i = None if start is None else level_index(start, name)
    marks = {}
    if start_i is not None and start_i != now_i:
        marks[start_i] = ("\u25cb", STEP_NOW)
    marks[now_i] = ("\u2605", STAR)
    rows = []
    for r in range(5):  # top row first; step i is i + 1 rows tall
        cells = []
        for i in range(4):
            if r >= 4 - i:
                cells.append({"blocks": [], "shade": STEP_NOW if i == now_i else STEP_OFF})
            elif r == 3 - i and i in marks:
                glyph, color = marks[i]
                cells.append({"blocks": _p(glyph, size=14, color=color, bold=True, bottom=0),
                              "shade": None, "center": True})
            else:
                cells.append({"blocks": [], "shade": None})
        rows.append({"cells": cells, "height": _FIT["step"]})
    rows.append({"cells": [{"blocks": _p(LEVELS[i], size=STEP_LABEL_PT, bottom=0),
                            "shade": None, "center": True, "valign": "top"} for i in range(4)]})
    return ("table", rows, [STEP_W] * 4)


def staircase_row(stairs):
    """Up to three staircases side by side: names, then steps, then captions, each on one line
    of an outer table so the steps line up even when a name wraps."""
    if not 1 <= len(stairs) <= 3:
        raise PaperError("a row holds one to three staircases")
    pad = 3 - len(stairs)
    names = [{"blocks": _p(s["name"], size=12, bold=True, bottom=2), "shade": None}
             for s in stairs]
    steps = [{"blocks": [_steps_table(s["now"], s.get("start"), s["name"])], "shade": None,
              "valign": "top"} for s in stairs]
    caps = [{"blocks": _p(s.get("caption", ""), size=NOTE_PT, color=GREY, top=2, bottom=0),
             "shade": None, "valign": "top"} for s in stairs]
    empty = [{"blocks": [], "shade": None} for _ in range(pad)]
    rows = [{"cells": names + empty}, {"cells": steps + empty}]
    if any(s.get("caption") for s in stairs):
        rows.append({"cells": caps + empty})
    return [("table", rows, [COL_W] * 3)]


def _legend():
    return _p(LEGEND, size=NOTE_PT, color=GREY, top=4, bottom=2)


def _reflection():
    n_first, n_second = _FIT["understand"], _FIT["next"]
    return (_head(SECTIONS["revision"][3]) + _p(HAND_BACK, size=NOTE_PT, color=GREY, italic=True)
            + _lines(n_first) + _head(SECTIONS["revision"][4]) + _lines(n_second))


def _quote_block(q):
    return (_p("\u201c%s\u201d" % q["text"], size=QUOTE_PT, italic=True)
            + _p(q["from"], size=NOTE_PT, color=GREY))


def _caption(start, now):
    if start is None:
        return "%s in your first rated unit." % LEVELS[now]
    if start == now:
        return "%s from the start." % LEVELS[now]
    if now > start:
        return "Started at %s. Now at %s." % (LEVELS[start], LEVELS[now])
    return "Was at %s. Latest unit: %s." % (LEVELS[start], LEVELS[now])


# ---- Will it fit on one page? -------------------------------------------------------------
PAGE_PT = 11 * 72 - 2 * MARGIN / 20   # usable height of a Letter page
TEXT_PT = 8.5 * 72 - 2 * MARGIN / 20  # usable width
LINE_FACTOR = 1.32                     # Arial line height in a Google Doc at 1.1 spacing


def _para_height(text, st, width):
    """Wrap word by word, as the page does, with an average Arial letter width."""
    per_char = st["size"] * (0.55 if st["bold"] else 0.5)
    lines = 0
    for part in (text or " ").split("\n"):
        n, used = 1, 0.0
        for word in part.split(" "):
            w = (len(word) + 1) * per_char
            if used and used + w > width:
                n, used = n + 1, 0.0
            used += w
        lines += n
    return lines * st["size"] * LINE_FACTOR + st["top"] + st["bottom"]


def estimate_height(blocks, width=TEXT_PT):
    total = 0.0
    for block in blocks:
        if block[0] == "p":
            total += _para_height(block[1], block[2], width)
            continue
        rows, widths = block[1], block[2]
        for row in rows:
            if row.get("height"):
                total += row["height"] / 20
                continue
            total += max([estimate_height(c["blocks"], w / 20 - 4)
                          for c, w in zip(row["cells"], widths)] or [0])
    return total


# ---- The four papers ----------------------------------------------------------------------
def _aspect_rows(spec, with_start):
    groups = spec.get("aspects")
    if not groups or not isinstance(groups, list):
        raise PaperError("aspects is missing")
    # Either a flat list of aspects or a list of {"lesson": ..., "aspects": [...]} (A&P).
    if not all(isinstance(g, dict) for g in groups):
        raise PaperError("each aspect is an object with name and now")
    if all("aspects" in g for g in groups):
        if len(groups) > 2:
            raise PaperError("at most two lessons on one paper")
        bands = [(_text(g, "lesson", 12), g["aspects"]) for g in groups]
    else:
        bands = [("", groups)]
    out = []
    for lesson, aspects in bands:
        if not isinstance(aspects, list) or not 1 <= len(aspects) <= 3:
            raise PaperError("one to three critical aspects per lesson")
        stairs = []
        for a in aspects:
            name = _text(a, "name", 14)
            now = level_index(a.get("now"), name)
            start = level_index(a["first"], name) if with_start and a.get("first") else None
            stairs.append({"name": name, "now": LEVELS[now],
                           "start": None if start is None else LEVELS[start],
                           "caption": _caption(start, now) if with_start else ""})
        if lesson:
            out += _p(lesson, size=BODY_PT, color=GREY, bold=True, top=4)
        out += staircase_row(stairs)
    return out + _legend()


def render_revision(spec):
    kind = spec["type"]
    first, short = _student(spec)
    growth = kind == "growth_writing"
    heads = SECTIONS[kind]
    out = _kicker(spec) + _title(TITLES[kind].format(first=first))
    out += _sub("%s \u00b7 %s \u00b7 %s" % (_text(spec, "lesson", 12), short, _date(spec)))
    out += _head(heads[0], top=6) + _aspect_rows(spec, with_start=growth)
    out += _head(heads[1]) + _p(_text(spec, "changed" if growth else "shows",
                                      LIMITS["changed" if growth else "shows"]))
    q = _quote(spec)
    if q:
        out += _quote_block(q)
    out += _head(heads[2]) + _p(_text(spec, "question", LIMITS["question"]), bold=True)
    out += _lines(_FIT["question"])
    return out + _reflection()


def _units_staircases(spec):
    """growth-page-staircase.md: three staircases from the unit levels."""
    units = spec.get("units") or []
    if not isinstance(units, list) or not all(isinstance(u, dict) for u in units):
        raise PaperError("units is a list of objects")
    rated = []
    for u in units:
        if not isinstance(u.get("science", []), list):
            raise PaperError("a unit's science is a list")
        for item in u.get("science", []):
            _text(item, "idea", 12, required=False)
        science = [s for s in u.get("science", []) if _is_level(s.get("level"))]
        writing = {k: u.get(k) for k in ("explaining", "evidence") if _is_level(u.get(k))}
        if science or writing:
            rated.append((u, science, writing))

    def split(level):
        parts = [p.strip() for p in str(level).split("\u2192")]
        return level_index(parts[0], "level"), level_index(parts[-1], "level")

    def unit_level(u, science, writing, track, first):
        if track == "Science ideas":
            if not science:
                return None
            vals = sorted(split(s["level"])[0 if first else 1] for s in science)
            return vals[(len(vals) - 1) // 2]
        key = "explaining" if track == "Explaining" else "evidence"
        return split(writing[key])[0 if first else 1] if key in writing else None

    stairs = []
    for track in ("Science ideas", "Explaining", "Using evidence"):
        seq = [(u, s, w) for u, s, w in rated if unit_level(u, s, w, track, True) is not None]
        if not seq:
            stairs.append({"name": track, "now": None, "caption": "Not rated yet."})
            continue
        now = unit_level(*seq[-1], track, False)
        start = unit_level(*seq[0], track, True) if len(seq) > 1 else None
        caption = _caption(start, now)
        last_u, last_s, _ = seq[-1]
        if track == "Science ideas" and now < 3 and any(split(s["level"])[1] > now
                                                         for s in last_s):
            caption += " One idea already went further."
        stairs.append({"name": track, "now": LEVELS[now],
                       "start": None if start is None else LEVELS[start], "caption": caption})
    return rated, stairs


def _is_level(value):
    if not value:
        return False
    parts = [p.strip().lower() for p in str(value).split("\u2192")]
    return all(p in LEVEL_ALIASES for p in parts)


def render_growth(spec):
    first, short = _student(spec)
    heads = SECTIONS["growth"]
    rated, stairs = _units_staircases(spec)
    out = _kicker(spec)
    unrated = _text(spec, "unrated_line", 30, required=False)
    if not rated:
        out += _title(NO_RATING_TITLE.format(first=first)) + _sub("%s \u00b7 %s" % (short,
                                                                                     _date(spec)))
        out += _head(heads[1], top=6)
        if unrated:
            out += _p(unrated, size=NOTE_PT, color=GREY)
        out += _p(NO_RATING_NOW) + _head(heads[3]) + _p(NO_RATING_NEXT)
        return out + _reflection()
    out += _title(TITLES["growth"].format(first=first)) + _sub("%s \u00b7 %s" % (short,
                                                                                  _date(spec)))
    out += _head(heads[0], top=6) + _p(_strongest(rated))
    shown = [s for s in stairs if s["now"]]
    out += _head(heads[1]) + staircase_row(shown) + _legend()
    for s in stairs:
        if not s["now"]:
            out += _p("%s: not rated yet." % s["name"], size=NOTE_PT, color=GREY)
    if unrated:
        out += _p(unrated, size=NOTE_PT, color=GREY)
    q = _quote(spec)
    if q:
        out += _head(heads[2]) + _quote_block(q)
    order = {"Using evidence": 0, "Explaining": 1, "Science ideas": 2}
    lowest = min(shown, key=lambda s: (LEVELS.index(s["now"]), order[s["name"]]))
    move, starter = NEXT_STEPS[lowest["name"]]
    out += _head(heads[3]) + _p(move) + _p("Try this: \u201c%s\u201d" % starter, bold=True)
    return out + _reflection()


def _strongest(rated):
    best = None  # (level, unit index, track rank, words, is_skill)
    for ui, (u, science, writing) in enumerate(rated):
        for s in science:
            lvl = level_index(str(s["level"]).split("\u2192")[-1], "level")
            cand = (lvl, ui, 1, s.get("idea") or "this idea", False)
            best = max(best, cand, key=lambda c: c[:3]) if best else cand
        for rank, key, words in ((0.5, "explaining", "explaining your thinking"),
                                 (0.4, "evidence", "using evidence")):
            if key in writing:
                lvl = level_index(str(writing[key]).split("\u2192")[-1], "level")
                cand = (lvl, ui, rank, words, True)
                best = max(best, cand, key=lambda c: c[:3]) if best else cand
    lvl, _, _, words, skill = best
    return "Your strongest %s so far is %s. You reached %s on it." % (
        "skill" if skill else "idea", words, LEVELS[lvl])


def render_copy_report(spec):
    first, short = _student(spec)
    heads = SECTIONS["copy_report"]
    seen, todo = spec.get("seen") or [], spec.get("do") or []
    if not 1 <= len(seen) <= 4 or not 1 <= len(todo) <= 3:
        raise PaperError("a Copy Report has 1 to 4 'seen' lines and 1 to 3 'do' lines")
    out = _kicker(spec) + _title(TITLES["copy_report"].format(first=first))
    out += _sub("%s \u00b7 %s \u00b7 %s" % (_text(spec, "lesson", 12), short, _date(spec)))
    out += _p(NOT_ACCUSING, size=NOTE_PT, color=GREY)
    out += _head(heads[0], top=6)
    for line in seen:
        out += _p(_text({"seen": line}, "seen", LIMITS["seen"]))
    out += _head(heads[1])
    for line in todo:
        out += _p(_text({"do": line}, "do", LIMITS["do"]))
    out += _p(RULE_25, size=NOTE_PT, color=GREY, top=6)
    out += _head(heads[2]) + _p(RESPOND, size=NOTE_PT, color=GREY, italic=True) + _lines(3)
    return out


RENDER = {"revision": render_revision, "growth_writing": render_revision,
          "growth": render_growth, "copy_report": render_copy_report}
ALLOWED_KEYS = {"type", "course", "section", "student", "lesson", "date", "aspects", "shows",
                "changed", "quote", "question", "units", "unrated_line", "seen", "do"}


def render_body(spec):
    if not isinstance(spec, dict):
        raise PaperError("a paper is one JSON object")
    if spec.get("type") not in TYPES:
        raise PaperError("type must be one of %s" % ", ".join(TYPES))
    extra = set(spec) - ALLOWED_KEYS
    if extra:
        raise PaperError("unknown keys: %s" % ", ".join(sorted(extra)))
    if spec["type"] == "growth" and not spec.get("course"):
        raise PaperError("course is missing")
    pages = 1
    try:
        for level in FIT_LEVELS:
            _FIT.update(level)
            blocks = RENDER[spec["type"]](spec)
            if estimate_height(blocks) <= pages * PAGE_PT:
                return blocks
    finally:
        _FIT.update(FIT_LEVELS[0])
    raise PaperError("too long for one page; shorten the longest text (shows, changed, "
                     "question or quote)")


# ---- .docx writer (standard library only) ---------------------------------------------------
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


CONTROL = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]")


def _x(text):
    return html.escape(CONTROL.sub(" ", text), quote=False)


def _p_xml(text, st, page_break=False, center=False):
    ppr = '<w:spacing w:before="%d" w:after="%d" w:line="264" w:lineRule="auto"/>' % (
        st["top"] * 20, st["bottom"] * 20)
    if page_break:
        ppr = "<w:pageBreakBefore/>" + ppr
    if center:
        ppr += '<w:jc w:val="center"/>'
    rpr = ('<w:rFonts w:ascii="{f}" w:hAnsi="{f}" w:cs="{f}" w:eastAsia="{f}"/>'.format(f=FONT)
           + ("<w:b/>" if st["bold"] else "") + ("<w:i/>" if st["italic"] else "")
           + '<w:color w:val="%s"/>' % st["color"].lstrip("#")
           + '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (st["size"] * 2, st["size"] * 2))
    run = '<w:r><w:rPr>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, _x(text))
    return "<w:p><w:pPr>%s</w:pPr>%s</w:p>" % (ppr, run if text else "")


def _blocks_xml(blocks, first_break=False, center=False):
    out, pending_break = [], first_break
    for block in blocks:
        if block[0] == "p":
            out.append(_p_xml(block[1], block[2], page_break=pending_break, center=center))
        else:
            if pending_break:
                out.append(_p_xml("", {"size": 2, "color": INK, "bold": False, "italic": False,
                                       "top": 0, "bottom": 0}, page_break=True))
            out.append(_table_xml(block[1], block[2]))
        pending_break = False
    return "".join(out)


NO_BORDERS = "".join('<w:%s w:val="nil"/>' % side
                     for side in ("top", "left", "bottom", "right", "insideH", "insideV"))


def _table_xml(rows, widths):
    grid = "".join('<w:gridCol w:w="%d"/>' % w for w in widths)
    tbl = ('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/>'
           '<w:tblBorders>%s</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="40" w:type="dxa"/>'
           '<w:right w:w="40" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>%s</w:tblGrid>'
           % (sum(widths), NO_BORDERS, grid))
    for row in rows:
        trpr = ""
        if row.get("height"):
            trpr = '<w:trPr><w:trHeight w:val="%d" w:hRule="exact"/></w:trPr>' % row["height"]
        tbl += "<w:tr>%s" % trpr
        for width, cell in zip(widths, row["cells"]):
            tcpr = '<w:tcW w:w="%d" w:type="dxa"/>' % width
            if cell.get("shade"):
                # A white edge between steps keeps them reading as separate blocks.
                tcpr += ('<w:tcBorders><w:left w:val="single" w:sz="24" w:color="FFFFFF"/>'
                         '<w:right w:val="single" w:sz="24" w:color="FFFFFF"/></w:tcBorders>'
                         '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
                         % cell["shade"].lstrip("#"))
            tcpr += '<w:vAlign w:val="%s"/>' % cell.get("valign", "bottom")
            body = _blocks_xml(cell["blocks"], center=cell.get("center", False))
            if not body.endswith("</w:p>"):
                body += "<w:p/>"  # every cell must end with a paragraph
            tbl += "<w:tc><w:tcPr>%s</w:tcPr>%s</w:tc>" % (tcpr, body)
        tbl += "</w:tr>"
    return tbl + "</w:tbl>"


def docx_bytes(papers):
    """papers: list of block lists, one per paper. Each paper starts on a new page."""
    # Google's .docx import misplaces pageBreakBefore, so each paper after the first starts
    # after an explicit page break run (tried both on 2026-12-21; this one keeps every line).
    brk = ('<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/>'
           '</w:pPr><w:r><w:rPr><w:sz w:val="2"/></w:rPr><w:br w:type="page"/></w:r></w:p>')
    body = brk.join(_blocks_xml(blocks) for blocks in papers)
    sect = ('<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="{m}" w:right="{m}" '
            'w:bottom="{m}" w:left="{m}" w:header="720" w:footer="720" w:gutter="0"/>'
            '</w:sectPr>').format(m=MARGIN)
    document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document %s>'
                '<w:body>%s%s</w:body></w:document>' % (W, body, sect))
    files = {
        "[Content_Types].xml": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.'
            'openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType='
            '"application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" '
            'ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType='
            '"application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
            '</Types>'),
        "_rels/.rels": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://'
            'schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type='
            '"http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
            'Target="word/document.xml"/></Relationships>'),
        "word/document.xml": document,
    }
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 21, 0, 0, 0))
            z.writestr(info, data)
    return buf.getvalue()


def render_docx(spec):
    return docx_bytes([render_body(spec)])


KICKER_RE = re.compile(r"^[^\n\u00b7]+ \u00b7 (REVISION PAPER|GROWTH AND WRITING|MY GROWTH|"
                       r"COPY REPORT)[ \t]*$", re.M)


# ---- Readback check -----------------------------------------------------------------------
def check_text(text):
    """Check a saved Doc's plain-text export: one or more papers, each in the one format.

    Returns a list of problems; an empty list means every paper matches."""
    text = text.replace("\ufeff", "").replace("\u2019", "'").replace("\r", "")
    problems = []
    if STALE_LEVELS.search(text):
        problems.append("old level words with dots still present")
    for word in STALE:
        if re.search(r"^[#*\s]*" + re.escape(word), text, re.M):
            problems.append("old format line still present: %r" % word)
    kickers = list(KICKER_RE.finditer(text))
    if not kickers:
        return problems + ["no paper kicker found (e.g. 'A2 FORENSICS \u00b7 REVISION PAPER')"]
    if text[:kickers[0].start()].strip():
        problems.append("text before the first paper's kicker: %r"
                        % text[:kickers[0].start()].strip()[:60])
    by_word = {v: k for k, v in KICKER_WORD.items()}
    for n, m in enumerate(kickers):
        kind = by_word[m.group(1)]
        end = kickers[n + 1].start() if n + 1 < len(kickers) else len(text)
        page = text[m.end():end]
        title = page.strip().splitlines()[0] if page.strip() else ""
        titles = [TITLES[kind]] + ([NO_RATING_TITLE] if kind == "growth" else [])
        if not any(re.fullmatch(t.format(first=r".+?"), title.strip()) for t in titles):
            problems.append("paper %d: title %r is not the %s title" % (n + 1, title, kind))
        heads = [h for h in SECTIONS[kind] if h not in OPTIONAL[kind]]
        if kind == "growth" and "here is where your growth starts" in title:
            heads = ["Where you are now", "Your next step"] + SECTIONS[kind][4:]
        pos = 0
        for h in heads:
            i = page.find(h, pos)
            if i < 0:
                problems.append("paper %d (%s): section %r missing or out of order"
                                % (n + 1, kind, h))
            else:
                pos = i + len(h)
    return problems


# ---- Files --------------------------------------------------------------------------------
def _inside_git(path):
    d = os.path.dirname(os.path.realpath(path))
    while True:
        if os.path.exists(os.path.join(d, ".git")):
            return True
        parent = os.path.dirname(d)
        if parent == d:
            return False
        d = parent


def _write(path, data):
    if _inside_git(path):
        raise PaperError("refusing to write %s inside a Git checkout; use private scratch" % path)
    if not path.endswith(".docx"):
        raise PaperError("the output file name must end in .docx")
    with open(path, "wb") as fh:
        fh.write(data)


def _load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main(argv):
    if len(argv) >= 3 and argv[0] == "render":
        spec = _load(argv[1])
        _write(argv[2], render_docx(spec))
        print(doc_title(spec))
    elif len(argv) >= 3 and argv[0] == "packet":
        specs = [_load(p) for p in argv[2:]]
        _write(argv[1], docx_bytes([render_body(s) for s in specs]))
        print("%d papers" % len(specs))
    elif len(argv) == 2 and argv[0] == "check":
        with open(argv[1], encoding="utf-8") as fh:
            text = fh.read()
        problems = check_text(text)
        for p in problems:
            print(p)
        n = len(KICKER_RE.findall(text.replace("\ufeff", "").replace("\r", "")))
        print("OK: %d papers" % n if not problems else "%d problems" % len(problems))
        return 1 if problems else 0
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (PaperError, OSError, ValueError) as err:
        print("refused: %s" % err, file=sys.stderr)
        sys.exit(1)
