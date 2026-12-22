"""Write Revision Paper text through the Anthropic Message Batches API (half price).

Candidate only (2026-12-04). Not part of any scheduled run until Katherine says yes.

Three commands:

  estimate MANIFEST                     offline token and cost estimate, sends nothing
  submit   MANIFEST --state STATE       sends one batch, saves its id in STATE
  collect  MANIFEST --state STATE --out DIR [--wait SECONDS]
                                        reads the batch, checks every paper, writes
                                        render-ready report JSON for the ones that pass,
                                        sends the failures to the next model, and writes
                                        DIR/summary.json with counts and the real cost;
                                        its "runs_row" gives the Route and Estimated cost
                                        cells for the run's row in the Runs tab

MANIFEST is private (it holds names). It lives outside any Git checkout, like
everything this script writes. One entry per paper:

  {"papers": [{
     "paper_id": "any private id", "course": "Biology", "lesson": "Cycle 05 Cells",
     "date": "YYYY-MM-DD", "display_name": "Sam R.", "kicker": "BIOLOGY / REVISION",
     "aspects": ["exact aspect name", ...],
     "answers": [{"code": "NOTES:05:CA1", "aspect": "exact aspect name",
                  "question": "the slide's question", "answer": "the student's text"}]}]}

What is sent to the API: course, lesson, aspect names, questions, codes and the
answers, with the student's first name blanked out of the answers. Never the
name, date, paper_id, section or any ID; requests are numbered p0001, p0002...

Papers use the lesson_onepage layout (Biology, Forensics). A&P's lessons_grouped
papers stay on the existing route.
"""
import argparse
import copy
import hashlib
import json
import os
import re
import sys
import time
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYSTEM_PROMPT = (HERE.parent / "reference" / "batch-feedback-system.md").read_text(encoding="utf-8")

LEVELS = ["Beginning", "Developing", "Proficient", "Extending", "Evidence unavailable"]
DEFAULT_MODELS = ["claude-sonnet-5-6"]  # Katherine, 2026-12-22: "move anyway to 5.6"
# USD per million tokens, standard price (claude-api skill, cached 2026-11-03).
# Batches are half price. Cache writes cost 1.25x input; cache reads are listed.
PRICES = {
    "claude-haiku-5-5": {"in": 0.10, "out": 0.50, "cache_read": 0.01},
    "claude-sonnet-5-5": {"in": 2.00, "out": 10.00, "cache_read": 0.10},
    "claude-sonnet-5-6": {"in": 2.00, "out": 10.00, "cache_read": 0.10},
    "claude-opus-5-5": {"in": 4.00, "out": 20.00, "cache_read": 0.20},
}
BATCH_DISCOUNT = 0.5
BANNED = ["genuine", "genuinely", "crucial", "delve", "dive", "unpack", "journey",
          "great job", "awesome", "amazing"]
STUDENT_TEXT_FORBIDDEN = ["ai", "artificial intelligence", "chatgpt", "copied", "copying",
                          "cheat", "cheating", "grade", "graded", "score"]
DASHES = re.compile(r"[‒–—―]| -- | - ")

SCHEMA = {
    "type": "object",
    "properties": {
        "aspects": {"type": "array", "items": {
            "type": "object",
            "properties": {"name": {"type": "string"}, "level": {"type": "string", "enum": LEVELS},
                           "evidence": {"type": "string"}},
            "required": ["name", "level", "evidence"], "additionalProperties": False}},
        "how_you_did": {"type": "string"},
        "question": {"type": "string"},
        "revision_questions": {"type": "array", "items": {
            "type": "object",
            "properties": {"code": {"type": "string"}, "question": {"type": "string"}},
            "required": ["code", "question"], "additionalProperties": False}},
        "possible_ai": {"type": "string", "enum": ["no", "maybe", "likely"]},
        "ai_reason": {"type": "string"},
        "teacher_notes": {"type": "string"},
    },
    "required": ["aspects", "how_you_did", "question", "revision_questions",
                 "possible_ai", "ai_reason", "teacher_notes"],
    "additionalProperties": False,
}


