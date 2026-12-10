"""CPU behavior tests; no model, GPU, torch, or old runtime required."""
import copy
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

MODULE = Path(__file__).resolve().parents[2] / 'implement_kernel.py'
spec = importlib.util.spec_from_file_location('ks_implement_test_entry', MODULE)
impl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(impl)
coder, agate = impl.coder, impl.agate
REAL_BUILD_REQUEST = agate.build_request
EXAMPLE = MODULE.parents[1] / 'schema_workflow/examples/vector_add'


def response(reference, *, failed=None, missing_timing=None, status='succeeded'):
    ids = reference['shapes']
    return {'job_id':'job-original','status':status,'cleanup_pending':False,
            'result':{'passed':{s:{i:{'status':'failed' if failed == i and s == 'correctness' else 'passed'} for i in ids}
                                for s in ('compile','correctness','performance')},
                      'correctness':{'shapes':{i:{'cases':[{'outputs':[{'passed':i != failed,'error':None}],
                                                        'error':None}]} for i in ids}},
                      'performance':{'shapes':{i:{'timing_stats':{'median_ms':0.01,'runs':100},'benchmark_mode':'eager'}
                                              for i in ids if i != missing_timing}},
                      'environment':{'gpu_name':'observed fake device'}}}


def reply(*, gaps=None, multi=False):
    return {'files':[{'path':'entry.py','content':'class Model:\n    def forward(self, x, y):\n        return x + y\n'}] +
                    ([{'path':'pkg/helper.py','content':'VALUE = 1\n'}] if multi else []),
            'entry_point':'entry.py','notes':'root 1..1024 and tiled 1025..65536 dispatch realized in entry.py; CPU fake source',
            'gaps':gaps or []}


class FakeClient:
    def __init__(self, reference, outcomes=None):
        self.reference = reference
        self.outcomes = outcomes or [response(reference)]
        self.submitted, self.queries, self.uploads = [], [], []
        self.fail_submit_once = False
        self.fail_query_once = False
        self._next = 0
    def submit_job(self, kind, request):
        self.submitted.append(copy.deepcopy(request))
        if self.fail_submit_once:
            self.fail_submit_once = False
            raise ConnectionError('ack lost')
        return {'job_id':'job-original','status':'queued'}
    def get_job(self, job_id, **kwargs):
        self.queries.append((job_id,kwargs))
        if self.fail_query_once:
            self.fail_query_once = False
            raise ConnectionError('query disconnected')
        r = self.outcomes[min(self._next, len(self.outcomes)-1)]
        self._next += 1
        return copy.deepcopy(r)
    def prepare_uploads(self, gpu, files, kind):
        self.uploads.append(files)
        return {'job_id':'job-original','uploads':[{'path':'candidate.zip','put_url':'https://upload.invalid/private?secret=hidden','upload_ref':'opaque-source-ref'}]}
    def upload_file(self,url,path):
        import zipfile
        self.uploaded_members = zipfile.ZipFile(path).namelist()


@pytest.fixture
def run(tmp_path, monkeypatch):
    folder = tmp_path / 'run'
    folder.mkdir()
    args = impl.parser().parse_args(['--task',str(EXAMPLE/'task.md'),'--schema',str(EXAMPLE/'schema'),
                                    '--eval-task',str(EXAMPLE/'eval'),'--gpu','L20D','--out',str(folder)])
    state = {'config':{'model':'qwen3.8-max[1m]','effort':'max','max_calls':3,'timeout_s':1,'gpu':'L20D'},
             'calls_used':0,'manifest':{},'feedback_ids':[],'feedback_paths':[],
             'consumed_feedback':0,'action':None,'initialized':False}
    impl.initialize(folder,args,state)
    config,reference = agate.load_eval(folder / 'inputs/eval')
    def build(kernel,entry,config,reference,gpu,key,name):
        files = coder.inventory(kernel)
        return {'candidate':(kernel/entry).read_text() if len(files)==1 else {'archive':'candidate.zip','entry_point':entry},
                'reference':reference,'options':config['options'],'spec':{'target_hardware':[gpu]},'idempotency_key':key}
    monkeypatch.setattr(agate,'build_request',build)
    return folder,state,config,reference


def writer(answers):
    remaining = iter(answers)
    def call(prompt,run,attempt,state,persist,dirs):
        assert 'DOC0:' in prompt and 'Effective schemas' in prompt
        state['calls_used'] += 1
        persist()
        value = copy.deepcopy(next(remaining))
        coder.save(attempt/'draft.json',{'structured_output':value,'reads':[{'tool':'Read','input':{'file_path':str(run/'inputs/schema/root.yaml')}}]})
        return value
    return call


