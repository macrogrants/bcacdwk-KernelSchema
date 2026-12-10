"""R3 choice of ordinary attachment. Exercise the three existing material readers on CPU."""

from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import hashlib
import json
import statistics
import sys

K = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(K))
from schema_design.tools import runner as design
from schema_extract.tools.inputs import SourceTree
from schema_implement.tools import coder
from schema_optimize.tools import runner as optimize

PIN = 'dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2'
BASE = 'gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-'
PAGE, TABLE = BASE + 'medians.md', BASE + 'times.tsv'
SHA = lambda data: hashlib.sha256(data).hexdigest()


def main():
    # This describes one hand-picked example. There is no proposed CLI or new reader in this probe.
    source = SourceTree(K, PIN)
    excerpts = []
    for name, ranges in [(PAGE, [(1, 7), (17, 17), (26, 26)]), (TABLE, [(1, 1), (22, 22)])]:
        data = source.read(name)
        lines = data.splitlines(keepends=True)
        for first, last in ranges:
            selected = b''.join(lines[first - 1:last])
            excerpts.append(dict(original=f'KernelSchema@{PIN}:{name}', file_sha256=SHA(data),
                                 lines=[first, last], excerpt_sha256=SHA(selected), excerpt=selected.decode()))
    raw = (json.dumps(dict(excerpts=excerpts), ensure_ascii=False, indent=2) + '\n').encode()
    assert '](E40002-l20d-capture-times.tsv)' in excerpts[0]['excerpt']
    with TemporaryDirectory(prefix='fit03-a-') as fresh:
        base = Path(fresh)
        attachment = base / 'report.json'
        attachment.write_bytes(raw)
        for stage in (design, optimize):
            out = base / stage.__name__
            out.mkdir()
            inputs = stage.Inputs(out)
            inputs.closure(attachment)
            assert list(inputs.records) == [str(attachment)]
            copy = out / inputs.records[str(attachment)]['snapshot']
            assert copy.read_bytes() == raw
        fixed = base / 'implement'
        info = coder.snapshot_reference(attachment, fixed)
        assert info['files'] == {'report.json': SHA(raw)}
        received = json.loads((fixed / 'report.json').read_bytes())['excerpts']
        assert all(SHA(item['excerpt'].encode()) == item['excerpt_sha256'] for item in received)
        row = next(csv.DictReader([received[3]['excerpt'], received[4]['excerpt']], delimiter='\t'))
        assert (row['operator'], row['case']) == ('fmha_fp8', '0')
        sums = [sum(map(int, row[f'capture_{i}_launch_ns'].split(','))) for i in range(5)]
        assert sums == list(map(int, row['capture_sums_ns'].split(',')))
        assert statistics.median(sums) / 1000 == float(row['median_us']) == 20.832
        print('design=1 implement=1 optimize=1', 'bytes', len(raw), 'sha256', SHA(raw))
        print('operator/case', row['operator'], row['case'], 'sums_ns', sums, 'median_us', row['median_us'])

        # Even a path inside a nested object can become a local dependency. The source exists in K,
        # but this detached single-file attachment has no such neighbor.
        trap = base / 'broken.json'
        trap.write_text(json.dumps(dict(source=dict(source_path=PAGE))), encoding='utf-8')
        for stage in (design, optimize):
            out = base / (stage.__name__ + '-trap')
            out.mkdir()
            try:
                stage.Inputs(out).closure(trap)
            except stage.Failure as exc:
                assert exc.reason == 'needs_input'
            else:
                raise AssertionError('unexpected acceptance of a required source_path')
        try:
            coder.snapshot_reference(trap, base / 'bad-implement')
        except coder.Problem as exc:
            assert exc.kind == 'needs_input'
        else:
            raise AssertionError('unexpected acceptance of a detached source_path')
        print('detached nested source_path: needs_input in all three low-level readers')


if __name__ == '__main__':
    main()
