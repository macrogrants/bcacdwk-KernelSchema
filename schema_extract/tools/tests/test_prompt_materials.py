"""Current invocation materials, staged checks and real source evidence."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
from unittest.mock import patch

from schema_extract.tools import maintenance
from schema_extract.tools.artifacts import load_yaml, write_yaml
from schema_extract.tools.inputs import resolve_request
from schema_extract.tools.agent import AgentCLI
from schema_extract.tools.common import ExtractError, manifest, read_json, rules_root, sha256, source_root, write_json
from schema_extract.tools.prompts import build_prompt
from schema_extract.tools.reading import stage_check
from schema_extract.tools.snapshots import rule_files
from schema_extract.tools.tests import test_stage_flow
from schema_template.tools.schema import wiki_directory
from schema_template.tools.wiki_catalog import wiki_directory_catalog


FAKE_CHECKER = r'''
import json, subprocess, sys
from pathlib import Path
from uuid import uuid4
if '--version' in sys.argv:
    print('extract-stage-helper-fixture 1')
    raise SystemExit()
prompt = sys.stdin.read()
context = json.loads(prompt.split("<invocation>\n", 1)[1].split("\n</invocation>", 1)[0])
import shlex
helper = shlex.split(context["check_command"])
schema = json.loads(sys.argv[sys.argv.index('--json-schema') + 1])
session = str(uuid4())
print(json.dumps({'type':'system','subtype':'init','session_id':session}), flush=True)
check = subprocess.run(helper, capture_output=True, text=True)
extra = subprocess.run([*helper, '--write'], capture_output=True, text=True)
response = {'attempt_id':schema['properties']['attempt_id']['enum'][0], 'exit_code':check.returncode,
            'output':check.stdout, 'stderr':check.stderr, 'extra_rejected':extra.returncode != 0,
            'host_visible':Path(schema['description']).exists()}
print(json.dumps({'type':'result','subtype':'success','is_error':False,'session_id':session,
                  'structured_output':response}), flush=True)
'''


class PromptMaterialsTests(unittest.TestCase):
    def setUp(self):
        self.flow = test_stage_flow.StageFlowTests()
        self.flow.setUp()
        self.addCleanup(self.flow.doCleanups)

    def check(self, attempt):
        config = read_json(Path(attempt['directory']) / 'materials/check.json')
        return stage_check(config, workspace=Path(attempt['workspace']), rules=rules_root(self.flow.lock),
                           baseline=Path(attempt['directory']) / 'materials/baseline', source=source_root(self.flow.lock))

    def test_p1_preview_is_read_only_and_reports_pending_normalization(self):
        self.flow.create()
        attempt = self.flow.prepare()
        self.flow.backend.write(attempt)
        before = manifest(Path(attempt['workspace']))
        completed = subprocess.run([attempt['check_command']], capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        result = json.loads(completed.stdout)
        self.assertEqual(manifest(Path(attempt['workspace'])), before)
        self.assertTrue(result['preview_passed'], result)
        self.assertTrue(result['pending_corrections'])
        self.assertFalse(result['raw_passed'])
        self.assertEqual(result['exit_code'], 0)
        self.assertTrue(result['corrections'])
        self.assertEqual(result['source_validation']['status'], 'verified')

        root = Path(attempt['workspace']) / 'root.yaml'
        text = root.read_text()
        describe = self.flow.backend.base['META_DATA']['Describe'] + '.'
        self.assertIn(describe, text)
        root.write_text(text.replace(describe, 'x' * 151, 1))
        rejected = self.check(attempt)
        self.assertEqual(rejected['exit_code'], 1, rejected)
        self.assertFalse(rejected['preview_passed'])
        self.assertIn('META_DATA.Describe: text has 151', '; '.join(rejected['check']['diagnostics']))

    def test_p1_wiki_catalog_reaches_both_roles_and_maintenance_respects_field_caps(self):
        f = self.flow
        source = f.directory / "source"
        kernel = source / "kernel.py"
        kernel.write_text("""def copy(x): return load_inline('copy', cpp_sources=HOST, cuda_sources=CUDA).forward(x)