def rejected_request(run, monkeypatch, *, multi=False):
    sdk=pytest.importorskip('atrex_gateway_client.errors')
    folder,state,config,reference=run
    def legacy(*args, **kwargs):
        wire=REAL_BUILD_REQUEST(*args, **kwargs)
        wire['harness']='atrex'
        return wire
    class Reject(FakeClient):
        def submit_job(self, kind, request):
            self.submitted.append(copy.deepcopy(request))
            raise sdk.GatewayError(422, {'reason':'request_validation_failed','error_class':'validation',
                'details':{'validation_errors':[{'loc':['body','harness'],'type':'enum',
                    'msg':"Input should be 'atrex_bench' or 'sol_execbench'"}]}})
    monkeypatch.setattr(agate,'build_request',legacy)
    client=Reject(reference)
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply(multi=multi)]))
    assert value['stop_reason']=='evaluation_failed' and state['calls_used']==1
    assert not client.queries
    monkeypatch.setattr(agate,'build_request',REAL_BUILD_REQUEST)
    return client,legacy


def test_full_cases_and_complete_resume_no_replay(run):
    folder,state,config,reference = run
    client = FakeClient(reference)
    factory=lambda _: (client,'fake-official-interface')
    value=impl.execute(folder,state,client_factory=factory,writer=writer([reply()]))
    assert set(value)=={'status','stop_reason','calls_used','schema','kernel','feedback'}
    assert value['status']=='complete' and state['calls_used']==1
    assert len(client.submitted)==1
    f=coder.read_json(folder/value['feedback'])
    assert len(f['cases'])==7 and all(row['passed'] for row in f['cases'])
    assert f['job']['status']=='succeeded'
    assert f['environment']=={'gpu_name':'observed fake device'}
    assert impl.execute(folder,state,client_factory=lambda _:pytest.fail('completed run touched SDK'))==value
    assert impl.execute(folder,state,recover_rejected=True,
                        client_factory=lambda _:pytest.fail('completed recovery touched SDK'))==value


def test_rejected_harness_reuses_candidate_without_coder_and_preserves_evidence(run,monkeypatch):
    folder,state,config,reference=run
    rejected_request(run,monkeypatch)
    original=coder.inventory(folder/'attempts/01')
    inputs=coder.inventory(folder/'inputs')
    previous=coder.read_json(folder/'attempts/01/request.json')
    state['config']['max_calls']=1
    client=FakeClient(reference)
    value=impl.execute(folder,state,recover_rejected=True,client_factory=lambda _:(client,'fake'),
                       writer=lambda *a:pytest.fail('transport recovery called coder'))
    assert value['status']=='complete' and value['calls_used']==1 and state['calls_used']==1
    assert value['kernel']=='attempts/02/kernel' and value['feedback']=='attempts/02/feedback.json'
    assert coder.inventory(folder/'attempts/01')==original
    assert coder.inventory(folder/'inputs')==inputs
    assert (folder/'attempts/02/notes.md').read_bytes()==(folder/'attempts/01/notes.md').read_bytes()
    assert not (folder/'attempts/02/draft.json').exists()
    assert len(client.submitted)==1 and client.submitted[0]['idempotency_key']!=previous['idempotency_key']
    fixed=client.submitted[0]
    assert {k for k in fixed if fixed[k]!=previous[k]}=={'harness','idempotency_key','name'}
    assert fixed['harness']=='atrex_bench'
    audit=state['request_recoveries'][0]
    assert audit['source_attempt']=='attempts/01' and audit['calls_used']==1
    assert audit['rejected_key']==previous['idempotency_key']
    assert audit['rejected_request_sha256']==coder.digest(previous)
    assert len(coder.read_json(folder/value['feedback'])['cases'])==7


def test_rejected_request_cannot_repeat_unchanged_body(run,monkeypatch):
    folder,state,config,reference=run
    _,legacy=rejected_request(run,monkeypatch)
    original=coder.inventory(folder)
    monkeypatch.setattr(agate,'build_request',legacy)
    with pytest.raises(coder.Problem,match='unchanged'):
        impl.execute(folder,state,recover_rejected=True,client_factory=lambda _:pytest.fail('unchanged touched SDK'))
    assert coder.inventory(folder)==original


@pytest.mark.parametrize('pending',['submit','query'])
def test_request_recovery_rejects_unresolved_action_then_normal_resume_uses_original(run,pending):
    folder,state,config,reference=run
    client=FakeClient(reference)
    setattr(client,'fail_'+pending+'_once',True)
    with pytest.raises(coder.Problem):
        impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    original=copy.deepcopy(state)
    with pytest.raises(coder.Problem,match='Original action is unresolved'):
        impl.execute(folder,state,recover_rejected=True,client_factory=lambda _:pytest.fail('recovery touched SDK'))
    assert state==original
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([]))
    assert value['status']=='complete' and value['calls_used']==1
    if pending=='submit':
        assert client.submitted[0]==client.submitted[1]
    else:
        assert len(client.submitted)==1 and all(job=='job-original' for job,_ in client.queries)


