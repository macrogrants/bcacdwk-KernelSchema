"""CPU-only R2 material transport probe. Run with Python, PyYAML and jsonschema from any cwd."""
import contextlib
import csv
import hashlib
import io
import json
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from schema_design.tools import runner as design
from schema_implement import implement_kernel as imp
from schema_optimize.tools import runner as opt
from schema_workflow import workflow as wf

EXAMPLE = ROOT / 'schema_workflow/examples/vector_add'
LANG = EXAMPLE / 'triton_3_7_1_language.json'
WIKI = ROOT / 'gpu_wiki'
PROFILE = WIKI / 'profile/nsight-compute/nvidia-sm103'
B300 = next((PROFILE / '2025.4.0.0').glob('E40001*.md'))
L20D = next((PROFILE / '2025.4.1.0').glob('E40002*.md'))
TABLE = next(L20D.parent.glob('E40002*.tsv'))
ORIGINAL = ROOT / 'kernel_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/performance/ncu/result.json'
REV = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], text=True).strip()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source(path):
    relative = path.relative_to(ROOT).as_posix()
    raw = path.read_bytes()
    committed = subprocess.check_output(['git', '-C', str(ROOT), 'show', f'{REV}:{relative}'])
    assert raw == committed, f'{path} differs from HEAD; re-evaluate the excerpt before binding'
    return {'locator': f'KernelSchema@{REV}:{relative}', 'source_sha256': sha(raw)}


def excerpts(path, lines):
    complete = path.read_text().splitlines()
    return {**source(path), 'numbered_lines': {str(n): complete[n - 1] for n in lines}}


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def packet(root):
    root.mkdir()
    rows = TABLE.read_bytes().splitlines(keepends=True)
    selected = [r for r in rows if r.startswith(b'nvfp4_fused_moe\t7\t')]
    assert len(selected) == 1
    (root / 'case7.tsv').write_bytes(rows[0] + selected[0])
    report = json.loads(ORIGINAL.read_bytes())
    case = report['shapes']['7']
    info = {
        'purpose': 'Historical examples of measurement scope. No vector_add measurement.',
        'b300': excerpts(B300, [3, 5, 7, 31, 35, 39, 41, 42]),
        'l20d': excerpts(L20D, [5, 15]),
        'selection': {**source(TABLE), 'selector': ['nvfp4_fused_moe', '7'], 'source_path': 'case7.tsv'},
        'original_moe': {**source(ORIGINAL), 'selector': 'shapes/7/kernels/*/last',
                         'device': report['environment']['name'], 'ncu': report['environment']['ncu'],
                         'source_commit': report['source_commit'], 'candidate_tree': report['formal_candidate_tree'],
                         'last_launches': [x[-1] for x in case['kernels']]},
    }
    write_json(root / 'scope.json', info)


def answers(scope, table=None):
    d = json.loads(scope.read_bytes())
    line = d['b300']['numbered_lines']['41']
    read, write, duration = (int(v.strip().replace(',', '')) for v in line.strip(' |').split('|')[1:4])
    window = table.read_text() if table else d['selection']['header_and_row']
    row, = csv.DictReader(io.StringIO(window), delimiter='\t')
    totals = [sum(map(int, row[f'capture_{i}_launch_ns'].split(','))) for i in range(5)]
    result = [round((read + write) / duration, 3), statistics.median(totals) / 1000,
              set(x['name'].split('::')[1].split('(')[0] for x in d['original_moe']['last_launches']) == {'k_finalize16'}]
    assert result == [1307.584, 133.152, True]
    return result


# Safe masked math on both paths. The intentionally wrong N=513 route is checked statically only.
WRONG_ROUTE = '''import torch
import triton
import triton.language as tl

@triton.jit
def add(x, y, z, n, block: tl.constexpr):
    i = tl.program_id(0) * block + tl.arange(0, block)
    value = tl.load(x + i, mask=i < n, other=0.0) + tl.load(y + i, mask=i < n, other=0.0)
    tl.store(z + i, value, mask=i < n)

class Model(torch.nn.Module):
    def forward(self, x, y):
        n = x.numel()
        block = 1024 if n <= 512 else 256
        z = torch.empty_like(x)
        add[(triton.cdiv(n, block),)](x, y, z, n, block=block)
        return z
'''
REPAIR = 'For N=513 the fixture selects tile=256; Task requires the root 1024 tile through N=1024. Repair Model.forward. No timing was observed.'


