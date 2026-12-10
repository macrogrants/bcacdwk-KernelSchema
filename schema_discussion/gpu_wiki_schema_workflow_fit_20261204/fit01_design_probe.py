"""Offline reader probes for the 2026-12-04 Design audit. Pass the checkout path."""
import argparse
import hashlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path)
    checkout = parser.parse_args().checkout.resolve()
    sys.path.insert(0, str(checkout))
    from schema_design.tools import runner
    from schema_implement import implement_kernel
    from schema_implement.tools import coder
    from schema_template.tools.rules import values

    example = checkout / 'schema_template/examples/fa4_prefill'
    report = checkout / 'gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md'
    table = report.with_name('E40002-l20d-capture-times.tsv')
    hardware = checkout / 'gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md'
    new_file = checkout / 'gpu_wiki/hardware/nvidia/E10022-tesla-k40-hardware-specifications.md'
    with TemporaryDirectory(prefix='design-wiki-probe-') as temporary:
        scratch = Path(temporary)
        task = scratch / 'task.md'
        task.write_text('Plan the existing paged causal FA4 prefill root regime on NVIDIA L20D, SM103, CuTe DSL 4.6.1. '
                        'Sample B=3, Q=[32,32,32], KV=[512,384,256]. Preserve output and out_after and time the complete callable.\n')
        output = scratch / 'design'
        output.mkdir()
        run = runner.Run(SimpleNamespace(task=task, out=output, reference=[]), 'design')
        run.preparation()
        candidates = runner.discover(run)
        records = list(run.inputs.records.values())
        wiki_count = sum(Path(row['source']).is_relative_to(checkout / 'gpu_wiki') for row in records)
        print('design defaults: records, neighbors, gpu_wiki files:', len(records), len(candidates), wiki_count)
        before = set(run.inputs.records)
        run.inputs.closure(table)
        print('Design closure with TSV alone: new source records:', len(set(run.inputs.records) - before))
        for path in (report, table, hardware, new_file):
            raw = path.read_bytes()
            verified = runner.git_provenance(path, raw)
            print(path.name, verified['status'], hashlib.sha256(raw).hexdigest(), verified.get('blob', '-'))
        fixed = runner.git_provenance(report, report.read_bytes())
        locator = fixed.get('locator')
        if locator is None:
            raise ValueError('This comparison requires the report to match its local HEAD blob.')
        print('verified page', locator)
        for slot, name in [('plain', locator), ('fragment', locator + '#launch'),
                           ('unchecked entry', locator + '::does_not_exist'),
                           ('unavailable revision', locator.replace(fixed['commit'], 'not-a-real-fit-r1-ref')),
                           ('pending', '<wiki-profile@pending:NVIDIA/>')]:
            key = 'root.CONTRACT.Hardware_specification.Wiki.Profile'
            errors = []
            values.wiki(name, key, errors)
            plan = {'CONTRACT': {'Hardware_specification': {'Wiki': {'Profile': name}}}}
            errors.extend(values.local_repository_errors({'root': example / 'root.yaml'}, {'root': SimpleNamespace(value=plan)}))
            print(slot, [str(error) for error in errors])
        _, views, _, effective_hw = coder.schema_view(example, scratch / 'implement-schema')
        print('Implement schema_view nodes:', sorted(views), 'Profile', effective_hw['Wiki']['Profile'])
        print('Implement schema_view copied E40002 data:', (scratch / 'implement-schema' / table.name).is_file())
        explicit_out = scratch / 'explicit-design'
        explicit_out.mkdir()
        explicit = runner.Run(SimpleNamespace(out=explicit_out, reference=[report]), 'design')
        runner.discover(explicit)
        relatives = explicit.inputs.bindings.get('explicit_reference_files', [])
        reference_bytes = sum((explicit_out / relative).stat().st_size for relative in relatives)
        print('Design discover with E40002 alone: records, explicit files, explicit bytes, total bytes, notes:',
              len(explicit.inputs.records), len(relatives), reference_bytes, explicit.inputs.total, explicit.notes)
        for path in (report, table, report.parent, checkout / 'gpu_wiki'):
            try:
                info = coder.snapshot_reference(path, scratch / path.stem)
                print('Implement reference', path.name, 'accepted', len(info['files']), info['sha256'])
            except coder.Problem as exc:
                print('Implement reference', path.name, exc.kind, str(exc))

        control = checkout / 'schema_workflow/examples/vector_add'
        implement_out = scratch / 'implement-control'
        implement_out.mkdir()
        args = SimpleNamespace(task=control / 'task.md', schema=control / 'schema', gpu='L20D',
                               eval_task=control / 'eval', kernel=None, feedback=[], reference=[table])
        state = {'manifest': {}, 'config': {'gpu': 'L20D'}, 'feedback_ids': [], 'feedback_paths': []}
        implement_kernel.initialize(implement_out, args, state)
        locations = state['reference_paths']
        prompt = implement_kernel.prompt(implement_out, state, implement_out / 'attempts/01')
        print('vector_add initialization control: references in prompt:',
              [(name, str(implement_out / name) in prompt) for name in locations])
        print('vector_add material bytes match:', (implement_out / locations[0] / table.name).read_bytes() == table.read_bytes())


if __name__ == '__main__':
    main()
