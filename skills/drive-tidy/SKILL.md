---
name: drive-tidy
description: The one way any file in Katherine's school Drive moves into ~delete or an archive folder. Dot is the one named runner; until its self-check is recorded, or Katherine names another runner, it is report-only. It builds the live-file list first, from the Agenda, the Lesson Host, Schoology, docs/decks_live_ids.csv, current teacher guides and the current-deck rule, refuses every move that touches a live file or a current or unsure deck, moves only into ~delete or a named archive folder, logs every row and reports to Katherine. Any other agent only prepares a proposed move list. Triggers - "tidy the Drive", "clean up the school Drive", "move stale files", "superseded files", "~delete", "archive old decks", "proposed move list".
---

# drive-tidy: one Drive tidy, with a live-file check before any move

Katherine chose on 2026-12-01 that one named agent, Dot, may tidy her school Drive on its
own, but only by following this skill, and that only she empties `~delete`.

**Report-only for now.** Dot is active again only once its self-check is recorded (Katherine,
2026-12-04; [`schedule/executors/dot.md`](https://github.com/kvond/ai-operations/blob/main/schedule/executors/dot.md)).
Until then, or until Katherine names another runner, no AI moves a file: every AI, Dot
included, only prepares a proposed move list (step 2). The
[System Map](https://github.com/kvond/ai-operations/blob/main/SYSTEM_MAP.md) also lists Drive
tidy as report-only.

Why it exists: on 2026-11-29 a Drive tidy, run by an agent following scattered rules that
said "stale and superseded files go to `~delete`", moved current lesson decks into
`~delete`, including 12 ▶ LIVE Biology decks and current A&P and Forensics decks. Read
vt-skill [`reference/04-organization.md`](../vt-skill/reference/04-organization.md) §4c
items 7 and 8 before every run. Item 7 says what a current lesson deck is. Item 8 names the
Lesson Host's live files. This skill applies them and does not restate them.

## Who may do what

| Who | What they may do |
|---|---|
| Dot | Once its self-check is recorded: run every step below and move files, only by this skill. Until then, a proposed move list only, as below. |
| Any other agent: Claude Duet, Claude Code, Codex, a teacher-guide or vt-skill job | Prepare a proposed move list in the format of step 2 and hand it to Dot or Katherine. Never move, rename or trash a file in the school Drive. |
| Katherine | Approve or change anything; she is the only one who empties `~delete`. |

Work only in the school account (her Red Clay school account). If Dot's Drive
connection is another account, stop: §4c item 4 says another account is not a fallback.

Student work, turn-in folders and student folders are outside this skill (§4c item 5).
Leave them alone.

## Folders this skill uses

| Folder | ID | Use |
|---|---|---|
| `~delete` | `PRIVATE-ID`; its ID is in the `~delete` row of `ai-ops/NAMES.md` (private `kvond/ai-operations`) | School account, top of My Drive. The holding folder. Inside it, each file goes under its original course and week or cycle path, for example `~delete/02 BIOLOGY/Cycle 09 — Cell Membrane & Transport`. No `~delete` folder is made inside a week or cycle folder. |
| A named archive folder | its ID in `ai-ops/NAMES.md` | Only a folder Katherine has named as an archive and that has its own row in `ai-ops/NAMES.md`. None is named yet. |
| `Drive tidy log` | ID recorded in `ai-ops/NAMES.md` after the first run creates it | The dated log of every run (step 4). |

## 1. Build the live-file list before anything else

Read every source below and write down each file ID it holds. Match by file ID, never by
name: a Student copy link carries the same ID as the deck it copies. If any one source
cannot be read, stop the run. Draft nothing and move nothing, and report which source failed
and why. A partial live list is how current decks were moved on 2026-11-29.

| Source | What goes on the list | How Dot reads it |
|---|---|---|
| `Agenda 26-27 CLEAN` | Every Drive ID in every course tab and list tab: the teacher deck, the Student copy link, the second deck, the lesson folder, the extra or activity link and the turn-in link of every row. | Through Dot's connected school Drive, as a Google Sheet, with the formula render option, so the `HYPERLINK` formulas show their targets. vt-skill [§9.3 A](../vt-skill/reference/09-distribution-and-closing-checklist.md) lists the tabs and columns. Read the header row of each tab; do not assume column letters. |
| Lesson Host live files | The Lesson Host script project, its lesson folder and every file and subfolder inside it, its data sheet, its roster sheet and the `Biology answers` sheet (§4c item 8). | The project ID is in [`skills/lesson-site-release/SKILL.md`](../lesson-site-release/SKILL.md) §1. Find the other files by a Drive name search in the school account, reading names, IDs and parent folders only. Never open the data sheet, the roster sheet or the answers sheet. Search for each name in the table below and put every match on the list. Then list the lesson folder's contents recursively, every file and subfolder at every depth, reading names and IDs only, and put each ID on the list. If the search finds no data sheet, no roster sheet, no answers sheet or no lesson folder, or the folder listing fails or comes back incomplete, the source counts as unread: stop. |
| Schoology | Every Drive file linked from any current Biology, A&P or Forensics section: assignment attachments, Google Drive assignments and links on lesson pages. | In Claude in Chrome in Katherine's UD Chrome on Windows, signed in to Schoology and started by her tap or message, reading each section's week folders, lesson pages and assignments as the daily check reads them ([`schoology-interface`](../schoology-interface/SKILL.md) §2 step 2). Read only; change nothing. |
| `docs/decks_live_ids.csv` | Every ID in the `doc_id` column. | From [`docs/decks_live_ids.csv`](https://github.com/kvond/ai-operations/blob/main/docs/decks_live_ids.csv) in the private `kvond/ai-operations` on GitHub `main` (moved from `kvond/optimized-system` 2026-12-03). |
| Current decks under §4c item 7 | Every deck item 7 counts as current: a name containing `LIVE`, a deck that a teacher guide or `VT Questions Teaching Notes` doc links to or names in its `Deck last checked` line, and a deck students received copies of. | Read each lesson's teacher guide or notes doc in the course folders through the connected school Drive. The Agenda's Student copy links and Schoology's Google Drive assignments show which decks students received copies of. A deck whose status you cannot settle is unsure, and unsure counts as live for this run. |
| Current teacher guides | Every Drive file that a current teacher guide or `VT Questions Teaching Notes` doc links to: decks, worksheets, keys, print PDFs, lab sheets, readings and the guide itself. | Through the connected school Drive, reading each guide's links in the course folders, as for the row above. teacher-guide §7 kept anything a guide still uses where it was. |
| START HERE decks | Every `/copy` link on slide 4 of the five START HERE decks. | Through the connected school Drive; the IDs are in vt-skill §9.3 B. |

Names to search for the Lesson Host files. A name proves nothing about whether a file is
live, so every match goes on the list:

```text
Lesson host
Lesson Host
fictional test
Biology answers
Schoology CSV Upload
```

Then check where each live file sits, from its own metadata. If a live file sits inside
`~delete`, it was moved by mistake. Do not move it back or repoint anything; list it for
Katherine with the folder it came from (§4c item 7).

Save the live list as one plain-text file per source, one ID per line, so step 3 can check
each source separately.

## 2. Draft the move list

List each file you propose to move, one row each, with these columns:

| Column | What it holds |
|---|---|
| `name` | The file name as Drive shows it. |
| `file_id` | The file's Drive ID, the bare ID only, never a link. |
| `mime_type` | The file's Drive type from its metadata. A folder never goes on the list. |
| `current_folder` | Where it sits now, as a path from the top of My Drive. |
| `target_folder` | Where it would go, for example `~delete/02 BIOLOGY/Cycle 09 — Cell Membrane & Transport`. |
| `target_root_id` | The ID of `~delete`, or of a named archive folder. |
| `replacement_id` | The Drive ID of the verified file that replaces it. |
| `reason` | One line on why the file is stale or superseded. |
| `deck_status` | For a lesson deck: `current`, `unsure` or `not current` under §4c item 7. Blank for anything else. |

A file belongs on the list only when it has a verified replacement: a named file that holds
its content, with every caller of the old file's ID repointed and read back (vt-skill §16.5
step 1). Newer modified dates and names without `LIVE` never decide (§4c item 7).

Never list any of these, whatever their age or name:

- a current working version, a current lesson deck (§4c item 7) or a Lesson Host live file
  (§4c item 8);
- an original, or source material needed for fidelity or licences;
- a file with unique content not yet merged into its replacement, such as unique slides;
- a student copy or any student work;
- a folder; only files move;
- anything without a verified replacement, or anything you are unsure about. Leave it where
  it is and put it in the log's unsure table for Katherine.

PowerPoint `.pptx` counterparts of verified native Google Slides decks may be listed, under
the same checks (vt-skill §17.13).

An agent other than Dot stops here and hands the list to Dot or Katherine. Until Dot's
self-check is recorded, Dot stops here too and hands the list to Katherine.

A nightly maintenance run proposes at most five moves a night, each with its `reason`
(moved from the saved nightly maintenance task on 2026-12-07).

## 3. Refuse every move that touches a live file

Check each row and refuse it if any of these is true:

- its file ID is on the live-file list from step 1, or is not a bare Drive ID;
- it is a folder;
- it has no verified replacement;
- §4c item 7 calls it a current deck, or you are unsure;
- it is a Lesson Host live file under §4c item 8;
- the step is anything but a move. Never rename a file, and never trash or delete one.

Run the guard on the list before any move, with one `--live` file per source from step 1.
The guard is [`scripts/drive_tidy_guard.py`](../../scripts/drive_tidy_guard.py) in this
repository (moved from `kvond/optimized-system` 2026-12-03). Pass the `~delete` folder ID
from `ai-ops/NAMES.md` with `--delete-folder`; the guard will not run without it.
It applies these refusals, refuses a target outside `~delete` or a named archive folder, and
stops without a result if any one `--live` file holds no ID:

```bash
python3 scripts/drive_tidy_guard.py --delete-folder DELETE_FOLDER_ID --live agenda_ids.txt --live lesson_host_ids.txt --live schoology_ids.txt --live current_deck_ids.txt --live teacher_guide_ids.txt --live start_here_ids.txt --live decks_live_ids.csv --moves proposed_moves.csv --out checked_moves.csv
```

For an archive folder named in `ai-ops/NAMES.md`, add `--archive` with its ID and path:

```text
--archive FOLDER_ID=PATH
```

If the guard exits with anything but 0, stop the run; nothing moves. The guard writes each
row back with `decision` and `refusal_reason`. Only rows marked `allowed` may move. The guard cannot see a folder's contents, so the live list from step 1
must already hold every file inside the Lesson Host folder.

## 4. Log the run before moving

Add the run to the `Drive tidy log`, a Google Doc in the school account at the top of My
Drive, beside `~delete`. First search the school Drive for a file with exactly that name and
use it if one exists. If more than one exists, stop and ask Katherine which to use. Only when
none exists, create it with that exact name, then put
its ID in the `Drive tidy log` row of `ai-ops/NAMES.md` through the usual pull request. Put the
newest run at the top. Log every row, allowed and refused, before moving anything, then mark
each allowed row as moved or failed once the move is read back.

Template for one run:

```text
Drive tidy, YYYY-MM-DD, run by Dot

Live-file list: N IDs from the Agenda, Lesson Host, Schoology, docs/decks_live_ids.csv,
current decks under section 4c item 7, current teacher guides, START HERE decks.
Every source read: yes.

Moved
| name | file_id | from | to | replacement_id | reason | result | blockers |

Refused
| name | file_id | from | proposed target | replacement_id | refusal reason |

Live files found inside ~delete
| name | file_id | folder it came from, if known |

Unsure, for Katherine
| name | file_id | what was checked | what is still open |
```

## 5. Move only the allowed rows

Move files only, one at a time, never a folder: a folder would carry files inside it that
the guard never checked. Move each allowed file into `~delete`, under its original course and week or cycle path, or
into a named archive folder, creating the course and week folders inside `~delete` as needed.
Keep the file's name. Moving a file within the school Drive keeps its file ID, so links still
open it. After each move, read the file's parent folder back from its own metadata, and mark
the row in the log.

Never empty `~delete` and never trash anything in it. Emptying `~delete` is Katherine's alone.

## 6. Report to Katherine

Send Katherine a short report with:

1. how many files moved and how many were refused;
2. the link to this run in the `Drive tidy log`;
3. any live file found inside `~delete`, with the folder it came from;
4. every unsure item, with what was checked and what is still open.

If the run stopped at step 1, the report says which source could not be read and that
nothing moved.