def test_rejected_request_with_upload_reservation_cannot_recover(run,monkeypatch):
    folder,state,config,reference=run
    rejected_request(run,monkeypatch,multi=True)
    original=coder.inventory(folder)
    assert coder.read_json(folder/'attempts/01/feedback.json')['job']['id']=='job-original'
    with pytest.raises(coder.Problem,match='without a job or upload reservation'):
        impl.execute(folder,state,recover_rejected=True,client_factory=lambda _:pytest.fail('reserved request touched SDK'))
    assert coder.inventory(folder)==original


@pytest.mark.parametrize('failure',['status','reason','gaps','binding','options','known_job'])
def test_recovery_requires_exact_rejection_and_unchanged_bindings(run,monkeypatch,failure):
    folder,state,config,reference=run
    rejected_request(run,monkeypatch)
    if failure in {'status','reason'}:
        path=folder/'attempts/01/response.json'
        value=coder.read_json(path)
        value['error'][failure]=401 if failure=='status' else 'unrelated_failure'
        coder.save(path,value)
        state['manifest']['attempts/01/response.json']={'files':coder.inventory(path)}
    elif failure=='gaps':
        state['reply']['gaps']=[{'kind':'needs_input','detail':'unresolved'}]
    elif failure in {'binding','known_job'}:
        path=folder/'attempts/01/feedback.json'
        value=coder.read_json(path)
        if failure=='binding': value['schema']['sha256']='wrong'
        else: value['job']={'id':'known-job'}
        coder.save(path,value)
        state['manifest']['attempts/01/feedback.json']={'files':coder.inventory(path)}
    else:
        def changed(*args,**kwargs):
            wire=REAL_BUILD_REQUEST(*args,**kwargs)
            wire['options']={**wire['options'],'timeout_s':1}
            return wire
        monkeypatch.setattr(agate,'build_request',changed)
    original=coder.inventory(folder)
    with pytest.raises(coder.Problem):
        impl.execute(folder,state,recover_rejected=True,client_factory=lambda _:pytest.fail('invalid recovery touched SDK'))
    assert coder.inventory(folder)==original and state['calls_used']==1


def test_same_schema_repair_uses_all_cases_and_preserves_attempt(run):
    folder,state,config,reference=run
    client=FakeClient(reference,[response(reference,failed='3'),response(reference)])
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply(),reply()]))
    assert value['status']=='complete' and state['calls_used']==2
    assert len(client.submitted)==2
    assert client.submitted[0]['reference']==client.submitted[1]['reference']
    first=coder.read_json(folder/'attempts/01/feedback.json')
    assert first['diagnosis']['kind']=='implementation_failed' and not first['cases'][3]['passed']
    assert first['schema']['sha256']==coder.read_json(folder/'attempts/02/feedback.json')['schema']['sha256']


def test_missing_timing_and_infrastructure_do_not_trigger_coder(run):
    folder,state,config,reference=run
    client=FakeClient(reference,[response(reference,missing_timing='0')])
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    assert value['stop_reason']=='evaluation_failed' and state['calls_used']==1
    assert not coder.read_json(folder/value['feedback'])['cases'][0]['passed']


def test_known_required_gap_cannot_submit_or_pass(run):
    folder,state,config,reference=run
    client=FakeClient(reference)
    state['config']['max_calls']=1
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([
        reply(gaps=[{'kind':'implementation_failed','detail':'tiled branch unfinished'}])]))
    assert value['status']=='incomplete' and not client.submitted


def test_design_gap_without_kernel(run):
    folder,state,config,reference=run
    r=reply(gaps=[{'kind':'design_gap','detail':'Missing required dispatcher decision'}]);r.update(files=[],entry_point=None)
    value=impl.execute(folder,state,client_factory=lambda _:(FakeClient(reference),'fake'),writer=writer([r]))
    assert value['kernel'] is None and value['stop_reason']=='design_gap'
    assert coder.read_json(folder/value['feedback'])['diagnosis']['detail']=='Missing required dispatcher decision'


def test_multifile_package_and_no_signed_url_artifact(run):
    folder,state,config,reference=run
    client=FakeClient(reference)
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply(multi=True)]))
    assert value['status']=='complete'
    assert set(client.uploaded_members)=={'entry.py','pkg/helper.py'}
    assert client.submitted[0]['candidate']=={'archive':'candidate.zip','entry_point':'entry.py'}
    assert client.submitted[0]['oss_files']==[{'path':'candidate.zip','upload_ref':'opaque-source-ref'}]
    assert 'secret=hidden' not in (folder/'state.json').read_text()


def test_unknown_submission_resumes_same_key_and_request(run):
    folder,state,config,reference=run
    client=FakeClient(reference);client.fail_submit_once=True
    with pytest.raises(coder.Problem):
        impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([]))
    assert value['status']=='complete' and state['calls_used']==1
    assert client.submitted[0]==client.submitted[1]