from torch.utils.cpp_extension import load_inline
def reference(x): return x
CUDA = r'''#include <cute/tensor.hpp>
__global__ void copy_kernel(float* x, float* y) { auto i = cute::Int<0>{}; y[i] = x[i]; }
torch::Tensor forward(torch::Tensor x) { auto y = torch::empty_like(x);
    copy_kernel<<<1,1>>>(x.data_ptr<float>(), y.data_ptr<float>()); return y; }'''
HOST = 'torch::Tensor forward(torch::Tensor); PYBIND11_MODULE(TORCH_EXTENSION_NAME, m) { m.def("forward", &forward); }'
""")
        scope = source / "task.md"
        scope.write_text("Target NVIDIA B300, with CuTe C++ from CUTLASS 4.3.2.\n")
        job = {"source_sha256": sha256(kernel.read_bytes()), "compiler": "nvcc V13.1.115", "torch_cuda": "13.0"}
        write_json(source / "build.json", job)
        descriptor = f.directory / "inputs.json"
        write_json(descriptor, {**f.bindings, "repository": "source", "scope": ["task.md", "build.json"]})
        f.source, f.bindings, names = resolve_request(test_stage_flow.REPO, source=str(descriptor))
        f.create(source_files=names)
        scope.write_text("Later local changes do not change this run.\n")
        micro = "/KernelSchema/gpu_wiki/microbench/nvidia/b300"
        hardware = f.backend.base["CONTRACT"]["Hardware_specification"]
        hardware.update(Device="NVIDIA B300", Architecture="SM103", Feature={
            "tma": "Tensor-map loads into SMEM signal mbarrier byte counts",
            "tcgen05.mma": "Supported UMMA shapes use one CTA or a CTA pair within one cluster"})
        hardware["Stack"].update(Language="CUDA C++", Toolchain="nvcc 13.1.115")
        hardware["Wiki"]["Microbench"] = micro
        hw_template = "/KernelSchema/gpu_wiki/programming/cute-cpp"
        hardware["Stack"]["Template"] = "CuTe C++ from CUTLASS 4.3.2"
        hardware["Wiki"]["Hardware"] = "/KernelSchema/gpu_wiki/hardware/nvidia"
        hardware["Wiki"]["Programming"].update(Language="/KernelSchema/gpu_wiki/programming/cuda-cpp",
            Virtual_ISA="/KernelSchema/gpu_wiki/programming/ptx", Machine_ISA="/KernelSchema/gpu_wiki/programming/sass",
            Template=hw_template)
        original = f.backend.proposal
        def proposal(attempt):
            result = original(attempt)
            evidence = result["source_evidence"]
            fixed = source_root(f.lock)
            self.assertEqual((fixed / "task.md").read_text().split(",")[0], "Target NVIDIA B300")
            self.assertEqual(read_json(fixed / "build.json")["source_sha256"], sha256((fixed / "kernel.py").read_bytes()))
            start = len(evidence)
            for category, path, line in (("scope", "task.md", 1), ("host", "kernel.py", 1),
                                         ("implementation", "kernel.py", 5), ("host", "build.json", 2),
                                         ("host", "build.json", 3)):
                evidence.append({"category": category, **f.backend.anchor(path, line)})
            result["conclusions"][0].update(text="B300 per fixed scope. DOC2 gives SM103, TMA and paired UMMA. "
                        "The selected host compiles embedded CUDA C++ with CuTe using the recorded nvcc.",
                        evidence=list(range(start, len(evidence))))
            if attempt.get("purpose") == "maintenance":
                result["revision_scope"] = maintenance.task_for(f.state, attempt)["fields"] if attempt["role"] == "worker" else []
            return result
        f.backend.proposal = proposal
        for role in ("worker", "reviewer"):
            attempt = f.prepare(stage="P1", role=role)
            prompt = build_prompt(f.state, f.lock, attempt)
            self.assertIn(micro, attempt["materials"]["wiki_directories"])
            self.assertIn(hw_template, attempt["materials"]["wiki_directories"])
            self.assertIn("/microbench/amd/mi308x", attempt["materials"]["wiki_directories"])
            self.assertIn("<wiki-directories>", prompt)
            self.assertIn(micro, prompt.split("<wiki-directories>", 1)[1])
            self.assertIn("先查本次目录清单", prompt)
            self.assertIn("核对型号、栈与适用条件", prompt)
            self.assertIn("独立对照清单与来源", prompt)
            self.assertIn("2.contract.hardware_specification.md", prompt)
            f.accept(attempt)
            check = read_json(Path(attempt["directory"]) / "check.json")
            self.assertEqual(check["hardware_gaps"], [])
            self.assertIn("Microbench", check["wiki_fields"])
            self.assertIn("Programming.Template", check["wiki_fields"])
        self.assertIsNotNone(f.state["stages"]["P1"]["approval"])
        field = "CONTRACT.Hardware_specification.Wiki.Microbench"
        def task(field, stage="P1"):
            return [{"stage": stage, "node": "root", "action": "patch", "reason": "Clarify the fixed contract field " + field,
                     "fields": [{"path": "root.yaml", "fields": [field]}]}]
        hw = "CONTRACT.Hardware_specification."
        for invalid in (task(field, "P2"), task("CONTRACT"), task(hw + "Stack"), task(hw + "Stack.Language.version"),
                        task(hw + "Stack.Template.version"), task(hw + "Architecture.family"), task(hw + "Wiki.Key")):
            with self.assertRaisesRegex(ExtractError, "outside its defining stage"):
                maintenance.submit_request(f.store, f.state["run_id"], tasks=invalid, issue_id="outside")
        cap = hw + "Feature.tcgen05.mma"
        narrower = task(hw + "Feature.tcgen05")[0]
        with self.assertRaisesRegex(ExtractError, "exceeds its sealed fields"):
            maintenance._patch_fields({**narrower, "plan_reason": "Review the single named mechanism"},
                {"revision_scope": task(cap)[0]["fields"], "artifact_evidence": [{"path": "root.yaml"}]}, f.state)
        approved = maintenance.submit_request(f.store, f.state["run_id"], tasks=task(cap), issue_id="paired-umma")
        self.assertEqual(approved["status"], "requested")
        f.state = maintenance.consume_requests(f.store, f.state)
        f.state = maintenance.mark_drained(f.store, f.state)
        def patch_feature(attempt):
            directory = Path(attempt["workspace"])
            raw = load_yaml(directory, "root.yaml", parser_root=f.backend.rules)
            raw["META_DATA"]["Version"] += 1
            raw["CONTRACT"]["Hardware_specification"]["Feature"]["tcgen05.mma"] += " and accumulate in TMEM"
            write_yaml(directory / "root.yaml", raw, parser_root=f.backend.rules)
        with patch.object(f.backend, "write", side_effect=patch_feature):
            f.step(stage="P1", role="worker")
            f.step(stage="P1", role="reviewer")
        self.assertEqual(f.state["maintenance"]["status"], "complete")
        root, _ = f.store.verify_checkpoint(f.state, f.state["checkpoint"])
        updated = load_yaml(root, "root.yaml")["CONTRACT"]["Hardware_specification"]
        self.assertTrue(updated["Feature"]["tcgen05.mma"].endswith("in TMEM"))
        self.assertEqual(updated["Device"], hardware["Device"])

    def test_cute_source_with_only_a_compilation_target_revises_an_omitted_stack(self):
        f = self.flow
        source = f.directory / "source"
        (source / "kernel.py").write_text("""def copy(x): return cute.compile(copy_kernel, x)(x)
