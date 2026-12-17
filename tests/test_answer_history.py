"""Fictional-only tests of immutable baselines and native revision observations."""
import copy
import importlib.util
import json
from pathlib import Path
import stat
import tempfile

MODULE = Path(__file__).parents[1] / 'skills/student-feedback/scripts/answer_history.py'
spec = importlib.util.spec_from_file_location('answer_history', MODULE)
history = importlib.util.module_from_spec(spec)
spec.loader.exec_module(history)


def item():
    code = 'NOTES:FW14:CA2-Q'
    return {'mode':'first','student_key':'fictional-001','course':'Forensics','section':'fictional-section',
        'assignment_pair':{'verified':True,'key':'fictional-pair','first_assignment_id':'F','revision_assignment_id':'S'},
        'question_code':code,'response_code':code,'slide_number':32,'prompt':'Explain the evidence.',
        'raw_text':'  An exact first answer.\n','evidence_status':'available',
        'binding':{'verified':True,'canonical_code':code,'response_code':code,'template_file_id':'template',
            'template_revision':'assigned-r1','template_sha256':'a'*64,'template_slide_id':'source-slide'},
        'native_selectors':{'slide_id':'copy-slide','response_regions':[{'object_id':'answer'}],'prompt_regions':[{'object_id':'prompt'}]},
        'source':{'verified':True,'file_id':'same-copy','revision_before':'r1','revision_after':'r1',
            'read_before':'2026-12-15T10:01:00Z','read_after':'2026-12-15T10:02:00Z',
            'turn_in':{'verified':True,'kind':'_F','assignment_id':'F','submission_id':'submit-F',
                'submitted_at':'2026-12-15T10:00:00Z','source_revision':'r1'}},
        'timing':{'verified':True,'stage':'first_grading','prior_grading_exists':False,
            'feedback_or_revision_started':False,'grading_event_id':'grade-1','first_graded_at':'2026-12-15T10:03:00Z'}}


def readback(rows=()):
    return {'tab':history.TAB,'readback_verified':True,'headers':history.HEADERS,'rows':list(rows)}


def saved(first=None):
    result = history.plan([first or item()], readback())
    assert result['counts'] == {'planned':1,'skipped':0,'held':0}
    return result['append_rows'][0]['values']


def revision(text='An explanation with evidence.', version='r2'):
    result = item(); result.update(mode='comparison',raw_text=text)
    result['source'].update(revision_before=version,revision_after=version,
        read_before='2026-12-16T10:01:00Z',read_after='2026-12-16T10:02:00Z')
    result['source']['turn_in'].update(kind='_S',assignment_id='S',submission_id='submit-S',
        submitted_at='2026-12-16T10:00:00Z',source_revision=version)
    result['timing']={'verified':True,'stage':'revision_review','compared_at':'2026-12-16T10:03:00Z'}
    return result


def test_first_is_lossless_literal_once_and_conflicting_first_never_overwrites():
    first = item(); first['raw_text'] = '=not_a_formula\n' + ('exact α 😀\n' * 1500)
    row = saved(first); assert row[11] == first['raw_text'] and len(row[11]) > 1500
    plan = history.plan([first], readback([row])); assert plan['counts']['skipped'] == 1
    changed = copy.deepcopy(first); changed['raw_text'] += 'changed'
    plan = history.plan([changed], readback([row])); assert plan['counts']['held'] == 1 and not plan['append_rows']
    planned = history.plan([first],readback())['append_rows'][0]
    assert planned['cells'][11] == {'userEnteredValue':{'stringValue':first['raw_text']}}
    assert all(set(c['userEnteredValue']) == {'stringValue'} for c in planned['cells'])


def test_drift_late_capture_unverified_binding_and_invalid_times_hold():
    for mutate in [lambda x:x['source'].update(revision_after='drift'),
        lambda x:x['timing'].update(prior_grading_exists=True),
        lambda x:x['timing'].update(feedback_or_revision_started=True),
        lambda x:x['binding'].update(verified=False),
        lambda x:x['source'].update(read_after='2026-12-15T09:00:00Z')]:
        value=item();mutate(value); result=history.plan([value],readback())
        assert result['counts']['held'] == 1 and not result['append_rows']


