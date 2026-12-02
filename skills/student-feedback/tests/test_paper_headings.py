"""Checks for the approved paper headings in scripts/render.py, using fictional packets only.

Run from the repository root:
    python3 -m unittest discover -s skills/student-feedback/tests -v

Typed packets (report["type"] = revision, feedback or writing) must print the approved heading,
and a typed packet with a missing or invalid date must be refused, not guessed. Untyped legacy
packets must render byte for byte as the renderer did before the heading change.
"""
import copy
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[1]
RENDER = SKILL / 'scripts' / 'render.py'
EXAMPLES = SKILL / 'examples'
FIXES = EXAMPLES / 'heading-fix-2026-11-17'
# Git blob of scripts/render.py before the heading change (on main since PR #68 follow-ups).
LEGACY_RENDER_BLOB = '8b375720b48be1478dfd36772032d43da8e9d3c8'
HAS_REPORTLAB = importlib.util.find_spec('reportlab') is not None
HAS_PDFTOTEXT = shutil.which('pdftotext') is not None

TYPED = {
    'revision': ('fictional-revision.json', 'REVISION', 'Revision assignment /10 pts', 'Summative', 1),
    'feedback': ('fictional-feedback.json', 'FEEDBACK', 'Feedback assignment /100 pts', 'Formative extra credit', 2),
    'writing': ('fictional-writing.json', 'WRITING', 'Writing assignment /100 pts', 'Formative extra credit', 2),
}


def load(path):
    return json.loads(Path(path).read_text())


def render(data, out, renderer=RENDER, invariant=False):
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / 'report.json'
        src.write_text(json.dumps(data))
        env = dict(os.environ)
        if invariant:
            env['RL_invariant'] = '1'
        return subprocess.run([sys.executable, str(renderer), str(src), str(out)],
                              capture_output=True, text=True, env=env)


def page_texts(pdf):
    text = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, text=True,
                          check=True).stdout
    return [page for page in text.split('\f') if page.strip()]


