"""Plan append-only Slides answer history. No network, scoring, or sheet/deck writes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from datetime import datetime
from pathlib import Path

TAB = 'Slides answer history'
HEADERS = ['Event key', 'Entry type', 'Baseline key', 'Baseline hash', 'Student key',
           'Course', 'Section', 'Assignment pair', 'Question code', 'Slide', 'Prompt',
           'First answer', 'Revised answer', 'What changed', 'Source file',
           'Source revision', 'Source read at', 'Template binding', 'Native selectors',
           'Answer hash', 'First graded at', 'Compared at', 'Evidence status',
           'Review status', 'Source evidence', 'Feedback']
CODE = re.compile(r'(NOTES|DRAFT|OPTIONAL|BANK|CHALLENGE):([^:\]\s]+):([^:\]\r\n]+)\Z')
HASH = re.compile(r'[a-f0-9]{64}\Z')
BASE_FIELDS = [h for h in HEADERS if h not in {'Event key', 'Baseline hash',
              'Revised answer', 'What changed', 'Compared at', 'Review status', 'Feedback'}]


class Hold(ValueError):
    """One answer lacks evidence; other verified answers may proceed."""


def packed(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def sha(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def required(obj, key):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise Hold('required source or identity field missing')
    return value


def stamp(value):
    try:
        result = datetime.fromisoformat(value.replace('Z', '+00:00'))
        if result.utcoffset() is None:
            raise ValueError()
        return result
    except (ValueError, TypeError, AttributeError):
        raise Hold('verified timestamp missing or invalid') from None


def pair_identity(pair):
    if pair.get('verified') is not True:
        raise Hold('assignment pair not verified')
    return {k: required(pair, k) for k in ('key', 'first_assignment_id', 'revision_assignment_id')}


def baseline_key(student, course, section, pair, code):
    return sha(packed([student, course, section, pair_identity(pair), code]))


def baseline_hash(row):
    return sha(packed({h: row[h] for h in BASE_FIELDS}))


def comparison_key(row):
    evidence = json.loads(row['Source evidence'])
    fields = ['Baseline key', 'Baseline hash', 'Student key', 'Course', 'Section',
              'Assignment pair', 'Question code', 'Slide', 'Prompt', 'First answer',
              'Revised answer', 'What changed', 'Source file', 'Source revision',
              'Template binding', 'Native selectors', 'Answer hash', 'Evidence status']
    return 'comparison:' + sha(packed([ {h: row[h] for h in fields},
                                       evidence['source']['turn_in'] ]))


def native_evidence_key(row):
    """A native field at one revision is immutable, across reads/submissions."""
    native = json.loads(row['Native selectors'])
    regions = [{k: region[k] for k in ('object_id', 'row', 'column') if k in region}
               for region in native['response_regions']]
    return packed([row['Source file'], row['Source revision'],
                   native['slide_id'], sorted(regions, key=packed)])


def history_index(history):
    if (history.get('tab') != TAB or history.get('headers') != HEADERS or
            history.get('readback_verified') is not True):
        raise ValueError('verified history tab/header readback required')
    first, events, replies = {}, {}, set()
    for values in history.get('rows', []):
        if not isinstance(values, list) or len(values) > len(HEADERS) or any(type(v) is not str for v in values):
            raise ValueError('history must contain raw string rows')
        if not any(values):
            continue
        row = dict(zip(HEADERS, values + [''] * (len(HEADERS) - len(values))))
        event, key = row['Event key'], row['Baseline key']
        if event in events or event in replies:
            raise ValueError('duplicate history event requires reconciliation')
        if row['Entry type'] == 'comment reply':
            # A student's reply to a revision comment (Katherine, 2026-12-16: "Read replies too").
            # The run appends these itself; they are growth evidence, never a baseline or comparison.
            parts = event.split(':')
            needed = ('Revised answer', 'Student key', 'Course', 'Section', 'Baseline key', 'Question code', 'Source file')
            if (len(parts) != 4 or parts[0] != 'reply' or not all(parts[1:]) or parts[1] != row['Source file'] or
                    any(not row[h].strip() for h in needed)):
                raise ValueError('comment reply readback mismatch')
            replies.add(event)
            continue
        evidence = json.loads(row['Source evidence'])
        if baseline_key(row['Student key'], row['Course'], row['Section'], evidence['assignment_pair'], row['Question code']) != key:
            raise ValueError('history identity mismatch')
        if row['Entry type'] == 'first':
            if event != 'first:' + key or row['Baseline hash'] != baseline_hash(row) or sha(row['First answer']) != row['Answer hash']:
                raise ValueError('baseline readback hash mismatch')
            if key in first:
                raise ValueError('conflicting baseline history requires reconciliation')
            first[key] = row
        elif row['Entry type'] != 'comparison' or event != comparison_key(row) or sha(row['Revised answer']) != row['Answer hash']:
            raise ValueError('comparison readback mismatch')
        events[event] = row
    for row in events.values():
        if row['Entry type'] == 'comparison' and (row['Baseline key'] not in first or
                row['Baseline hash'] != first[row['Baseline key']]['Baseline hash'] or
                row['First answer'] != first[row['Baseline key']]['First answer']):
            raise ValueError('comparison has no matching verified baseline')
    return first, events


def verified_item(item):
    mode = item.get('mode')
    if mode not in ('first', 'comparison'):
        raise Hold('unknown capture mode')
    student, course, section = (required(item, k) for k in ('student_key', 'course', 'section'))
    pair = item['assignment_pair']; pair_identity(pair)
    code = required(item, 'question_code'); match = CODE.fullmatch(code)
    response = item.get('response_code', code)
    if not match or match[1] == 'DRAFT' or not isinstance(response, str) or not CODE.fullmatch(response):
        raise Hold('full canonical question identity required')
    binding, native, source, timing = (item[k] for k in ('binding', 'native_selectors', 'source', 'timing'))
    if binding.get('verified') is not True or binding.get('canonical_code') != code or binding.get('response_code') != response:
        raise Hold('response/template binding not verified')
    for k in ('template_file_id', 'template_revision', 'template_slide_id'):
        required(binding, k)
    if not HASH.fullmatch(required(binding, 'template_sha256')):
        raise Hold('assigned template checksum required')
    if response != code and not (mode == 'comparison' and response == 'DRAFT:' + code.split(':', 1)[1] and binding.get('paired_with') == code):
        raise Hold('revision partner mapping not verified')
    required(native, 'slide_id')
    for name in ('response_regions', 'prompt_regions'):
        regions = native.get(name)
        if not isinstance(regions, list) or not regions:
            raise Hold('native selectors missing')
        for region in regions:
            required(region, 'object_id')
            if ('row' in region) != ('column' in region) or any(type(region[k]) is not int or region[k] < 0 for k in ('row', 'column') if k in region):
                raise Hold('invalid native table selector')
        if len({packed(r) for r in regions}) != len(regions):
            raise Hold('ambiguous duplicate native selectors')
    if source.get('verified') is not True or timing.get('verified') is not True:
        raise Hold('source/timing evidence not verified')
    required(source, 'file_id')
    revision = required(source, 'revision_before')
    if revision != required(source, 'revision_after'):
        raise Hold('source changed during read')
    before, after = stamp(source.get('read_before')), stamp(source.get('read_after'))
    turn = source['turn_in']; kind = '_F' if mode == 'first' else '_S'
    assignment = pair['first_assignment_id' if mode == 'first' else 'revision_assignment_id']
    if (turn.get('verified') is not True or turn.get('kind') != kind or
            turn.get('assignment_id') != assignment or turn.get('source_revision') != revision):
        raise Hold('verified submitted source/version required')
    required(turn, 'submission_id')
    if not stamp(turn.get('submitted_at')) <= before <= after:
        raise Hold('source read/turn-in timing inconsistent')
    raw = item.get('raw_text'); status = item.get('evidence_status')
    if status not in ('available', 'blank') or not isinstance(raw, str):
        raise Hold('missing/unavailable/ambiguous evidence is not a blank')
    if (status == 'blank') != (not raw.strip()):
        raise Hold('blank/readable evidence status inconsistent')
    if not isinstance(item.get('prompt'), str) or not item['prompt'].strip():
        raise Hold('verified question prompt required')
    return mode, baseline_key(student, course, section, pair, code)


def make_row(item, first):
    mode, key = verified_item(item)
    source, timing, binding = item['source'], item['timing'], item['binding']
    raw = item['raw_text']; row = {h: '' for h in HEADERS}
    row.update({'Entry type': mode, 'Baseline key': key, 'Student key': item['student_key'],
                'Course': item['course'], 'Section': item['section'], 'Assignment pair': item['assignment_pair']['key'],
                'Question code': item['question_code'], 'Slide': str(item.get('slide_number', '')) + ' · ' + item['native_selectors']['slide_id'],
                'Prompt': item['prompt'], 'Source file': source['file_id'], 'Source revision': source['revision_after'],
                'Source read at': source['read_after'], 'Template binding': packed(binding),
                'Native selectors': packed(item['native_selectors']), 'Answer hash': sha(raw),
                'Evidence status': item['evidence_status'],
                'Source evidence': packed({'assignment_pair': item['assignment_pair'], 'source': source, 'timing': timing})})
    feedback = item.get('feedback', '')
    if not isinstance(feedback, str):
        raise Hold('feedback must be the posted comment text')
    row['Feedback'] = feedback  # same text as Submission audit column M; never hashed
    if mode == 'first':
        if (timing.get('stage') != 'first_grading' or timing.get('prior_grading_exists') is not False or
                timing.get('feedback_or_revision_started') is not False):
            raise Hold('late baseline/backfill prohibited')
        required(timing, 'grading_event_id')
        if stamp(timing.get('first_graded_at')) < stamp(source['read_after']):
            raise Hold('first-grading timing inconsistent')
        row.update({'Event key': 'first:' + key, 'First answer': raw,
                    'First graded at': timing['first_graded_at'], 'What changed': 'First answer captured',
                    'Review status': 'First baseline; readback required before revision feedback'})
        row['Baseline hash'] = baseline_hash(row)
    else:
        if first is None:
            raise Hold('no verified first-grading baseline; do not backfill')
        original_binding = json.loads(first['Template binding'])
        if any(binding[k] != original_binding[k] for k in ('template_file_id', 'template_revision', 'template_sha256', 'template_slide_id')):
            raise Hold('assigned template binding changed')
        if item['prompt'] != first['Prompt']:
            raise Hold('question prompt changed; verify the binding')
        if timing.get('stage') != 'revision_review' or stamp(source['turn_in']['submitted_at']) <= stamp(first['First graded at']):
            raise Hold('no later verified revision turn-in')
        if stamp(timing.get('compared_at')) < stamp(source['read_after']):
            raise Hold('comparison timing inconsistent')
        change = 'unchanged' if raw == first['First answer'] else 'filled blank' if not first['First answer'].strip() and raw.strip() else 'text changed'
        row.update({'Baseline hash': first['Baseline hash'], 'First answer': first['First answer'],
                    'Revised answer': raw, 'What changed': change + '; conceptual review required',
                    'First graded at': first['First graded at'], 'Compared at': timing['compared_at'],
                    'Review status': 'Conceptual review required; no growth or grade inferred'})
        row['Event key'] = comparison_key(row)
    if any(len(value.encode('utf-16-le')) // 2 > 50000 for value in row.values()):
        raise Hold('cell limit exceeded; preserve source privately, never truncate')
    return row


def plan(items, history):
    """Return literal stringValue appends and exact readback expectations, never write."""
    first, events = history_index(history)
    native_evidence = {}
    for row in events.values():
        native_key = native_evidence_key(row)
        if native_key in native_evidence and native_evidence[native_key] != row['Answer hash']:
            raise ValueError('history has conflicting immutable native evidence')
        native_evidence[native_key] = row['Answer hash']
    result = {'schema_version': 1, 'tab': TAB, 'headers': HEADERS,
              'append_rows': [], 'skipped': [], 'holds': []}
    for index, item in enumerate(items):
        try:
            _, key = verified_item(item)
            row = make_row(item, first.get(key))
            native_key = native_evidence_key(row)
            if native_key in native_evidence and native_evidence[native_key] != row['Answer hash']:
                raise Hold('same native revision/field has conflicting answer text')
            event = row['Event key']
            if event in events:
                existing = events[event]
                if row['Entry type'] == 'first' and row['Baseline hash'] != existing['Baseline hash']:
                    raise Hold('conflicting first baseline; never overwrite')
                result['skipped'].append({'item': index, 'reason': 'verified event already recorded'})
                continue
            values = [row[h] for h in HEADERS]
            result['append_rows'].append({'item': index, 'event_key': event, 'values': values,
                'cells': [{'userEnteredValue': {'stringValue': value}} for value in values],
                'readback_row_sha256': sha(packed(values))})
            events[event] = row  # deduplicate this plan; pending baselines are not readable history
            native_evidence[native_key] = row['Answer hash']
        except (Hold, KeyError, TypeError, AttributeError) as exc:
            reason = str(exc) if isinstance(exc, Hold) else 'required evidence structure missing'
            result['holds'].append({'item': index, 'reason': reason})
    result['counts'] = {'planned': len(result['append_rows']), 'skipped': len(result['skipped']), 'held': len(result['holds'])}
    return result


def private_path(value):
    """Reject checkout paths and symlink routes into a checkout, for inputs and output."""
    lexical = Path(os.path.abspath(os.path.expanduser(str(value))))
    resolved = lexical.resolve()
    for path in (lexical, resolved):
        if any((parent / '.git').exists() for parent in (path, *path.parents)):
            raise ValueError('private data must remain outside Git')
    return resolved


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True); parser.add_argument('--history', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args(argv)
    try:
        source, history, output = (private_path(x) for x in (args.input, args.history, args.out))
        document = json.loads(source.read_text()); previous = json.loads(history.read_text())
        if document.get('schema_version') != 1 or not isinstance(document.get('items'), list):
            raise ValueError('unsupported input schema')
        result = plan(document['items'], previous)
        output.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(result['counts'], sort_keys=True))
        return 1 if result['holds'] else 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        print(json.dumps({'planned': 0, 'skipped': 0, 'held': 0, 'error': 1}, sort_keys=True))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
