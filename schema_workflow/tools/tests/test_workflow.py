"""Orchestration behavior through real fake-CLI subprocesses; no model/SDK."""
import importlib.util
import hashlib
import json
from pathlib import Path
import sys

import pytest

MODULE = Path(__file__).resolve().parents[2] / 'workflow.py'
spec = importlib.util.spec_from_file_location('standalone_workflow_test', MODULE)
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)

FAKE = r'''
import json, os, sys
from pathlib import Path
kind = Path(__file__).stem
args = sys.argv[1:]
def option(key, default=None):
    return args[args.index(key)+1] if key in args else default
out = Path(option('--resume') or option('--out'))
plan = Path(os.environ['WORKFLOW_FAKE_PLAN'])
data = json.loads(plan.read_text())
step = data['steps'].pop(0)
assert step.pop('module') == kind, (kind, step)
events = data.setdefault('events', [])
events.append({'module':kind, 'out':str(out), 'argv':args})
plan.write_text(json.dumps(data))
out.mkdir(parents=True, exist_ok=True)
old = json.loads((out/'state.json').read_text()) if (out/'state.json').exists() else {'calls':0, 'attempt':0, 'jobs':0}
status = step.get('status','complete')
reason = step.get('reason','done' if status=='complete' else 'implementation_failed')
value = {'status':status,'stop_reason':reason,'calls_used':step.get('calls',old['calls']+1 if kind=='implement' else 1)}
if kind=='implement':
    if old.get('pending'):
        old['pending'] = False
    else:
        old['attempt'] += 1
        old['jobs'] += 1
    attempt = out/'attempts'/f"{old['attempt']:02d}"
    attempt.mkdir(parents=True, exist_ok=True)
    schema = out/'inputs/schema'
    schema.mkdir(parents=True, exist_ok=True)
    (schema/'root.yaml').write_text('fixed schema')
    value.update(schema='inputs/schema',kernel=None,feedback=None)
    if step.get('kernel',True):
        kernel = attempt/'kernel'
        kernel.mkdir(exist_ok=True)
        (kernel/'entry.py').write_text('complete source '+str(old['attempt']))
        value['kernel'] = str(kernel.relative_to(out))
    if status!='interrupted':
        (attempt/'feedback.json').write_text(json.dumps({'diagnosis':reason,'job':'original-job'}))
        value['feedback'] = str((attempt/'feedback.json').relative_to(out))
    old.update(calls=value['calls_used'],pending=status=='interrupted')
    (out/'state.json').write_text(json.dumps(old))
else:
    (out/'notes.md').write_text('concrete decision evidence')
    schema = out/'schema'
    schema.mkdir(exist_ok=True)
    (schema/'root.yaml').write_text('schema '+out.name)
    value.update(schema='schema',notes='notes.md')
    if kind=='optimize':
        value.update(decision=step.get('decision','keep'),required_fix=step.get('required',False))
(out/'result.json').write_text(json.dumps(value))
print(str(out/'result.json') if not step.get('bad_stdout') else str(out/'wrong.json'))
sys.exit(step.get('code',{'complete':0,'incomplete':1,'interrupted':2}[status]))
'''


@pytest.fixture
def setup(tmp_path, monkeypatch):
    scripts = {}
    for name in ('design', 'implement', 'optimize'):
        path = tmp_path / (name + '.py')
        path.write_text(FAKE)
        scripts[name] = path
    monkeypatch.setattr(w, 'SCRIPTS', scripts)
    plan = tmp_path/'plan.json'
    monkeypatch.setenv('WORKFLOW_FAKE_PLAN',str(plan))
    (tmp_path/'task.md').write_text('fixed task')
    schema=tmp_path/'schema'
    schema.mkdir()
    (schema/'root.yaml').write_text('initial schema')
    kernel=tmp_path/'seed'
    kernel.mkdir()
    (kernel/'entry.py').write_text('seed source')
    (tmp_path/'feedback.json').write_text('{}')
    def launch(steps, start='schema', extra=()):
        plan.write_text(json.dumps({'steps':steps}))
        args=['--task',str(tmp_path/'task.md'),'--out',str(tmp_path/'run'), *extra]
        if start!='task':
            args+=['--schema',str(schema)]
        if start=='external':
            args+=['--kernel',str(kernel),'--feedback',str(tmp_path/'feedback.json')]
        code=w.main(args)
        return code, w.read(tmp_path/'run/result.json')
    return tmp_path,plan,launch


def I(**kw): return {'module':'implement',**kw}
def O(**kw): return {'module':'optimize',**kw}


@pytest.mark.parametrize('start', ['task','schema','external'])
def test_three_starts_complete_and_do_not_replay(setup,start,capsys):
    base,plan,launch=setup
    steps=([{'module':'design'}] if start=='task' else [O()] if start=='external' else []) + [I(),O()]
    code,result=launch(steps,start)
    assert code==0 and result['stop_reason']=='done'
    before=w.read(plan)
    assert not before['steps']
    assert w.main(['--resume',str(base/'run')])==0
    assert w.read(plan)==before
    pair=result['last_usable']
    assert '/attempts/01/kernel' in pair['kernel'] and pair['feedback'].endswith('/attempts/01/feedback.json')
    assert set(result)=={'status','stop_reason','last_usable','latest_attempt'}
    events=before['events']
    assert all('--reference' not in event['argv'] for event in events)
    if start=='external':
        assert [e['module'] for e in events]==['optimize','implement','optimize']
        assert [e['argv'][e['argv'].index('--max-calls')+1] for e in events if e['module']=='optimize']==['1','1']
    assert capsys.readouterr().out.splitlines()==[str(base/'run/result.json')]*2


