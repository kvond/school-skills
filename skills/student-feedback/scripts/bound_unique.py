"""Compare extracted regions by full category:cycle:ID, never by slide/ID alone.

usage: bound_unique.py name=path [name=path ...] [--source actual-template.json]
                 [--manifest reviewed-bindings.json] [--json]
Use one invocation per actual assigned template version. No scoring or writes.
"""
import argparse
import collections
import json
import sys
from pathlib import Path
from response_bindings import extract, load


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('decks',nargs='+');p.add_argument('--source');p.add_argument('--manifest');p.add_argument('--json',action='store_true')
    a=p.parse_args(argv)
    try:
        source=load(a.source) if a.source else None
        manifest=json.loads(Path(a.manifest).read_text()) if a.manifest else None
        reports={}
        for arg in a.decks:
            if '=' not in arg:raise ValueError('Expected name=path')
            name,path=arg.split('=',1)
            if not name or name in reports:raise ValueError('Names must be nonempty and unique')
            reports[name]=extract(load(path),source=source,manifest=manifest)
        count=collections.Counter()
        for report in reports.values():
            for b in report['bindings']:
                for line in set(b['text'].splitlines()):count[(b['marker'],line)]+=1
        n=len(reports)
        for report in reports.values():
            for b in report['bindings']:
                b['unique_lines']=[line for line in b['text'].splitlines() if n==1 or count[(b['marker'],line)]<n]
        if a.json:print(json.dumps({'schema_version':1,'decks':reports,'notice':'Comparison aid only. Common text is not proof of copying or incompletion.'},ensure_ascii=False,indent=2))
        else:
            for name,report in reports.items():
                print(f'################ {name}')
                for b in report['bindings']:
                    print(f"[{b['category']}:{b['cycle']}:{b['question_id']}] {b['status']}")
                    for line in b['unique_lines']:print('   ',line)
                for issue in report['issues']:print(name,'REVIEW:',json.dumps(issue,ensure_ascii=False),file=sys.stderr)
        return 1 if any(i['severity']=='error' for r in reports.values() for i in r['issues']) or any(b['status']=='review' for r in reports.values() for b in r['bindings']) else 0
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as exc:
        print('ERROR:',exc,file=sys.stderr);return 2


if __name__=='__main__':sys.exit(main())
