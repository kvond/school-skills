"""Drive tidy guard: fictional file IDs only; nothing reaches Google."""
import csv
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import drive_tidy_guard as guard  # noqa: E402

# Moved from kvond/optimized-system 2026-12-03. Fictional ~delete ID: the real one
# stays in the private ai-ops/NAMES.md and reaches the guard through --delete-folder.
DELETE = '1FICTIONALdeleteFolderZZZZZZZZZZZZ'
LIVE_DECK = '1FICTIONALliveDeckAAAAAAAAAAAAAAAAAAAAAAAAA'
STALE_DOC = '1FICTIONALstaleDocBBBBBBBBBBBBBBBBBBBBBBBBB'
OTHER_DOC = '1FICTIONALotherDocCCCCCCCCCCCCCCCCCCCCCCCCC'
ARCHIVE = '1FICTIONALarchiveFolderDDDDDDDDDD'
GUIDE = '1FICTIONALteacherGuideEEEEEEEEEEEEEEEEEEEEEE'


def row(**overrides):
    base = {
        'name': 'Old notes draft',
        'file_id': STALE_DOC,
        'mime_type': 'application/vnd.google-apps.document',
        'current_folder': '02 BIOLOGY/Cycle 09',
        'target_folder': '~delete/02 BIOLOGY/Cycle 09',
        'target_root_id': DELETE,
        'replacement_id': GUIDE,
        'reason': 'replaced by the teacher guide',
        'deck_status': '',
    }
    base.update(overrides)
    return base


def decide(rows, live=(LIVE_DECK,), roots=None):
    return guard.check_moves(rows, set(live), roots or {DELETE: '~delete'})


class LiveIdReadingTests(unittest.TestCase):
    def test_ids_come_out_of_links_csv_cells_and_bare_lines(self):
        text = ('https://docs.google.com/presentation/d/%s/copy\n'
                'Cycle 09,%s,notes\n'
                '%s\n' % (LIVE_DECK, STALE_DOC, OTHER_DOC))
        self.assertEqual(guard.read_live_ids([text]), {LIVE_DECK, STALE_DOC, OTHER_DOC})

    def test_short_words_and_host_names_are_not_ids(self):
        self.assertEqual(guard.read_live_ids(['docs.google.com Cycle 09 LIVE deck']), set())


class DecisionTests(unittest.TestCase):
    def test_stale_file_to_delete_is_allowed(self):
        [result] = decide([row()])
        self.assertEqual(result['decision'], 'allowed')
        self.assertEqual(result['refusal_reason'], '')

    def test_live_id_is_refused(self):
        [result] = decide([row(file_id=LIVE_DECK)])
        self.assertEqual(result['decision'], 'refused')
        self.assertIn('live-file list', result['refusal_reason'])

    def test_live_in_name_is_refused_even_off_the_list(self):
        [result] = decide([row(name='▶ LIVE — Cycle 09 — Cell Membrane')])
        self.assertEqual(result['decision'], 'refused')
        self.assertIn('LIVE', result['refusal_reason'])

    def test_current_unsure_and_unknown_deck_status_are_refused(self):
        for status in ('current', 'unsure', 'Unsure', 'maybe'):
            [result] = decide([row(deck_status=status)])
            self.assertEqual(result['decision'], 'refused', status)

    def test_not_current_deck_is_allowed(self):
        [result] = decide([row(deck_status='not current')])
        self.assertEqual(result['decision'], 'allowed')

    def test_rename_and_trash_are_refused(self):
        for action in ('rename', 'trash', 'delete'):
            [result] = decide([row(action=action)])
            self.assertEqual(result['decision'], 'refused', action)
            self.assertIn('not a move', result['refusal_reason'])

    def test_blank_action_means_move(self):
        [result] = decide([row(action='')])
        self.assertEqual(result['decision'], 'allowed')

    def test_other_target_is_refused_unless_named_archive(self):
        archived = row(target_root_id=ARCHIVE, target_folder='Old Biology/Cycle 09')
        [refused] = decide([archived])
        self.assertEqual(refused['decision'], 'refused')
        [allowed] = decide([archived], roots={DELETE: '~delete', ARCHIVE: 'Old Biology'})
        self.assertEqual(allowed['decision'], 'allowed')

    def test_missing_and_duplicate_ids_are_refused(self):
        results = decide([row(file_id=''), row(), row()])
        self.assertEqual([r['decision'] for r in results], ['refused'] * 3)
        self.assertIn('no file ID', results[0]['refusal_reason'])
        self.assertIn('more than once', results[1]['refusal_reason'])


    # Review fixes, 2026-12-01.
    def test_file_id_must_be_a_bare_drive_id(self):
        for bad in ('abc', 'https://docs.google.com/document/d/%s/edit' % STALE_DOC,
                    STALE_DOC + ' ', ' ' + STALE_DOC + '/'):
            [result] = decide([row(file_id=bad)])
            self.assertEqual(result['decision'], 'refused', bad)

    def test_target_path_must_sit_inside_the_root(self):
        for path in ('02 BIOLOGY/Cycle 09', '~delete', '~deleteX/Cycle 09', ''):
            [result] = decide([row(target_folder=path)])
            self.assertEqual(result['decision'], 'refused', path)
            self.assertIn('not inside', result['refusal_reason'])

    def test_live_anywhere_in_name_is_refused(self):
        for name in ('Deck_LIVE_v2', 'LIVEdeck', 'Cycle 09 LIVE'):
            [result] = decide([row(name=name)])
            self.assertEqual(result['decision'], 'refused', name)

    def test_folders_and_blank_types_are_refused(self):
        for mime in ('application/vnd.google-apps.folder', ''):
            [result] = decide([row(mime_type=mime)])
            self.assertEqual(result['decision'], 'refused', mime)

    def test_replacement_must_be_a_different_drive_id(self):
        for replacement in ('', 'see guide', STALE_DOC):
            [result] = decide([row(replacement_id=replacement)])
            self.assertEqual(result['decision'], 'refused', replacement)

    def test_row_with_extra_fields_is_refused(self):
        extra = row()
        extra[None] = ['stray']
        [result] = decide([extra])
        self.assertEqual(result['decision'], 'refused')
        self.assertNotIn(None, result)