class Refused(Exception):
    pass


# ---------- privacy and paths ----------

def inside_git_checkout(path):
    folder = Path(path).resolve()
    folder = folder if folder.is_dir() else folder.parent
    for f in [folder, *folder.parents]:
        if (f / ".git").exists():
            return True
    return False


def private_path(path, what):
    if inside_git_checkout(path):
        raise Refused("%s %s is inside a Git checkout; keep student work in private storage." % (what, path))
    return Path(path)


def first_name(display_name):
    return (display_name or "").strip().split(" ")[0]


# First names that are also everyday English words. Only these get the narrower,
# capitalization-based blanking; every other name is blanked in any case.
WORD_NAMES = set("""
will may mark grace hope rose faith joy june april august summer autumn sky chase hunter
bill art jack ray dawn max bob sue pat rob drew lane reed rich frank sterling page
holly ivy lily daisy iris violet jade amber ruby pearl crystal honey star storm rain
river brook ocean forest stone wade gray grey penny buddy angel destiny harmony
patience charity justice royal king prince major hero sunny cherry hazel olive
rocky dash ace sage glen dale cliff guy chance chip dusty bud mason miles
""".split())

SENTENCE_START = re.compile(r"(?:^|[.!?:;]\s+|\n\s*|[\"'(]\s*)$")


def name_spots(text, name):
    """Where the student's first name stands as a name, not as an ordinary word.

    Most names are blanked in any case ("avery thinks" too). Names in WORD_NAMES,
    like Will, May, Mark or Grace, are also words, so for them only the name as written
    (capitalized, or in capitals) counts. At the start of a sentence a capital is no
    sign, so there it counts unless the same word turns up in lower case in TEXT,
    which shows it is a word this text uses ("Will the cell ... it will divide").
    """
    if not name or len(name) < 2:
        return []
    if name.lower() not in WORD_NAMES:
        # An ordinary name: every copy, in any case, is the name.
        return [m.span() for m in re.finditer(r"(?i)\b%s\b" % re.escape(name), text)]
    word_also = re.search(r"\b%s\b" % re.escape(name.lower()), text) is not None
    spots = []
    for m in re.finditer(r"\b(%s|%s)\b" % (re.escape(name), re.escape(name.upper())), text):
        at_start = SENTENCE_START.search(text[:m.start()]) is not None
        if not at_start or not word_also:
            spots.append(m.span())
    return spots


def blank_name(text, name):
    for a, b in reversed(name_spots(text, name)):
        text = text[:a] + "[name]" + text[b:]
    return text


def norm(text):
    return re.sub(r"\s+", " ", (text or "").replace("’", "'").replace("“", '"')
                  .replace("”", '"')).strip().lower()


def is_blank(answer):
    return not norm(answer) or norm(answer) in {"(blank)", "n/a", "."}


# Not an answer (Katherine, 2026-12-17: "tell them why an answer was not accepted and idk counts
# as a no answer"; SKILL.md, not-an-answer-2026-12-17): "idk", "I don't know" and the like, or the
# question pasted back with nothing else. Same word list and pasted-question test as
# not_an_answer in skills/grading-manager/scripts/revision_scores.py (a test checks they agree).
# Such an answer goes to the API as (blank), so it is rated like a blank, and its slide gets the
# note below in place of a revision question: it says why the answer was not accepted and asks
# for one in the student's own words, with no quote of the pasted question. A paper never names
# the student, so the note leaves out the first name a Slides comment or Lesson Host note starts with.
NO_ANSWER_WORDS = {"idk", "i dk", "i dont know", "i do not know", "dont know", "do not know",
                   "no idea", "i have no idea", "not sure", "im not sure", "i am not sure",
                   "dunno", "i dunno", "no clue"}
