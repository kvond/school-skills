#!/usr/bin/env python3
"""Drive tidy guard: refuse every proposed move that touches a live file.

    python3 scripts/drive_tidy_guard.py --delete-folder DELETE_FOLDER_ID \
        --live agenda_ids.txt --live lesson_host_ids.txt \
        --live schoology_ids.txt --live guide_ids.txt --live decks_live_ids.csv \
        --moves proposed_moves.csv --out checked_moves.csv

DELETE_FOLDER_ID is the school account's `~delete` folder ID from `ai-ops/NAMES.md` in the
private kvond/ai-operations. This public repository holds no private file IDs, so the
guard takes it as an argument and refuses to run without a bare Drive ID there.

Moved from kvond/optimized-system on 2026-12-03 (Katherine: "yes consolidate and update
as you move and save"). The only change: the `~delete` ID is now an argument, not a
constant.

The drive-tidy skill (skills/drive-tidy/SKILL.md) builds the live-file list first and
then drafts a move list. This script is the last check before any move runs. It reads:

- one --live file per source. Any text works: a list of IDs, a CSV, or pasted Drive
  links. Every Drive-style file ID found anywhere in the text goes on the live list, so
  links copied from the Agenda, Schoology or a teacher guide can be passed as they are.
  Reading too much only refuses more moves, which is safe. A --live file with no ID in it
  means that source was not read, so the guard stops.
- the proposed move list (--moves), a CSV with the columns in MOVE_COLUMNS.

It writes the move list back with two more columns, `decision` (allowed or refused) and
`refusal_reason`, and prints a one-line count. It moves nothing and makes no network
calls. Standard library only.

A row is refused when any of these is true:
- its action is anything but a move (never rename, trash or delete);
- it has more fields than the header;
- its file ID is not a bare Drive ID, or appears more than once in the move list;
- its file ID is on the live list;
- it is a folder, or its type is blank (only files move, never a folder);
- its replacement ID is not a bare Drive ID, or is the file's own ID;
- its name contains LIVE anywhere (vt-skill 04-organization.md section 4c item 7a);
- its deck_status is current or unsure, or a value the guard does not know;
- its target root is not ~delete or a named archive folder (--archive), or its target
  path does not start inside that folder.

Exit status 0 when the check ran, 2 when it could not run (a --live file with no IDs, a
missing file, or a move list without the required columns). Nothing is written to --out
unless the check ran.
"""
import argparse
import csv
import io
import re
import sys
from pathlib import Path

# The school account's ~delete holding folder. Its ID comes from ai-ops/NAMES.md
# (private kvond/ai-operations) through --delete-folder; no private ID is kept here.
DELETE_FOLDER_PATH = '~delete'
FOLDER_MIME = 'application/vnd.google-apps.folder'

MOVE_COLUMNS = [
    'name',            # file name as Drive shows it
    'file_id',         # Drive file ID of the file to move
    'mime_type',       # the file's Drive type; a folder is refused
    'current_folder',  # where it sits now, as a path
    'target_folder',   # where it would go, for example ~delete/02 BIOLOGY/Cycle 09
    'target_root_id',  # ID of the holding folder at the top of that path
    'replacement_id',  # Drive ID of the verified file that replaces it
    'reason',          # one line on why the file is stale
    'deck_status',     # for a lesson deck: current, unsure or not current; blank otherwise
]
OPTIONAL_COLUMNS = ['action']  # blank or move; anything else is refused

ID_CORE = r'[A-Za-z0-9_-]{25,}'
# A Drive file or folder ID standing alone inside any text.
ID_PATTERN = re.compile(r'(?<![A-Za-z0-9_-])' + ID_CORE + r'(?![A-Za-z0-9_-])')
BARE_ID = re.compile(ID_CORE)
DECK_STATUSES = {'', 'not current', 'current', 'unsure'}


def read_live_ids(texts):
    """Every Drive-style ID in the given texts."""
    ids = set()
    for text in texts:
        ids.update(ID_PATTERN.findall(text))
    return ids


def is_bare_id(value):
    return bool(BARE_ID.fullmatch(value))


def target_inside(target_folder, root_path):
    return target_folder.startswith(root_path + '/') and len(target_folder) > len(root_path) + 1


