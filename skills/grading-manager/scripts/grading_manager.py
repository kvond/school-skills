#!/usr/bin/env python3
"""Grading Manager: route a piece of Loop 2 student work to its next stage.

Reads stages.json, the one source of truth for the stages, next to this
script's folder. Standard library only. No network, no school records.

  grading_manager.py next <kind> --verified <stage_id|none>
  grading_manager.py waiting-on-katherine
  grading_manager.py check
  grading_manager.py render [--stdout]

Exit codes: 0 ok; 1 check failed; 2 unknown kind or stage, or bad usage;
3 the stage is not established, so no AI proceeds on it.

Exceptions are stages Katherine owns that come up only when something goes
wrong, such as a scan page no AI could match. They sit outside the ordered
stages, so `next` never routes to one; `waiting-on-katherine` lists them.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = SKILL_DIR.parents[1]
STAGES_JSON = SKILL_DIR / "stages.json"
STAGES_MD = SKILL_DIR / "STAGES.md"
SKILL_MD = SKILL_DIR / "SKILL.md"

# Files other lanes add to this skill folder; links to them count as present.
PLANNED_FILES = {"biology-revision-path.md", "known-fixes.md", "OPEN-WORK.md"}
NOT_ESTABLISHED_LINKS = {"biology-revision-path.md", "OPEN-WORK.md"}
OWNER_KINDS = {"ai", "katherine", "lesson_host_timer", "schoology_timer"}
HANDOFF_CHANNEL = "Morning School Brief"
STAGE_KEYS = {"id", "name", "evidence", "next_action", "owner", "owner_kind",
              "destination", "verify", "receipt", "rule_link", "established",
              "not_established_note", "handoff"}
KIND_KEYS = {"id", "name", "matches", "rule_link", "stages"}
EXCEPTION_KEYS = STAGE_KEYS | {"applies_to"}
SCORE_PLACES = ("CSV Upload", "Ready batches")

EXIT_OK, EXIT_CHECK, EXIT_UNKNOWN, EXIT_NOT_ESTABLISHED = 0, 1, 2, 3


def load(path=STAGES_JSON):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def kind_by_id(data, kind_id):
    for kind in data["kinds"]:
        if kind["id"] == kind_id:
            return kind
    return None


class RouteError(Exception):
    def __init__(self, message, code):
        super().__init__(message)
        self.code = code


def next_stage(data, kind_id, verified):
    """Return (kind, stage after `verified`, or None when the kind is done).

    `verified` is a stage ID or "none". Raises RouteError for an unknown kind
    or stage, and for a verified stage that is not established.
    """
    kind = kind_by_id(data, kind_id)
    if kind is None:
        raise RouteError("Unknown kind: %s. Known kinds: %s" % (
            kind_id, ", ".join(k["id"] for k in data["kinds"])), EXIT_UNKNOWN)
    stages = kind["stages"]
    if verified in (None, "", "none"):
        return kind, stages[0]
    ids = [s["id"] for s in stages]
    if verified not in ids:
        raise RouteError("Unknown stage for %s: %s. Stages: %s" % (
            kind_id, verified, ", ".join(ids)), EXIT_UNKNOWN)
    index = ids.index(verified)
    if not stages[index]["established"]:
        raise RouteError("Stage %s is not established, so it cannot be a verified step. %s See %s" % (
            verified, stages[index]["not_established_note"], stages[index]["rule_link"]),
            EXIT_NOT_ESTABLISHED)
    if index + 1 == len(stages):
        return kind, None
    return kind, stages[index + 1]


def latest_verified(kind, visible_stage_ids):
    """The latest stage in the kind's order whose evidence is visible, or "none"."""
    latest = "none"
    for stage in kind["stages"]:
        if stage["id"] in visible_stage_ids:
            latest = stage["id"]
    return latest