NOT_AN_ANSWER_NOTES = {
    "pasted": "Your answer repeats the question, so it doesn't count yet. Can you answer it in your own words?",
    "idk": "Saying you don't know doesn't count as an answer yet. Can you answer in your own words?",
}


def _norm_words(text):
    text = str(text or "").lower()
    for mark in ("\u2019", "\u2018", "\u02bc", "`", "'"):
        text = text.replace(mark, "")
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text).split())


def not_an_answer(answer, *questions):
    """True when the answer is only "idk" and the like, or the question pasted back."""
    words = _norm_words(answer)
    if not words:
        return False  # a blank is blank, handled as no text
    if words in NO_ANSWER_WORDS:
        return True
    for question in questions:
        q = _norm_words(question)
        # A pasted question adds no word the question lacks, so a filled-in
        # blank or a "Yes, ..." answer keeps its credit.
        if (len(q) >= 12 and set(words.split()) <= set(q.split())
                and SequenceMatcher(None, words, q).ratio() >= 0.9):
            return True
    return False


def not_an_answer_note(a):
    """The note for manifest answer A when it is not an answer; "" for any other answer."""
    if _norm_words(a.get("answer")) in NO_ANSWER_WORDS:
        return NOT_AN_ANSWER_NOTES["idk"]
    return NOT_AN_ANSWER_NOTES["pasted"] if not_an_answer(a.get("answer"), a.get("question") or "") else ""


def no_answer(a):
    """Blank or not an answer: rated Evidence unavailable, and the model writes it no revision question."""
    return is_blank(a.get("answer")) or not_an_answer(a.get("answer"), a.get("question") or "")


# ---------- requests ----------

def load_manifest(path):
    data = json.loads(private_path(path, "Manifest").read_text(encoding="utf-8"))
    papers = data["papers"]
    for i, p in enumerate(papers):
        for key in ("paper_id", "course", "lesson", "date", "display_name", "aspects", "answers"):
            if key not in p:
                raise Refused("Paper %d is missing %s." % (i + 1, key))
        for a in p["answers"]:
            if a.get("aspect") not in p["aspects"]:
                raise Refused("Paper %d: answer %s names an aspect not in its aspect list."
                              % (i + 1, a.get("code")))
    return papers


def custom_ids(papers):
    return {"p%04d" % (i + 1): p for i, p in enumerate(papers)}


def lesson_block(p):
    lines = ["COURSE: %s" % p["course"], "LESSON: %s" % p["lesson"], "CRITICAL ASPECTS, in order:"]
    lines += ["- %s" % a for a in p["aspects"]]
    lines.append("RESPONSE QUESTIONS:")
    for a in p["answers"]:
        lines.append("[%s] aspect: %s | question: %s" % (a["code"], a["aspect"], a.get("question", "")))
    return "\n".join(lines)


def student_block(p):
    name = first_name(p["display_name"])
    lines = ["THIS STUDENT'S ANSWERS:"]
    for a in p["answers"]:
        text = blank_name(a.get("answer") or "", name).strip()
        lines.append("[%s] %s" % (a["code"], "(blank)" if no_answer(a) else text))
    return "\n".join(lines)


def answered_codes(p):
    """The codes with a real answer: each gets a revision question from the model."""
    return [x["code"] for x in p["answers"] if not no_answer(x)]


def question_key(code, i):
    return ("q%d_%s" % (i + 1, re.sub(r"[^A-Za-z0-9_-]", "_", str(code))))[:64]


def schema_for(p):
    """revision_questions has a required field for every code in the lesson block, so a reply
    cannot leave a slide out; the field is empty for a blank answer. Papers with the same lesson
    block share one schema, which keeps the prompt cache (a change of format starts it again)."""
    if not p["answers"]:
        return SCHEMA
    s = copy.deepcopy(SCHEMA)
    props = {question_key(a["code"], i): {"type": "string", "description":
                                          "Revision question for [%s]: one question under 30 words, ending with a "
                                          "question mark. Empty when the answer for [%s] is (blank)." % (a["code"], a["code"])}
             for i, a in enumerate(p["answers"])}
    s["properties"]["revision_questions"] = {
        "type": "object", "description": "One revision question for each answered code, named for its code.",
        "properties": props, "required": list(props), "additionalProperties": False}
    return s