def good_name(data):
    """The file title the renderer itself recommends for a typed packet."""
    spec = importlib.util.spec_from_file_location('render_under_test', RENDER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.packet_filename(data)


@unittest.skipUnless(HAS_REPORTLAB, 'reportlab not installed')
class TypedHeadingTest(unittest.TestCase):
    def test_fictional_packets_are_fictional(self):
        for name in list(f for f, *_ in TYPED.values()) + ['fictional-legacy-untyped.json']:
            data = load(FIXES / name)
            self.assertTrue(data['lesson'].startswith('Fictional'), name)

    def test_typed_packets_keep_page_counts_and_file_titles(self):
        with tempfile.TemporaryDirectory() as tmp:
            for kind, (name, label, _, _, pages) in TYPED.items():
                data = load(FIXES / name)
                title = good_name(data)
                self.assertIn(' %s ' % label, title)
                self.assertNotIn('(', title)
                self.assertTrue(title.startswith(data['date']))
                out = Path(tmp) / title
                result = render(data, out)
                self.assertEqual(result.returncode, 0, result.stderr)
                body = out.read_bytes()
                self.assertEqual(body.count(b'/Type /Page\n') + body.count(b'/Type /Page>>'), pages, kind)

    @unittest.skipUnless(HAS_PDFTOTEXT, 'pdftotext not installed')
    def test_every_page_shows_type_points_category_and_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            for kind, (name, label, points, category, pages) in TYPED.items():
                data = load(FIXES / name)
                out = Path(tmp) / good_name(data)
                self.assertEqual(render(data, out).returncode, 0)
                texts = page_texts(out)
                self.assertEqual(len(texts), pages, kind)
                for number, text in enumerate(texts, 1):
                    first = text.strip().splitlines()[0]
                    self.assertIn('TYPE: %s' % label, first, kind)
                    self.assertIn(points, first, kind)
                    self.assertIn(category, first, kind)
                    for value in (data['lesson'], data['name'], data['date']):
                        self.assertIn(value, text, kind)
                    if pages > 1:
                        self.assertIn('Page %d of %d' % (number, pages), text, kind)
                    else:
                        self.assertNotIn('Page 1 of 1', text, kind)
                other = [lab for _, lab, *_ in TYPED.values() if lab != label]
                for lab in other:
                    self.assertNotIn('TYPE: %s' % lab, '\n'.join(texts), kind)

    @unittest.skipUnless(HAS_PDFTOTEXT, 'pdftotext not installed')
    def test_writing_page_two_keeps_10_pts_summative_label_when_typed(self):
        # Katherine's choice, November 18, 2026: the writing challenge page keeps
        # "10 pts summative extra credit" even on a typed Writing paper.
        with tempfile.TemporaryDirectory() as tmp:
            typed = load(FIXES / 'fictional-writing.json')
            out = Path(tmp) / good_name(typed)
            self.assertEqual(render(typed, out).returncode, 0)
            pages = page_texts(out)
            self.assertIn('10 pts summative extra credit', pages[1])
            self.assertIn('Formative extra credit', pages[0])
            legacy = load(EXAMPLES / 'biology-writing.json')
            old = Path(tmp) / 'legacy.pdf'
            self.assertEqual(render(legacy, old).returncode, 0)
            text = '\n'.join(page_texts(old))
            self.assertIn('10 pts summative extra credit', text)
            self.assertNotIn('TYPE:', text)

    @unittest.skipUnless(HAS_PDFTOTEXT, 'pdftotext not installed')
    def test_revision_omits_improve_next_time_but_keeps_question_and_writing_room(self):
        heading = 'HOW I CAN IMPROVE MY RESPONSES NEXT TIME'
        with tempfile.TemporaryDirectory() as tmp:
            rev = load(FIXES / 'fictional-revision.json')
            out = Path(tmp) / good_name(rev)
            self.assertEqual(render(rev, out).returncode, 0)
            text = '\n'.join(page_texts(out))
            self.assertNotIn(heading, text)
            self.assertIn('ONE QUESTION TO THINK ABOUT', text)
            self.assertIn(rev['question'], text)
            self.assertIn("WHAT I UNDERSTAND NOW THAT I DIDN'T BEFORE", text)
            # Feedback on the same one-page layout, and the untyped legacy page, keep section 5.
            fb = dict(rev, type='feedback')
            out = Path(tmp) / good_name(fb)
            self.assertEqual(render(fb, out).returncode, 0)
            self.assertIn(heading, '\n'.join(page_texts(out)))
            legacy = load(FIXES / 'fictional-legacy-untyped.json')
            out = Path(tmp) / 'legacy.pdf'
            self.assertEqual(render(legacy, out).returncode, 0)
            self.assertIn(heading, '\n'.join(page_texts(out)))
            # Typed Feedback and Writing packets keep their own sections unchanged.
            for name, kept in (('fictional-feedback.json', 'What I understand now that I didn'),
                               ('fictional-writing.json', 'My explanation')):
                data = load(FIXES / name)
                out = Path(tmp) / good_name(data)
                self.assertEqual(render(data, out).returncode, 0, name)
                self.assertIn(kept, '\n'.join(page_texts(out)), name)

    def test_missing_or_invalid_date_is_refused_not_guessed(self):
        base = load(FIXES / 'fictional-revision.json')
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'fictional REVISION paper.pdf'
            cases = [('drop', None), ('set', ''), ('set', None), ('set', '2026-02-30'),
                     ('set', '11/16/2026'), ('set', 'Nov 16'), ('set', '2026-11-16T07:30'), ('set', 20261116)]
            for how, value in cases:
                data = copy.deepcopy(base)
                if how == 'drop':
                    data.pop('date')
                else:
                    data['date'] = value
                result = render(data, out)
                self.assertNotEqual(result.returncode, 0, (how, value))
                self.assertIn('needs its date as YYYY-MM-DD', result.stderr, (how, value))
                self.assertIn('not guessed', result.stderr)
                self.assertFalse(out.exists(), (how, value))
            for name in ('fictional-feedback.json', 'fictional-writing.json'):
                data = load(FIXES / name)
                data.pop('date')
                result = render(data, Path(tmp) / good_name(dict(data, date='x')))
                self.assertNotEqual(result.returncode, 0, name)
                self.assertIn('YYYY-MM-DD', result.stderr, name)

    def test_invalid_type_layout_name_lesson_or_file_name_is_refused(self):
        rev = load(FIXES / 'fictional-revision.json')
        wr = load(FIXES / 'fictional-writing.json')
        with tempfile.TemporaryDirectory() as tmp:
            cases = [
                (dict(rev, type='summative'), 'x REVISION.pdf', 'revision, feedback or writing'),
                (dict(rev, type=''), 'x REVISION.pdf', 'revision, feedback or writing'),
                (dict(rev, type=None), 'x REVISION.pdf', 'revision, feedback or writing'),
                (dict(rev, type='writing'), 'x WRITING.pdf', 'does not fit layout'),
                (dict(wr, type='revision'), 'x REVISION.pdf', 'does not fit layout'),
                (dict(rev, name='Avery Quinlan'), 'x REVISION.pdf', 'first name and last initial'),
                (dict(rev, lesson=''), 'x REVISION.pdf', 'needs its lesson'),
                (rev, 'fictional paper.pdf', 'must name TYPE REVISION'),
                (rev, 'fictional FEEDBACK paper.pdf', 'must name TYPE REVISION'),
                (rev, 'fictional REVISION FEEDBACK paper.pdf', 'must name TYPE REVISION'),
                (rev, 'fictional REVISION paper (copy).pdf', 'no parentheses'),
            ]
            for data, filename, message in cases:
                out = Path(tmp) / filename
                result = render(data, out)
                self.assertNotEqual(result.returncode, 0, filename)
                self.assertIn(message, result.stderr, (filename, data.get('type')))
                self.assertFalse(out.exists(), filename)

    def test_displayed_name_is_one_first_name_and_one_last_initial(self):
        rev = load(FIXES / 'fictional-revision.json')
        with tempfile.TemporaryDirectory() as tmp:
            for name in ('Avery Q.', 'Avery Q', 'Mary-Kate Q.', "D'Andre Q.", 'D’Andre Q'):
                data = dict(rev, name=name)
                result = render(data, Path(tmp) / good_name(data))
                self.assertEqual(result.returncode, 0, (name, result.stderr))
            for name in ('Avery Quinn Q.', 'Avery Quinn Q', 'Avery Quinlan', 'Avery', 'Avery Qu.',
                         'Q.', 'Avery Q..', 'Avery 7.', 'Mary- Q.', '', None):
                data = dict(rev, name=name)
                out = Path(tmp) / 'fictional REVISION paper.pdf'
                result = render(data, out)
                self.assertNotEqual(result.returncode, 0, name)
                self.assertIn('first name and last initial', result.stderr, name)
                self.assertFalse(out.exists(), name)

    def test_type_word_is_case_insensitive(self):
        data = dict(load(FIXES / 'fictional-revision.json'), type='Revision')
        with tempfile.TemporaryDirectory() as tmp:
            result = render(data, Path(tmp) / good_name(data))
            self.assertEqual(result.returncode, 0, result.stderr)


@unittest.skipUnless(HAS_REPORTLAB, 'reportlab not installed')
class LegacyOutputTest(unittest.TestCase):
    """An old caller that supplies no type gets exactly the old bytes."""

    def legacy_renderer(self, tmp):
        try:
            blob = subprocess.run(['git', '-C', str(ROOT), 'cat-file', '-p', LEGACY_RENDER_BLOB],
                                  capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            self.skipTest('pre-change renderer blob not available in this checkout')
        path = Path(tmp) / 'legacy_render.py'
        path.write_bytes(blob)
        return path

    def test_untyped_examples_are_byte_identical_to_the_old_renderer(self):
        names = [EXAMPLES / n for n in ('biology-lesson.json', 'ap-lessons-grouped.json',
                                        'biology-writing.json', 'forensics-writing-cer.json')]
        names.append(FIXES / 'fictional-legacy-untyped.json')
        with tempfile.TemporaryDirectory() as tmp:
            old_renderer = self.legacy_renderer(tmp)
            for src in names:
                data = load(src)
                self.assertNotIn('type', data, src.name)
                before, after = Path(tmp) / 'before.pdf', Path(tmp) / 'after.pdf'
                self.assertEqual(render(data, before, old_renderer, invariant=True).returncode, 0, src.name)
                self.assertEqual(render(data, after, invariant=True).returncode, 0, src.name)
                self.assertEqual(before.read_bytes(), after.read_bytes(), src.name)


if __name__ == '__main__':
    unittest.main()