@pytest.mark.parametrize('changed', ['environment.json', 'neighbor/dispatch.yaml'])
@pytest.mark.parametrize('neighbor_entry', ['neighbor', 'neighbor/root.yaml'])
def test_references_reach_design_and_only_materials_reach_implement(setup, monkeypatch, changed, neighbor_entry):
    base,plan,launch=setup
    reference=base/'environment.json'
    reference.write_text('{"source":"cache","arch":"sm_103"}')
    neighbor=base/'neighbor'
    neighbor.mkdir()
    (neighbor/'root.yaml').write_text('reference schema')
    (neighbor/'dispatch.yaml').write_text('reference dispatch')
    monkeypatch.chdir(base)
    code,_=launch([{'module':'design'},I(),O()],start='task',
                  extra=['--reference','environment.json','--reference',neighbor_entry])
    assert code==0
    events=w.read(plan)['events']
    args=events[0]['argv']
    expected=[str(reference),str(base/neighbor_entry)]
    assert [args[index+1] for index,key in enumerate(args) if key=='--reference']==expected
    implement_args=events[1]['argv']
    assert [implement_args[index+1] for index,key in enumerate(implement_args) if key=='--reference']==[str(reference)]
    assert implement_args[implement_args.index('--feedback')+1] == str(base/'run/design/notes.md')
    assert '--reference' not in events[2]['argv']
    state=w.read(base/'run/state.json')
    assert state['config']['reference']==expected
    assert str(reference) in state['inputs'] and str(neighbor) in state['inputs']
    before=w.read(plan)
    assert w.main(['--resume',str(base/'run')])==0
    (base/changed).write_text('changed reference bytes')
    assert w.main(['--resume',str(base/'run')])==1
    assert w.read(base/'run/result.json')['stop_reason']=='input_changed'
    assert w.read(base/'run/result.json')['last_usable'] is None
    assert w.read(plan)==before


@pytest.mark.parametrize('start', ['schema','external'])
def test_schema_neighbor_requires_the_design_start(setup,start):
    base,_,launch=setup
    (base/'schema/dispatch.yaml').write_text('index')
    with pytest.raises(SystemExit) as error:
        launch([],start=start,extra=['--reference',str(base/'schema')])
    assert error.value.code==2
    assert not (base/'run').exists()


@pytest.mark.parametrize('indexes', [('dispatch.md',), ('dispatch.yml',), ('dispatch.yaml', 'dispatch.md')])
def test_legacy_or_ambiguous_reference_cannot_be_passed_as_ordinary_material(setup, indexes):
    base, _, launch = setup
    neighbor = base/'neighbor'
    neighbor.mkdir()
    for name in ('root.yml', *indexes):
        (neighbor/name).write_text('ambiguous reference fixture')
    with pytest.raises(SystemExit) as rejected:
        launch([], start='task', extra=['--reference', str(neighbor/'root.yml')])
    assert rejected.value.code == 2 and not (base/'run').exists()


def test_missing_sibling_cannot_stand_in_for_a_schema_reference(setup):
    base, _, launch = setup
    neighbor = base/'schema'
    (neighbor/'dispatch.yaml').write_text('fixture index')
    with pytest.raises(SystemExit) as rejected:
        launch([], start='task', extra=['--reference', str(neighbor/'absent.yml')])
    assert rejected.value.code == 2 and not (base/'run').exists()


def test_resume_detects_a_changed_reference_boundary_even_with_same_file_bytes(setup):
    base, plan, launch = setup
    material = base/'ordinary'
    material.mkdir()
    reference = material/'facts.json'
    reference.write_text('{"fact":"fixture"}')
    assert launch([{'module':'design'}, I(), O()], start='task', extra=['--reference', str(reference)])[0] == 0
    before = w.read(plan)
    for name in ('root.yml', 'dispatch.yaml'):
        (material/name).write_text('new sibling')
    assert w.main(['--resume', str(base/'run')]) == 1
    assert w.read(base/'run/result.json')['stop_reason'] == 'input_changed'
    assert w.read(plan) == before


def test_resume_cannot_replace_references(setup):
    base,plan,launch=setup
    launch([{'module':'design'},I(),O()],start='task',extra=['--reference',str(base/'feedback.json')])
    before=w.read(plan)
    with pytest.raises(SystemExit) as error:
        w.main(['--resume',str(base/'run'),'--reference',str(base/'task.md')])
    assert error.value.code==2
    assert w.read(plan)==before


def test_older_state_reuses_ordinary_references_after_resume_and_revise(setup):
    base, plan, launch = setup
    ref = base / 'environment.txt'
    ref.write_text('ordinary environment')
    steps = [I(status='interrupted'), I(), O(decision='revise'), I(), O()]
    assert launch(steps, extra=['--reference', str(ref)])[0] == 2
    state_file = base / 'run/state.json'
    state = w.read(state_file)
    del state['config']['material_references']
    w.save(state_file, state)
    assert w.main(['--resume', str(base/'run')]) == 0
    events = w.read(plan)['events']
    assert '--reference' not in events[1]['argv']
    new = events[3]['argv']
    assert new[new.index('--reference') + 1] == str(ref)


def test_reference_cannot_contain_output_directory(setup):
    base,_,launch=setup
    with pytest.raises(SystemExit) as error:
        launch([],start='task',extra=['--reference',str(base)])
    assert error.value.code==2
    assert not (base/'run').exists()


def test_real_design_snapshots_environment_and_delivers_it_to_writer(setup,monkeypatch):
    """Run the actual Design CLI material path, replacing only its model call."""
    base,_,launch=setup
    script=base/'design_materials.py'
    script.write_text(f'''
import sys
sys.path.insert(0, {str(MODULE.parents[1])!r})
from schema_design.tools import runner as design
def inspect(self, prompt, output_schema, phase):
    self.result['calls_used'] += 1
    self.last_reads = []
    if phase == 'select':
        return {{'references': [], 'notes': 'CPU material delivery check'}}
    (self.out/'cpu_writer_prompt.txt').write_text(prompt)
    return {{'files': [], 'notes': 'CPU material delivery check; no model or GPU invocation',
             'missing': ['CPU fixture stops after inspecting the fixed input']}}
design.Run.call = inspect
raise SystemExit(design.main())
''')
    monkeypatch.setitem(w.SCRIPTS,'design',script)
    reference=MODULE.parent/'examples/vector_add/environment.json'
    code,result=launch([],start='task',extra=['--reference',str(reference)])
    assert code==1 and result['stop_reason']=='needs_input'
    out=base/'run/design'
    manifest=w.read(out/'input/manifest.json')
    record=next(item for item in manifest['files'] if item['source']==str(reference))
    original=reference.read_bytes()
    assert (out/record['snapshot']).read_bytes()==original
    assert record['sha256']==hashlib.sha256(original).hexdigest()
    assert record['snapshot'] in manifest['bindings']['explicit_reference_files']
    assert original.decode() in (out/'cpu_writer_prompt.txt').read_text()
    assert w.read(out/'result.json')['schema'] is None