def request_params(p, model):
    return {
        "model": model,
        "max_tokens": 12000,  # room for Sonnet 5.6 adaptive thinking (2026-12-22)
        "output_config": {"effort": "low", "format": {"type": "json_schema", "schema": schema_for(p)}},
        "system": [
            {"type": "text", "text": SYSTEM_PROMPT, "cache_control": {"type": "ephemeral"}},
            {"type": "text", "text": lesson_block(p), "cache_control": {"type": "ephemeral"}},
        ],
        "messages": [{"role": "user", "content": student_block(p)}],
    }


def build_requests(id_map, model, only=None):
    # Same-lesson papers sit next to each other so the lesson block is read from cache.
    ids = sorted((only or id_map.keys()), key=lambda c: (id_map[c]["course"], id_map[c]["lesson"], c))
    return [{"custom_id": c, "params": request_params(id_map[c], model)} for c in ids]


# ---------- checks ----------

def words(text):
    return len(re.findall(r"[\w']*\w[\w']*", text or ""))


# ---------- tidying a reply (same as sftTidy_ in apps-script/SlidesFeedbackTest.gs) ----------
# Before the checks: the revision questions for answered slides go back to a list in slide order;
# a quote that is the student's words in the same order, but for case, punctuation or a small
# spelling slip (one letter) in a word of four or more letters, is replaced by the student's exact
# words there, cut to 25 words; and a last sentence, or its part after the last comma, that starts
# like a question (What, Why, How, Do you...) but ends in a full stop gets its question mark.
# "What you wrote...", "When you test it..." and "If..." are not questions by their start. A quote with a word added, missing or moved stays as
# written, and the checks catch it.

def _tok(t):
    return re.sub(r"[^\w]", "", norm(t))


def _lev(a, b):
    """Edits between two words, a swap of two neighbouring letters counting as one."""
    d = [[i] + [0] * len(b) for i in range(len(a) + 1)]
    d[0] = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[len(a)][len(b)]


def _same_word(a, b):
    if a == b:
        return True
    if min(len(a), len(b)) < 4:
        return False
    return abs(len(a) - len(b)) <= 1 and _lev(a, b) <= 1


def fit_evidence(ev, answers):
    nev = norm(ev)
    if not nev:
        return ev
    if any(nev in norm(x) for x in answers) and words(ev) <= 25:
        return ev
    et = [t for t in (_tok(x) for x in nev.split(" ")) if t]
    if not et:
        return ev
    for x in answers:
        toks = (x or "").split()
        at = [i for i, t in enumerate(toks) if _tok(t)]
        keys = [_tok(toks[i]) for i in at]
        for i in range(len(keys) - len(et) + 1):
            if all(_same_word(keys[i + j], et[j]) for j in range(len(et))):
                span = toks[at[i]:at[i + len(et) - 1] + 1]
                while len(span) > 1 and words(" ".join(span)) > 25:
                    span = span[:-1]
                return " ".join(span)
    return ev