def describe(kind, stage, data):
    if stage is None:
        return data["done_note"]
    lines = [
        "Kind: %s (%s)" % (kind["name"], kind["id"]),
        "Next stage: %s, %s" % (stage["id"], stage["name"]),
    ]
    if not stage["established"]:
        lines += ["Not established: %s" % stage["not_established_note"],
                  "See: %s" % stage["rule_link"],
                  "No AI proceeds on this stage."]
        return "\n".join(lines)
    lines += [
        "Owner: %s (%s)" % (stage["owner"], stage["owner_kind"]),
        "Next action: %s" % stage["next_action"],
        "Destination: %s" % stage["destination"],
        "Evidence it happened: %s shows %s" % (stage["evidence"]["where"], stage["evidence"]["proves"]),
        "Reopen to verify: %s" % stage["verify"],
        "Receipt: %s" % (stage["receipt"] or "none of its own"),
        "Rule: %s" % stage["rule_link"],
    ]
    if stage["owner_kind"] == "katherine":
        handoff = stage["handoff"]
        lines.append("Handoff for the %s: %s When: %s. Open: %s." % (
            handoff["channel"], handoff["action"], handoff["when"], handoff["link_name"]))
    return "\n".join(lines)


def waiting_on_katherine(data):
    """Every established stage Katherine owns, in file order."""
    return [(kind, stage) for kind in data["kinds"] for stage in kind["stages"]
            if stage["owner_kind"] == "katherine" and stage["established"]]


def exceptions(data):
    """Katherine's stages that come up only when something goes wrong."""
    return list(data.get("exceptions") or [])


def waiting_text(data):
    groups = []
    for kind, stage in waiting_on_katherine(data):
        handoff = stage["handoff"]
        key = (handoff["action"], handoff["when"], handoff["link_name"])
        for group in groups:
            if group["key"] == key:
                group["stages"].append(stage["id"])
                break
        else:
            groups.append({"key": key, "channel": handoff["channel"], "stages": [stage["id"]]})
    lines = ["Stages that wait on Katherine. List one in the %s only when a live record "
             "shows it is due today." % HANDOFF_CHANNEL]
    for group in groups:
        action, when, link_name = group["key"]
        lines.append("- %s When: %s. Open: %s. Stages: %s." % (
            action, when, link_name, ", ".join(group["stages"])))
    if exceptions(data):
        lines.append("Only when it comes up:")
        for item in exceptions(data):
            handoff = item["handoff"]
            lines.append("- %s When: %s Open: %s. Exception: %s." % (
                handoff["action"], handoff["when"], handoff["link_name"], item["id"]))
    return "\n".join(lines)


# Markdown rendering -------------------------------------------------------

def cell(text):
    return str(text).replace("\n", " ").replace("|", "\\|")