def test_repair_resumes_one_directory_and_accumulates_calls(setup):
    base,plan,launch=setup
    code,result=launch([I(),O(decision='repair',required=True),I(calls=2),O()])
    assert code==0
    events=w.read(plan)['events']
    assert events[0]['out']==events[2]['out'] and '--resume' in events[2]['argv']
    assert '--feedback' in events[2]['argv']
    assert result['last_usable']['kernel'].endswith('attempts/02/kernel')
    assert w.read(base/'run/state.json')['versions'][0]['implementation']['calls_used']==2


def test_external_repair_first_build_and_reserved_optimize(setup):
    base,plan,launch=setup
    code,_=launch([O(decision='repair',required=True),I(),O()], 'external')
    assert code==0
    event=w.read(plan)['events'][1]
    assert '--out' in event['argv'] and '--resume' not in event['argv'] and '--kernel' in event['argv']


def test_external_references_follow_first_optimize_snapshot_through_revise(setup, monkeypatch):
    import shutil
    base, plan, launch = setup
    explicit = base / 'ordinary.txt'
    explicit.write_text('caller-supplied bytes')
    attached = base / 'prior.txt'
    attached.write_text('bytes attached by the prior implementation')
    fixed_roots = []
    run_child = w.Workflow.child

    def child_with_manifest(self):
        value = run_child(self)
        action = self.state['action']
        if action.get('external'):
            out = self.run / action['out']
            entries = []
            for index, source in enumerate([explicit, attached]):
                root = out / 'input/reference' / str(index)
                root.mkdir(parents=True)
                shutil.copyfile(source, root / source.name)
                fixed_roots.append(str(root))
                files = {source.name: hashlib.sha256(source.read_bytes()).hexdigest()}
                entries.append({'snapshot': str(root.relative_to(out)), 'files': files, 'sha256': w.digest(root)})
            w.save(out/'input/manifest.json', {'bindings': {'references': entries}})
        return value

    monkeypatch.setattr(w.Workflow, 'child', child_with_manifest)
    code, _ = launch([O(decision='repair', required=True), I(), O(decision='revise'), I(), O()],
                     start='external', extra=['--reference', str(explicit)])
    assert code == 0
    refs = [[argv[i + 1] for i, option in enumerate(argv) if option == '--reference']
            for argv in [event['argv'] for event in w.read(plan)['events']]]
    assert refs == [[str(explicit)], fixed_roots, [], fixed_roots, []]
    (Path(fixed_roots[1]) / attached.name).write_text('changed')
    assert w.main(['--resume', str(base/'run')]) == 1
    assert w.read(base/'run/result.json')['stop_reason'] == 'input_changed'


def test_revise_new_version_retests_and_uses_latest_source(setup):
    base,plan,launch=setup
    code,result=launch([I(),O(decision='revise'),I(),O()])
    assert code==0 and result['last_usable']['kernel'].startswith('v002/')
    events=w.read(plan)['events']
    assert events[2]['argv'][events[2]['argv'].index('--kernel')+1].endswith('v001/implement/attempts/01/kernel')
    assert events[2]['argv'][events[2]['argv'].index('--schema')+1].endswith('v001/optimize/01/schema')


def test_fixed_materials_reach_each_new_version_without_readding_on_repair(setup):
    base,plan,launch=setup
    reference=base/'language.json'
    reference.write_text('{"language":"CPU fixture"}')
    neighbor=base/'neighbor'
    neighbor.mkdir()
    (neighbor/'root.yml').write_text('Schema reference')
    (neighbor/'dispatch.yaml').write_text('reference boundary')
    code,_=launch([{'module':'design'},I(),O(decision='repair',required=True),I(calls=2),
                   O(decision='revise'),I(),O()],start='task',
                  extra=['--reference',str(reference),'--reference',str(neighbor/'dispatch.yaml')])
    assert code==0
    attempts=[event['argv'] for event in w.read(plan)['events'] if event['module']=='implement']
    for args in (attempts[0],attempts[2]):
        assert [args[i+1] for i,key in enumerate(args) if key=='--reference']==[str(reference)]
    assert '--resume' in attempts[1] and '--reference' not in attempts[1]
    assert len(w.read(base/'run/state.json')['versions'])==2


def test_design_gap_without_source_can_revise(setup):
    base,plan,launch=setup
    code,_=launch([I(status='incomplete',reason='design_gap',kernel=False),O(decision='revise',required=True),I(),O()])
    assert code==0
    assert '--kernel' not in w.read(plan)['events'][1]['argv']


@pytest.mark.parametrize('required,expected',[(False,0),(True,1)])
def test_last_version_optional_proposal_and_required_defect(setup,required,expected):
    _,_,launch=setup
    code,result=launch([I(),O(decision='revise',required=required)],extra=['--max-versions','1'])
    assert code==expected and result['stop_reason']=='limit'
    assert bool(result['last_usable']) is not required
    assert result['latest_attempt'].endswith('optimize/01/result.json')


def test_keep_after_failure_does_not_rebuild_or_claim_success(setup):
    _,plan,launch=setup
    code,result=launch([I(status='incomplete',reason='implementation_failed'),O()])
    assert code==1 and result['stop_reason']=='implementation_failed'
    assert len(w.read(plan)['events'])==2


def test_limit_does_not_reset_coder_or_clear_required_problem(setup):
    base,plan,launch=setup
    code,result=launch([I(calls=2),O(decision='repair',required=True)],extra=['--max-calls-per-schema','2'])
    assert code==1 and result['stop_reason']=='limit' and result['last_usable'] is None
    assert len(w.read(plan)['events'])==2
    assert len(w.read(base/'run/state.json')['versions'])==1