# A question opener: what, how, which, who or whose not followed by a subject ("What you wrote...",
# "How the drop..."); why, where or when followed by a helping verb or "not" ("When the stain
# dries, ..." is not a question); or a helping verb followed by a subject. The part after a
# sentence's last comma counts only when it opens with a wh-word and a helping verb, with at most
# one word between them (exactly one after which, who or whose), or "how many/much/long/far/often".
# Same rule as SlidesFeedbackTest.gs; letters are ASCII only, as in JavaScript.
AUX = "can|could|do|does|did|is|are|was|were|would|should|will|might|may|must|has|have|had|shall"
SUBJ = "you|your|i|we|our|they|their|he|his|she|her|it|its|this|that|these|those|the|a|an|there"
HELPS = (r"|(?:can|could|does|did|is|are|was|were|would|should|will|has|had)\s+(?:you|your|it|its|this|that"
         r"|these|those|they|their|there|we|he|she|the|a|an|any|each|one|some|someone|anyone)\b"
         r"|(?:do|have)\s+(?:you|it|this|that|these|those|they|there|we|he|she)\b)")
ASKS = re.compile(r"^[\"'“‘(]*(?:(?:what|how|which|who|whose)\b(?!\s+(?:" + SUBJ + r")\b)"
                  r"|(?:why|where|when)\s+(?:" + AUX + r"|not)\b" + HELPS, re.I)
ASK_CLAUSE = re.compile(r"^[\"'“‘(]*(?:(?:what|why|how|where|when)\s+"
                        r"(?:(?!(?:" + SUBJ + r")\b)(?-i:[A-Za-z'])+\s+)?(?:" + AUX + r")\b"
                        r"|(?:which|who|whose)\s+(?!(?:" + SUBJ + "|" + AUX + r")\b)(?-i:[A-Za-z'])+\s+(?:" + AUX + r")\b"
                        r"|how\s+(?:many|much|long|far|often)\b" + HELPS, re.I)
QEND = re.compile(r"\?[\"'”’)]*$")


def fix_ask(q):
    s = (q or "").strip()
    if not s or QEND.search(s):
        return s
    last = re.split(r"[.!?][\"'”’)]*\s+", s)[-1]
    ask = ASKS.search(last) or ("," in last and ASK_CLAUSE.search(last[last.rindex(",") + 1:].strip()))
    return re.sub(r"[.!]*$", "", s) + "?" if ask else s


def tidy(p, out):
    out = copy.deepcopy(out or {})
    rq = out.get("revision_questions")
    if isinstance(rq, dict):
        # A slide whose answer is not an answer gets the not-an-answer note, whatever the reply holds.
        out["revision_questions"] = [
            {"code": x["code"], "question": not_an_answer_note(x) or rq[question_key(x["code"], i)]}
            for i, x in enumerate(p["answers"])
            if not_an_answer_note(x) or (not is_blank(x.get("answer")) and question_key(x["code"], i) in rq)]
    name = first_name(p["display_name"])
    for a in out.get("aspects") or []:
        if (isinstance(a, dict) and a.get("level") != "Evidence unavailable"
                and isinstance(a.get("evidence"), str) and a["evidence"]):
            answers = [blank_name(x.get("answer") or "", name) for x in p["answers"] if x["aspect"] == a.get("name")]
            a["evidence"] = fit_evidence(a["evidence"], answers)
    if isinstance(out.get("question"), str):
        out["question"] = fix_ask(out["question"])
    for r in out.get("revision_questions") or []:
        if isinstance(r, dict) and isinstance(r.get("question"), str):
            r["question"] = fix_ask(r["question"])
    return out