def test_known_job_resumes_only_original_query(run):
    folder,state,config,reference=run
    client=FakeClient(reference);client.fail_query_once=True
    with pytest.raises(coder.Problem,match='original job'):
        impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([]))
    assert value['status']=='complete' and len(client.submitted)==1
    assert all(job=='job-original' and kwargs['include_spec'] and kwargs['timeout']<=30 for job,kwargs in client.queries)


def test_cancellation_cleanup_unknown_stays_interrupted(run):
    folder,state,config,reference=run
    view=response(reference,status='cancelled');view['cleanup_pending']=True
    client=FakeClient(reference,[view])
    with pytest.raises(coder.Problem,match='cleanup'):
        impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    assert state['action']['job_id']=='job-original' and len(client.submitted)==1


def test_changed_fixed_source_stops_before_sdk(run):
    folder,state,config,reference=run
    (folder/'inputs/eval/input.py').write_text('changed')
    with pytest.raises(coder.Problem,match='Fixed input'):
        impl.execute(folder,state,client_factory=lambda _:pytest.fail('SDK called'))


def test_feedback_relative_dependencies_are_fixed(tmp_path):
    source=tmp_path/'old';source.mkdir();(source/'kernel').mkdir()
    (source/'kernel/helper.py').write_text('value=3')
    coder.save(source/'feedback.json',{'kernel':{'path':'kernel'}})
    m=coder.freeze_feedback(source/'feedback.json',tmp_path/'fixed')
    assert len(m)==2
    assert any('helper.py' in v['files'] for v in m.values())


def test_unsafe_reply_retained_before_rejection(tmp_path):
    r=reply();r['files'][0]['path']='../escape.py'
    coder.save(tmp_path/'draft.json',r)
    with pytest.raises(coder.Problem):coder.materialize(r,tmp_path/'kernel')
    assert (tmp_path/'draft.json').exists() and not (tmp_path/'kernel').exists()


def test_qwen_environment_preserves_connection_without_persisting_it(tmp_path,monkeypatch):
    config=tmp_path/'auth';config.mkdir()
    coder.save(config/'settings.json',{'env':{'ANTHROPIC_API_KEY':'test-only-config-key',
                                          'ANTHROPIC_BASE_URL':'https://configured.invalid',
                                          'HTTPS_PROXY':'https://proxy.invalid','UNRELATED':'do-not-add'}})
    monkeypatch.setenv('CLAUDE_CONFIG_DIR',str(config))
    monkeypatch.setenv('ANTHROPIC_API_KEY','process-value')
    monkeypatch.delenv('ANTHROPIC_BASE_URL',raising=False)
    env=coder.cli_environment('max')
    assert env['ANTHROPIC_API_KEY']=='process-value' and env['ANTHROPIC_BASE_URL']=='https://configured.invalid'
    assert env.get('UNRELATED')!='do-not-add' and env['CLAUDE_CODE_EFFORT_LEVEL']=='max'
    assert 'process-value' not in coder.redact('process-value',env)


def test_stream_retains_reads_and_final_not_thinking():
    events=[{'type':'assistant','message':{'content':[{'type':'thinking','thinking':'private'},
             {'type':'tool_use','name':'Read','input':{'file_path':'/fixed/root.yaml'}}]}},
            {'type':'result','structured_output':reply(),'result':'final text'}]
    value,draft=coder.parse_stream('\n'.join(json.dumps(x) for x in events))
    assert value==reply() and draft['reads'][0]['input']['file_path']=='/fixed/root.yaml'
    assert 'private' not in json.dumps(draft)


def test_help_another_cwd_and_missing_material_result(tmp_path):
    help_result=subprocess.run([sys.executable,str(MODULE),'--help'],cwd=tmp_path,capture_output=True,text=True)
    assert help_result.returncode==0 and '--resume' in help_result.stdout
    run=tmp_path/'missing'
    r=subprocess.run([sys.executable,str(MODULE),'--task',str(EXAMPLE/'task.md'),'--out',str(run)],cwd=tmp_path,capture_output=True,text=True)
    assert r.returncode==1 and r.stdout.strip()==str(run/'result.json')
    assert coder.read_json(run/'result.json')['stop_reason']=='needs_input'


def test_real_sdk_builder_uses_fixed_explicit_options(tmp_path):
    pytest.importorskip('atrex_gateway_client')
    config,ref=agate.load_eval(EXAMPLE/'eval')
    kernel=tmp_path/'kernel';kernel.mkdir();(kernel/'entry.py').write_text('class Model: pass')
    wire=agate.build_request(kernel,'entry.py',config,ref,'L20D','key','test')
    assert wire['options']==config['options'] and len(wire['reference']['shapes'])==7
    assert wire['spec']['languages']==['triton']
    assert config['harness']=='atrex' and wire['harness']=='atrex_bench'
    assert wire['runner_overrides']==config['runner_overrides']
    assert wire['atrex_bench_version']==config['atrex_bench_version']
    assert wire['mode']=='full'


