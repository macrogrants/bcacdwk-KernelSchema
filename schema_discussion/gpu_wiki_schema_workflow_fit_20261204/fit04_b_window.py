"""Build an Optimize author window, stopping immediately before its first writing call."""
import ast
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

K = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(K))
from schema_implement import implement_kernel as implement
from schema_optimize.tools import runner as optimize
from fit02_consumer_probe import EXAMPLE, LANG, WRONG_ROUTE, initialize


def main():
    source_area = Path(tempfile.mkdtemp(prefix='ks-r5-supplied-'))
    out = Path(tempfile.mkdtemp(prefix='ks-r5-reader-')) / 'optimize'
    page = next(K.glob('gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001*.md'))
    sample = source_area / 'profiling.json'
    args = []
    for first, last in [(1, 7), (31, 35), (37, 41)]:
        args += ['--lines', str(page.relative_to(K)), str(first), str(last)]
    subprocess.run([sys.executable, '-B', str(K/'schema_workflow/tools/wiki_excerpt.py'), '--ref',
                    'dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2', *args, '--out', str(sample)], check=True)
    producer = source_area / 'implementation'
    state = initialize(producer, [LANG, sample])
    attempt = implement.next_attempt(producer, state)
    candidate = {'files': [{'path': 'kernel.py', 'content': WRONG_ROUTE}], 'entry_point': 'kernel.py',
                 'notes': '', 'gaps': []}
    state['candidate'] = implement.coder.materialize(candidate, attempt / 'kernel')
    # Inspect the literal dispatch expression in the materialized source, without running kernel code.
    tree = ast.parse((attempt / 'kernel/kernel.py').read_bytes())
    expression, = (node.value for node in ast.walk(tree) if isinstance(node, ast.Assign)
                   and isinstance(node.targets[0], ast.Name) and node.targets[0].id == 'block')
    assert isinstance(expression, ast.IfExp) and isinstance(expression.test, ast.Compare)
    assert isinstance(expression.test.ops[0], ast.LtE) and expression.test.left.id == 'n'
    lengths = json.loads((EXAMPLE/'eval/shapes.json').read_bytes())
    trace = ['CPU source inspection of the delivered branch; no device execution.', 'case_id | n | selected block']
    for key, value in lengths.items():
        n = value['input_kwargs']['n']
        constant = expression.body if n <= expression.test.comparators[0].value else expression.orelse
        trace.append(f'{key} | {n} | {constant.value}')
    (attempt/'notes.md').write_text('\n'.join(trace) + '\n')
    implement.feedback(producer, state, attempt, 'implementation_failed',
                       'A static branch trace is attached. No candidate job was submitted.')
    implement.result(producer, state, 'incomplete', 'implementation_failed', attempt)

    class Captured(BaseException):
        pass

    def stop(self, prompt, _schema, phase):
        assert phase == 'optimize' and self.result['calls_used'] == 0
        (self.out / 'request.txt').write_text(prompt)
        raise Captured

    argv = ['--task', str(EXAMPLE/'task.md'), '--schema', str(EXAMPLE/'schema'), '--kernel', str(attempt/'kernel'),
            '--feedback', str(producer/'result.json'), '--out', str(out)]
    for name in sys.argv[1:]:
        argv.extend(['--reference', name])
    try:
        with patch.object(optimize.Run, 'call', stop):
            optimize.main(argv)
    except Captured:
        pass
    assert (out / 'request.txt').is_file()
    (out / 'result.json').unlink()
    (out / 'notes.md').unlink()
    assert {path.name for path in out.iterdir()} == {'request.txt', 'input'}
    print(out)


if __name__ == '__main__':
    main()
