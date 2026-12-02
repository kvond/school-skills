"""Conservative native-Slides response extraction. No scoring, writes or network.

A source is the actual assigned/QA template, not today's different teacher version.
Geometry proposes only recognized writing surfaces; an explicit reviewed manifest
handles nonstandard/multipart/table regions. Ambiguity is data, never an answer.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

MARKER = re.compile(r"\[\[(NOTES|DRAFT|OPTIONAL|BANK|CHALLENGE):([^:\]\s]+):([^:\]\r\n]+)\]\]")
BOILER = {'your answer — then your revision', 'your first answer', 'your revised answer',
          'think first. discuss with a partner. then write.', 'your reasoning and revision',
          'write privately first. discuss after your first answer is recorded.'}
# Explicit source tokens, not a test for whether arbitrary light-colored text is an answer.
WRITING_FILLS = {'F2F6F9', 'F0F0F0', 'F2F2F2', 'EFEFEF', 'FFFF00', 'FFF2CC'}
IDENTITY = (1., 0., 0., 1., 0., 0.)


def resource(raw):
    """Unwrap current MCP, old content-object, or bare native resource, without guessing."""
    if not isinstance(raw, dict):
        raise ValueError('Input must be a native presentation object or supported connector envelope')
    if isinstance(raw.get('slides'), list):
        if any(not isinstance(slide,dict) for slide in raw['slides']):
            raise ValueError('Every native slide must be an object')
        return raw
    if isinstance(raw.get('structuredContent'), dict):
        return resource(raw['structuredContent'])
    if isinstance(raw.get('content'), dict):
        return resource(raw['content'])
    raise ValueError('No native slides array; fetch the full native resource, not an outline/PDF')


def load(path):
    return resource(json.loads(Path(path).read_text()))


def points(dimension):
    unit = dimension.get('unit', 'EMU')
    if unit not in ('EMU', 'PT'):
        raise ValueError('Unsupported dimension unit: ' + str(unit))
    value = float(dimension.get('magnitude', 0)) / (12700 if unit == 'EMU' else 1)
    if not math.isfinite(value):
        raise ValueError('Non-finite geometry')
    return value


def matrix(t):
    unit = t.get('unit', 'EMU')
    factor = 12700 if unit == 'EMU' else 1 if unit == 'PT' else None
    if factor is None:
        raise ValueError('Unsupported transform unit: ' + str(unit))
    m = (float(t.get('scaleX', 1)), float(t.get('shearY', 0)),
         float(t.get('shearX', 0)), float(t.get('scaleY', 1)),
         float(t.get('translateX', 0))/factor, float(t.get('translateY', 0))/factor)
    if not all(math.isfinite(v) for v in m):
        raise ValueError('Non-finite transform')
    return m


def compose(p, c):
    a,b,cx,d,e,f = p
    g,h,i,j,k,l = c
    return (a*g+cx*h, b*g+d*h, a*i+cx*j, b*i+d*j, a*k+cx*l+e, b*k+d*l+f)


def text_of(text):
    return ''.join(x.get('textRun', {}).get('content', '') for x in text.get('textElements', []))


def clean(text):
    return '\n'.join(line.strip() for line in MARKER.sub('', text).splitlines()
                     if line.strip() and line.strip().lower() not in BOILER)


def selector_key(selector):
    if not isinstance(selector, dict) or not isinstance(selector.get('object_id'), str):
        raise ValueError('Region selector requires object_id')
    cell = ('row' in selector, 'column' in selector)
    if cell[0] != cell[1]:
        raise ValueError('Table selector requires both row and column')
    if cell[0]:
        if any(type(selector[k]) is not int or selector[k] < 0 for k in ('row', 'column')):
            raise ValueError('Table row/column must be nonnegative integers')
        return (selector['object_id'], selector['row'], selector['column'])
    return (selector['object_id'],)


def fill_hex(shape):
    fill = shape.get('shapeProperties', {}).get('shapeBackgroundFill', {})
    # A retained solidFill is not visible when NOT_RENDERED, and resolving an
    # inherited theme/page fill needs separate source evidence. Neither proves
    # an intended writing surface for automatic geometry.
    if fill.get('propertyState') not in (None,'RENDERED'):
        return None
    solid = fill.get('solidFill', {})
    rgb = solid.get('color', {}).get('rgbColor')
    if not isinstance(rgb, dict) or solid.get('alpha', 1) < .99:
        return None
    return ''.join(f'{max(0,min(255,round(rgb.get(k,0)*255))):02X}' for k in ('red','green','blue'))


def flatten(slides):
    records, issues = [], []
    seen = set()
    for number, slide in enumerate(slides, 1):
        sid = slide.get('objectId')
        def walk(elements, parent=IDENTITY, ancestors=()):
            for element in elements:
                if not isinstance(element,dict):
                    raise ValueError('Every native page element must be an object')
                oid = element.get('objectId')
                if not oid or oid in seen:
                    issues.append(dict(kind='duplicate_or_missing_object_id', severity='error', slide_id=sid, object_id=oid))
                    continue
                seen.add(oid)
                try:
                    m = compose(parent, matrix(element.get('transform', {})))
                    size = element.get('size', {})
                    w, h = points(size.get('width', {})), points(size.get('height', {}))
                    xy = [(m[0]*x+m[2]*y+m[4], m[1]*x+m[3]*y+m[5]) for x,y in ((0,0),(w,0),(w,h),(0,h))]
                    bounds = [min(x for x,y in xy), min(y for x,y in xy), max(x for x,y in xy), max(y for x,y in xy)]
                    aligned = abs(m[1]) < 1e-8 and abs(m[2]) < 1e-8 and m[0] > 0 and m[3] > 0
                except (ValueError, TypeError, OverflowError) as exc:
                    issues.append(dict(kind='invalid_geometry', severity='error', slide_id=sid, object_id=oid, reason=str(exc)))
                    continue
                common = dict(slide_id=sid, slide_number=number, object_id=oid,
                              bounds=bounds, aligned=aligned, ancestors=list(ancestors), element=element)
                if 'shape' in element:
                    shape = element['shape']
                    records.append(dict(common, selector={'object_id':oid}, key=(oid,),
                                        text=text_of(shape.get('text', {})), fill=fill_hex(shape), kind='shape'))
                if 'table' in element:
                    for r, row in enumerate(element['table'].get('tableRows', [])):
                        for c, cell in enumerate(row.get('tableCells', [])):
                            loc = cell.get('location', {})
                            rr, cc = loc.get('rowIndex', r), loc.get('columnIndex', c)
                            # Table/merged-cell geometry is deliberately NOT inferred.
                            records.append(dict(common, selector={'object_id':oid,'row':rr,'column':cc},
                                                key=(oid,rr,cc), text=text_of(cell.get('text', {})),
                                                fill=None, kind='table_cell', cell=cell))
                walk(element.get('elementGroup', {}).get('children', []), m, ancestors+(oid,))
        walk(slide.get('pageElements', []))
    keys = Counter(r['key'] for r in records)
    for key, count in keys.items():
        if count > 1:
            issues.append(dict(kind='duplicate_region', severity='error', region=list(key)))
    return records, issues


def markers(records):
    out = defaultdict(list)
    for region in records:
        if '[[MARKER-INVENTORY:' in region['text']:
            continue
        for m in MARKER.finditer(region['text']):
            out[m.group(0)].append((region, m.groups()))
    return out


def marker_issues(records):
    issues=[]
    for region in records:
        if '[[MARKER-INVENTORY:' in region['text']:continue
        matches=list(MARKER.finditer(region['text']))
        for prefix in re.finditer(r'\[\[(?:NOTES|DRAFT|OPTIONAL|BANK|CHALLENGE)\b',region['text']):
            if not any(m.start()==prefix.start() for m in matches):
                issues.append(dict(kind='malformed_marker',severity='error',region=region['selector']))
        for m in matches:
            if not m.group(0).isascii() or m.group(3)!=m.group(3).strip():
                issues.append(dict(kind='non_ascii_or_padded_marker',severity='error',marker=m.group(0),region=region['selector']))
    return issues


def writing(region):
    x1,y1,x2,y2 = region['bounds']
    return (region['kind']=='shape' and region['fill'] in WRITING_FILLS and
            x2-x1 >= 40 and y2-y1 >= 24)


def inside_page(region, page_bounds):
    if page_bounds is None:return False
    x1,y1,x2,y2=region['bounds'];width,height=page_bounds
    return x1>=-.01 and y1>=-.01 and x2<=width+.01 and y2<=height+.01


def geometry_target(label, regions, page_bounds):
    """Return a unique conservative suggestion or an explicit reason, never nearest-text."""
    if label['kind']!='shape':
        return None, 'table_marker_requires_manifest'
    if page_bounds is None:
        return None, 'page_geometry_unknown_requires_manifest'
    if not inside_page(label,page_bounds):
        return None, 'marker_outside_page_requires_manifest'
    if not label['aligned']:
        return None, 'rotated_or_sheared_marker_requires_manifest'
    same_slide = [r for r in regions if r['slide_id']==label['slide_id']]
    # Legacy code inside a source-blank/known-placeholder writing field.
    if writing(label) and not clean(label['text']):
        return [label], None
    x1,y1,x2,y2 = label['bounds']
    candidates = [];outside = []
    for region in same_slide:
        if region['key']==label['key'] or not writing(region) or not region['aligned']:
            continue
        a,b,c,d = region['bounds']
        overlap = max(0, min(x2,c)-max(x1,a))
        gap = b-y2
        # A label can include the printed question. It must be above, aligned
        # with >=80% of the smaller width, and within an explicit 64pt gap.
        if -2 <= gap <= 64 and overlap >= .8*min(x2-x1,c-a):
            (candidates if inside_page(region,page_bounds) else outside).append(region)
    if len(candidates)!=1:
        if not candidates and outside:return None, 'writing_surface_outside_page_requires_manifest'
        return None, 'ambiguous_writing_regions' if candidates else 'no_unambiguous_writing_region'
    return candidates, None


def canonical(value):
    """Ignore only ephemeral image URLs, not sourceUrl, styles, geometry or IDs."""
    if isinstance(value, dict):
        return {k:canonical(v) for k,v in value.items() if k not in ('contentUrl','thumbnailUrl')}
    if isinstance(value, list):
        return [canonical(v) for v in value]
    return value


def source_digest(presentation):
    return hashlib.sha256(json.dumps(canonical(presentation),sort_keys=True).encode()).hexdigest()


def static_text_signature(text):
    """Retain visible static text/styles while ignoring only the marker glyphs.

    Native positions are UTF16; regex/run slicing below is in Python characters.
    Keeping these two coordinate systems separate avoids emoji index drift.
    """
    full=text_of(text);spans=[(m.start(),m.end()) for m in MARKER.finditer(full)]
    runs=[];offset=0
    for el in text.get('textElements',[]):
        run=el.get('textRun')
        if not run:continue
        raw=run.get('content','')
        kept=''.join(ch for i,ch in enumerate(raw,offset) if not ch.isspace() and not any(a<=i<b for a,b in spans))
        offset+=len(raw)
        if kept:
            style=canonical(run.get('style',{}))
            if runs and runs[-1]['style']==style:runs[-1]['text']+=kept
            else:runs.append({'text':kept,'style':style})
    paragraphs=[];encoded=full.encode('utf-16-le')
    for el in text.get('textElements',[]):
        if 'paragraphMarker' not in el:continue
        start=el.get('startIndex',0)*2;end=el.get('endIndex',len(encoded)//2)*2
        part=encoded[start:end].decode('utf-16-le',errors='ignore')
        plain=' '.join(MARKER.sub('',part).split())
        if plain:paragraphs.append({'text':plain,'style':canonical(el['paragraphMarker'].get('style',{}))})
    return {'plain_text':' '.join(MARKER.sub('',full).split()),'runs':runs,'paragraphs':paragraphs}


def source_guard(source, current, allowed_regions):
    """Unexpected changes are explicit holds, never stray response text.

    Missing code-only labels/inventory are diagnostics, not a new student
    inventory/readiness gate. Existing found codes retain separate handling.
    """
    allowed = defaultdict(set)
    for key in allowed_regions:
        allowed[key[0]].add(key)
    source_records, _ = flatten(source.get('slides', []))
    code_only_labels = {r['key'][0] for r in source_records if r['kind']=='shape'
                        and MARKER.search(r['text']) and not MARKER.sub('',r['text']).strip()}
    inventories = {r['key'][0] for r in source_records if r['kind']=='shape'
                   and '[[MARKER-INVENTORY:' in r['text']}
    def project(presentation):
        obj = canonical(copy.deepcopy(presentation.get('slides', [])))
        for slide in obj:
            def walk(elements):
                kept=[]
                for element in elements:
                    oid=element.get('objectId'); shape=element.get('shape')
                    if shape is not None:
                        txt=text_of(shape.get('text', {}))
                        if '[[MARKER-INVENTORY:' in txt or (oid in inventories and not txt.strip()):
                            continue
                        if (oid,) in allowed[oid]:
                            shape.pop('text', None)
                        elif oid in code_only_labels and not MARKER.sub('',txt).strip():
                            # An absent source code-only label does not invent
                            # a student requirement or block other found codes.
                            continue
                        else:
                            # Code removal/change is handled by the marker
                            # mapping; compare the retained printed text.
                            shape['text'] = static_text_signature(shape.get('text',{}))
                    if 'table' in element:
                        for r,row in enumerate(element['table'].get('tableRows', [])):
                            for c,cell in enumerate(row.get('tableCells', [])):
                                loc=cell.get('location',{});key=(oid,loc.get('rowIndex',r),loc.get('columnIndex',c))
                                if key in allowed[oid]:cell.pop('text',None)
                                else:cell['text']=static_text_signature(cell.get('text',{}))
                    if 'elementGroup' in element:
                        element['elementGroup']['children']=walk(element['elementGroup'].get('children',[]))
                    kept.append(element)
                return kept
            slide['pageElements']=walk(slide.get('pageElements',[]))
        return obj
    before, after = project(source), project(current)
    changes=[]
    if before!=after:
        a={s.get('objectId'):s for s in before};b={s.get('objectId'):s for s in after}
        for sid in sorted(set(a)|set(b), key=str):
            if a.get(sid)!=b.get(sid):changes.append(sid)
        if [s.get('objectId') for s in before]!=[s.get('objectId') for s in after]:
            changes.append('slide_order')
    if canonical(source.get('pageSize')) != canonical(current.get('pageSize')):
        changes.append('page_size')
    return changes


def extract(raw, *, source=None, manifest=None):
    current=resource(raw); reference=resource(source) if source is not None else current
    page_size=reference.get('pageSize',{})
    width,height=points(page_size.get('width',{})),points(page_size.get('height',{}))
    page_bounds=(width,height) if width>0 and height>0 else None
    regions, issues=flatten(current['slides']); ref_regions, ref_issues=flatten(reference['slides'])
    issues += ref_issues if source is not None else []
    issues += marker_issues(regions)
    if source is not None:issues += marker_issues(ref_regions)
    found, ref_found=markers(regions),markers(ref_regions)
    by_key={r['key']:r for r in regions};ref_by_key={r['key']:r for r in ref_regions}
    configs={}
    if manifest is not None:
        if source is None:
            raise ValueError('Explicit manifest requires --source for source/field verification')
        if not isinstance(manifest,dict) or manifest.get('schema_version')!=1 or not isinstance(manifest.get('bindings'),list):
            raise ValueError('Manifest requires schema_version1 and a bindings list')
        for field,actual in [('source_presentation_id',reference.get('presentationId')),('source_revision',reference.get('revisionId')),('source_sha256',source_digest(reference))]:
            if field in manifest and manifest[field]!=actual:
                raise ValueError('Manifest '+field+' does not match the supplied actual source')
        for entry in manifest['bindings']:
            if not isinstance(entry,dict):
                raise ValueError('Each manifest binding must be an object')
            code=entry.get('marker','')
            if not MARKER.fullmatch(code) or code in configs:
                raise ValueError('Manifest has malformed or duplicate full marker: '+code)
            if not isinstance(entry.get('response_regions'),list) or not entry['response_regions']:
                raise ValueError('Manifest binding needs nonempty response_regions')
            configs[code]=entry
        for code in configs:
            if code not in ref_found:
                raise ValueError('Manifest marker is absent from the supplied source: '+code)
    bindings=[];owners=defaultdict(set);allowed=set()
    for code, hits in found.items():
        if len(hits)!=1:
            issues.append(dict(kind='duplicate_marker',severity='error',marker=code,count=len(hits)));continue
        label,parts=hits[0]; ref_hits=ref_found.get(code,[])
        if source is not None and len(ref_hits)!=1:
            issues.append(dict(kind='marker_not_uniquely_in_source',severity='error',marker=code));continue
        ref_label=ref_hits[0][0] if source is not None else label
        if source is not None and (label['key']!=ref_label['key'] or label['slide_id']!=ref_label['slide_id']):
            issues.append(dict(kind='marker_moved_from_source',severity='error',marker=code));continue
        method='source_geometry' if source is not None else 'geometry_only'
        prompt=clean(ref_label['text']) if not writing(ref_label) else ''
        if manifest is not None:
            entry=configs.get(code)
            if not entry:
                issues.append(dict(kind='unmapped_marker',severity='error',marker=code));continue
            if entry.get('slide_id')!=ref_label['slide_id'] or selector_key(entry.get('marker_region',{}))!=ref_label['key']:
                issues.append(dict(kind='manifest_marker_mismatch',severity='error',marker=code));continue
            try:
                keys=[selector_key(s) for s in entry['response_regions']]
                targets=[ref_by_key[k] for k in keys]
                if len(set(keys))!=len(keys) or any(t['slide_id']!=ref_label['slide_id'] for t in targets):
                    raise ValueError('Duplicate/moved response region')
                prompt='\n'.join(clean(ref_by_key[selector_key(s)]['text']) for s in entry.get('prompt_regions',[])) or prompt
            except (KeyError,ValueError) as exc:
                issues.append(dict(kind='manifest_region_missing_or_invalid',severity='error',marker=code,reason=str(exc)));continue
            method='manifest'
        else:
            targets,problem=geometry_target(ref_label,ref_regions,page_bounds)
            if problem:
                issues.append(dict(kind=problem,severity='error',marker=code,marker_region=ref_label['selector']));continue
            # A nonblank legacy inside field cannot be distinguished from a
            # printed question without its actual source/explicit manifest.
            if source is None and targets[0]['key']==label['key'] and clean(label['text']):
                issues.append(dict(kind='legacy_inside_requires_source',severity='error',marker=code));continue
        if label['key'] not in {t['key'] for t in targets}:
            prompt=clean(ref_label['text'])
        keys=[t['key'] for t in targets]
        for key in keys:owners[key].add(code)
        conflicting=[k for k in keys if len(owners[k])>1]
        if conflicting:
            affected=set().union(*(owners[k] for k in conflicting))
            for claimant in sorted(affected):
                issues.append(dict(kind='response_region_shared_by_codes',severity='error',marker=claimant,
                                   possible_markers=sorted(affected),regions=[by_key[k]['selector'] if k in by_key else list(k) for k in conflicting]))
            # Do not leave an ambiguous response attributed to the first owner.
            # Exact conflicting selectors stay in the diagnostic for source review.
            bindings=[b for b in bindings if b['marker'] not in affected]
            continue
        actual=[];problem=None
        for target in targets:
            region=by_key.get(target['key'])
            if region is None or region['slide_id']!=label['slide_id']:
                problem='response_region_missing_or_moved';break
            if region['kind']=='shape' and (region['bounds'][2]-region['bounds'][0]<40 or region['bounds'][3]-region['bounds'][1]<24):
                problem='response_surface_too_small_or_degenerate';break
            if region['key']==label['key'] and len(MARKER.findall(region['text']))>1:
                problem='multiple_markers_in_response_region';break
            if region['key']!=label['key'] and MARKER.search(region['text']):
                problem='response_region_contains_another_marker';break
            txt=clean(region['text']);template=clean(target['text']) if source is not None else None
            if source is not None and txt==template:txt=''
            elif source is not None and template:
                # Retain exact field text rather than guessing which substring
                # is a learner's contribution to a nonempty source field.
                problem='nonempty_source_field_requires_review'
            actual.append(dict(region=region['selector'],text=txt,raw_text=region['text'],source_text=template,
                               bounds_pt=[round(v,4) for v in region['bounds']] if region['kind']=='shape' else None,
                               geometry_scope='shape' if region['kind']=='shape' else 'table_container_only',
                               container_bounds_pt=[round(v,4) for v in region['bounds']] if region['kind']=='table_cell' else None))
        if problem and problem!='nonempty_source_field_requires_review':
            issues.append(dict(kind=problem,severity='error',marker=code));continue
        if problem:issues.append(dict(kind=problem,severity='error',marker=code))
        allowed.update(keys)
        bindings.append(dict(marker=code,category=parts[0],cycle=parts[1],question_id=parts[2],
                             slide_id=label['slide_id'],slide_number=label['slide_number'],
                             marker_region=label['selector'],method=method,prompt=prompt,regions=actual,
                             text='\n'.join(a['text'] for a in actual if a['text']),
                             status='review' if problem or source is None else 'extracted',
                             review_reasons=[problem] if problem else ['source_not_supplied'] if source is None else []))
    # Missing student codes are warnings, not invented denominator items.
    if source is not None:
        for code in ref_found.keys()-found.keys():
            issues.append(dict(kind='source_marker_absent_in_copy',severity='warning',marker=code))
        # Allow every source-bound response field in source comparison, including
        # a field whose code alone was removed from an otherwise available copy.
        for code,hits in ref_found.items():
            if len(hits)!=1:continue
            if code in configs:
                allowed.update(selector_key(s) for s in configs[code]['response_regions'])
            elif manifest is None:
                targets,problem=geometry_target(hits[0][0],ref_regions,page_bounds)
                if not problem:allowed.update(t['key'] for t in targets)
        changes=source_guard(reference,current,allowed)
        if changes:
            issues.append(dict(kind='unexpected_source_change',severity='error',slides=changes))
            for binding in bindings:
                binding['status']='review';binding['review_reasons'].append('unexpected_source_change')
    else:changes=[]
    # Any mapping conflict affecting a region invalidates BOTH claimants.
    invalid={i.get('marker') for i in issues if i['severity']=='error'}
    for binding in bindings:
        if binding['marker'] in invalid:
            binding['status']='review'
            binding['review_reasons'] += [i['kind'] for i in issues if i.get('marker')==binding['marker'] and i['severity']=='error' and i['kind'] not in binding['review_reasons']]
    return dict(schema_version=1,presentation_id=current.get('presentationId'),revision=current.get('revisionId'),
                source_presentation_id=reference.get('presentationId') if source is not None else None,
                source_revision=reference.get('revisionId') if source is not None else None,
                source_sha256=source_digest(reference) if source is not None else None,
                found_markers=[dict(marker=code,category=hits[0][1][0],cycle=hits[0][1][1],question_id=hits[0][1][2],
                                    occurrences=len(hits),regions=[hit[0]['selector'] for hit in hits]) for code,hits in found.items()],
                bindings=bindings,issues=issues,source_changes=changes,
                notice='Extraction only: no readiness, identity, completion, copied-text, correctness or grade decisions.')