def test_optimize_allowance_sum_and_chain_completion(setup):
    base,plan,launch=setup
    code,result=launch([I(),O(decision='repair',required=True,calls=2),I(calls=2)])
    assert code==0 and result['stop_reason']=='limit'
    assert len(w.read(plan)['events'])==3
    assert len(w.read(base/'run/state.json')['versions'][0]['optimize'])==1


def test_no_success_feedback_decision_is_not_complete(setup):
    _,_,launch=setup
    code,result=launch([I(status='incomplete',reason='design_gap',kernel=False),O(decision='repair',required=True,calls=2),I(calls=2)])
    assert code==1 and result['stop_reason']=='limit'


def test_optional_new_version_failure_retains_original_pair(setup):
    _,_,launch=setup
    code,result=launch([I(),O(decision='revise'),I(status='incomplete',reason='evaluation_failed')])
    assert code==1 and result['stop_reason']=='evaluation_failed'
    assert result['last_usable']['schema'].startswith('v001/')
    assert result['latest_attempt'].startswith('v002/')


def test_original_job_resume_and_completed_stages_not_replayed(setup):
    base,plan,launch=setup
    code,_=launch([I(status='interrupted'),I(calls=1),O()])
    assert code==2
    assert w.main(['--resume',str(base/'run')])==0
    events=w.read(plan)['events']
    assert events[0]['out']==events[1]['out'] and '--resume' in events[1]['argv']
    assert w.read(base/'run/v001/implement/state.json')['jobs']==1


def test_partial_writer_is_not_replayed_or_counted_as_zero(setup):
    base,plan,launch=setup
    code,_=launch([I(),O(status='interrupted')])
    assert code==2
    before=w.read(plan)
    assert w.main(['--resume',str(base/'run')])==2
    assert w.read(plan)==before


@pytest.mark.parametrize('bad', [{'bad_stdout':True},{'code':1}])
def test_child_stdout_and_status_are_checked(setup,bad):
    _,_,launch=setup
    code,result=launch([I(**bad)])
    assert code==2 and result['last_usable'] is None


def test_immutable_pair_change_detected_on_completed_resume(setup):
    base,plan,launch=setup
    _,result=launch([I(),O()])
    (base/'run'/result['last_usable']['kernel']/'entry.py').write_text('changed')
    before=w.read(plan)
    assert w.main(['--resume',str(base/'run')])==1
    assert w.read(base/'run/result.json')['stop_reason']=='input_changed'
    assert w.read(plan)==before