def test_service_validation_errors_keep_field_diagnosis_without_payload_secrets():
    sdk=pytest.importorskip('atrex_gateway_client.errors')
    error=sdk.GatewayError(422, {'reason':'request_validation_failed','error_class':'validation',
        'message':'raw message secret=hidden','details':{'validation_errors':[
            {'loc':['body','harness'],'type':'enum',
             'msg':"Input should be 'atrex_bench' or 'sol_execbench'",
             'input':'private input','ctx':{'secret':'hidden'},'url':'https://private.invalid?token=hidden'},
            {'loc':['body','options'],'type':'value_error','msg':'Invalid value at https://private.invalid?x=hidden'},
            {'loc':['body','token'],'type':'value_error','msg':'token=private-token'},
            'raw error with private input'], 'authorization':'Bearer private-token'}})
    safe=agate.service_error(error)
    errors=safe['details']['validation_errors']
    assert errors[0]=={'loc':['body','harness'],'type':'enum',
                       'msg':"Input should be 'atrex_bench' or 'sol_execbench'"}
    assert errors[1]['msg']=='Invalid value at [url omitted]'
    assert errors[2]['msg']=='[sensitive validation message omitted]'
    assert len(errors)==3
    assert all(word not in json.dumps(safe) for word in ('hidden','private','Bearer'))


def test_completed_candidate_digest_is_checked_on_resume(run):
    folder,state,config,reference=run
    client=FakeClient(reference)
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    (folder/value['kernel']/'entry.py').write_text('class Model: pass')
    with pytest.raises(coder.Problem,match='Fixed input differs'):
        impl.execute(folder,state,client_factory=lambda _:pytest.fail('corrupt completed source touched SDK'))


def test_new_feedback_keeps_cumulative_allowance_and_original_success(run,tmp_path):
    folder,state,config,reference=run
    client=FakeClient(reference)
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    first=(folder/value['feedback']).read_bytes()
    f=tmp_path/'repair.md';f.write_text('Fix explicit wrapper dispatch in the same design.')
    assert impl.add_feedback(folder,state,[f])
    assert not impl.add_feedback(folder,state,[f])
    second=impl.execute(folder,state,new_feedback=True,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    assert second['calls_used']==2 and second['kernel']!=value['kernel']
    assert (folder/value['feedback']).read_bytes()==first
    assert len(client.submitted)==2


def test_dead_coder_timeout_can_resume_with_remaining_calls(run):
    folder,state,config,reference=run
    state['calls_used']=1
    state['result']={'status':'interrupted','stop_reason':'interrupted','calls_used':1,'schema':'inputs/schema','kernel':None,'feedback':None}
    client=FakeClient(reference)
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    assert value['status']=='complete' and value['calls_used']==2


def test_actual_cli_adapter_argv_environment_and_no_thinking(run,tmp_path,monkeypatch):
    folder,state,config,reference=run
    bindir=tmp_path/'bin';bindir.mkdir()
    fake=bindir/'claude'
    fake.write_text('#!'+sys.executable+'\nimport json,os,sys\n'
                    'args=sys.argv[1:]\n'
                    'assert args[args.index("--tools")+1]=="Read,Glob,Grep"\n'
                    'assert args[args.index("--permission-mode")+1]=="dontAsk"\n'
                    'assert args[args.index("--settings")+1]==\'{"disableAllHooks":true}\'\n'
                    'assert os.environ["ANTHROPIC_BASE_URL"]=="https://cpu-qwen.invalid"\n'
                    'prompt=sys.stdin.read()\nassert "DOC0:" in prompt\n'
                    'print(json.dumps({"type":"assistant","message":{"content":[{"type":"thinking","thinking":"hidden"},{"type":"tool_use","name":"Read","input":{"file_path":"/fixed/schema/root.yaml"}}]}}))\n'
                    'print(json.dumps({"type":"result","structured_output":'+repr(reply())+',"result":"final only"}))\n')
    fake.chmod(0o755)
    monkeypatch.setenv('PATH',str(bindir)+os.pathsep+os.environ['PATH'])
    monkeypatch.setenv('ANTHROPIC_BASE_URL','https://cpu-qwen.invalid')
    attempt=impl.next_attempt(folder,state)
    returned=coder.invoke(impl.prompt(folder,state,attempt),folder,attempt,state,
                          lambda:coder.save(folder/'state.json',state),[folder/'inputs'])
    draft=coder.read_json(attempt/'draft.json')
    assert returned==reply() and state['calls_used']==1 and state['action'] is None
    assert draft['reads'][0]['tool']=='Read' and 'hidden' not in json.dumps(draft)
    assert 'cpu-qwen.invalid' not in (attempt/'draft.json').read_text()


def test_bad_output_is_counted_retained_and_retryable(run):
    folder,state,config,reference=run
    bad=reply();bad['files'][0]['path']='/escape.py'
    client=FakeClient(reference)
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([bad,reply()]))
    assert value['status']=='complete' and value['calls_used']==2
    assert coder.read_json(folder/'attempts/01/feedback.json')['diagnosis']['kind']=='write_failed'
    assert coder.read_json(folder/'attempts/01/draft.json')['structured_output']==bad
    assert len(client.submitted)==1