def test_full_codes_assignment_pairs_and_sections_cannot_collide():
    a=item(); b=item(); b['question_code']=b['response_code']='NOTES:FW15:CA2-Q'
    b['binding'].update(canonical_code=b['question_code'],response_code=b['response_code'])
    c=item();c['section']='another-section'
    d=item();d['assignment_pair']['first_assignment_id']='different-F';d['source']['turn_in']['assignment_id']='different-F'
    rows=history.plan([a,b,c,d],readback())['append_rows']
    assert len(rows)==4 and len({r['values'][2] for r in rows})==4


def test_blank_is_saved_unavailable_is_held_and_filled_blank_never_claims_growth():
    first=item();first.update(raw_text=' \n',evidence_status='blank');row=saved(first)
    unavailable=item();unavailable.update(raw_text='',evidence_status='unavailable')
    assert history.plan([unavailable],readback())['counts']['held']==1
    result=history.plan([revision()],readback([row]));assert result['append_rows'][0]['values'][13]=='filled blank; conceptual review required'
    assert result['append_rows'][0]['values'][11]==' \n'


def test_same_deck_revision_and_explicit_draft_partner_compare_without_box_changes():
    row=saved();later=revision();result=history.plan([later],readback([row]));observation=result['append_rows'][0]['values']
    assert observation[14]==row[14] and observation[15]=='r2' and observation[11]==row[11]
    assert observation[13]=='text changed; conceptual review required'
    assert history.plan([later],readback([row,observation]))['counts']['skipped']==1
    later['response_code']='DRAFT:FW14:CA2-Q';later['binding'].update(response_code=later['response_code'],paired_with=later['question_code'])
    later['native_selectors']['response_regions']=[{'object_id':'existing-revised-answer'}]
    assert history.plan([later],readback([row]))['counts']['planned']==1
    later['binding'].pop('paired_with');assert history.plan([later],readback([row]))['counts']['held']==1


def test_later_unchanged_is_observation_not_second_first_grade_or_growth():
    first=item();row=saved(first);later=revision(first['raw_text'],version='r1')
    result=history.plan([later],readback([row]));assert result['append_rows'][0]['values'][13]=='unchanged; conceptual review required'
    replay=revision();replay['source']['turn_in']['submitted_at']='2026-12-15T10:00:00Z'
    assert history.plan([replay],readback([row]))['counts']['held']==1
    inconsistent=revision('different text',version='r1');assert history.plan([inconsistent],readback([row]))['counts']['held']==1
    assert history.plan([revision()],readback())['counts']['held']==1
    assert history.plan([first,revision()],readback())['counts']=={'planned':1,'skipped':0,'held':1}


def test_conflicting_native_evidence_is_held_against_saved_and_pending_comparisons():
    first=saved(); a=revision('Observed text B.'); b=revision('Contradictory text C.')
    observed=history.plan([a],readback([first]))['append_rows'][0]['values']
    assert history.plan([b],readback([first,observed]))['counts']=={'planned':0,'skipped':0,'held':1}
    assert history.plan([a,b],readback([first]))['counts']=={'planned':1,'skipped':0,'held':1}
    b['source']['turn_in'].update(submission_id='another-S',submitted_at='2026-12-16T10:00:30Z')
    assert history.plan([b],readback([first,observed]))['counts']['held']==1
    later=copy.deepcopy(a);later['source']['turn_in'].update(submission_id='later-S',submitted_at='2026-12-17T10:00:00Z')
    later['source'].update(read_before='2026-12-17T10:01:00Z',read_after='2026-12-17T10:02:00Z')
    later['timing']['compared_at']='2026-12-17T10:03:00Z'
    assert history.plan([later],readback([first,observed]))['counts']['planned']==1
    assert history.plan([a],readback([first,observed]))['counts']['skipped']==1
    b['source'].update(revision_before='r3',revision_after='r3');b['source']['turn_in']['source_revision']='r3'
    assert history.plan([b],readback([first,observed]))['counts']['planned']==1


def test_already_contradictory_history_requires_reconciliation_before_planning():
    import pytest
    first=saved();observed=history.plan([revision('Text B.')],readback([first]))['append_rows'][0]['values']
    contradiction=dict(zip(history.HEADERS,observed))
    contradiction['Revised answer']='Text C.';contradiction['Answer hash']=history.sha('Text C.')
    contradiction['Event key']=history.comparison_key(contradiction)
    rows=[first,observed,[contradiction[h] for h in history.HEADERS]];original=copy.deepcopy(rows)
    with pytest.raises(ValueError,match='conflicting immutable native evidence'):
        history.plan([revision('Text D.',version='r3')],readback(rows))
    assert rows==original