@pytest.mark.parametrize('recover_rejected',[False,True])
def test_real_workflow_implement_and_optimize_preserve_reference_materials(tmp_path,monkeypatch,recover_rejected):
    """Use real business CLIs/material paths; Design output, model and GPU are CPU fixtures."""
    example=MODULE.parent/'examples/vector_add'
    language=example/'triton_3_7_1_language.json'
    bundle=tmp_path/'manual'
    bundle.mkdir()
    (bundle/'index.md').write_text('[local facts](facts.json)')
    (bundle/'facts.json').write_text('{"fact":"CPU local-link material"}')
    source=tmp_path/'source.py'
    source.write_text('def cpu_source_context(): return 1\n')
    materials=[language,example/'environment.json',bundle,source]
    script=r'''
import json, shutil, sys
from pathlib import Path
sys.path.insert(0, CHECKOUT)
from schema_implement.tools.tests.test_implement import impl, FakeClient, reply, writer
mode=Path(__file__).stem
recover_rejected=RECOVER_REJECTED
example=Path(EXAMPLE)
language=example/'triton_3_7_1_language.json'
if mode=='design':
    args=sys.argv[1:]
    out=Path(args[args.index('--out')+1])
    out.mkdir()
    shutil.copytree(example/'schema',out/'schema')
    (out/'notes.md').write_text('CPU Schema fixture; no Design/model acceptance claim')
    (out/'result.json').write_text(json.dumps({'status':'complete','stop_reason':'done',
        'calls_used':1,'schema':'schema','notes':'notes.md'}))
    print(out/'result.json')
    raise SystemExit(0)
if mode=='implement':
    _,reference=impl.agate.load_eval(example/'eval')
    impl.agate.connect=lambda _: (FakeClient(reference),'CPU fake transport')
    if recover_rejected and '--resume' not in sys.argv:
        from atrex_gateway_client.errors import GatewayError
        original_build=impl.agate.build_request
        def legacy(*args,**kwargs):
            wire=original_build(*args,**kwargs)
            wire['harness']='atrex'
            return wire
        impl.agate.build_request=legacy
        class Reject(FakeClient):
            def submit_job(self,kind,request):
                raise GatewayError(422,{'reason':'request_validation_failed','error_class':'validation'})
        impl.agate.connect=lambda _: (Reject(reference),'CPU fake transport')
    def inspect(prompt,run,attempt,state,persist,dirs):
        assert '--recover-rejected-request' not in sys.argv, 'request recovery must not call coder'
        assert 'Fixed supplementary references' in prompt
        records=[state['manifest'][path] for path in state['reference_paths']]
        assert len(records)==4 and not any(Path(item['origin']).name=='schema' for item in records)
        for path,item in zip(state['reference_paths'],records):
            original=Path(item['origin'])
            root=original if original.is_dir() else original.parent
            for name,digest in item['files'].items():
                raw=(run/path/name).read_bytes()
                assert raw==(root/name).read_bytes() and impl.coder.sha(raw)==digest
        (run/'cpu_material_read.json').write_text(json.dumps(records))
        return writer([reply()])(prompt,run,attempt,state,persist,dirs)
    impl.coder.invoke=inspect
    raise SystemExit(impl.main())
from schema_optimize.tools import runner as optimize
def decide(self,prompt,output_schema,phase):
    assert language.read_text() in prompt and 'CPU local-link material' in prompt
    assert 'job-original' in prompt and 'observed fake device' in prompt
    records=list(self.inputs.records.values())
    fixed=next(item for item in records if Path(item['source']).name==language.name)
    assert '/inputs/reference/' in fixed['source'] and fixed['source']!=str(language)
    assert (self.out/fixed['snapshot']).read_bytes()==language.read_bytes()
    feedback=next(json.loads((self.out/item['snapshot']).read_text()) for item in records
                  if Path(item['source']).name=='feedback.json' and 'materials' in json.loads((self.out/item['snapshot']).read_text()))
    assert any(item['origin']==str(language) and item['files'][language.name]==fixed['sha256']
               for item in feedback['materials'])
    if recover_rejected:
        assert feedback['diagnosis']['kind']=='done' and feedback['job']['status']=='succeeded'
        assert not any('/attempts/01/' in item['source'] for item in records)
    (self.out/'cpu_material_read.json').write_text(json.dumps({'record':fixed,'materials':feedback['materials']}))
    self.result['calls_used']+=1
    return {'decision':'keep','required_fix':False,'notes':'CPU fixture verifies material delivery only',
            'files':[],'missing':[]}
optimize.Run.call=decide
raise SystemExit(optimize.main())
'''.replace('CHECKOUT',repr(str(MODULE.parents[1]))).replace('EXAMPLE',repr(str(example))).replace('RECOVER_REJECTED',repr(recover_rejected))
    for name in ('design','implement','optimize'):
        path=tmp_path/(name+'.py')
        path.write_text(script)
        monkeypatch.setitem(w.SCRIPTS,name,path)
    original={str(path):w.digest(path) for path in (example/'task.md',example/'eval',*materials)}
    run=tmp_path/'run'
    args=['--task',str(example/'task.md'),'--eval-task',str(example/'eval'),
          '--gpu','L20D','--out',str(run),'--reference',str(example/'schema')]
    for path in materials:
        args+=['--reference',str(path)]
    assert w.main(args)==(1 if recover_rejected else 0)
    if recover_rejected:
        rejected=w.read(run/'result.json')
        assert rejected['stop_reason']=='evaluation_failed'
        old=w.digest(run/'v001/implement/attempts/01')
        design=w.digest(run/'design')
        assert w.main(['--resume',str(run),'--recover-rejected-request'])==0
        state=w.read(run/'state.json')
        assert len(state['versions'])==1 and state['versions'][0]['implementation']['calls_used']==1
        assert state['last_usable']['kernel']=='v001/implement/attempts/02/kernel'
        assert w.digest(run/'v001/implement/attempts/01')==old and w.digest(run/'design')==design
        assert w.main(['--resume',str(run),'--recover-rejected-request'])==0
    result=w.read(run/'result.json')
    assert result['status']=='complete'
    observed=w.read(run/'v001/optimize/01/cpu_material_read.json')
    assert len(observed['materials'])==len(materials)
    assert observed['record']['sha256']==hashlib.sha256(language.read_bytes()).hexdigest()
    assert len(w.read(run/'v001/implement/cpu_material_read.json'))==len(materials)
    assert {str(path):w.digest(path) for path in (example/'task.md',example/'eval',*materials)}==original

    # The completed pair's Implement-owned copy is also an immutable delivery.
    feedback = run / result['last_usable']['feedback']
    attached = next(item for item in w.read(feedback)['materials'] if language.name in item['files'])
    (feedback.parent / attached['path'] / language.name).write_bytes(b'changed after completion')
    assert w.main(['--resume', str(run)]) == 1
    resumed = w.read(run/'result.json')
    assert resumed['last_usable'] is None and resumed['stop_reason'] == 'input_changed'
    assert language.name in w.read(run/'state.json')['diagnostic']


def test_workflow_recovery_interruption_then_queries_original_action(setup):
    base,plan,launch=setup
    code,_=launch([I(status='incomplete',reason='evaluation_failed'),I(status='interrupted',calls=1),I(calls=1),O()])
    assert code==1
    run=base/'run'
    assert w.main(['--resume',str(run),'--recover-rejected-request'])==2
    state_before=(run/'state.json').read_bytes()
    assert w.main(['--resume',str(run),'--recover-rejected-request'])==2
    assert (run/'state.json').read_bytes()==state_before
    assert w.main(['--resume',str(run)])==0
    events=w.read(plan)['events']
    assert [event['module'] for event in events]==['implement','implement','implement','optimize']
    assert len({event['out'] for event in events[:3]})==1
    assert '--recover-rejected-request' in events[1]['argv']
    assert '--recover-rejected-request' not in events[2]['argv']
    state=w.read(run/'state.json')
    assert len(state['versions'])==1 and state['versions'][0]['implementation']['calls_used']==1


def test_recover_committed_child_without_relaunch_or_double_count(setup):
    base,plan,launch=setup
    code,_=launch([I(status='interrupted'),I(calls=1),O()])
    assert code==2
    state=w.read(base/'run/state.json')
    workflow=w.Workflow(base/'run',state)
    value=workflow.child()  # Child finishes, then the coordinator stops before consuming it.
    assert value['status']=='complete'
    before=w.read(plan)['events']
    assert w.main(['--resume',str(base/'run')])==0
    events=w.read(plan)['events']
    assert events[:len(before)]==before and len(events)==len(before)+1
    assert w.read(base/'run/state.json')['versions'][0]['implementation']['calls_used']==1