def test_service_failure_cannot_be_reinterpreted_as_repair(run):
    folder,state,config,reference=run
    broken=response(reference,failed='0',status='failed')
    broken['error']={'error_class':'infra','reason':'worker_lost'}
    client=FakeClient(reference,[broken])
    value=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    assert value['stop_reason']=='evaluation_failed'
    assert impl.execute(folder,state,new_feedback=True,client_factory=lambda _:pytest.fail('infra sent to coder'))==value


def test_observed_comparator_mismatch_does_not_pass(run):
    folder,state,config,reference=run
    view=response(reference);view['result']['runner_config']={'atol':0.5,'rtol':0.5}
    rows,env,reason,detail=agate.interpret(view,reference,config)
    assert reason=='evaluation_failed' and 'differs' in detail


def test_pending_job_is_settled_before_new_repair_feedback(run,tmp_path):
    folder,state,config,reference=run
    client=FakeClient(reference);client.fail_query_once=True
    with pytest.raises(coder.Problem):
        impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    note=tmp_path/'repair.md';note.write_text('Resolve wrapper branch coverage in the same Schema.')
    impl.add_feedback(folder,state,[note])
    value=impl.execute(folder,state,new_feedback=True,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    assert value['status']=='complete' and value['calls_used']==2
    assert state['consumed_feedback']==1 and len(client.submitted)==2
    assert coder.read_json(folder/'attempts/01/feedback.json')['diagnosis']['kind']=='done'


def test_repair_with_exhausted_calls_gets_new_failure_diagnosis(run,tmp_path):
    folder,state,config,reference=run
    state['config']['max_calls']=1
    client=FakeClient(reference)
    old=impl.execute(folder,state,client_factory=lambda _:(client,'fake'),writer=writer([reply()]))
    note=tmp_path/'repair.md';note.write_text('Required code fix after observed candidate.')
    impl.add_feedback(folder,state,[note])
    value=impl.execute(folder,state,new_feedback=True,client_factory=lambda _:(client,'fake'),writer=writer([]))
    assert value['status']=='incomplete' and value['calls_used']==1 and value['kernel'] is None
    assert value['feedback']!=old['feedback']
    assert coder.read_json(folder/value['feedback'])['diagnosis']['kind']=='implementation_failed'
    assert coder.read_json(folder/old['feedback'])['diagnosis']['kind']=='done'


def test_fixed_references_are_separate_from_repair_feedback(tmp_path,monkeypatch):
    source=tmp_path/'language.json'
    original=(EXAMPLE/'triton_3_7_1_language.json').read_bytes()
    source.write_bytes(original)
    repair=tmp_path/'repair.md'
    repair.write_text('A distinct implementation repair note, not a language reference.')
    folder=tmp_path/'run'
    _,reference=agate.load_eval(EXAMPLE/'eval')
    client=FakeClient(reference)
    monkeypatch.setattr(agate,'connect',lambda _: (client,'cpu-fake'))
    def inspect(prompt,run,attempt,state,persist,dirs):
        assert 'Fixed supplementary references' in prompt
        assert 'references cannot replace CONTRACT' in prompt
        fixed=run/state['reference_paths'][0]
        assert (fixed/source.name).read_bytes()==original
        # The source may disappear/change after capture; this attempt uses fixed bytes.
        source.write_text('{"changed":"after capture"}')
        return writer([reply()])(prompt,run,attempt,state,persist,dirs)
    monkeypatch.setattr(coder,'invoke',inspect)
    assert impl.main(['--task',str(EXAMPLE/'task.md'),'--schema',str(EXAMPLE/'schema'),
                      '--eval-task',str(EXAMPLE/'eval'),'--gpu','L20D','--out',str(folder),
                      '--reference',str(source),'--feedback',str(repair)])==0
    result=coder.read_json(folder/'result.json')
    evidence=coder.read_json(folder/result['feedback'])
    assert len(evidence['materials'])==1
    material=evidence['materials'][0]
    assert material['origin']==str(source) and material['files']=={source.name:coder.sha(original)}
    assert material['sha256']==coder.digest(material['files'])
    fixed=(folder/result['feedback']).parent/material['path']
    assert (fixed/source.name).read_bytes()==original
    assert evidence['environment']=={'gpu_name':'observed fake device'}
    assert str(repair) not in json.dumps(evidence['materials'])
    with pytest.raises(SystemExit) as error:
        impl.main(['--resume',str(folder),'--reference',str(source)])
    assert error.value.code==2
    (fixed/source.name).write_text('modified fixed material')
    monkeypatch.setattr(agate,'connect',lambda _:pytest.fail('changed material reached SDK'))
    assert impl.main(['--resume',str(folder)])==1
    assert coder.read_json(folder/'result.json')['stop_reason']=='input_changed'


@pytest.mark.parametrize('case',['missing_json','missing_markdown','wiki_file','wiki_escape','escape','absolute','parent_directory','candidate_binding'])
def test_reference_boundary_fails_during_initialization(tmp_path,monkeypatch,case):
    source=tmp_path/'material.json'
    outside=tmp_path/'outside.txt'
    outside.write_text('Not included by a standalone source snapshot.')
    if case in {'missing_markdown','wiki_file','wiki_escape'}:
        source=source.with_suffix('.md')
        target={'missing_markdown':'missing.md','wiki_file':'/KernelSchema/gpu_wiki/hardware/README.md',
                'wiki_escape':'/KernelSchema/gpu_wiki/../../outside'}[case]
        source.write_text(f'[required source]({target})')
    elif case=='candidate_binding':
        source.write_text(json.dumps({'kernel':{'files':{'entry.py':'old candidate digest'}}}))
    else:
        link={'missing_json':'missing.json','escape':'outside.txt','absolute':str(outside),'parent_directory':'.'}[case]
        source.write_text(json.dumps({'path':link}))
    folder=tmp_path/'run'
    monkeypatch.setattr(agate,'connect',lambda _:pytest.fail('invalid material reached SDK'))
    monkeypatch.setattr(coder,'invoke',lambda *args:pytest.fail('invalid material reached coder'))
    assert impl.main(['--task',str(EXAMPLE/'task.md'),'--schema',str(EXAMPLE/'schema'),
                      '--eval-task',str(EXAMPLE/'eval'),'--gpu','L20D','--out',str(folder),
                      '--reference',str(source)])==1
    result=coder.read_json(folder/'result.json')
    assert result['stop_reason']=='needs_input' and result['calls_used']==0
    assert result['kernel'] is None
    assert not list(folder.rglob('request.json'))


def test_complete_reference_directory_preserves_local_link_topology(tmp_path):
    source=tmp_path/'sources'
    (source/'docs').mkdir(parents=True)
    (source/'index.json').write_text('{"path":"docs/language.md"}')
    (source/'docs/language.md').write_text('[details](../facts.json)')
    (source/'facts.json').write_text('{"fact":"fixed CPU material"}')
    target=tmp_path/'fixed'
    info=coder.snapshot_reference(source,target)
    assert info['origin']==str(source) and coder.inventory(target)==coder.inventory(source)
    assert (target/'docs/../facts.json').read_bytes()==(source/'facts.json').read_bytes()
    (source/'docs/language.md').write_text('[escape](../../other.json)')
    (tmp_path/'other.json').write_text('{}')
    with pytest.raises(coder.Problem,match='escaping local link'):
        coder.snapshot_reference(source,tmp_path/'rejected')


@pytest.mark.parametrize('entry', ['dispatch.yaml', 'root.yml', 'tiled.yml'])
def test_schema_entry_fixes_index_without_changing_effective_identity(tmp_path, monkeypatch, entry):
    import shutil
    source = tmp_path/'schema'
    shutil.copytree(EXAMPLE/'schema', source)
    for node in ['root', 'tiled']:
        (source/(node+'.yaml')).rename(source/(node+'.yml'))
    (source/'notes.txt').write_text('Retain the supplied directory byte-for-byte.')
    first, before, _, _ = coder.schema_view(source/entry, tmp_path/'first')
    raw_snapshot = coder.snapshot
    def drift(origin, target, **options):
        index = origin/'dispatch.yaml'
        with index.open('ab') as stream:
            stream.write(b'\n')
        return raw_snapshot(origin, target, **options)
    with monkeypatch.context() as patch:
        patch.setattr(coder, 'snapshot', drift)
        with pytest.raises(coder.Problem, match='differs from the validated') as rejected:
            coder.schema_view(source/entry, tmp_path/'changed')
        assert rejected.value.kind == 'input_changed'
    second, after, _, _ = coder.schema_view(source/entry, tmp_path/'retry')
    assert second['files'] == coder.inventory(tmp_path/'retry') == coder.inventory(source)
    assert second['sha256'] != first['sha256'] and before == after
    assert set(after['tiled']['source_manifest']) == {'root.yml', 'tiled.yml'}


def test_task_links_and_schema_attachments_are_fixed_for_the_coder(tmp_path):
    import shutil
    task = tmp_path/'task.md'
    task.write_text('Use the [selector](choice.py).')
    kernel = tmp_path/'choice.py'
    kernel.write_text('def choose(n): return "root" if n <= 1024 else "tiled"')
    schema = tmp_path/'candidate'
    shutil.copytree(EXAMPLE/'schema', schema)
    (schema/'attachment.txt').write_text('keep this reference')
    with (schema/'dispatch.yaml').open('a') as index:
        index.write('code_selects:\n  - details: Choose root through 1024 elements and tiled above 1024\n')
    run = tmp_path/'run'
    run.mkdir()
    args = impl.parser().parse_args(['--task', str(task), '--schema', str(schema), '--eval-task',
                                    str(EXAMPLE/'eval'), '--gpu', 'L20D', '--out', str(run)])
    state = {'manifest': {}, 'feedback_ids': [], 'feedback_paths': []}
    impl.initialize(run, args, state)
    info = state['schema']
    assert next((run/'inputs/task_materials').rglob('choice.py')).read_bytes() == kernel.read_bytes()
    assert set(info['files']) == {'root.yaml', 'tiled.yaml', 'dispatch.yaml', 'attachment.txt'}
    assert info['files'] == coder.inventory(run/'inputs/schema')

@pytest.mark.parametrize('edit', ['stable', 'replace-response', 'remove-notes', 'replace-member', 'add-member'])
@pytest.mark.parametrize('with_reference', [False, True])
def test_first_implement_receives_the_optimize_feedback_closure(tmp_path, monkeypatch, edit, with_reference):
    from schema_optimize.tools import runner as optimize

    source = tmp_path/'sender'
    source.mkdir()
    kernel = source/'entry.py'
    kernel.write_text('class Model: pass')
    attached = source/'records'
    attached.mkdir()
    member = attached/'trace.zip'
    member.write_bytes(b'\xffabc')
    (source/'request.json').write_text('{"evidence":"original request"}')
    response = source/'response.json'
    response.write_text('{"evidence":"original response"}')
    note = source/'notes.md'
    note.write_text('original notes')
    (source/'feedback.json').write_text(json.dumps({'request':'request.json', 'response':'response.json',
            'notes':'notes.md', 'archive':'records', 'path':'optional.json', 'cases':[], 'job':None}))
    result = source/'result.json'
    result.write_text(json.dumps({'stop_reason':'implementation_failed', 'feedback':'feedback.json'}))
    out = tmp_path/'optimize'
    args = ['--task',str(EXAMPLE/'task.md'),'--schema',str(EXAMPLE/'schema'),'--kernel',str(kernel),
            '--feedback',str(result),'--out',str(out)]
    if with_reference:
        args.extend(['--reference',str(EXAMPLE/'environment.json')])
    def decide(self, prompt, _schema, _phase):
        assert 'original request' in prompt and 'original response' in prompt and 'original notes' in prompt
        self.result['calls_used'] += 1
        return {'decision':'repair','required_fix':True,'files':[],'missing':[],'notes':'CPU receipt'}
    monkeypatch.setattr(optimize.Run, 'call', decide)
    assert optimize.main(args) == 0
    (source/'optional.json').write_text('never reviewed')
    if edit == 'replace-response':
        response.write_text('changed response')
    elif edit == 'remove-notes':
        note.unlink()
    elif edit == 'replace-member':
        member.write_bytes(b'changed member')
    elif edit == 'add-member':
        (attached/'new.txt').write_text('unreviewed')
    delivered = tmp_path/'implement'
    args = ['--task',str(EXAMPLE/'task.md'),'--schema',str(EXAMPLE/'schema'),'--kernel',str(kernel),
            '--eval-task',str(EXAMPLE/'eval'),'--gpu','L20D','--max-calls','1','--out',str(delivered),
            '--feedback',str(result),'--feedback',str(out/'result.json')]
    for record in coder.read_json(out/'input/manifest.json')['bindings'].get('references', []):
        args.extend(['--reference',str(out/record['snapshot'])])
    def inspect(prompt, run, attempt, state, persist, dirs):
        assert edit == 'stable'
        received = run/'inputs/feedback'
        assert next(received.rglob('response.json')).read_text() == response.read_text()
        assert next(received.rglob('trace.zip')).read_bytes() == b'\xffabc'
        assert not list(received.rglob('optional.json'))
        return writer([{'files': [], 'entry_point':None,'notes':'receipt',
                        'gaps':[{'kind':'design_gap','detail':'end of CPU inspection'}]}])(
                            prompt, run, attempt, state, persist, dirs)
    monkeypatch.setattr(coder,'invoke',inspect)
    monkeypatch.setattr(agate,'connect',lambda _: (None,'offline'))
    assert impl.main(args) == 1
    terminal = coder.read_json(delivered/'result.json')
    assert terminal['calls_used'] == (1 if edit == 'stable' else 0)
    assert terminal['stop_reason'] == {'stable':'design_gap','remove-notes':'needs_input'}.get(edit, 'input_changed')