def render_markdown(data):
    out = [
        "<!-- Generated by scripts/grading_manager.py render from stages.json. Do not edit by hand. -->",
        "",
        "# Grading Manager stages",
        "",
        "Generated from [stages.json](stages.json) (version %s, updated %s). Do not edit this page by hand: "
        "change stages.json, then run `python3 skills/grading-manager/scripts/grading_manager.py render`." % (
            data["version"], data["updated"]),
        "",
        "Each row is one stage, in order. Find the latest stage whose evidence you can see, then do the "
        "next one only if you own it. How to use this page is in [SKILL.md](SKILL.md).",
        "",
    ]
    for kind in data["kinds"]:
        out += [
            "## %s" % kind["name"],
            "",
            "Kind `%s`. %s [Governing rule](%s)." % (kind["id"], kind["matches"], kind["rule_link"]),
            "",
            "| Stage | Evidence: where | Evidence: must show | Next action | Owner | Destination | Reopen to verify | Receipt | Rule |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for stage in kind["stages"]:
            action = stage["next_action"]
            if not stage["established"]:
                action = "**Not established.** %s" % stage["not_established_note"]
            owner = "%s (`%s`)" % (stage["owner"], stage["owner_kind"])
            out.append("| `%s` %s | %s | %s | %s | %s | %s | %s | %s | [rule](%s) |" % (
                stage["id"], cell(stage["name"]), cell(stage["evidence"]["where"]),
                cell(stage["evidence"]["proves"]), cell(action), cell(owner),
                cell(stage["destination"]), cell(stage["verify"]),
                cell(stage["receipt"] or "none"), stage["rule_link"]))
        out += ["", "After the last stage: %s" % data["done_note"], ""]
    out += [
        "## Waiting on Katherine",
        "",
        "These established stages are hers. Each goes in the %s only when a live record shows it is "
        "due; she reviews posted grades afterward, which is not a waiting stage." % HANDOFF_CHANNEL,
        "",
        "| Stage | Action | When | Open |",
        "|---|---|---|---|",
    ]
    for _kind, stage in waiting_on_katherine(data):
        handoff = stage["handoff"]
        out.append("| `%s` | %s | %s | %s |" % (
            stage["id"], cell(handoff["action"]), cell(handoff["when"]), cell(handoff["link_name"])))
    out.append("")
    if exceptions(data):
        out += [
            "## Only when it comes up",
            "",
            "These are Katherine's too, but they arise only when something goes wrong. The router never "
            "routes to one; a run that meets one records it and puts the handoff in the %s." % HANDOFF_CHANNEL,
            "",
            "| Exception | Applies to | Action | When | Open | Evidence it happened | Rule |",
            "|---|---|---|---|---|---|---|",
        ]
        for item in exceptions(data):
            handoff = item["handoff"]
            out.append("| `%s` %s | %s | %s | %s | %s | %s shows %s | [rule](%s) |" % (
                item["id"], cell(item["name"]), cell(", ".join("`%s`" % k for k in item["applies_to"])),
                cell(handoff["action"]), cell(handoff["when"]), cell(handoff["link_name"]),
                cell(item["evidence"]["where"]), cell(item["evidence"]["proves"]), item["rule_link"]))
        out.append("")
    return "\n".join(out)


# Checks -------------------------------------------------------------------

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
ANCHOR_TAG_RE = re.compile(r"<a\s+(?:id|name)=\"([^\"]+)\"")


def github_slug(heading):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = text.replace("`", "").replace("*", "").lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors_in(markdown):
    anchors, seen, fenced = set(), {}, False
    for line in markdown.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        match = HEADING_RE.match(line)
        if match:
            slug = github_slug(match.group(2))
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            anchors.add(slug if count == 0 else "%s-%d" % (slug, count))
        anchors.update(ANCHOR_TAG_RE.findall(line))
    return anchors


def check_link(link, base_dir, where, problems):
    if re.match(r"^[a-z]+:", link) or link.startswith("//"):
        return  # absolute links, including private repositories, are not checked here
    path_part, _, anchor = link.partition("#")
    if not path_part:
        return
    target = (base_dir / path_part).resolve()
    planned = target.parent == SKILL_DIR and target.name in PLANNED_FILES
    if not target.exists():
        if not planned:
            problems.append("%s: link target missing: %s" % (where, link))
        return
    if anchor and target.suffix == ".md":
        if anchor not in anchors_in(target.read_text(encoding="utf-8")):
            problems.append("%s: anchor missing: %s" % (where, link))


def markdown_links(text):
    links, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if not fenced:
            links += LINK_RE.findall(line)
    return links


def check(data, stages_md_text=None, skill_md_text=None):
    problems = []
    if not isinstance(data.get("version"), int) or not data.get("updated") or not data.get("done_note"):
        problems.append("stages.json needs version, updated and done_note")
    kinds = data.get("kinds") or []
    if not kinds:
        problems.append("stages.json has no kinds")
    kind_ids, stage_ids = set(), set()
    for kind in kinds:
        missing = KIND_KEYS - set(kind)
        if missing:
            problems.append("kind %s missing %s" % (kind.get("id"), sorted(missing)))
            continue
        if kind["id"] in kind_ids:
            problems.append("duplicate kind id %s" % kind["id"])
        kind_ids.add(kind["id"])
        check_link(kind["rule_link"], SKILL_DIR, "kind %s" % kind["id"], problems)
        stages = kind["stages"]
        if not stages:
            problems.append("kind %s has no stages" % kind["id"])
            continue
        prefixes = {s.get("id", "").split(".")[0] for s in stages}
        if len(prefixes) != 1:
            problems.append("kind %s mixes stage ID prefixes %s" % (kind["id"], sorted(prefixes)))
        for stage in stages:
            sid = stage.get("id", "?")
            extra = set(stage) - STAGE_KEYS
            if extra:
                problems.append("%s has unknown fields %s" % (sid, sorted(extra)))
            if sid in stage_ids:
                problems.append("duplicate stage id %s" % sid)
            stage_ids.add(sid)
            if "." not in sid:
                problems.append("%s: stage IDs look like kind.stage" % sid)
            for field in ("name", "next_action", "owner", "owner_kind", "destination", "verify", "rule_link"):
                if not str(stage.get(field) or "").strip():
                    problems.append("%s missing %s" % (sid, field))
            evidence = stage.get("evidence") or {}
            for field in ("where", "proves"):
                if not str(evidence.get(field) or "").strip():
                    problems.append("%s missing evidence.%s" % (sid, field))
            if "receipt" not in stage:
                problems.append("%s missing receipt (use null when it writes none)" % sid)
            if stage.get("owner_kind") not in OWNER_KINDS:
                problems.append("%s owner_kind must be one of %s" % (sid, sorted(OWNER_KINDS)))
            if not isinstance(stage.get("established"), bool):
                problems.append("%s established must be true or false" % sid)
            elif stage["established"] and "not_established_note" in stage:
                problems.append("%s has a not_established_note but is established" % sid)
            elif not stage["established"]:
                if not str(stage.get("not_established_note") or "").strip():
                    problems.append("%s is not established but has no not_established_note" % sid)
                if str(stage.get("rule_link") or "").partition("#")[0] not in NOT_ESTABLISHED_LINKS:
                    problems.append("%s is not established; link it to %s" % (sid, sorted(NOT_ESTABLISHED_LINKS)))
            if stage.get("owner_kind") == "katherine":
                handoff = stage.get("handoff") or {}
                for field in ("action", "when", "link_name", "channel"):
                    if not str(handoff.get(field) or "").strip():
                        problems.append("%s handoff missing %s" % (sid, field))
                if handoff.get("channel") != HANDOFF_CHANNEL:
                    problems.append("%s handoff channel must be %s" % (sid, HANDOFF_CHANNEL))
                if re.search(r"https?://", json.dumps(handoff)):
                    problems.append("%s handoff names its file; it does not link it" % sid)
            elif "handoff" in stage:
                problems.append("%s has a handoff but is not Katherine's" % sid)
            if stage.get("rule_link"):
                check_link(stage["rule_link"], SKILL_DIR, sid, problems)
        # A score never ends on a CSV or a Ready batch: the gradebook confirms it.
        last = stages[-1]
        if last.get("owner_kind") == "katherine":
            problems.append("kind %s ends on a Katherine stage; her review is the done note" % kind["id"])
        if "gradebook" not in last.get("verify", "").lower() or "gradebook" not in last.get("evidence", {}).get("where", "").lower():
            problems.append("kind %s: its last stage must verify by gradebook readback" % kind["id"])
        if last.get("id", "").endswith((".ready", ".staged")):
            problems.append("kind %s ends on a Ready or staged stage" % kind["id"])
        for position, stage in enumerate(stages):
            where = stage.get("evidence", {}).get("where", "")
            if any(place in where for place in SCORE_PLACES):
                later = stages[position + 1:]
                if not any("gradebook" in s.get("verify", "").lower() for s in later):
                    problems.append("%s stages a score with no later gradebook readback" % stage.get("id"))
    for item in exceptions(data):
        eid = item.get("id", "?")
        extra = set(item) - EXCEPTION_KEYS
        if extra:
            problems.append("%s has unknown fields %s" % (eid, sorted(extra)))
        if not eid.startswith("exception."):
            problems.append("%s: exception IDs start with exception." % eid)
        if eid in stage_ids:
            problems.append("duplicate stage id %s" % eid)
        stage_ids.add(eid)
        applies = item.get("applies_to") or []
        if not applies or any(k not in kind_ids for k in applies):
            problems.append("%s applies_to must name known kinds" % eid)
        if item.get("owner_kind") != "katherine" or item.get("established") is not True:
            problems.append("%s must be an established stage Katherine owns" % eid)
        for field in ("name", "next_action", "owner", "destination", "verify", "rule_link"):
            if not str(item.get(field) or "").strip():
                problems.append("%s missing %s" % (eid, field))
        evidence = item.get("evidence") or {}
        for field in ("where", "proves"):
            if not str(evidence.get(field) or "").strip():
                problems.append("%s missing evidence.%s" % (eid, field))
        handoff = item.get("handoff") or {}
        for field in ("action", "when", "link_name", "channel"):
            if not str(handoff.get(field) or "").strip():
                problems.append("%s handoff missing %s" % (eid, field))
        if handoff.get("channel") != HANDOFF_CHANNEL:
            problems.append("%s handoff channel must be %s" % (eid, HANDOFF_CHANNEL))
        if re.search(r"https?://", json.dumps(handoff)):
            problems.append("%s handoff names its file; it does not link it" % eid)
        if item.get("rule_link"):
            check_link(item["rule_link"], SKILL_DIR, eid, problems)
    if stages_md_text is not None and not problems:
        if stages_md_text != render_markdown(data):
            problems.append("STAGES.md differs from render; run grading_manager.py render")
        for link in markdown_links(stages_md_text):
            check_link(link, SKILL_DIR, "STAGES.md", problems)
    if skill_md_text is not None:
        for link in markdown_links(skill_md_text):
            check_link(link, SKILL_DIR, "SKILL.md", problems)
        if any(line.lstrip().startswith("|") for line in skill_md_text.splitlines()):
            problems.append("SKILL.md holds a table; tables belong in stages.json and STAGES.md")
    return problems


# Command line -------------------------------------------------------------

def main(argv=None):
    parser = argparse.ArgumentParser(description="Route Loop 2 student work to its next stage.")
    sub = parser.add_subparsers(dest="command", required=True)
    nxt = sub.add_parser("next", help="the stage after the last verified one")
    nxt.add_argument("kind")
    nxt.add_argument("--verified", required=True, help="the last verified stage ID, or none")
    sub.add_parser("waiting-on-katherine", help="stages Katherine owns, for the brief")
    sub.add_parser("check", help="validate stages.json, STAGES.md and SKILL.md links")
    ren = sub.add_parser("render", help="write STAGES.md from stages.json")
    ren.add_argument("--stdout", action="store_true", help="print instead of writing STAGES.md")
    args = parser.parse_args(argv)
    data = load()

    if args.command == "next":
        try:
            kind, stage = next_stage(data, args.kind, args.verified)
        except RouteError as error:
            print(str(error), file=sys.stderr)
            return error.code
        print(describe(kind, stage, data))
        if stage is not None and not stage["established"]:
            return EXIT_NOT_ESTABLISHED
        return EXIT_OK
    if args.command == "waiting-on-katherine":
        print(waiting_text(data))
        return EXIT_OK
    if args.command == "check":
        stages_md = STAGES_MD.read_text(encoding="utf-8") if STAGES_MD.exists() else ""
        skill_md = SKILL_MD.read_text(encoding="utf-8") if SKILL_MD.exists() else None
        problems = check(data, stages_md, skill_md)
        if problems:
            print("\n".join(problems), file=sys.stderr)
            return EXIT_CHECK
        print("ok: %d kinds, %d stages" % (len(data["kinds"]), sum(len(k["stages"]) for k in data["kinds"])))
        return EXIT_OK
    text = render_markdown(data)
    if args.stdout:
        sys.stdout.write(text)
    else:
        STAGES_MD.write_text(text, encoding="utf-8")
        print("wrote %s" % STAGES_MD.name)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