def publish_scalar_neighbor(tmp_path, repo, nodes):
    """Publish a real, P6-approved Extract delivery using its offline worker/reviewer."""
    from schema_extract.tools.inputs import SourceTree
    from schema_extract.tools.runner import DEFAULT_CONFIG, run
    from schema_extract.tools.snapshots import freeze_inputs
    from schema_extract.tools.store import Store
    from schema_extract.tools.tests.test_stage_flow import FixtureBackend

    copy = {'path': 'kernel.py', 'symbol': 'copy'}
    bindings = {'format': 'schema_extract.source.v2', 'id': 'scalar_copy', 'directory': '.',
                'entrypoint': copy, 'host': copy, 'input': copy, 'io': [copy], 'acceptance': [copy],
                'scope': [copy], 'reference': {'path': 'kernel.py', 'symbol': 'reference'}}
    tree = SourceTree(repo)
    tree.commit = tree.git('rev-parse', 'HEAD').decode().strip()
    store = Store(tmp_path/'extract')
    store.initialize()
    lock = freeze_inputs(store.root, tree, bindings, ['kernel.py'], {**DEFAULT_CONFIG, 'agent_binary': '/usr/bin/true'})
    neighbor = tmp_path/'reviewed-scalar'
    state = store.create(lock, neighbor)
    class ScalarBackend(FixtureBackend):
        def index(self, workspace, *, final=False):
            from schema_extract.tools.tests.test_artifact_transactions import write_scalar_index
            rule = 'Negative inputs take the alternate copy and all remaining inputs return directly'
            write_scalar_index(workspace, nodes, selector=rule if final else None)

        def write(self, attempt):
            if attempt['stage'] in ('P2', 'P4'):
                import yaml
                from schema_extract.tools.common import source_root
                page = self.rules/'schema_template/dispatch.yaml'
                body = (source_root(self.lock)/'kernel.py').read_bytes()
                assert hashlib.sha256(body).hexdigest() == self.lock['source']['files']['kernel.py']
                assert b'alternate(x) if x < 0 else x' in body
                assert set(yaml.safe_load(page.read_bytes())['designs']['root']) == {'method', 'workload'}
                assert hashlib.sha256(page.read_bytes()).hexdigest() == self.lock['rules']['files']['schema_template/dispatch.yaml']
            super().write(attempt)

    backend = ScalarBackend(lock, [{'id': node, 'instance': 'kernel.py::' + ('copy' if node == 'root' else node)}
                                   for node in nodes], [{'id': node, 'wait_for': []} for node in nodes[1:]])
    backend.missing_selector = True
    state = run(store, state['run_id'], transport=backend)
    assert state['published'], state.get('reason')
    roles = [call['role'] for call in backend.calls if call['stage'] == 'P6']
    assert roles == ['reviewer', 'worker', 'reviewer']
    proof = w.read(neighbor/'.extraction/receipt.json')
    assert set(proof['files']) == {'dispatch.yaml', *(node+'.yaml' for node in nodes)}
    assert proof['files']['dispatch.yaml'] == hashlib.sha256((neighbor/'dispatch.yaml').read_bytes()).hexdigest()
    return neighbor, proof


