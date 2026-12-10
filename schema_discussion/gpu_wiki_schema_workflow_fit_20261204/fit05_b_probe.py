"""Offline reproductions for reviewer B. Run with the repository's test dependencies."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

D = Path(__file__).resolve().parent
K = D.parents[1]
sys.path[:0] = [str(K), str(D)]
from fit02_consumer_probe import EXAMPLE, fixed_feedback, initialize
from schema_implement import implement_kernel as implement
from schema_implement.tools.tests.test_implement import FakeClient, reply, writer
from schema_optimize.tools import runner as optimize
from schema_workflow import workflow


def read(path):
    return json.loads(path.read_bytes())


def write(path, data):
    path.write_text(json.dumps(data), encoding='utf-8')


def old_candidate(area, material):
    source = area / 'sender'
    state = initialize(source, [material] if material else [])
    attempt = fixed_feedback(source, state)
    response = attempt / 'response.json'
    write(response, {'scope': 'original historical response'})
    raw = attempt / 'feedback.json'
    value = read(raw)
    value['response'] = response.name
    if material is None:
        value.pop('materials')
    write(raw, value)
    return source, attempt, response


def first_optimize(area, source, attempt, references):
    out = area / 'first-optimize'
    args = ['--task', str(EXAMPLE/'task.md'), '--schema', str(EXAMPLE/'schema'),
            '--kernel', str(attempt/'kernel'), '--feedback', str(source/'result.json'),
            '--out', str(out)]
    for root in references:
        args.extend(['--reference', str(root)])

    def reviewed(self, prompt, _schema, _phase):
        assert 'original historical response' in prompt
        self.result['calls_used'] += 1
        return {'decision': 'repair', 'required_fix': True, 'files': [], 'missing': [],
                'notes': 'Offline binding check; fix the submitted overlap branch.'}

    with patch.object(optimize.Run, 'call', reviewed), redirect_stdout(StringIO()):
        assert optimize.main(args) == 0
    return out


def overlap(area, reverse):
    material = area / 'one' / 'paper.txt'
    material.parent.mkdir()
    material.write_text('byte-identical papers with separate provenance')
    second = area / 'two' / material.name
    second.parent.mkdir()
    second.write_bytes(material.read_bytes())
    source, attempt, _ = old_candidate(area, material)
    copy = source/'inputs/reference/000'
    args = ([copy, material] if reverse else [material, copy]) + [second]
    out = first_optimize(area, source, attempt, args)
    manifest = read(out/'input/manifest.json')
    groups = manifest['bindings']['references']
    for item in groups:
        root = out/item['snapshot']
        assert root.is_dir() and workflow.digest(root) == item['sha256'], (root, groups)
    assert len(groups) == 2 and {item['origin'] for item in groups} == {str(material), str(second)}, groups
    assert {str(material), str(copy)} == next(set(item['sources']) for item in groups
                                              if item['origin'] == str(material)), groups
    print('verified distinct origins, two explicit orders:', reverse)


def changed_response(area, mode, legacy):
    material = None if legacy else area / 'notes.txt'
    if material:
        material.write_text('supplementary fact')
    source, attempt, response = old_candidate(area, material)
    out = first_optimize(area, source, attempt, [])
    if mode == 'changed':
        write(response, {'scope': 'a different historical response'})
    else:
        response.unlink()
    args = ['--task', str(EXAMPLE/'task.md'), '--eval-task', str(EXAMPLE/'eval'),
            '--gpu', 'L20D', '--schema', str(EXAMPLE/'schema'), '--kernel', str(attempt/'kernel'),
            '--feedback', str(source/'result.json'), '--feedback', str(out/'result.json'),
            '--max-calls', '1', '--out', str(area/'implement')]
    for group in read(out/'input/manifest.json')['bindings'].get('references', []):
        args.extend(['--reference', str(out/group['snapshot'])])
    observed = []

    def inspect(prompt, work, candidate, state, persist, dirs):
        docs = [read(p) for p in (work/'inputs/feedback').rglob('response.json')]
        observed.extend(docs)
        return writer([{'files': [], 'entry_point': None, 'notes': 'Offline witness',
                        'gaps': [{'kind':'design_gap', 'detail':'End local test'}]}])(
                            prompt, work, candidate, state, persist, dirs)

    with patch.object(implement.coder, 'invoke', inspect), \
         patch.object(implement.agate, 'connect', lambda _: (None, 'CPU no submission')), \
         redirect_stdout(StringIO()):
        implement.main(args)
    result = read(area/'implement/result.json')
    if result['calls_used']:
        assert observed and all(x['scope'] == 'original historical response' for x in observed), (result, observed)
    else:
        assert result['stop_reason'] in {'input_changed', 'needs_input'}, result
    print('reviewed external response:', mode, 'legacy:', legacy, 'result:', result['stop_reason'],
          'calls:', result['calls_used'])


def current_material(area):
    original = area/'reference.txt'
    original.write_text('current packet')
    out = area/'workflow'
    args = ['--task', str(EXAMPLE/'task.md'), '--eval-task', str(EXAMPLE/'eval'), '--gpu', 'L20D',
            '--schema', str(EXAMPLE/'schema'), '--reference', str(original), '--out', str(out)]
    _, oracle = implement.agate.load_eval(EXAMPLE/'eval')

    def child(self):
        self.check_inputs()
        a = self.state['action']
        command = {'implement': implement.main, 'optimize': optimize.main}[a['module']]
        with redirect_stdout(StringIO()) as stream:
            rc = command(a['args'])
        return self.validate_child(self.run/a['out']/'result.json', rc, stream.getvalue())

    def keep(self, prompt, _schema, _phase):
        assert 'current packet' in prompt
        self.result['calls_used'] += 1
        return {'decision':'keep', 'required_fix':False, 'notes':'CPU artifact receipt',
                'files':[], 'missing':[]}

    with patch.object(workflow.Workflow, 'child', child), patch.object(implement.coder, 'invoke', writer([reply()])), \
         patch.object(implement.agate, 'connect', lambda _: (FakeClient(oracle), 'CPU fake transport')), \
         patch.object(optimize.Run, 'call', keep), redirect_stdout(StringIO()):
        assert workflow.main(args) == 0
    f = out/read(out/'result.json')['last_usable']['feedback']
    record, = read(f)['materials']
    member = f.parent/record['path']/original.name
    member.write_text('same name, replaced bytes')
    with redirect_stdout(StringIO()):
        rc = workflow.main(['--resume', str(out)])
    result = read(out/'result.json')
    assert rc == 1 and result['stop_reason'] == 'input_changed' and result['last_usable'] is None, result
    print('completed resume after I material substitution:', result['stop_reason'])


if __name__ == '__main__':
    tests = {'origin-first': lambda a: overlap(a, False), 'copy-first': lambda a: overlap(a, True),
             'response-changed': lambda a: changed_response(a, 'changed', False),
             'response-missing': lambda a: changed_response(a, 'missing', False),
             'legacy-response-changed': lambda a: changed_response(a, 'changed', True),
             'legacy-response-missing': lambda a: changed_response(a, 'missing', True),
             'resume-current-material': current_material}
    selected = sys.argv[1:] or list(tests)
    failures = []
    for name in selected:
        directory = Path(tempfile.mkdtemp(prefix='ks-r5-b-check-' + name + '-'))
        print(name, directory, flush=True)
        try:
            tests[name](directory)
        except (AssertionError, OSError) as exc:
            failures.append(name)
            print('FAIL', name, exc, flush=True)
    if failures:
        raise SystemExit('Failed checks: ' + ', '.join(failures))
