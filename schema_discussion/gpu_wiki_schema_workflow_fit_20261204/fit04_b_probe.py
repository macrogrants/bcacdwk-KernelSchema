"""Run the three CLI entry points with real local collection, deterministic writers and a CPU transport."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

K = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(K))
from schema_design.tools import runner as design
from schema_implement import implement_kernel as implement
from schema_implement.tools.tests.test_implement import FakeClient, reply, writer
from schema_optimize.tools import runner as optimize
from schema_workflow import workflow
from fit02_consumer_probe import fixed_feedback, initialize

EXAMPLE = K / 'schema_workflow/examples/vector_add'
SCHEMA = EXAMPLE / 'schema'
LANG = EXAMPLE / 'triton_3_7_1_language.json'
ENV = EXAMPLE / 'environment.json'


def files(directory):
    return [{'path': p.name, 'content': p.read_text()} for p in sorted(directory.glob('*.yaml'))]


def simulate(base, label, start, decisions, profile, programming, sabotage=None):
    area = base / label
    area.mkdir()
    run = area / 'workflow'
    refs = [profile, programming, LANG, ENV]
    expectation = {workflow.digest(p) for p in refs}
    args = ['--task', str(EXAMPLE / 'task.md'), '--gpu', 'L20D', '--eval-task', str(EXAMPLE / 'eval'),
            '--out', str(run)]
    if start == 'task':
        args += ['--reference', str(SCHEMA)]
    else:
        args += ['--schema', str(SCHEMA)]
    if start == 'external':
        source = area / 'external'
        state = initialize(source, [programming, LANG])
        attempt = fixed_feedback(source, state)
        args += ['--kernel', str(attempt / 'kernel'), '--feedback', str(source / 'result.json')]
        refs = [profile, LANG, ENV]  # LANG is declared independently by the sender as well.
    for ref in refs:
        args += ['--reference', str(ref)]

    events = []
    outcomes = iter(decisions)
    _, reference = implement.agate.load_eval(EXAMPLE / 'eval')

    def author_design(self, prompt, _schema, phase):
        self.result['calls_used'] += 1
        self.last_reads = []
        if phase == 'select':
            return {'references': [], 'notes': 'CPU test selects no neighbor'}
        assert profile.read_text() in prompt and programming.read_text() in prompt
        assert len(self.inputs.bindings['explicit_reference_files']) == 4
        return {'files': files(SCHEMA), 'notes': 'CPU fixture uses the tracked vector_add collection', 'missing': []}

    def author_kernel(prompt, out, attempt, state, persist, dirs):
        fixed = [out / p for p in state['reference_paths']]
        assert len(fixed) == 4 and {workflow.digest(p) for p in fixed} == expectation
        assert all(str(p) in prompt for p in fixed)
        return writer([reply()])(prompt, out, attempt, state, persist, dirs)

    def author_optimize(self, prompt, _schema, _phase):
        groups = self.inputs.bindings['references']
        assert len(groups) == 4
        assert {workflow.digest(self.out / g['snapshot']) for g in groups} == expectation
        assert all(g['sha256'] == workflow.digest(self.out / g['snapshot']) for g in groups)
        assert all(p.read_text() in prompt for p in (profile, programming, LANG, ENV))
        feedback_path = next(Path(p) for p in self.inputs.bindings['feedback_files'] if Path(p).name == 'feedback.json')
        current = json.loads((self.out / self.inputs.records[str(feedback_path)]['snapshot']).read_bytes())
        external_first = start == 'external' and len(events) == 1
        if external_first:
            assert current['cases'] == [] and current['job'] is None
            assert 'N=513' in current['diagnosis']['detail']
        else:
            assert current['job']['id'] == 'job-original' and current['environment']['gpu_name'] == 'observed fake device'
            assert len(current['cases']) == len(reference['shapes'])
            assert len(current['materials']) == 4
        decision = next(outcomes)
        proposed = []
        if decision == 'revise':
            proposed = files(self.out / 'input/schema')
            root = next(item for item in proposed if item['path'] == 'root.yaml')
            old = 'Keep independent FP32 addition without intermediate materialization'
            assert old in root['content']
            root['content'] = root['content'].replace(old, 'Compute each independent FP32 sum directly in its output tile')
        self.result['calls_used'] += 1
        return {'decision': decision, 'required_fix': decision == 'repair', 'files': proposed, 'missing': [],
                'notes': 'Deterministic CPU transport decision for material and version tests.'}

    def child(self):
        self.check_inputs()
        action = self.state['action']
        module, argv = action['module'], action['args']
        events.append((module, action['out'], '--resume' in argv, argv.count('--reference')))
        if sabotage and module == 'implement':
            root = source / 'inputs/reference/000'
            item = root / programming.name
            item.write_bytes(item.read_bytes() + b' ')
            if sabotage == 'rebind':
                old = json.loads((attempt / 'feedback.json').read_bytes())
                record = old['materials'][0]
                record['files'] = implement.coder.inventory(root)
                record['sha256'] = implement.coder.digest(record['files'])
                implement.coder.save(attempt / 'feedback.json', old)
        if module == 'optimize' and not action['external']:
            assert '--reference' not in argv
        dispatch = {'design': design.main, 'implement': implement.main, 'optimize': optimize.main}
        with redirect_stdout(StringIO()) as output:
            code = dispatch[module](argv)
        return self.validate_child(self.run / action['out'] / 'result.json', code, output.getvalue())

    with patch.object(workflow.Workflow, 'child', child), patch.object(design.Run, 'call', author_design), \
         patch.object(implement.coder, 'invoke', author_kernel), patch.object(optimize.Run, 'call', author_optimize), \
         patch.object(implement.agate, 'connect', lambda _: (FakeClient(reference), 'CPU fake transport')):
        status = workflow.main(args)
        result = workflow.read(run / 'result.json')
        if sabotage:
            assert status == 1 and result['stop_reason'] == ('input_changed' if sabotage == 'rebind' else 'needs_input'), result
            implementation = workflow.read(run / 'v001/implement/result.json')
            assert implementation['calls_used'] == 0 and not list((run / 'v001/implement').rglob('request.json'))
        else:
            assert status == 0, result
            assert next(outcomes, None) is None
            count = len(events)
            assert workflow.main(['--resume', str(run)]) == 0 and len(events) == count
    print(label, result['status'], result['stop_reason'], events, flush=True)


if __name__ == '__main__':
    profile, programming = map(Path, sys.argv[1:])
    base = Path(tempfile.mkdtemp(prefix='ks-fit04-b-'))
    print('CPU artifacts', base, flush=True)
    for label, start, steps in (
            ('task-repair-revise', 'task', ['repair', 'revise', 'keep']),
            ('existing', 'schema', ['keep']), ('external-keep', 'external', ['keep', 'keep']),
            ('external-repair', 'external', ['repair', 'revise', 'keep']),
            ('external-revise', 'external', ['revise', 'repair', 'keep'])):
        simulate(base, label, start, steps, profile, programming)
    for edit in ('bytes', 'rebind'):
        simulate(base, 'tamper-' + edit, 'external', ['repair'], profile, programming, sabotage=edit)