def scalar_model_subprocess():
    """Offline claude replacement. Read material only from the scopes passed by each real CLI."""
    import yaml
    prompt = sys.stdin.read()
    out = Path.cwd()
    scopes = [Path(sys.argv[i+1]) for i, arg in enumerate(sys.argv) if arg == '--add-dir']
    reply_fields = json.loads(sys.argv[sys.argv.index('--json-schema')+1])['properties']
    reads = []

    def read(path):
        assert any(path.is_relative_to(scope) for scope in scopes), (path, scopes)
        value = path.read_text()
        assert value.strip()
        reads.append(path)
        tool_id = str(len(reads))
        print(json.dumps({'type': 'assistant', 'message': {'content': [
            {'type': 'tool_use', 'name': 'Read', 'input': {'file_path': str(path)}, 'id': tool_id}]}}))
        print(json.dumps({'type': 'user', 'message': {'content': [
            {'type': 'tool_result', 'tool_use_id': tool_id, 'content': value[:100]}]}}))
        return value

    def check_index(path):
        body = read(path)
        parsed = yaml.safe_load(body)
        fact = parsed['code_selects'][0]
        assert fact == {'details': 'Negative inputs take the alternate copy and all remaining inputs return directly'}
        return parsed, hashlib.sha256(body.encode()).hexdigest()

    if 'entry_point' in reply_fields:
        assert sys.argv[sys.argv.index('--tools')+1] == 'Read,Glob,Grep'
        index, checksum = check_index(out/'inputs/schema/dispatch.yaml')
        template = read(out/'inputs/rules/schema_template__dispatch.yaml/dispatch.yaml')
        assert 'One worker copies' in template
        effective = json.loads(read(out/'inputs/effective.json'))['nodes']
        root = yaml.safe_load(read(out/'inputs/schema/root.yml'))
        assert root['CONTRACT']['Hardware_specification']['Device'] == 'Scalar fixture device'
        assert 'One worker produces' in effective['root']['effective_yaml']
        if 'alternate' in index['designs']:
            raw = yaml.safe_load(read(out/'inputs/schema/alternate.yml'))
            assert raw['DESIGN']['Math_reshape'] == {'from': 'root'}
            assert effective['alternate']['origins']['Math_reshape']['provider'] == 'root'
            assert set(effective['alternate']['source_manifest']) == {'root.yml', 'alternate.yml'}
        assert index['changes']['second_copy']['baselines'].keys() == index['designs'].keys()
        note = read(next((out/'inputs/feedback').rglob('notes.md')))
        assert ('not selected' if 'v001' in out.parts else 'Received index') in note
        assert all(str(p) in prompt for p in [out/'inputs/schema/dispatch.yaml', out/'inputs/effective.json'])
        code = ('class Model:\n    def forward(self, x):\n'
                '        return x.clone() if x < 0 else x\n')
        answer = {'files': [{'path': 'model.py', 'content': code}], 'entry_point': 'model.py',
                  'notes': 'Negative values take alternate. Optional second copy not selected. Index ' + checksum, 'gaps': []}
        for guide in (out/'inputs/reference').rglob('ABI.md'):
            answer['notes'] += ' Read ' + read(guide).strip() + ' ' + hashlib.sha256(read(guide.parent/'kernel.py').encode()).hexdigest()
    else:
        inputs = out/'input'
        manifest = json.loads(read(inputs/'manifest.json'))
        rows = manifest['files']
        bindings = manifest['bindings']
        if 'references' in reply_fields:
            selected = [item for item in bindings['discovered_references'] if item['title'] == 'reviewed-scalar']
            checksums = [check_index(Path(item['dispatch']))[1] for item in selected]
            answer = {'references': [{'id': item['id'], 'purpose': 'Compare the negative-input alternate copy'}
                                     for item in selected], 'notes': 'Read reviewed scalar index ' + ' '.join(checksums)}
        else:
            read(inputs/'schema_docs/3.design.math_reshape.md')
            template = read(inputs/'schema_template/dispatch.yaml')
            assert 'One worker copies' in template and template in prompt
            key = 'schema' if 'decision' in reply_fields else 'reference_1'
            fixed = out/bindings[key]['snapshot']
            index, checksum = check_index(fixed/'dispatch.yaml')
            assert (fixed/'dispatch.yaml').read_text() in prompt
            if key == 'schema':
                if 'alternate' in index['designs']:
                    assert 'from: root' in read(fixed/'alternate.yml')
                    assert bindings[key]['nodes']['alternate']['origins']['Math_reshape']['provider'] == 'root'
                feedback = next(json.loads(read(out/row['snapshot'])) for row in rows
                                if Path(row['source']).name == 'feedback.json')
                assert checksum in feedback['implementation_notes'] and feedback['cases'][0]['passed']
                assert feedback['schema']['files']['dispatch.yaml'] == checksum
                assert any('hardware.json' in m['files'] for m in feedback['materials'])
                answer = {'decision': 'keep', 'required_fix': False, 'files': [], 'missing': [],
                          'notes': 'Received index ' + checksum + ' and the checked scalar case'}
                if 'v001' in out.parts:
                    root = yaml.safe_load(read(fixed/'root.yml'))
                    root['DESIGN']['Work_schedule']['Thesis'] = 'One worker produces each scalar directly'
                    index['coverage'] = [{'details': 'The revised one-worker schedule covers one scalar'}]
                    candidate = Path(prompt.split('CANDIDATE DIRECTORY (the only writable location): ')[1].splitlines()[0])
                    names = ['dispatch.yaml', *(node+'.yml' for node in index['designs'])]
                    for name in names:
                        if name == 'alternate.yml':
                            body = read(fixed/name)
                        else:
                            body = yaml.safe_dump(root if name == 'root.yml' else index, sort_keys=False, width=220)
                        (candidate/name).write_text(body)
                    answer.update(decision='revise', files=names)
            else:
                hardware = json.loads(read(out/next(row['snapshot'] for row in rows
                                                    if Path(row['source']).name == 'hardware.json')))
                assert 'Python 3.13' in prompt and 'effective_yaml' in prompt
                root = yaml.safe_load(read(fixed/'root.yaml'))
                root['CONTRACT']['Hardware_specification'] = hardware
                index['changes'] = {'second_copy': {'type': 'local', 'baselines': {
                    node: 'DESIGN.Work_schedule::MAIN.Mapping.Worker_count' for node in index['designs']},
                    'details': 'The single worker could copy twice while retaining only its final result. Verify equality and the extra cost before use'}}
                candidate = Path(prompt.split('CANDIDATE DIRECTORY (the only writable location): ')[1].splitlines()[0])
                settings = json.loads(sys.argv[sys.argv.index('--settings')+1])
                assert 'Write(/' + str(candidate) + '/*.yaml)' in settings['permissions']['allow']
                files = {'root.yml': root, 'dispatch.yaml': index}
                if 'alternate' in index['designs']:
                    alt = yaml.safe_load(read(fixed/'alternate.yaml'))
                    alt['DESIGN']['Math_reshape'] = {'from': 'root'}
                    files['alternate.yml'] = alt
                for filename, value in files.items():
                    (candidate/filename).write_text(yaml.safe_dump(value, sort_keys=False, width=220))
                answer = {'files': list(files), 'missing': [],
                          'notes': 'Use alternate for negative inputs. Second copy not selected. Read source index ' + checksum}
    print(json.dumps({'type': 'result', 'subtype': 'success', 'is_error': False,
                      'result': answer['notes'], 'structured_output': answer}))