def initialize(run, references, repair_feedback=(), task=None):
    run.mkdir()
    argv = ['--task', str(task or EXAMPLE / 'task.md'), '--eval-task', str(EXAMPLE / 'eval'),
            '--schema', str(EXAMPLE / 'schema'), '--gpu', 'L20D', '--out', str(run)]
    for path in references:
        argv.extend(['--reference', str(path)])
    for path in repair_feedback:
        argv.extend(['--feedback', str(path)])
    state = {'manifest': {}, 'feedback_ids': [], 'feedback_paths': [], 'config': {'gpu': 'L20D'}, 'calls_used': 0}
    imp.initialize(run, imp.parser().parse_args(argv), state)
    return state


def fixed_feedback(run, state):
    attempt = imp.next_attempt(run, state)
    reply = {'files': [{'path': 'kernel.py', 'content': WRONG_ROUTE}], 'entry_point': 'kernel.py', 'notes': REPAIR,
             'gaps': [{'kind': 'implementation_failed', 'detail': REPAIR}]}
    state['candidate'] = imp.coder.materialize(reply, attempt / 'kernel')
    (attempt / 'notes.md').write_text(REPAIR)
    feedback = imp.feedback(run, state, attempt, 'implementation_failed', REPAIR, reply=reply)
    imp.result(run, state, 'incomplete', 'implementation_failed', attempt)
    assert feedback['cases'] == [] and feedback['environment'] == {} and feedback['job'] is None
    return attempt


def snapshots(tmp, directory):
    single = json.loads((directory/'scope.json').read_bytes())
    single['selection'].pop('source_path')
    single['selection']['header_and_row'] = (directory/'case7.tsv').read_text()
    write_json(tmp/'single-slice.json', single)
    inputs = {'all_wiki': WIKI, 'single_b300_md': B300, 'single_l20d_md': L20D,
              'tsv': TABLE, 'selected': directory, 'single_slice': tmp/'single-slice.json',
              'language': LANG, 'pointer': tmp / 'pointer.json'}
    write_json(inputs['pointer'], source(B300))
    for label, p in inputs.items():
        try:
            inv = imp.coder.snapshot_reference(p, tmp / f'fixed-{label}')
            size = sum((tmp / f'fixed-{label}' / n).stat().st_size for n in inv['files'])
            print('snapshot_reference', label, len(inv['files']), size, inv['sha256'])
            if label == 'single_slice':
                print('One-file reference answers', answers(tmp/f'fixed-{label}'/p.name))
        except imp.Problem as exc:
            print('snapshot_reference', label, exc.kind, str(exc).split(': ', 1)[0])
    one_page = tmp/'design-b300-page'; one_page.mkdir()
    collected = design.Inputs(one_page); collected.closure(B300)
    print('Design closure(B300 page) files/bytes', len(collected.records), collected.total)
    d_out = tmp / 'design'
    d_out.mkdir()
    a = design.parser('design').parse_args(['--task', str(EXAMPLE / 'task.md'), '--out', str(d_out),
                                            '--reference', str(directory), '--reference', str(LANG)])
    r = design.Run(a, 'design')
    r.preparation()
    candidates = design.discover(r)
    supplied = r.inputs.bindings['explicit_reference_files']
    facts = sum((d_out / p).stat().st_size for p in supplied)
    assert set(Path(p).name for p in supplied) == {'case7.tsv', 'scope.json', LANG.name}
    print('Design selectable Schema neighbors / separately fixed supplementary files+bytes', len(candidates), len(supplied), facts)


def handoff(tmp, directory):
    run = tmp / 'implement'
    state = initialize(run, [directory, LANG])
    attempt = fixed_feedback(run, state)
    prompt = imp.prompt(run, state, attempt)
    assert all(str(run / p) in prompt for p in state['reference_paths'])
    original_inputs = json.loads((attempt / 'feedback.json').read_bytes())
    for material in original_inputs['materials']:
        assert material['sha256'] == imp.coder.digest(material['files'])
    print('Implement supplementary roots', state['reference_paths'], 'observed cases/job', original_inputs['cases'], original_inputs['job'])
    print('Implement reference answers', answers(run / 'inputs/reference/000/scope.json', run / 'inputs/reference/000/case7.tsv'))

    def inspect_writer(r, prompt, _schema, _phase):
        records = r.inputs.records
        origin = run / 'inputs/reference/000/scope.json'
        scope = r.out / records[str(origin)]['snapshot']
        inline = json.loads(scope.read_bytes())
        pointed = origin.parent / inline['selection']['source_path']
        table = r.out / records[str(pointed)]['snapshot']
        assert not (scope.parent / inline['selection']['source_path']).exists()
        assert records[str(origin)]['git']['status'] != 'verified'
        print('Optimize flat material Git status', records[str(origin)]['git']['status'])
        assert original_inputs['materials'][0]['files'][pointed.name] == sha(table.read_bytes())
        assert scope.read_text() in prompt and table.read_text() in prompt and LANG.read_text() in prompt
        assert WRONG_ROUTE in prompt
        print('Optimize manifest', records[str(origin)]['snapshot'], records[str(pointed)]['snapshot'], 'answers', answers(scope, table))
        print('Optimize prompt bytes', len(prompt.encode()), 'including static diagnosis; no GPU observations')
        r.result['calls_used'] += 1  # one deterministic writer fixture invocation
        return {'decision': 'repair', 'required_fix': True, 'files': [], 'notes': REPAIR, 'missing': []}

    out = tmp / 'optimize'
    argv = ['--task', str(EXAMPLE / 'task.md'), '--schema', str(EXAMPLE / 'schema'), '--kernel', str(attempt / 'kernel'),
            '--feedback', str(run / 'result.json'), '--out', str(out)]
    with patch.object(opt.Run, 'call', inspect_writer):
        assert opt.main(argv) == 0, (out/'result.json').read_text() + (out/'notes.md').read_text()
    assert json.loads((out / 'result.json').read_bytes())['decision'] == 'repair'
    return run, attempt, out