def check_paper(p, out):
    """Return a list of problems; an empty list means the paper can be rendered."""
    problems = []
    name = first_name(p["display_name"])
    by_aspect = {a: [x for x in p["answers"] if x["aspect"] == a] for a in p["aspects"]}
    got = [a["name"] for a in out.get("aspects", [])]
    if got != list(p["aspects"]):
        problems.append("aspect names or order differ from the deck")
    for a in out.get("aspects", []):
        answers = by_aspect.get(a["name"], [])
        all_blank = all(no_answer(x) for x in answers)
        quotes = [blank_name(x.get("answer") or "", name) for x in answers if not no_answer(x)]
        if a["level"] not in LEVELS:
            problems.append("level outside the scale")
        elif all_blank and a["level"] != "Evidence unavailable":
            problems.append("blank aspect rated %s" % a["level"])
        elif not all_blank and a["level"] == "Evidence unavailable":
            problems.append("answered aspect marked Evidence unavailable")
        if a["level"] != "Evidence unavailable":
            if not a.get("evidence") or not any(norm(a["evidence"]) in norm(x) for x in quotes):
                problems.append("evidence is not the student's own words")
            elif words(a["evidence"]) > 25:
                problems.append("evidence over 25 words")
    if words(out.get("how_you_did")) > 60:
        problems.append("how_you_did over 60 words")
    q = (out.get("question") or "").strip()
    if not QEND.search(q) or words(q) > 35:
        problems.append("question must be one question under 35 words")
    answered = [x["code"] for x in p["answers"] if not is_blank(x.get("answer"))]
    rq = out.get("revision_questions", [])
    if [r["code"] for r in rq] != answered:
        problems.append("revision questions do not match the answered slides")
    notes = {x["code"]: not_an_answer_note(x) for x in p["answers"]}
    for r in rq:
        if not QEND.search(r["question"].strip()) or words(r["question"]) > 30:
            problems.append("revision question for %s must be one question under 30 words" % r["code"])
        if notes.get(r["code"]) and r["question"] != notes[r["code"]]:
            problems.append("%s is not an answer and needs the not-an-answer note" % r["code"])
    student_text = " ".join([out.get("how_you_did", ""), q] + [r["question"] for r in rq])
    if DASHES.search(student_text):
        problems.append("dash in student text")
    low = norm(student_text)
    for w in BANNED + STUDENT_TEXT_FORBIDDEN:
        if re.search(r"\b%s\b" % re.escape(w), low):
            problems.append("student text uses %r" % w)
    if name_spots(student_text, name):
        problems.append("student text names the student")
    return sorted(set(problems))


def render_ready(p, out):
    """The report JSON render.py takes, plus the extra parts it ignores."""
    return {
        "type": "revision",
        "layout": "lesson_onepage",
        "kicker": p.get("kicker") or "%s / REVISION" % p["course"].upper(),
        "name": p["display_name"],
        "lesson": p["lesson"],
        "date": p["date"],
        "aspects": [{"name": a["name"], "level": a["level"]} for a in out["aspects"]],
        "how_you_did": out["how_you_did"],
        "question": out["question"],
        "footer": "Conceptual feedback is not a grade.",
        "revision_questions": out["revision_questions"],
        "teacher_only": {"evidence": {a["name"]: a["evidence"] for a in out["aspects"]},
                         "possible_ai": out["possible_ai"], "ai_reason": out["ai_reason"],
                         "teacher_notes": out["teacher_notes"]},
    }


# ---------- cost ----------

def cost_of(model, usage, batch=True):
    pr = PRICES[model]
    m = BATCH_DISCOUNT if batch else 1.0
    return m * (usage.get("input_tokens", 0) * pr["in"]
                + usage.get("cache_creation_input_tokens", 0) * pr["in"] * 1.25
                + usage.get("cache_read_input_tokens", 0) * pr["cache_read"]
                + usage.get("output_tokens", 0) * pr["out"]) / 1e6


def estimate(papers, model, output_tokens=1500):
    """Rough, offline: about 4 characters a token. Real usage comes from collect."""
    # Each different lesson block (and so reply format) writes the cache once; papers that share
    # it read it.
    system_tokens = len(SYSTEM_PROMPT) // 4
    seen = set()
    total = {"input_tokens": 0, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0,
             "output_tokens": 0}
    for p in sorted(papers, key=lambda p: (p["course"], p["lesson"])):
        block = lesson_block(p)
        kind = "cache_read_input_tokens" if block in seen else "cache_creation_input_tokens"
        seen.add(block)
        total[kind] += system_tokens + len(block) // 4
        total["input_tokens"] += len(student_block(p)) // 4
        total["output_tokens"] += output_tokens
    return total, cost_of(model, total)


