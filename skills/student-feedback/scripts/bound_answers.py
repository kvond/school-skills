"""Inspect exact native response regions; 'all' remains explicit full-slide inspection.

usage: bound_answers.py deck.json [answers|all] [--source actual-template.json]
                  [--manifest reviewed-bindings.json] [--json]
No scoring or source writes. Without a source, geometry-only results need review.
"""
import argparse
import json
import sys
from pathlib import Path
from response_bindings import extract, flatten, load


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('deck');p.add_argument('mode',nargs='?',choices=['answers','all'],default='answers')
    p.add_argument('--source');p.add_argument('--manifest');p.add_argument('--json',action='store_true')
    a=p.parse_args(argv)
    try:
        current=load(a.deck)
        if a.mode=='all':
            regions,issues=flatten(current['slides'])
            for i,s in enumerate(current['slides'],1):
                print(f'--- slide {i}');print('\n'.join(r['text'].strip() for r in regions if r['slide_id']==s.get('objectId') and r['text'].strip())[:1500])
            return 1 if issues else 0
        report=extract(current,source=load(a.source) if a.source else None,
                       manifest=json.loads(Path(a.manifest).read_text()) if a.manifest else None)
        if a.json:print(json.dumps(report,ensure_ascii=False,indent=2))
        else:
            for b in report['bindings']:
                print(f"=== slide {b['slide_number']} {b['category']}:{b['cycle']}:{b['question_id']}")
                print('  PROMPT:',b['prompt'] or '[not established]')
                print('  STATUS:',b['status'],b['method'])
                for r in b['regions']:
                    print('  REGION:',json.dumps(r['region'],sort_keys=True))
                    print('  >>',r['text'] or '[blank / unchanged source]')
            for issue in report['issues']:print('REVIEW:',json.dumps(issue,ensure_ascii=False),file=sys.stderr)
        return 1 if any(i['severity']=='error' for i in report['issues']) or any(b['status']=='review' for b in report['bindings']) else 0
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as exc:
        print('ERROR:',exc,file=sys.stderr);return 2


if __name__=='__main__':sys.exit(main())