def prompt_cost(tmp, references, label):
    run = tmp/f'{label}-implement'; state = initialize(run, references)
    attempt = fixed_feedback(run, state)
    def inspect(r, prompt, _schema, _phase):
        print('Complete Optimize prompt', label, len(r.inputs.records), len(prompt.encode()),
              'B300 table cell', '43,549,696' in prompt, 'MoE raw ns', '3808,3904,4064,6272,60032,44416,11168' in prompt,
              'actual finalize name', '::k_finalize16(' in prompt)
        r.result['calls_used'] += 1
        return {'decision':'repair','required_fix':True,'files':[],'notes':REPAIR,'missing':[]}
    out = tmp/f'{label}-optimize'
    args = ['--task',str(EXAMPLE/'task.md'),'--schema',str(EXAMPLE/'schema'),'--kernel',str(attempt/'kernel'),
            '--feedback',str(run/'result.json'),'--out',str(out)]
    with patch.object(opt.Run, 'call', inspect):
        assert opt.main(args) == 0, (out/'notes.md').read_text()


def route(tmp, directory, run, attempt, out):
    # Stop each real workflow CLI at first planned argv; subprocess/model/remote are never started.
    class StopBeforeChild(BaseException):
        pass
    def stop(w):
        a = w.state['action']
        args = a['args']
        print('Workflow first child', a['module'], 'refs', [args[i+1] for i,v in enumerate(args) if v == '--reference'],
              'feedback', [Path(args[i+1]).name for i,v in enumerate(args) if v == '--feedback'])
        raise StopBeforeChild()
    schema = ['--schema', str(EXAMPLE / 'schema')]
    external = schema + ['--kernel', str(attempt / 'kernel'), '--feedback', str(run / 'result.json')]
    for name, options in [('task', ['--reference', str(directory), '--reference', str(EXAMPLE/'schema')]),
                          ('existing', schema), ('external', external),
                          ('existing-ref', schema + ['--reference', str(directory)]),
                          ('external-ref', external + ['--reference', str(directory)])]:
        args = ['--task', str(EXAMPLE / 'task.md'), '--eval-task', str(EXAMPLE / 'eval'), '--gpu', 'L20D',
                '--out', str(tmp / f'wf-{name}'), *options]
        try:
            with patch.object(wf.Workflow, 'child', stop), contextlib.redirect_stderr(io.StringIO()) as err:
                wf.main(args)
        except StopBeforeChild:
            assert name in ('task', 'existing', 'external')
        except SystemExit as e:
            assert e.code == 2 and name.endswith('-ref')
            print('Workflow rejects', name, err.getvalue().strip().splitlines()[-1])
    # Consume existing production-shaped Optimize result for an external repair. Then freeze the received arguments.
    wdir = tmp / 'wf-external'
    w = wf.Workflow(wdir, wf.read(wdir/'state.json'))
    planned = wdir/w.state['action']['out']
    shutil.copytree(out, planned)
    assert w.consume(wf.read(planned/'result.json')) is None
    a = w.state['action']['args']
    feedbacks = [Path(a[i+1]) for i,v in enumerate(a) if v == '--feedback']
    assert '--reference' not in a and len(feedbacks) == 2
    next_run = tmp / 'repair-implement'
    st = initialize(next_run, [], feedbacks)
    att = fixed_feedback(next_run, st)
    seen = [p for p in (next_run/'inputs/feedback').rglob('scope.json')]
    assert len(seen) == 1 and (att / 'feedback.json').is_file()
    mat = imp.coder.read_json(att / 'feedback.json')['materials']
    assert mat == []
    clean = tmp/'next-opt-read'
    clean.mkdir()
    read = opt.Run(opt.parser('optimize').parse_args(['--task', str(EXAMPLE/'task.md'), '--schema', str(EXAMPLE/'schema'),
                                                     '--feedback', str(next_run/'result.json'), '--out', str(clean)]), 'optimize')
    read.preparation()
    opt.read_feedback(read)
    assert not any(Path(p).name == 'scope.json' for p in read.inputs.records)
    print('External repair with refs only in prior result: first Implement repair-feedback copies', len(seen),
          'new feedback materials', mat, 'next Optimize scope.json records', 0)
    # Revision after an external start only seeds the new version with the Optimize result.
    # Use the production version/implement calls with exactly the operands consume uses at lines 418–421.
    w.version(str(planned/'input/schema'), str(attempt/'kernel'), [str(planned/'result.json')]); w.implement()
    print('New version feedback argv', [Path(w.state['action']['args'][i+1]).name for i,v in enumerate(w.state['action']['args']) if v=='--feedback'],
          'reference present', '--reference' in w.state['action']['args'])
    # Confirm absence of an independent reference flag without ever running a production writer.
    try:
        with contextlib.redirect_stderr(io.StringIO()) as err:
            opt.parser('optimize').parse_args(['--task','t','--schema','s','--feedback','f','--out','o','--reference','m'])
    except SystemExit as e:
        assert e.code == 2
        print('Standalone Optimize rejects reference', err.getvalue().strip().splitlines()[-1])