from cutlass import cute
def reference(x): return x
@cute.kernel
def copy_kernel(x): x[0] = x[0]
""")
        (source / "task.md").write_text("Compile target sm_103a. No physical device or deployment specified.\n")
        (source / "environment.txt").write_text("Selected job compiler: nvidia-cutlass-dsl 4.6.1 bundled compiler.\n")
        descriptor = f.directory / "inputs.json"
        write_json(descriptor, {**f.bindings, "repository": "source", "scope": ["task.md", "environment.txt"]})
        f.source, f.bindings, names = resolve_request(test_stage_flow.REPO, source=str(descriptor))
        f.create(source_files=names)
        original = f.backend.proposal
        def proposal(attempt):
            response = original(attempt)
            evidence = response["source_evidence"]
            start = len(evidence)
            for category, path, line in (("scope", "task.md", 1), ("host", "kernel.py", 1),
                                         ("implementation", "kernel.py", 4), ("host", "environment.txt", 1)):
                evidence.append({"category": category, **f.backend.anchor(path, line)})
            response["conclusions"][0].update(text="The fixed entry compiles CuTe DSL with its bundled compiler. "
                "Scope specifies a compiler target only; the physical model and matching card specification are absent.",
                evidence=list(range(start, len(evidence))))
            if attempt["role"] == "reviewer" and load_yaml(Path(attempt["workspace"]), "root.yaml")[
                    "CONTRACT"]["Hardware_specification"]["Stack"]["Language"] is None:
                response.update(decision="revise", issues=[{"kind": "source_misread", "scope": "root.yaml Stack.Language",
                    "detail": "The candidate explicitly compiles a CuTe DSL kernel.",
                    "evidence": [start + 1], "recovery_condition": "Register the selected implementation stack."}])
            return response
        f.backend.proposal = proposal
        f.step(stage="P1", role="worker")
        f.step(stage="P1", role="reviewer")
        self.assertIsNone(f.state["stages"]["P1"]["approval"])
        hw = f.backend.base["CONTRACT"]["Hardware_specification"]
        hw["Stack"].update(Language="CuTe DSL 4.6.1", Toolchain="nvidia-cutlass-dsl 4.6.1 bundled compiler")
        hw["Wiki"]["Programming"]["Language"] = "/KernelSchema/gpu_wiki/programming/cute-dsl"
        f.backend.base["META_DATA"]["Version"] = 2
        f.step(stage="P1", role="worker")
        reviewer = f.step(stage="P1", role="reviewer")
        self.assertIsNotNone(f.state["stages"]["P1"]["approval"])
        self.assertEqual(read_json(Path(reviewer["directory"]) / "check.json")["hardware_gaps"],
                         ["Device", "Architecture", "Feature"])
        root, _ = f.store.verify_checkpoint(f.state, f.state["checkpoint"])
        facts = load_yaml(root, "root.yaml")["CONTRACT"]["Hardware_specification"]
        self.assertEqual(facts["Stack"], hw["Stack"])
        self.assertIsNone(facts["Device"])

    def test_catalog_uses_only_actual_directories_of_the_named_checkout(self):
        host = self.flow.directory / "bundle"
        for folder in ("gpu_wiki/hardware/nvidia", "gpu_wiki/microbench/nvidia/b300",
                       "gpu_wiki/microbench/nvidia/h100", "gpu_wiki/programming/cuda-cpp",
                       "gpu_wiki/profile", "kernel_wiki/batch/operators/gemm/dense/gemm_case",
                       "schema_wiki/batch/operators/gemm"):
            (host / folder).mkdir(parents=True)
        (host / "gpu_wiki/microbench/nvidia/l20").write_text("This is a file.")
        (host / "gpu_wiki/microbench/nvidia/escape").symlink_to(self.flow.directory, target_is_directory=True)
        for hint in ("B300 using CUDA C++", "H100", "A100", "unspecified target"):
            catalog = wiki_directory_catalog(host, hint)
            with self.subTest(hint=hint):
                for part in ("/nvidia/b300", "/nvidia/h100", "/hardware/nvidia", "/programming/cuda-cpp"):
                    self.assertIn(part, catalog)
                self.assertIn("按任务和固定来源确认", catalog)
                for line in catalog.splitlines():
                    if line.startswith("- "):
                        self.assertIsNotNone(wiki_directory(line.split()[1], checkout=host))
        for suffix in ("l20", "escape", "missing", "b300#note"):
            self.assertIsNone(wiki_directory("/KernelSchema/gpu_wiki/microbench/nvidia/" + suffix, checkout=host))
        catalog = wiki_directory_catalog(host)
        self.assertEqual([line for line in catalog.splitlines() if line.startswith(("- /KernelSchema/kernel_wiki", "- /KernelSchema/schema_wiki"))],
                         ["- /KernelSchema/kernel_wiki", "- /KernelSchema/schema_wiki"])
        (host / "gpu_wiki/microbench/nvidia/b300").rmdir()
        self.assertNotIn("/nvidia/b300", wiki_directory_catalog(host, "B300"))

    def test_portable_python_copy_needs_no_device_or_compiler_to_complete_p1(self):
        f = self.flow
        f.create()
        hardware = f.backend.base["CONTRACT"]["Hardware_specification"]
        hardware["Execution"] = {"unit": None}
        hardware["Stack"]["Language"] = "Python"
        original = f.backend.proposal
        def proposal(attempt):
            result = original(attempt)
            next(item for item in result["conclusions"] if item["subject"] == "coverage").update(
                text="The bound copy(x) returns its input. No physical device, unit hierarchy, machine specification "
                     "or compiler is identified by the fixed Python source.", evidence=[0])
            return result
        f.backend.proposal = proposal
        f.step(stage="P1", role="worker")
        reviewer = f.step(stage="P1", role="reviewer")
        self.assertIsNotNone(f.state["stages"]["P1"]["approval"])
        self.assertEqual(set(read_json(Path(reviewer["directory"]) / "check.json")["hardware_gaps"]),
                         {"Device", "Architecture", "Execution", "Feature", "Stack.Toolchain"})

    def test_reviewer_cannot_approve_a_directory_removed_since_the_worker_check(self):
        f, repo = self.flow, test_stage_flow.REPO
        host = f.directory / "isolated-checkout"
        for name in rule_files(repo):
            target = host / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(repo / name, target)
        for route in ("gpu_wiki/hardware", "gpu_wiki/programming", "gpu_wiki/profile", "kernel_wiki", "schema_wiki"):
            (host / route).mkdir(parents=True)
        micro = host / "gpu_wiki/microbench/test-vendor/test-card"
        micro.mkdir(parents=True)
        with patch("schema_extract.tools.snapshots.rules_root", return_value=host):
            f.create()
        f.backend.base["CONTRACT"]["Hardware_specification"]["Wiki"]["Microbench"] = "/KernelSchema/gpu_wiki/microbench/test-vendor/test-card"
        f.step(stage="P1", role="worker")
        micro.rmdir()
        reviewer = f.prepare(stage="P1", role="reviewer")
        f.accept(reviewer)
        check = read_json(Path(reviewer["directory"]) / "check.json")
        self.assertEqual(check["exit_code"], 1)
        self.assertIn("Wiki.Microbench", str(check["diagnostics"]))
        self.assertIsNone(f.state["stages"]["P1"]["approval"])

    def test_p2_and_p4_do_not_require_planned_files_and_scopes_still_apply(self):
        self.flow.create(('root', 'planned'))
        self.flow.step(stage='P1', role='worker')
        self.flow.step(stage='P1', role='reviewer')
        attempt = self.flow.prepare(stage='P2', role='worker')
        self.flow.backend.write(attempt)
        checked = self.check(attempt)
        self.assertTrue(checked['preview_passed'], checked)
        self.assertEqual(checked['check']['selection'], 'awaiting_proposal')
        self.assertEqual(checked['check']['directory']['registered_nodes'], ['planned', 'root'])
        self.assertIn('schema_template/dispatch.yaml', self.flow.lock['rules']['files'])
        rule_materials = {item['path'] for item in attempt['materials']['rules']}
        self.assertIn(str(rules_root(self.flow.lock) / 'schema_template/dispatch.yaml'), rule_materials)
        self.assertFalse(checked['raw_passed'])
        self.flow.accept(attempt)
        self.flow.step(stage='P2', role='reviewer')
        self.flow.step(stage='P3', role='worker')
        self.flow.step(stage='P3', role='reviewer')
        attempt = self.flow.prepare(stage='P4', role='worker')
        self.flow.backend.write(attempt)
        checked = self.check(attempt)
        self.assertEqual(checked['exit_code'], 0, checked)
        root = Path(attempt['workspace']) / 'root.yaml'
        root.write_text(root.read_text().replace('Version: 3', 'Version: 4'))
        rejected = self.check(attempt)
        self.assertEqual(rejected['exit_code'], 1, rejected)
        self.assertTrue(rejected['diagnostics'])

    def test_p6_receives_worker_facts_after_final_content_and_only_real_documents_are_provided(self):
        self.flow.create()
        self.flow.through_root()
        attempt = self.flow.prepare(stage='P6', role='reviewer')
        text = build_prompt(self.flow.state, self.flow.lock, attempt)
        context = json.loads(text.split('<invocation>\n', 1)[1].split('\n</invocation>', 1)[0])
        self.assertEqual(context['workspace'], attempt['workspace'])
        self.assertEqual(context['workflow_page'], str(rules_root(self.flow.lock) / 'EXTRACT_SCHEMA.md'))
        self.assertNotIn('/source', context['implementation_source'])
        self.assertEqual(context['reading_order'][-1], 'process_records')
        self.assertTrue(any(item['stage'] == 'P2' and item.get('role') == 'worker' for item in context['process_records']))
        self.assertTrue(any(item['stage'] == 'P4' and item.get('role') == 'worker' for item in context['process_records']))
        self.assertFalse(set(context['read_specs']) & set(context['provided_documents']))
        for path in context['provided_documents']:
            self.assertIn('<document path=' + json.dumps(path) + '>', text)
        material = attempt['materials']
        for record in material['records']:
            relative = Path(record['path']).relative_to(material['directory']).as_posix()
            self.assertEqual(manifest(Path(material['directory']))[relative], material['files'][relative]['sha256'])
        exposed = set(attempt['read_directories'])
        available_rules = {Path(item['path']).relative_to(rules_root(self.flow.lock)).as_posix()
                           for item in material['rules']}
        self.assertTrue({'README.md', 'EXTRACT_SCHEMA.md', 'schema_extract/README.md',
                         'schema_extract/REVIEW.md',
                         'schema_extract/tools/README.md', 'schema_extract/issues/README.md',
                         'schema_template/README.md', 'schema_template/tools/README.md'} <= available_rules)
        self.assertFalse(any('/archive/' in name or name.startswith(('schema_wiki/', 'kernel_wiki/'))
                             for name in available_rules))
        self.assertNotIn(str(self.flow.store.run_dir(attempt['run_id'])), exposed)
        self.assertEqual(self.check(attempt)['exit_code'], 0)
        root = Path(attempt['workspace']) / 'root.yaml'
        self.assertIn('META_DATA', root.read_text())
        root.write_text(root.read_text().replace('META_DATA', 'meta_data', 1))
        rejected = self.check(attempt)
        self.assertEqual(rejected['exit_code'], 1, rejected)
        self.assertFalse(rejected['raw_passed'])
        self.assertNotIn(str(self.flow.store.root), exposed)

    def test_real_helper_reads_frozen_source_and_rejects_extra_arguments(self):
        self.flow.create()
        self.flow.step(stage='P1', role='worker')
        attempt = self.flow.prepare(stage='P1', role='reviewer')
        fake = self.flow.directory / 'helper-cli'
        fake.write_text('#!' + sys.executable + '\n' + FAKE_CHECKER)
        fake.chmod(0o755)
        attempt['executable'] = str(fake)
        write_json(Path(attempt['directory']) / 'attempt.json', attempt)
        schema = {'type':'object', 'additionalProperties':False,
                  'description':str(self.flow.store.run_dir(attempt['run_id']) / 'state.json'),
                  'properties':{'attempt_id':{'type':'string','enum':[attempt['attempt_id']]},
                                'exit_code':{'type':'integer'}, 'output':{'type':'string'},
                                'stderr':{'type':'string'}, 'extra_rejected':{'type':'boolean'},
                                'host_visible':{'type':'boolean'}},
                  'required':['attempt_id','exit_code','output','stderr','extra_rejected','host_visible']}
        configuration = self.flow.directory / 'claude-config'
        configuration.mkdir()
        before = manifest(Path(attempt['workspace']))
        with patch.dict(os.environ, {'CLAUDE_CONFIG_DIR':str(configuration)}):
            result = AgentCLI(backend='claude', executable=str(fake), model=attempt['model']).run(
                attempt=attempt, prompt=build_prompt(self.flow.state, self.flow.lock, attempt), schema=schema)
        self.assertEqual(result['outcome'], 'completed', result)
        response = result['response']
        self.assertEqual(response['exit_code'], 0, response)
        checked = json.loads(response['output'])
        self.assertTrue(checked['raw_passed'], checked)
        self.assertEqual(checked['source_validation']['status'], 'verified')
        self.assertTrue(response['extra_rejected'])
        self.assertTrue(response['host_visible'])
        self.assertEqual(manifest(Path(attempt['workspace'])), before)
        root = Path(attempt['workspace']) / 'root.yaml'
        self.assertIn('META_DATA', root.read_text())
        root.write_text(root.read_text().replace('META_DATA', 'meta_data', 1))
        rejected = self.check(attempt)
        self.assertEqual(rejected['exit_code'], 1, rejected)
        self.assertFalse(rejected['raw_passed'])


if __name__ == '__main__':
    unittest.main()