def test_cell_overflow_and_template_drift_hold_without_truncation():
    value=item();value['raw_text']='😀'*25001
    result=history.plan([value],readback());assert result['counts']['held']==1 and 'cell limit' in result['holds'][0]['reason']
    later=revision();later['binding']['template_revision']='another-assigned-version'
    assert history.plan([later],readback([saved()]))['counts']['held']==1


def test_history_tampering_is_not_accepted_as_verified_baseline():
    import pytest
    row=saved();row[11]+='tampered'
    with pytest.raises(ValueError):history.plan([revision()],readback([row]))


def test_cli_private_plan_counts_mode_no_overwrite_and_git_symlink_routes(capsys):
    import pytest
    with tempfile.TemporaryDirectory() as directory:
        root=Path(directory);source=root/'input.json';previous=root/'history.json';output=root/'plan.json'
        source.write_text(json.dumps({'schema_version':1,'items':[item()]}));previous.write_text(json.dumps(readback()))
        args=['--input',str(source),'--history',str(previous),'--out',str(output)]
        assert history.main(args)==0
        assert json.loads(capsys.readouterr().out)=={'planned':1,'skipped':0,'held':0}
        assert stat.S_IMODE(output.stat().st_mode)==0o600
        assert history.main(args)==2;capsys.readouterr()
        checkout=root/'checkout';checkout.mkdir();(checkout/'.git').write_text('gitdir: elsewhere')
        (root/'into-git').symlink_to(checkout,target_is_directory=True)
        with pytest.raises(ValueError):history.private_path(root/'into-git'/'leak.json')
        (checkout/'outside').symlink_to(root,target_is_directory=True)
        with pytest.raises(ValueError):history.private_path(checkout/'outside'/'leak.json')
        assert history.private_path(root/'safe.json')==(root/'safe.json').resolve()


def test_comment_reply_rows_do_not_break_planning_and_must_be_well_formed():
    # Katherine, 2026-12-16: "Read replies too". Reply rows share the tab but are never baselines.
    first = saved()
    reply = dict.fromkeys(history.HEADERS, '')
    reply.update({'Event key':'reply:same-copy:fictional-comment:fictional-reply','Entry type':'comment reply',
                  'Revised answer':'Because the blood dried first.','Student key':'fictional-001',
                  'Course':'Forensics','Section':'fictional-section','Baseline key':first[2],
                  'Question code':'NOTES:FW14:CA2-Q','Source file':'same-copy'})
    reply_row = [reply[h] for h in history.HEADERS]
    plan = history.plan([item()], readback([first, reply_row]))
    assert plan['counts'] == {'planned':0,'skipped':1,'held':0}
    plan = history.plan([revision()], readback([first, reply_row]))
    assert plan['counts']['planned'] == 1
    for bad in ({'Event key':'fictional-comment'}, {'Revised answer':'  '}, {'Student key':''},
                {'Event key':'reply:other-copy:fictional-comment:fictional-reply'},
                {'Event key':'reply:same-copy::fictional-reply'}):
        broken = dict(reply, **bad)
        try:
            history.plan([item()], readback([first, [broken[h] for h in history.HEADERS]]))
            raise AssertionError('malformed reply row accepted')
        except ValueError:
            pass
    try:
        history.plan([item()], readback([first, reply_row, reply_row]))
        raise AssertionError('duplicate reply row accepted')
    except ValueError:
        pass


def test_feedback_column_is_last_and_not_hashed():
    assert history.HEADERS[-1] == 'Feedback' and len(history.HEADERS) == 26
    assert 'Feedback' not in history.BASE_FIELDS
    plain = history.plan([item()], readback([]))
    with_fb = item(); with_fb['feedback'] = 'Can you say the same thing using the word mist?'
    posted = history.plan([with_fb], readback([]))
    row = dict(zip(history.HEADERS, posted['append_rows'][0]['values']))
    assert row['Feedback'] == with_fb['feedback']
    assert row['Baseline hash'] == dict(zip(history.HEADERS, plain['append_rows'][0]['values']))['Baseline hash']


def test_feedback_must_be_text_and_old_rows_still_read():
    bad = item(); bad['feedback'] = ['not text']
    assert history.plan([bad], readback([]))['holds']
    first = history.plan([item()], readback([]))['append_rows'][0]['values']
    replay = history.plan([item()], readback([first[:-1]]))  # a 25-value row from before Feedback
    assert replay['counts'] == {'planned': 0, 'skipped': 1, 'held': 0}