# ---------- API ----------

def client():
    import anthropic  # imported here so the tests and estimate need no SDK or key
    return anthropic.Anthropic()


def submit(api, id_map, model, only=None):
    reqs = build_requests(id_map, model, only)
    batch = api.messages.batches.create(requests=reqs)
    return {"batch_id": batch.id, "model": model, "custom_ids": [r["custom_id"] for r in reqs],
            "submitted": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def as_dict(usage):
    if usage is None:
        return {}
    if isinstance(usage, dict):
        return usage
    return {k: getattr(usage, k, 0) or 0 for k in
            ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")}


def text_of(message):
    for b in message.content:
        if getattr(b, "type", None) == "text":
            return b.text
    return ""


def manifest_digest(papers):
    return hashlib.sha256(json.dumps(papers, sort_keys=True).encode()).hexdigest()


def collect(api, id_map, state, out_dir, models, wait=0, poll=30, save=lambda state: None):
    """Read every ended batch in STATE. Returns True when nothing is left running.

    SAVE is called with STATE after each batch is read and after each retry batch is
    sent, so an interrupted wait never loses a batch id or sends a paid batch twice."""
    deadline = time.time() + wait
    results = state.setdefault("results", {})
    for b in state["batches"]:
        if b.get("read"):
            continue
        while True:
            status = api.messages.batches.retrieve(b["batch_id"]).processing_status
            if status == "ended" or time.time() >= deadline:
                break
            time.sleep(poll)
        if status != "ended":
            return False
        for r in api.messages.batches.results(b["batch_id"]):
            cid, res = r.custom_id, r.result
            if any(t.get("batch_id") == b["batch_id"] for t in results.get(cid, [])):
                continue  # already read before an interruption
            p = id_map[cid]
            entry = {"model": b["model"], "batch_id": b["batch_id"], "usage": {}, "problems": []}
            if res.type == "succeeded":
                msg = res.message
                entry["usage"] = as_dict(msg.usage)
                stop = getattr(msg, "stop_reason", None)
                if stop == "refusal":
                    entry["problems"] = ["model declined"]
                elif stop not in (None, "end_turn"):
                    entry["problems"] = ["reply cut off (%s)" % stop]
                else:
                    try:
                        out = tidy(p, json.loads(text_of(msg)))
                        entry["problems"] = check_paper(p, out)
                    except (ValueError, KeyError, TypeError):
                        entry["problems"] = ["reply was not valid JSON"]
                        out = None
                    if not entry["problems"]:
                        (out_dir / ("%s.json" % cid)).write_text(
                            json.dumps(render_ready(p, out), ensure_ascii=False, indent=1), encoding="utf-8")
            else:
                entry["problems"] = ["batch request %s" % res.type]
            results.setdefault(cid, []).append(entry)
        b["read"] = True
        save(state)
    # Failures go to the next model, once each.
    retry = {}
    for cid, tries in results.items():
        last = tries[-1]
        if last["problems"]:
            i = models.index(last["model"]) if last["model"] in models else len(models)
            if i + 1 < len(models):
                retry.setdefault(models[i + 1], []).append(cid)
    for model, cids in retry.items():
        state["batches"].append(submit(api, id_map, model, cids))
        save(state)
    if retry:
        return collect(api, id_map, state, out_dir, models, max(0, deadline - time.time()), poll, save)
    return True


def status_of(last):
    if not last:
        return "not read"
    if not last["problems"]:
        return "ready"
    if any(p in ("batch request errored", "batch request expired") for p in last["problems"]):
        return "retry"  # the API did not answer; submit again, nothing is wrong with the paper
    return "needs you"


def summary(id_map, state):
    rows, cost = [], 0.0
    for cid, p in id_map.items():
        tries = state.get("results", {}).get(cid, [])
        for t in tries:
            cost += cost_of(t["model"], t["usage"])
        last = tries[-1] if tries else None
        rows.append({"custom_id": cid, "paper_id": p["paper_id"],
                     "status": status_of(last),
                     "model": last and last["model"], "problems": last["problems"] if last else []})
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return {"counts": counts, "cost_usd": round(cost, 4),
            "cost_per_paper_usd": round(cost / max(1, len(rows)), 5), "papers": rows}


def runs_cells(s, state, finished=True):
    """The Route and Estimated cost cells for the run's own row in the Runs tab of the Grading
    Checklist (Katherine, 2026-12-21: "I'm trying to decide if the API runs are worth it").
    The cost is real: priced from the usage the API returned, never from the estimate."""
    used = []
    for b in state.get("batches", []):
        if b["model"] not in used:
            used.append(b["model"])
    ids = [b["batch_id"] for b in state.get("batches", [])]
    return {"Job": "slides_feedback_api",
            "Occurrence id": "slides_feedback_api:" + (ids[0] if ids else "none"),
            "Route": "API: %s, half-price batch" % " then ".join(used or state.get("models", [])),
            # A batch still running has not billed everything yet, so its cost is not final.
            "Estimated cost": "$%.4f" % s["cost_usd"] if finished else "unknown",
            "What failed": "" if finished else "batch still running; collect again for the real cost",
            "Batch ref": " ".join(ids)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["estimate", "submit", "collect"])
    ap.add_argument("manifest")
    ap.add_argument("--state")
    ap.add_argument("--out")
    ap.add_argument("--models", default=",".join(DEFAULT_MODELS),
                    help="first model, then the models a failed paper goes to, comma separated")
    ap.add_argument("--wait", type=int, default=0, help="seconds collect may wait for the batch")
    a = ap.parse_args(argv)
    models = [m.strip() for m in a.models.split(",") if m.strip()]
    for m in models:
        if m not in PRICES:
            raise Refused("Unknown model %s." % m)
    papers = load_manifest(a.manifest)
    id_map = custom_ids(papers)
    if a.command == "estimate":
        usage, cost = estimate(papers, models[0])
        print(json.dumps({"papers": len(papers), "model": models[0], "estimated_tokens": usage,
                          "estimated_cost_usd": round(cost, 4),
                          "per_paper_usd": round(cost / max(1, len(papers)), 5)}, indent=1))
        return 0
    if not a.state:
        raise Refused("--state is required.")
    state_path = private_path(a.state, "State file")
    if a.command == "submit":
        if state_path.exists():
            raise Refused("State file already exists; collect it or choose a new one. Nothing sent twice.")
        state = {"manifest_sha256": manifest_digest(papers), "models": models,
                 "batches": [submit(client(), id_map, models[0])]}
        state_path.write_text(json.dumps(state, indent=1), encoding="utf-8")
        print("Submitted batch %s for %d papers." % (state["batches"][0]["batch_id"], len(papers)))
        return 0
    if not a.out:
        raise Refused("--out is required.")
    out_dir = private_path(a.out, "Output folder")
    out_dir.mkdir(parents=True, exist_ok=True)
    state = json.loads(state_path.read_text(encoding="utf-8"))
    if state["manifest_sha256"] != manifest_digest(papers):
        raise Refused("The manifest changed since submit; the numbering would not match.")
    def save(s):
        state_path.write_text(json.dumps(s, indent=1), encoding="utf-8")
    done = collect(client(), id_map, state, out_dir, state["models"], a.wait, save=save)
    save(state)
    s = summary(id_map, state)
    s["runs_row"] = runs_cells(s, state, done)
    (out_dir / "summary.json").write_text(json.dumps(s, indent=1), encoding="utf-8")
    print(json.dumps({"finished": done, "counts": s["counts"], "cost_usd": s["cost_usd"],
                      "runs_row": s["runs_row"]}))
    return 0 if done else 3


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refused as e:
        print("Refused: %s" % e, file=sys.stderr)
        sys.exit(2)
