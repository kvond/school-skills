"""Privacy check for the Grading Manager skill and its test fixtures.

kvond/school-skills is public. Everything under skills/grading-manager/ and
tests/fixtures/grading-manager/ must hold no email address, no Google Drive,
Docs or Sheets link, no bare Google file ID, no Schoology user link and no
real-looking student ID. Fictional IDs start with FAKE- (the repository's older
fixtures also use FICTIONAL inside an ID). Addresses at reserved example
domains (example.com, example.org, example.net, .example, .invalid, .test)
cannot belong to a person and are allowed.

A failure names the file, the line and the kind of problem, never the value,
so the check itself does not copy private data into a log.
"""
import csv
import io
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / 'skills' / 'grading-manager'
FIXTURE_DIR = ROOT / 'tests' / 'fixtures' / 'grading-manager'

EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})')
RESERVED_EMAIL_DOMAINS = ('example.com', 'example.org', 'example.net')
RESERVED_EMAIL_TLDS = ('.example', '.invalid', '.test')
GOOGLE_URL = re.compile(r'(?i)\b(?:docs|drive|sheets)\.google\.com\b')
SCHOOLOGY_USER = re.compile(r'(?i)schoology\.com/user/')
LONG_TOKEN = re.compile(r'[A-Za-z0-9_-]{25,}')
ID_LABEL = (r'(?:unique[ _-]?user[ _-]?id|user[ _-]?id|student[ _-]?id'
            r'|student[ _-]?number|school[ _-]?id|sis[ _-]?id)')
LABELLED_ID = re.compile(r'(?i)\b' + ID_LABEL + r'\b\W{0,6}\d{6,}\b')
ID_HEADER = re.compile(r'(?i)^\W*' + ID_LABEL + r'\W*$')
SIX_DIGITS = re.compile(r'\d{6,}')


def _allowed_token(token):
    return token.startswith('FAKE-') or 'FICTIONAL' in token


WORD_PIECE = re.compile(r'[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+')


def _reads_as_words(token):
    """A code name such as classSaveC09ConceptRevision or Code-golive-2026-11-23-answers-v3.

    It splits into word pieces with at most two single letters, and words of three
    or more letters make up at least half of it. A random file ID does not.
    """
    pieces = [p for part in re.split(r'[-_]', token) for p in WORD_PIECE.findall(part)]
    letters = [p for p in pieces if not p.isdigit()]
    single = [p for p in letters if len(p) == 1]
    long_letters = sum(len(p) for p in letters if len(p) >= 3)
    return bool(letters) and len(single) <= 2 and long_letters * 2 >= len(token)


def _looks_like_google_id(token):
    """A bare Google file ID: 25+ characters mixing upper case, lower case and digits."""
    return (not _allowed_token(token)
            and not _reads_as_words(token)
            and any(c.isdigit() for c in token)
            and any(c.isupper() for c in token)
            and any(c.islower() for c in token))


def _private_email(domain):
    domain = domain.lower()
    if domain in RESERVED_EMAIL_DOMAINS or domain.endswith(RESERVED_EMAIL_TLDS):
        return False
    return True


def line_problems(line):
    """Kinds of private data found in one line of text."""
    found = []
    if any(_private_email(m.group(1)) for m in EMAIL.finditer(line)):
        found.append('email address')
    if GOOGLE_URL.search(line):
        found.append('Google Drive, Docs or Sheets link')
    if SCHOOLOGY_USER.search(line):
        found.append('Schoology user link')
    if any(_looks_like_google_id(m.group(0)) for m in LONG_TOKEN.finditer(line)):
        found.append('bare Google file ID')
    if LABELLED_ID.search(line):
        found.append('student or user ID')
    return found


def _bad_id_value(value):
    value = str(value).strip()
    return bool(SIX_DIGITS.fullmatch(value)) and not _allowed_token(value)


def table_problems(rows):
    """(row number, kind) for 6+ digit values under an ID column header."""
    found = []
    rows = list(rows)
    if not rows:
        return found
    id_columns = [i for i, cell in enumerate(rows[0]) if ID_HEADER.match(cell or '')]
    for number, row in enumerate(rows[1:], start=2):
        if any(i < len(row) and _bad_id_value(row[i]) for i in id_columns):
            found.append((number, 'student or user ID in an ID column'))
    return found


def markdown_table_problems(text):
    """Check pipe tables: a header row, a separator row, then body rows."""
    found = []
    lines = text.splitlines()
    i = 0
    while i < len(lines) - 1:
        head, sep = lines[i].strip(), lines[i + 1].strip()
        if head.startswith('|') and re.fullmatch(r'\|?[\s:|-]+\|?', sep) and '-' in sep:
            def cells(s):
                return [c.strip() for c in s.strip().strip('|').split('|')]
            block = [cells(head)]
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith('|'):
                block.append(cells(lines[j]))
                j += 1
            for row_number, kind in table_problems(block):
                line_number = i + row_number + (1 if row_number > 1 else 0)
                found.append((line_number, kind))
            i = j
        else:
            i += 1
    return found


