#!/usr/bin/env python3
"""Render a one-page Copy Report PDF from JSON.
Retired for student papers on 2026-12-21: every student paper is made with paper.py
(../reference/paper-template.md). Kept for its tests and for history.


A Copy Report tells a student, without accusing them, what the teacher noticed:
wording that matches another student's word for word, or more of their wording
than the 25% rule allows coming from AI or another source. It never names the
other student. See SKILL.md, "Copy Report".

JSON fields:
  kicker   e.g. "A3 FORENSICS | COPY REPORT"
  name     "First L."
  lesson   e.g. "Blood Evidence Part 1 Notes"
  date     "YYYY-MM-DD"
  seen     list of 1-4 plain sentences: what was noticed, where (slide or question)
  do       list of 1-3 plain sentences: what to do next

Usage: copy_report.py report.json "YYYY-MM-DD COPY REPORT <lesson> <First L>.pdf"
"""
import json
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

INK, MUTED, RULE = colors.HexColor("#1f2d3d"), colors.HexColor("#5b6b7c"), colors.HexColor("#c9d6e3")
base = ParagraphStyle("base", fontName="Helvetica", fontSize=11, leading=15, textColor=INK, alignment=TA_LEFT)
kicker = ParagraphStyle("kicker", parent=base, fontName="Helvetica-Bold", fontSize=8, textColor=MUTED)
title = ParagraphStyle("title", parent=base, fontName="Helvetica-Bold", fontSize=20, leading=24)
sub = ParagraphStyle("sub", parent=base, fontSize=9, textColor=MUTED)
head = ParagraphStyle("head", parent=base, fontName="Helvetica-Bold", fontSize=12, spaceBefore=10, spaceAfter=4)

NOT_ACCUSING = ("This is not an accusation. It tells you what I noticed in your work, "
                "so you know I see it and can show me your own thinking.")
AI_RULE = ("The 25% rule: you may use AI or other sources to find information, but no more "
           "than 25% of your words can come from them. The rest must be your own words.")
REQUIRED = ("kicker", "name", "lesson", "date", "seen", "do")


class ReportError(ValueError):
    pass


def check(d):
    for k in REQUIRED:
        if not d.get(k):
            raise ReportError("missing %s" % k)
    if not 1 <= len(d["seen"]) <= 4:
        raise ReportError("seen needs 1-4 sentences")
    if not 1 <= len(d["do"]) <= 3:
        raise ReportError("do needs 1-3 sentences")


def build(d, out):
    check(d)
    p = lambda t, s=base: Paragraph(escape(t), s)
    story = [p(d["kicker"], kicker), Spacer(1, 4), p(d["name"], title),
             p("%s | %s" % (d["lesson"], d["date"]), sub), Spacer(1, 10), p(NOT_ACCUSING),
             p("1  WHAT I NOTICED", head)]
    story += [p("• " + s) for s in d["seen"]]
    story += [p("2  WHAT TO DO", head)]
    story += [p("• " + s) for s in d["do"]]
    story += [Spacer(1, 6), p(AI_RULE), p("3  YOUR RESPONSE", head),
              p("Write one or two sentences in your own words, then hand this page back to me.", sub)]
    box = Table([[""]], colWidths=[7 * inch], rowHeights=[2.2 * inch])
    box.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, RULE)]))
    story.append(box)
    doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=0.75 * inch, rightMargin=0.75 * inch,
                            topMargin=0.75 * inch, bottomMargin=0.75 * inch,
                            title="Copy Report", author="Dr. V")
    doc.build(story)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        build(json.load(f), sys.argv[2])