class CommandLineTests(unittest.TestCase):
    def write(self, folder, name, text):
        path = Path(folder) / name
        path.write_text(text, encoding='utf-8')
        return str(path)

    def moves_csv(self, rows):
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=guard.MOVE_COLUMNS, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
        return buffer.getvalue()

    def test_writes_decisions(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'live.txt', LIVE_DECK + '\n')
            moves = self.write(folder, 'moves.csv',
                               self.moves_csv([row(), row(file_id=LIVE_DECK, name='Cycle 09 deck')]))
            out = str(Path(folder) / 'checked.csv')
            self.assertEqual(guard.main(['--delete-folder', DELETE, '--live', live, '--moves', moves, '--out', out]), 0)
            with open(out, encoding='utf-8') as handle:
                decisions = [r['decision'] for r in csv.DictReader(handle)]
        self.assertEqual(decisions, ['allowed', 'refused'])

    def test_empty_live_list_stops(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'live.txt', '\n')
            moves = self.write(folder, 'moves.csv', self.moves_csv([row()]))
            self.assertEqual(guard.main(['--delete-folder', DELETE, '--live', live, '--moves', moves]), 2)

    def test_a_failed_run_removes_an_old_result_file(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'live.txt', '\n')
            moves = self.write(folder, 'moves.csv', self.moves_csv([row()]))
            out = Path(folder) / 'checked.csv'
            out.write_text('file_id,decision\nOLD,allowed\n', encoding='utf-8')
            self.assertEqual(guard.main(['--delete-folder', DELETE, '--live', live, '--moves', moves, '--out', str(out)]), 2)
            self.assertFalse(out.exists())

    def test_any_empty_live_source_stops_even_beside_the_deck_list(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'agenda.txt', 'the Agenda could not be read\n')
            moves = self.write(folder, 'moves.csv', self.moves_csv([row()]))
            out = Path(folder) / 'checked.csv'
            code = guard.main(['--delete-folder', DELETE, '--live', self.write(folder, 'decks_live_ids.csv', 'key,doc_id\nc09,' + LIVE_DECK + '\n'), '--live', live,
                               '--moves', moves, '--out', str(out)])
            self.assertEqual(code, 2)
            self.assertFalse(out.exists())

    def test_extra_fields_do_not_crash_or_leave_a_partial_file(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'live.txt', LIVE_DECK)
            text = self.moves_csv([row()]) + self.moves_csv([row(file_id=OTHER_DOC)]).split('\n')[1] + ',stray\n'
            moves = self.write(folder, 'moves.csv', text)
            out = str(Path(folder) / 'checked.csv')
            self.assertEqual(guard.main(['--delete-folder', DELETE, '--live', live, '--moves', moves, '--out', out]), 0)
            with open(out, encoding='utf-8') as handle:
                decisions = [r['decision'] for r in csv.DictReader(handle)]
        self.assertEqual(decisions, ['allowed', 'refused'])

    def test_missing_columns_stop(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'live.txt', LIVE_DECK)
            moves = self.write(folder, 'moves.csv', 'name,file_id\nx,%s\n' % STALE_DOC)
            self.assertEqual(guard.main(['--delete-folder', DELETE, '--live', live, '--moves', moves]), 2)

    def test_delete_folder_must_be_a_bare_drive_id(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'live.txt', LIVE_DECK)
            moves = self.write(folder, 'moves.csv', self.moves_csv([row()]))
            out = Path(folder) / 'checked.csv'
            for bad in ('', 'PRIVATE-ID', 'https://drive.google.com/drive/folders/' + DELETE):
                with self.subTest(bad=bad):
                    code = guard.main(['--delete-folder', bad, '--live', live,
                                       '--moves', moves, '--out', str(out)])
                    self.assertEqual(code, 2)
                    self.assertFalse(out.exists())

    def test_delete_folder_is_required(self):
        with tempfile.TemporaryDirectory() as folder:
            live = self.write(folder, 'live.txt', LIVE_DECK)
            moves = self.write(folder, 'moves.csv', self.moves_csv([row()]))
            with self.assertRaises(SystemExit):
                guard.main(['--live', live, '--moves', moves])


if __name__ == '__main__':
    unittest.main()