def json_problems(data, path='$'):
    """Find ID-labelled keys whose value is a 6+ digit number."""
    found = []
    if isinstance(data, dict):
        for key, value in data.items():
            if ID_HEADER.match(str(key)) and not isinstance(value, (dict, list)) and _bad_id_value(value):
                found.append((f'{path}.{key}', 'student or user ID'))
            found.extend(json_problems(value, f'{path}.{key}'))
    elif isinstance(data, list):
        for index, value in enumerate(data):
            found.extend(json_problems(value, f'{path}[{index}]'))
    return found


def file_problems(path):
    """Every problem in one file, as 'relative/path:where: kind'."""
    rel = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.name
    out = [f'{rel}: file name: {kind}' for kind in line_problems(rel)]
    try:
        text = path.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        return out + [f'{rel}: not text, so it cannot be checked; keep binary files out of these folders']
    for number, line in enumerate(text.splitlines(), start=1):
        out += [f'{rel}:{number}: {kind}' for kind in line_problems(line)]
    suffix = path.suffix.lower()
    if suffix in ('.csv', '.tsv'):
        dialect = 'excel-tab' if suffix == '.tsv' else 'excel'
        out += [f'{rel}:{n}: {kind}' for n, kind in table_problems(csv.reader(io.StringIO(text), dialect))]
    elif suffix == '.md':
        out += [f'{rel}:{n}: {kind}' for n, kind in markdown_table_problems(text)]
    elif suffix == '.json':
        try:
            data = json.loads(text)
        except ValueError:
            data = None
        out += [f'{rel}: {where}: {kind}' for where, kind in json_problems(data)]
    return out


def checked_files():
    files = []
    for folder in (SKILL_DIR, FIXTURE_DIR):
        if folder.is_dir():
            files += sorted(p for p in folder.rglob('*')
                            if p.is_file() and '__pycache__' not in p.parts)
    return files


class GradingManagerPrivacy(unittest.TestCase):
    def test_skill_folder_is_present(self):
        self.assertTrue(SKILL_DIR.is_dir(), 'skills/grading-manager/ is missing')
        self.assertTrue(checked_files(), 'no files found to check')

    def test_no_private_data(self):
        problems = [p for f in checked_files() for p in file_problems(f)]
        self.assertEqual(problems, [], 'Private data in a public folder:\n' + '\n'.join(problems))


class DetectorSelfTest(unittest.TestCase):
    """The detector must catch each kind and must leave fictional and ordinary text alone."""

    # Built at run time so this file holds no realistic value of its own.
    fake_google_id = '1' + 'AbC9' * 8
    fake_email = 'someone' + '@' + 'school-district.org'

    def test_catches_each_kind(self):
        cases = {
            'email address': f'Send it to {self.fake_email}.',
            'Google Drive, Docs or Sheets link': 'See https://docs.google.com/spreadsheets/d/x/edit',
            'Schoology user link': 'https://redclayschools.schoology.com/user/42/info',
            'bare Google file ID': f'File ID {self.fake_google_id}',
            'student or user ID': 'Unique User ID: ' + '7' * 7,
        }
        for kind, line in cases.items():
            with self.subTest(kind=kind):
                self.assertIn(kind, line_problems(line))

    def test_catches_ids_in_tables_and_json(self):
        csv_rows = [['Student', 'unique_user_id', 'Score'], ['Fictional Student A', '1' * 8, '9']]
        self.assertTrue(table_problems(csv_rows))
        markdown = '| Student | Unique User ID |\n| --- | --- |\n| Fictional Student A | ' + '3' * 6 + ' |'
        self.assertEqual(markdown_table_problems(markdown), [(3, 'student or user ID in an ID column')])
        self.assertTrue(json_problems({'rows': [{'unique_user_id': int('4' * 9)}]}))

    def test_leaves_fictional_and_ordinary_text_alone(self):
        clean = [
            'Unique User ID: FAKE-0001',
            'The function classSaveC09ConceptRevision in Code-golive-2026-11-23-answers-v3.gs',
            '| Student | Unique User ID |',
            '| Fictional Student A | FAKE-0002 |',
            'Write to fictional.student@example.com or teacher@school.invalid.',
            'See ../scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging',
            'Column `Cycle 09 · Cell Membrane & Transport (Day 1)`, posted 2026-12-03 at 2:15 p.m.',
            'Fictional deck 1FICTIONALliveDeckAAAAAAAAAAAAAAAAAAAAAAAAA',
            'Commit ' + 'a1b2c3d4e5' * 4 + ' on GitHub.',
            'Batch FAKE-C09-A4-2026-12-03-day2-notes-batch-0001 is Ready.',
        ]
        for line in clean:
            with self.subTest(line=line):
                self.assertEqual(line_problems(line), [])
        rows = [['Student', 'Unique User ID'], ['Fictional Student A', 'FAKE-0001']]
        self.assertEqual(table_problems(rows), [])
        self.assertEqual(json_problems({'unique_user_id': 'FAKE-0003', 'points': 100000}), [])


if __name__ == '__main__':
    unittest.main()