def controls(tmp, directory, run, attempt):
    # Independent copies of feedback keep the schema/kernel and its relative paths. All mutations are in /tmp.
    state = json.loads((run/'state.json').read_bytes())
    folder = run/'inputs/reference/000'
    material = folder/'scope.json'
    original = material.read_bytes()
    cases = [('bytes_changed', lambda: material.write_bytes(original + b' ')), ('dir_missing', lambda: folder.rename(run/'held'))]
    for label, mutate in cases:
        mutate()
        out = tmp/f'control-{label}'
        out.mkdir()
        a = opt.parser('optimize').parse_args(['--task', str(EXAMPLE/'task.md'), '--schema', str(EXAMPLE/'schema'),
                          '--feedback', str(run/'result.json'), '--out', str(out)])
        reader = opt.Run(a, 'optimize')
        records = opt.read_feedback(reader)
        fixed, resolved, _ = reader.inputs.schema(EXAMPLE/'schema', 'schema')
        opt.feedback_evidence(records, fixed, resolved, attempt/'kernel')
        current = reader.inputs.records.get(str(material))
        declared = state['manifest']['inputs/reference/000']['files']['scope.json']
        assert current is None if label == 'dir_missing' else current['sha256'] != declared
        print('Detached handoff', label, 'read_feedback + feedback_evidence returned; material',
              'absent' if current is None else 'hash mismatches declaration')
        try:
            imp.coder.check_manifest(run, state['manifest'])
        except imp.Problem:
            pass
        else:
            raise AssertionError('The owning Implement manifest should catch a changed input')
        if label == 'dir_missing':
            (run/'held').rename(folder)
        else:
            material.write_bytes(original)
    # An unchanged frozen Task can select explicitly hosted files only if it already contains real local links.
    task_area = tmp/'fixture-task'; task_area.mkdir()
    shutil.copytree(EXAMPLE/'eval', task_area/'eval'); shutil.copytree(directory, task_area/'references')
    task = task_area/'task.md'
    task.write_text((EXAMPLE/'task.md').read_text() + '\nHistorical supplementary files: [profile notes](references/scope.json) and [window](references/case7.tsv).\n')
    linked_run = tmp/'linked-implement'; st = initialize(linked_run, [], task=task)
    assert (list((linked_run/'inputs/task_materials').rglob('scope.json')) and not st['reference_paths'])
    linked_out = tmp/'linked-opt'; linked_out.mkdir()
    a = opt.parser('optimize').parse_args(['--task', str(task), '--schema', str(EXAMPLE/'schema'), '--out', str(linked_out), '--feedback', str(run/'result.json')])
    reader = opt.Run(a, 'optimize'); prompt = reader.preparation()
    assert (task_area/'references/scope.json').read_text() in prompt and (task_area/'references/case7.tsv').read_text() in prompt
    print('Task with explicit local links reaches both task-material readers, dedicated references', st['reference_paths'])


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(prefix='ks-fit02-consumer-') as loc:
        tmp = Path(loc); directory = tmp/'slice'
        packet(directory)
        snapshots(tmp, directory)
        run, attempt, out = handoff(tmp, directory)
        for label, sources in [('zero', []), ('one', [tmp/'single-slice.json', LANG]), ('all', [WIKI, LANG])]:
            prompt_cost(tmp, sources, label)
        route(tmp, directory, run, attempt, out)
        controls(tmp, directory, run, attempt)