@pytest.mark.parametrize('nodes', [('root',), ('root', 'alternate')])
def test_reviewed_extract_to_workflow_reads_same_index_and_real_nodes(tmp_path, monkeypatch, nodes):
    import os
    import shutil
    import subprocess
    import yaml
    from schema_template.tools import schema as template

    checkout = MODULE.parents[1]
    repo = tmp_path/'scalar-source'
    repo.mkdir()
    body = ('def copy(x): return alternate(x) if x < 0 else x\n\n'
            'def reference(x): return x\n\ndef alternate(x): return x\n')
    (repo/'kernel.py').write_text(body)
    def git(*args):
        return subprocess.check_output(['git', '-C', str(repo), '-c', 'user.name=Offline',
                                       '-c', 'user.email=offline@example.invalid', *args], text=True).strip()
    git('init', '-q')
    git('add', 'kernel.py')
    git('commit', '-qm', 'Scalar wrapper and reference')
    published, proof = publish_scalar_neighbor(tmp_path, repo, nodes)
    neighbor = tmp_path/'detached'/'reviewed-scalar'
    shutil.copytree(published, neighbor, ignore=shutil.ignore_patterns('.extraction'))
    shutil.rmtree(repo)
    published.rename(tmp_path/'original-delivery')
    (tmp_path/'extract').rename(tmp_path/'archived-extract')
    # Each node can also be opened through its alternative YAML extension.
    renamed = tmp_path/'renamed'
    renamed.mkdir()
    for name in proof['files']:
        filename = name if name == 'dispatch.yaml' else Path(name).with_suffix('.yml').name
        shutil.copyfile(neighbor/name, renamed/filename)
    from schema_design.tools.runner import Inputs
    reader = Inputs(tmp_path)
    copied, reviewed = reader.schema(renamed/(nodes[-1]+'.yml'), 'renamed')
    assert (copied/'dispatch.yaml').read_bytes() == (neighbor/'dispatch.yaml').read_bytes()
    assert reviewed.source_hashes == {Path(name).stem: sha for name, sha in proof['files'].items() if name != 'dispatch.yaml'}
    task_dir = tmp_path/'task-material'
    task_dir.mkdir()
    task = task_dir/'task.md'
    task.write_text('Copy one FP32 scalar on the Scalar fixture device with Python 3.13. '
                    'For x<0 implement alternate, otherwise use root. Return exactly x. '
                    'Use [hardware](/KernelSchema/gpu_wiki/hardware) for lookup and the fixed '
                    '[reference](eval/reference.py) and [cases](eval/shapes.json).')
    evaluate = task_dir/'eval'
    evaluate.mkdir()
    (evaluate/'reference.py').write_text('class Model:\n    def forward(self, x): return x\n')
    (evaluate/'input.py').write_text('def _make_inputs(x): return (x,)\n')
    (evaluate/'shapes.json').write_text(json.dumps({str(i): {'init_kwargs': {}, 'input_kwargs': {'x': x}}
                                                   for i, x in enumerate([-1, 0, 1])}))
    config = w.read(MODULE.parent/'examples/vector_add/eval/eval.json')
    config.update(operator='scalar_copy', languages=['python'])
    config['options'].update(atol=0, rtol=0)
    (evaluate/'eval.json').write_text(json.dumps(config))
    hardware = yaml.safe_load((checkout/'schema_template/tools/tests/fixtures/minimal/root.yaml').read_text())['CONTRACT']['Hardware_specification']
    hardware.update(Device='Scalar fixture device', Stack={'Language': 'Python 3.13', 'Toolchain': 'CPython 3.13'})
    ordinary = task_dir/'hardware.json'
    ordinary.write_text(json.dumps(hardware))
    executable = tmp_path/'claude'
    executable.write_text(f'#!{sys.executable}\nimport sys\nsys.path.insert(0, {str(checkout)!r})\n'
                          'from schema_workflow.tools.tests.test_workflow import scalar_model_subprocess\nscalar_model_subprocess()\n')
    executable.chmod(0o755)
    monkeypatch.setenv('PATH', str(tmp_path) + os.pathsep + os.environ['PATH'])
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setenv('CLAUDE_CONFIG_DIR', str(tmp_path/'offline-auth'))
    implement = tmp_path/'implement.py'
    implement.write_text(f'import sys\nsys.path.insert(0, {str(checkout)!r})\n'
                         'from schema_implement.tools.tests.test_implement import impl, FakeClient\n'
                         f'_, ref = impl.agate.load_eval({str(evaluate)!r})\n'
                         'impl.agate.connect = lambda _: (FakeClient(ref), "offline")\nraise SystemExit(impl.main())\n')
    monkeypatch.setitem(w.SCRIPTS, 'implement', implement)
    with pytest.raises(template.SchemaError, match='Hardware_specification'):
        template.validate_directory(neighbor)
    gap = tmp_path/'unbound'
    missing = subprocess.run([sys.executable, str(implement), '--task', str(task), '--schema', str(neighbor/'dispatch.yaml'),
                              '--eval-task', str(evaluate), '--gpu', 'Scalar', '--out', str(gap)], capture_output=True)
    assert missing.returncode == 1 and w.read(gap/'result.json')['stop_reason'] == 'design_gap'
    assert w.read(gap/'result.json')['calls_used'] == 0
    out = tmp_path/'workflow'
    manual = task_dir/'ABI examples'
    manual.mkdir()
    (manual/'ABI.md').write_text('The ordinary scalar ABI is a single FP32 value. '
                                 'See [programming](/KernelSchema/gpu_wiki/programming).')
    (manual/'kernel.py').write_text('def illustration(): return 7\n')
    args = ['--task', str(task), '--reference', str(neighbor/(nodes[-1]+'.yaml')), '--reference', str(ordinary),
            '--reference', str(manual), '--eval-task', str(evaluate), '--gpu', 'Scalar', '--out', str(out)]
    assert w.main(args) == 0
    d, i, o = out/'design', out/'v001/implement', out/'v001/optimize/01'
    assert proof['files']['dispatch.yaml'] in w.read(d/'drafts/01.json')['structured_output']['notes']
    neighbor_record = w.read(d/'input/manifest.json')['bindings']['reference_1']
    assert neighbor_record['files'] == proof['files']
    index = d/'schema/dispatch.yaml'
    checksum = hashlib.sha256(index.read_bytes()).hexdigest()
    assert checksum != proof['files']['dispatch.yaml']
    for fixed in [i/'inputs/schema', o/'input/schema']:
        assert w.digest(fixed) == w.digest(d/'schema')
        assert (fixed/'dispatch.yaml').read_bytes() == index.read_bytes()
    feedback = w.read(i/'attempts/01/feedback.json')
    assert feedback['schema']['sha256'] == w.digest(d/'schema')
    assert checksum in feedback['implementation_notes'] and checksum in (o/'notes.md').read_text()
    assert set(feedback['schema']['effective_identity']) == set(nodes)
    assert w.read(o/'result.json')['decision'] == 'revise'
    revised = o/'schema'
    assert w.digest(revised) != w.digest(d/'schema')
    assert w.read(out/'v002/optimize/01/result.json')['decision'] == 'keep'
    for fixed in (out/'v002/implement/inputs/schema', out/'v002/optimize/01/input/schema'):
        assert w.digest(fixed) == w.digest(revised)
    assert w.read(out/'state.json')['config']['material_references'] == [str(ordinary), str(manual)]
    for version in ('v001', 'v002'):
        impl = out/version/'implement'
        guide, = (impl/'inputs/reference').rglob('ABI.md')
        copy = guide.parent/'kernel.py'
        assert guide.read_bytes() == (manual/'ABI.md').read_bytes()
        assert copy.read_bytes() == (manual/'kernel.py').read_bytes()
        notes = w.read(impl/'attempts/01/feedback.json')['implementation_notes']
        assert 'Read ' + guide.read_text() + ' ' + hashlib.sha256(copy.read_bytes()).hexdigest() in notes
    assert w.main(['--resume', str(out)]) == 0
    (neighbor/'dispatch.yaml').write_bytes((neighbor/'dispatch.yaml').read_bytes() + b'\n')
    assert w.main(['--resume', str(out)]) == 1 and w.read(out/'result.json')['stop_reason'] == 'input_changed'