def refusal_reasons(row, live_ids, allowed_roots, duplicate_ids):
    """Why one proposed move is refused; an empty list means it is allowed.

    allowed_roots maps a holding folder's ID to its path, for example ~delete.
    """
    reasons = []
    if row.get(None):
        reasons.append('row has more fields than the header')
    action = (row.get('action') or 'move').strip().lower()
    file_id = row.get('file_id') or ''  # not stripped: anything but a bare ID is refused
    name = row.get('name') or ''
    mime = (row.get('mime_type') or '').strip()
    replacement = row.get('replacement_id') or ''
    status = (row.get('deck_status') or '').strip().lower()
    root = (row.get('target_root_id') or '').strip()
    target = (row.get('target_folder') or '').strip()

    if action != 'move':
        reasons.append('not a move: only moves are allowed, never ' + action)
    if not file_id:
        reasons.append('no file ID')
    elif not is_bare_id(file_id):
        reasons.append('file ID is not a bare Drive ID')
    elif file_id in duplicate_ids:
        reasons.append('file ID listed more than once')
    if file_id and file_id in live_ids:
        reasons.append('on the live-file list')
    if not mime:
        reasons.append('no file type, so it may be a folder')
    elif mime == FOLDER_MIME:
        reasons.append('a folder: only files move, never a folder')
    if not is_bare_id(replacement):
        reasons.append('no verified replacement ID')
    elif replacement == file_id:
        reasons.append('replacement ID is the file itself')
    if 'LIVE' in name:
        reasons.append('name contains LIVE, so the deck is current')
    if status not in DECK_STATUSES:
        reasons.append('deck status not recognised, so unsure')
    elif status in ('current', 'unsure'):
        reasons.append('deck is ' + status)
    if root not in allowed_roots:
        reasons.append('target is not ~delete or a named archive folder')
    elif not target_inside(target, allowed_roots[root]):
        reasons.append('target path is not inside ' + allowed_roots[root] + '/')
    return reasons


def check_moves(rows, live_ids, allowed_roots):
    """Return the rows with decision and refusal_reason filled in.

    allowed_roots maps each allowed holding folder ID to its path.
    """
    seen, duplicates = set(), set()
    for row in rows:
        file_id = row.get('file_id') or ''
        if file_id in seen:
            duplicates.add(file_id)
        seen.add(file_id)
    checked = []
    for row in rows:
        reasons = refusal_reasons(row, live_ids, allowed_roots, duplicates)
        out = {k: ('' if v is None else v) for k, v in row.items() if k is not None}
        out['decision'] = 'refused' if reasons else 'allowed'
        out['refusal_reason'] = '; '.join(reasons)
        checked.append(out)
    return checked


def read_moves(text):
    reader = csv.DictReader(io.StringIO(text))
    missing = [c for c in MOVE_COLUMNS if c not in (reader.fieldnames or [])]
    if missing:
        raise ValueError('move list is missing columns: ' + ', '.join(missing))
    return reader.fieldnames, list(reader)


def render_checked(fieldnames, rows):
    columns = list(fieldnames) + [c for c in ('decision', 'refusal_reason') if c not in fieldnames]
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=columns, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def parse_archive(value):
    """An --archive value is FOLDER_ID=PATH, both from ai-ops/NAMES.md."""
    folder_id, sep, path = value.partition('=')
    folder_id, path = folder_id.strip(), path.strip().rstrip('/')
    if not sep or not is_bare_id(folder_id) or not path:
        raise ValueError('--archive must be FOLDER_ID=PATH, got ' + value)
    return folder_id, path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--delete-folder', required=True,
                        help='the ~delete folder ID from ai-ops/NAMES.md')
    parser.add_argument('--live', action='append', required=True,
                        help='a file holding live IDs or links; one per source')
    parser.add_argument('--moves', required=True, help='the proposed move list, CSV')
    parser.add_argument('--archive', action='append', default=[],
                        help='FOLDER_ID=PATH of a named archive folder in ai-ops/NAMES.md')
    parser.add_argument('--out', help='write the checked list here (default: print it)')
    args = parser.parse_args(argv)

    if args.out:
        # A result left from an earlier run must never be read as this run's result.
        Path(args.out).unlink(missing_ok=True)

    try:
        delete_folder = args.delete_folder.strip()
        if not is_bare_id(delete_folder):
            raise ValueError('--delete-folder must be a bare Drive folder ID from ai-ops/NAMES.md')
        allowed_roots = {delete_folder: DELETE_FOLDER_PATH}
        allowed_roots.update(parse_archive(a) for a in args.archive)
        live_ids = set()
        for path in args.live:
            ids = read_live_ids([Path(path).read_text(encoding='utf-8')])
            if not ids:
                raise ValueError('no live IDs in %s, so that source was not read and no move may run'
                                 % path)
            live_ids |= ids
        fieldnames, rows = read_moves(Path(args.moves).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError) as error:
        print('drive_tidy_guard: ' + str(error), file=sys.stderr)
        return 2

    checked = check_moves(rows, live_ids, allowed_roots)
    text = render_checked(fieldnames, checked)
    if args.out:
        with open(args.out, 'w', encoding='utf-8', newline='') as handle:
            handle.write(text)
    else:
        sys.stdout.write(text)
    allowed = sum(1 for r in checked if r['decision'] == 'allowed')
    print('drive_tidy_guard: %d live IDs, %d allowed, %d refused'
          % (len(live_ids), allowed, len(checked) - allowed), file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
