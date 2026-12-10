"""CPU boundaries with self-contained task material and no real model calls."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from schema_optimize.tools import runner as r


def schema_files(chain=False):
    import yaml
    root = {
        "META_DATA": {"Name": "pair_add", "Describe": "Add two scalar inputs in a CPU protocol fixture", "Version": 1},
        "CONTRACT": {
            "Algorithm_requirement": {
                "Input": {name: {"meaning": name + " scalar", "shape": [], "dtype": "fp32"} for name in ("x", "y")},
                "Output": {"z": {"meaning": "Sum scalar", "shape": [], "dtype": "fp32"}},
                "Compute": [{"Name": "Add", "Math": "z = x + y"}],
                "Golden_reference": {"Source": "testing.invalid/pair@v1:reference.py::add", "Tolerance": {"z": "exact"}},
            },
            "Hardware_specification": {
                "Device": "Protocol fixture device", "Architecture": "fixture",
                "Execution": {"cta": "A work group", "warp": "One group within a CTA"},
                "Feature": {"register": "Private scalar storage"},
                "Stack": {"Language": "Fixture language 1", "Toolchain": "Fixture compiler 1"},
                "Wiki": {"Hardware": "/KernelSchema/gpu_wiki/hardware",
                         "Programming": {"Language": "/KernelSchema/gpu_wiki/programming"},
                         "Microbench": "/KernelSchema/gpu_wiki/microbench",
                         "Sota": {"Kernel": "/KernelSchema/kernel_wiki",
                                  "Schema": "/KernelSchema/schema_wiki"},
                         "Profile": "/KernelSchema/gpu_wiki/profile"},
            },
        },
        "DESIGN": {
            "Math_reshape": {"Thesis": "Add the two scalars directly", "Rewrite": [{"Name": "Add", "Math": "z = x + y"}]},
            "Work_schedule": {"Thesis": "Assign the sum to one worker", "Step": {"MAIN": {
                "Describe": "Produce z", "Decomposition": {"Partition": {},
                    "Worktile": {"Invariant": {name: {"meaning": name + " scalar", "shape": [], "dtype": "fp32"} for name in ("x", "y")}},
                    "Target": {"Single_tile": {"z": {"meaning": "Sum scalar", "shape": [], "dtype": "fp32"}}}},
                "Mapping": {"Worker": {"unit": "cta", "unit_count": 1}, "Worker_count": 1},
                "Schedule": {"Worker_assignment": {"Preassigned": {"start": 0, "count": 1}, "Refill": "none", "Exit": "assigned_done"}},
            }}, "Flow": {"Launch": [{"step": ["MAIN"]}]}},
            "Tile_pipeline": {"Thesis": "One serial role adds the scalars", "Step": {"MAIN": {"Role": {"MAIN": {
                "Info": {"Describe": "Add x and y", "Member": "warp[0:1]", "Using_verb": {
                    "compute": {"z": {"execution_mode": "serial", "describe": "Read x and y; done makes z visible"}}}},
                "Pipe": ["compute:z"],
            }}}}},
        },
    }
    nodes = {"root": root}
    if chain:
        root["META_DATA"]["Dispatch"] = {"when": "All legal scalar pairs"}
        for name, provider in (("middle", "root"), ("leaf", "middle")):
            node = deepcopy(root)
            node.pop("CONTRACT")
            node["META_DATA"]["Dispatch"] = {"id": name, "when": "All legal scalar pairs"}
            node["DESIGN"] = {region: {"from": provider} for region in root["DESIGN"]}
            nodes[name] = node
    files = [{"path": name + ".yaml", "content": yaml.safe_dump(node, sort_keys=False)} for name, node in nodes.items()]
    index = {"designs": {name: {"method": "Sum both operands with one worker",
                                "workload": "All legal FP32 scalar pairs"} for name in nodes}}
    return files + [{"path": "dispatch.yaml", "content": yaml.safe_dump(index, sort_keys=False)}]



class OptimizeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="optimize-cpu-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.task = self.base / "task.md"
        self.task.write_text("Add x and y producing z; all scalar pairs are legal.")
        self.schema = self.base / "original"
        self.schema.mkdir()
        for item in schema_files(chain=True):
            (self.schema / item["path"]).write_text(item["content"])
        # Input bytes are canonical and valid, so a byte-equivalent revise is truly a no-op.
        from schema_template.tools import schema as template
        plan = template.normalize_directory(self.schema)
        for name, content in plan.candidates.items():
            plan.files[name].write_text(content)
        template.validate_directory(self.schema)
        self.original = r.tree_hashes(self.schema)
        self.kernel = self.base / "kernel"
        self.kernel.mkdir()
        (self.kernel / "model.py").write_text("from helper import add\nclass Model:\n    def forward(self, x, y): return add(x,y)\n")
        (self.kernel / "helper.py").write_text("def add(x,y): return x+y\n")
        self.feedback = self.base / "feedback.json"
        self.feedback.write_text(json.dumps({"cases": [{"case_id": "0", "passed": True, "latency": 2.5,
                                                       "unit": "us", "statistic": "median"}],
            "kernel": {"path": "kernel", "files": r.tree_hashes(self.kernel), "sha256": r.files_digest(r.tree_hashes(self.kernel))},
            "schema": {"path": "original", "files": self.original, "sha256": r.files_digest(self.original)},
            "implementation_notes": "The helper implements the scalar sum", "environment": {"device": "observed fixture"}}))
        self.prompts = []
        self.run_count = 0

    def fake(self, answers):
        iterator = iter(answers)
        def call(args, prompt, schema, out, path, seed):
            self.prompts.append(prompt)
            answer = deepcopy(next(iterator))
            if "files" in answer:
                files = answer["files"]
                candidate = out / seed["candidate_directory"]
                for item in files:
                    if r.candidate_name(item["path"]):
                        (candidate / item["path"]).write_text(item["content"])
                answer = {**answer, "files": [item["path"] for item in files]}
            value = {**seed, "state": "finished", "final_answer": json.dumps(answer), "structured_output": answer,
                     "reads": [{"tool": "Read", "input": {"file_path": str(out / "input/schema_docs/6.realization.md")},
                                "status": "completed"}], "diagnostics": []}
            r.atomic_json(path, value)
            return value
        return call

    def run_optimize(self, answers, kernel=True, feedback=None, count=1, references=()):
        self.run_count += 1
        out = self.base / f"run{self.run_count}"
        argv = ["--task", str(self.task), "--schema", str(self.schema / "leaf.yaml"), "--feedback", str(feedback or self.feedback),
                "--out", str(out), "--max-calls", str(count)]
        for source in references:
            argv += ["--reference", str(source)]
        if kernel:
            argv += ["--kernel", str(self.kernel if kernel is True else kernel)]
        stdout, stderr = StringIO(), StringIO()
        with patch.object(r, "native_call", self.fake(answers)) as native, redirect_stdout(stdout), redirect_stderr(stderr):
            code = r.main(argv)
        self.assertEqual(stdout.getvalue(), str(out / "result.json") + "\n")
        self.assertEqual(r.tree_hashes(self.schema), self.original)
        return code, out, json.loads((out / "result.json").read_text())

    def answer(self, decision, required=False, files=None):
        return {"decision": decision, "required_fix": required, "files": files or [], "missing": [],
                "notes": "helper.py and feedback.json show the concrete state; no invented speedup"}

    def original_files(self):
        return [{"path": path.name, "content": path.read_text()} for path in sorted(self.schema.iterdir())]

    def revised_files(self):
        files = self.original_files()
        root = next(item for item in files if item["path"] == "root.yaml")
        root["content"] = root["content"].replace("Version: 1", "Version: 2")
        root["content"] = root["content"].replace("Member: warp[0:1]", "Member: cta[0:1]")
        self.assertIn("Member: cta[0:1]", root["content"])
        return files

    def test_schema_attachment_must_match_the_validated_directory(self):
        note = self.schema / "notes.md"
        note.write_text("before")
        inputs = r.Inputs(self.base)
        copy_file = inputs.file

        def changed_during_copy(source, destination):
            if source != note:
                return copy_file(source, destination)
            note.write_text("during")
            try:
                return copy_file(source, destination)
            finally:
                note.write_text("before")

        with patch.object(inputs, "file", side_effect=changed_during_copy), self.assertRaises(r.Failure) as error:
            inputs.schema(self.schema, "snapshot")
        self.assertEqual(error.exception.reason, "input_changed")

    def test_keep_reads_complete_kernel_feedback_and_full_from_chain(self):
        code, out, result = self.run_optimize([self.answer("keep")])
        self.assertEqual(code, 0, (out / "notes.md").read_text())
        self.assertEqual((result["decision"], result["required_fix"]), ("keep", False))
        self.assertEqual(r.tree_hashes(out / result["schema"]), self.original)
        self.assertIn("def add(x,y): return x+y", self.prompts[0])
        self.assertIn('"latency": 2.5', self.prompts[0])
        self.assertIn('"chain": ["leaf", "middle", "root"]', self.prompts[0])
        self.assertIn('"source_manifest"', self.prompts[0])

    def test_keep_preserves_binary_schema_attachment_without_inlining_it_as_text(self):
        blob = self.schema / "measurement.bin"
        blob.write_bytes(b"\x00\xff")
        self.original = r.tree_hashes(self.schema)
        feedback = json.loads(self.feedback.read_text())
        feedback["schema"].update(files=self.original, sha256=r.files_digest(self.original))
        self.feedback.write_text(json.dumps(feedback))
        code, out, result = self.run_optimize([self.answer("keep")])
        self.assertEqual(code, 0, (out / "notes.md").read_text())
        self.assertEqual((out / result["schema"] / blob.name).read_bytes(), blob.read_bytes())

    def test_repair_preserves_schema_and_requires_fix(self):
        code, out, result = self.run_optimize([self.answer("repair", True)])
        self.assertEqual((code, result["decision"], result["required_fix"]), (0, "repair", True))
        self.assertFalse((out / "schema").exists())
        self.assertEqual(r.tree_hashes(out / result["schema"]), self.original)

    def test_contract_drift_rejected_before_normalization_and_draft_retained(self):
        files = self.original_files()
        root = next(item for item in files if item["path"] == "root.yaml")
        root["content"] = root["content"].replace("z: exact", "z: 0.5")
        self.assertIn("z: 0.5", root["content"])
        code, out, result = self.run_optimize([self.answer("revise", True, files)])
        self.assertEqual((code, result["decision"], result["schema"]), (1, None, None))
        self.assertIs(result["required_fix"], True)
        self.assertIn("before normalization", (out / "notes.md").read_text())
        self.assertIn("z: 0.5", (out / "drafts/01/root.yaml").read_text())

    def test_contract_drift_after_normalization_is_rejected(self):
        from schema_template.tools import schema as template
        original_normalize = template.normalize_directory
        def change_plan(directory):
            from dataclasses import replace
            plan = original_normalize(directory)
            candidates = dict(plan.candidates)
            candidates["root"] = (directory / "root.yaml").read_text().replace("z: exact", "z: 0.5")
            return replace(plan, candidates=candidates)
        with patch.object(template, "normalize_directory", side_effect=change_plan):
            code, out, result = self.run_optimize([self.answer("revise", False, self.original_files())])
        self.assertEqual((code, result["decision"]), (1, None))
        self.assertIn("after normalization", (out / "notes.md").read_text())

    def test_noop_reorder_or_version_bump_is_not_revision(self):
        files = self.original_files()
        for item in files:
            item["content"] = item["content"].replace("Version: 1", "Version: 2")
        code, out, result = self.run_optimize([self.answer("revise", False, files)])
        self.assertEqual((code, result["decision"]), (1, None))
        self.assertIn("no substantive", (out / "notes.md").read_text())

    def test_index_only_revision_changes_directory_but_cannot_be_kept_as_a_revision(self):
        files = self.original_files()
        index = next(item for item in files if item["path"] == "dispatch.yaml")
        index["content"] += "coverage:\n  - details: All three scalar designs have overlapping workloads\n"
        code, out, result = self.run_optimize([self.answer("revise", False, files)])
        self.assertEqual((code, result["decision"], result["schema"]), (1, None, None))
        self.assertIn("no substantive", (out / "notes.md").read_text())
        self.assertIn("overlapping workloads", (out / "drafts/01/dispatch.yaml").read_text())

    def test_revise_accepts_changed_design_without_contract_drift(self):
        files = self.revised_files()
        code, out, result = self.run_optimize([self.answer("revise", False, files)])
        self.assertEqual(code, 0, (out / "notes.md").read_text())
        self.assertEqual((result["decision"], result["required_fix"]), ("revise", False))
        from schema_template.tools.schema import resolve_directory
        updated = resolve_directory(out / result["schema"])
        self.assertEqual(updated.effective_document("leaf")["DESIGN"]["Tile_pipeline"]["Step"]["MAIN"]["Role"]["MAIN"]["Info"]["Member"], "cta[0:1]")

    def test_bad_response_does_not_infer_safe_required_fix(self):
        code, out, result = self.run_optimize([{"unexpected": "response"}])
        self.assertEqual((code, result["decision"], result["required_fix"]), (1, None, None))

    def test_partial_native_timeout_cannot_be_hidden_by_keep(self):
        out = self.base / "partial"
        first = True
        keep = self.fake([self.answer("keep")])
        root = next(item for item in self.original_files() if item["path"] == "root.yaml")
        def native(args, prompt, schema, directory, draft_path, seed):
            nonlocal first
            if not first:
                return keep(args, prompt, schema, directory, draft_path, seed)
            first = False
            (directory / seed["candidate_directory"] / "root.yaml").write_text(root["content"])
            return {**seed, "structured_output": None, "diagnostics": ["timeout; process group reaped"], "reads": []}
        with patch.object(r, "native_call", native), redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            code = r.main(["--task", str(self.task), "--schema", str(self.schema), "--kernel", str(self.kernel),
                           "--feedback", str(self.feedback), "--out", str(out), "--max-calls", "2"])
        result = json.loads((out / "result.json").read_text())
        self.assertEqual((code, result["decision"], result["calls_used"]), (1, None, 2))
        self.assertIn("cannot be hidden", (out / "notes.md").read_text())
        self.assertEqual((out / "drafts/01/root.yaml").read_text(), root["content"])

    def test_failed_revision_cannot_turn_into_keep(self):
        code, out, result = self.run_optimize([self.answer("revise", False, self.original_files()), self.answer("keep")], count=2)
        self.assertEqual((code, result["decision"], result["calls_used"]), (1, None, 2))
        self.assertIn("cannot be hidden", (out / "notes.md").read_text())

    def test_wrong_feedback_binding_fails_before_model(self):
        value = json.loads(self.feedback.read_text())
        value["kernel"]["files"]["helper.py"] = "wrong"
        self.feedback.write_text(json.dumps(value))
        code, out, result = self.run_optimize([])
        self.assertEqual((code, result["calls_used"], result["stop_reason"]), (1, 0, "needs_input"))

    def test_invalid_existing_schema_cannot_be_reported_as_keep(self):
        path = self.schema / "root.yaml"
        path.write_text(path.read_text().replace("    Flow:", "    Not_a_flow:"))
        self.original = r.tree_hashes(self.schema)
        code, out, result = self.run_optimize([])
        self.assertEqual((code, result["calls_used"], result["decision"], result["stop_reason"]), (1, 0, None, "needs_input"))

    def test_relative_feedback_closure_keeps_original_measurement_bytes(self):
        evidence = self.base / "measurements"
        evidence.mkdir()
        response = evidence / "response.json"
        response.write_text('{"cases":[{"passed":true,"latency":1.25}],"job":"original"}\n')
        value = json.loads(self.feedback.read_text())
        value["response"] = "measurements/response.json"
        self.feedback.write_text(json.dumps(value))
        code, out, result = self.run_optimize([self.answer("keep")])
        self.assertEqual(code, 0, (out / "notes.md").read_text())
        manifest = json.loads((out / "input/manifest.json").read_text())
        record = next(item for item in manifest["files"] if item["source"] == str(response))
        self.assertEqual((out / record["snapshot"]).read_bytes(), response.read_bytes())
        self.assertIn('"latency":1.25', self.prompts[0])

    def test_no_kernel_only_accepts_real_design_gap_result(self):
        self.feedback.write_text(json.dumps({"diagnosis": {"kind": "design_gap", "detail": "Work schedule omits a required branch"}, "kernel": None}))
        result_path = self.base / "implement-result.json"
        result_path.write_text(json.dumps({"status": "incomplete", "stop_reason": "design_gap", "kernel": None,
                                           "schema": "original", "feedback": "feedback.json", "calls_used": 1}))
        code, out, result = self.run_optimize([self.answer("revise", True, self.revised_files())], kernel=False, feedback=result_path)
        self.assertEqual(code, 0, (out / "notes.md").read_text())
        self.assertIn("There is no kernel", self.prompts[0])
        self.assertFalse((out / "input/kernel").exists())
        code, out, result = self.run_optimize([], kernel=False, feedback=self.feedback)
        self.assertEqual((code, result["stop_reason"], result["calls_used"]), (1, "needs_input", 0))

    def test_single_file_with_real_helper_is_incomplete_not_silently_truncated(self):
        code, out, result = self.run_optimize([], kernel=self.kernel / "model.py")
        self.assertEqual((code, result["stop_reason"], result["calls_used"]), (1, "needs_input", 0))
        self.assertIn("complete source directory", (out / "notes.md").read_text())

    def attach(self, root, origin):
        files = r.tree_hashes(root)
        entry = {"path": str(root.relative_to(self.base)), "files": files,
                 "sha256": r.files_digest(files), "origin": str(origin)}
        value = json.loads(self.feedback.read_bytes())
        value.setdefault("materials", []).append(entry)
        self.feedback.write_text(json.dumps(value))
        return entry

    def test_material_groups_preserve_names_and_deduplicate_only_verified_copies(self):
        import shutil
        original = self.base / "source"
        for name in ("a", "b"):
            (original / name).mkdir(parents=True)
            (original / name / "facts.txt").write_text("selected " + name)
        (original / "index.md").write_text("[facts](a/facts.txt)")
        frozen = self.base / "frozen"
        shutil.copytree(original, frozen)
        self.attach(frozen, original)
        other = self.base / "other/a/facts.txt"
        other.parent.mkdir(parents=True)
        other.write_text("independent same name")
        code, out, result = self.run_optimize([self.answer("keep")], references=[original, original, other])
        self.assertEqual(code, 0, (out / "notes.md").read_text())
        groups = json.loads((out / "input/manifest.json").read_bytes())["bindings"]["references"]
        self.assertEqual(len(groups), 2)
        group = next(item for item in groups if item["origin"] == str(original))
        self.assertEqual(set(group["sources"]), {str(original), str(frozen)})
        self.assertEqual(r.tree_hashes(out / group["snapshot"]), r.tree_hashes(original))
        self.assertEqual(self.prompts[0].count("\nselected a\n"), 1)
        self.assertIn("independent same name", self.prompts[0])
        (frozen / "a/facts.txt").write_text("tampered")
        code, out, result = self.run_optimize([], references=[original])
        self.assertEqual((result["calls_used"], result["stop_reason"]), (0, "needs_input"))
        self.assertIn("a/facts.txt", (out / "notes.md").read_text())

    def test_declaration_can_join_two_already_explicit_verified_roots(self):
        original = self.base / "paper.txt"
        original.write_text("same bytes")
        fixed = self.base / "sender"
        fixed.mkdir()
        (fixed / original.name).write_bytes(original.read_bytes())
        independent = self.base / "independent" / original.name
        independent.parent.mkdir()
        independent.write_bytes(original.read_bytes())
        self.attach(fixed, original)
        for pair in ([original, fixed], [fixed, original]):
            with self.subTest(pair=pair):
                code, out, _ = self.run_optimize([self.answer("keep")], references=[*pair, independent])
                self.assertEqual(code, 0, (out/"notes.md").read_text())
                manifest = json.loads((out/"input/manifest.json").read_bytes())
                groups = manifest["bindings"]["references"]
                self.assertEqual(len(groups), 2)
                self.assertEqual({g["origin"] for g in groups}, {str(original), str(independent)})
                for group in groups:
                    self.assertEqual(r.tree_hashes(out / group["snapshot"]), group["files"])
                self.assertTrue(all((out / entry["snapshot"]).is_file() for entry in manifest["files"]))

    def test_declared_packages_must_match_each_capture_before_the_writer(self):
        import shutil
        folder = self.base / "frozen"
        for kind, marker in [("missing", "frozen"), ("removed", "b.txt"), ("extra", "new.txt"),
                             ("changed", "a.txt"), ("digest", "SHA-256")]:
            with self.subTest(kind=kind):
                folder.mkdir()
                for name in ("a.txt", "b.txt"):
                    (folder / name).write_text(name)
                self.feedback.write_text("{}")
                entry = self.attach(folder, self.base / "archived-original")
                if kind == "missing":
                    shutil.rmtree(folder)
                elif kind == "removed":
                    (folder / "b.txt").unlink()
                elif kind == "extra":
                    (folder / "new.txt").write_text("new")
                elif kind == "changed":
                    (folder / "a.txt").write_text("changed")
                else:
                    entry["sha256"] = "0" * 64
                    self.feedback.write_text(json.dumps({"materials": [entry]}))
                code, out, result = self.run_optimize([])
                self.assertEqual((code, result["calls_used"], result["stop_reason"], result["decision"]),
                                 (1, 0, "needs_input", None))
                note = (out / "notes.md").read_text()
                self.assertIn(str(self.feedback), note)
                self.assertIn(marker, note)
                if folder.exists():
                    shutil.rmtree(folder)

    def test_current_result_directory_keeps_binary_material_and_omits_unselected_attempt(self):
        sender = self.base / "prior-run"
        folder = sender / "reference"
        folder.mkdir(parents=True)
        blob = folder / "raw.bin"
        blob.write_bytes(b"\xff\0")
        files = r.tree_hashes(folder)
        (sender / "current.json").write_text(json.dumps({"materials": [
            {"path": "reference", "files": files, "sha256": r.files_digest(files), "origin": "archived"}]}))
        (sender / "result.json").write_text(json.dumps({"stop_reason": "done", "feedback": "current.json"}))
        (sender / "older.json").write_text('{"materials":[{"path":"missing","sha256":"stale"}]}')
        code, out, result = self.run_optimize([self.answer("keep")], feedback=sender)
        self.assertEqual(code, 0, (out / "notes.md").read_text())
        manifest = json.loads((out / "input/manifest.json").read_bytes())
        group, = manifest["bindings"]["references"]
        self.assertEqual((out / group["snapshot"] / "raw.bin").read_bytes(), blob.read_bytes())
        self.assertNotIn(str(sender / "older.json"), {item["source"] for item in manifest["files"]})

    def test_supplementary_json_and_task_links_cannot_supply_candidate_identity(self):
        fake_result = self.base / "not-this-result.json"
        fake_result.write_text(json.dumps({"stop_reason": "design_gap", "kernel": None, "feedback": "gap.json"}))
        (self.base / "gap.json").write_text(json.dumps({"diagnosis": {"kind": "design_gap", "detail": "unrelated"}}))
        self.task.write_text("[old run](not-this-result.json)")
        self.feedback.write_text('{"path":"missing-optional.json"}')
        code, out, result = self.run_optimize([], kernel=False)
        self.assertEqual((code, result["stop_reason"], result["calls_used"]), (1, "needs_input", 0))
        self.assertIn("Without --kernel", (out / "notes.md").read_text())
        archive = self.base / "archive"
        archive.mkdir()
        (archive / "result.json").write_bytes(fake_result.read_bytes())
        (archive / "gap.json").write_bytes((self.base / "gap.json").read_bytes())
        self.task.write_text("Add two scalar inputs.")
        code, out, result = self.run_optimize([], kernel=False, references=[archive])
        self.assertEqual((code, result["stop_reason"], result["calls_used"]), (1, "needs_input", 0))
        self.assertIn("Without --kernel", (out / "notes.md").read_text())
        plain = self.base / "plain.json"
        plain.write_text('{"diagnosis":{"kind":"design_gap","detail":"only historical"},"cases":[]}')
        code, out, result = self.run_optimize([self.answer("keep")], references=[plain])
        self.assertEqual(code, 0, (out / "notes.md").read_text())

    def test_help_from_other_cwd(self):
        process = subprocess.run([sys.executable, str(r.CHECKOUT / "schema_optimize/optimize_schema.py"), "--help"],
                                 cwd=self.base, text=True, capture_output=True)
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertIn("--feedback", process.stdout)

    def test_native_cli_from_another_cwd_reads_complete_inputs(self):
        binaries = self.base / "bin"
        binaries.mkdir()
        script = binaries / "claude"
        answer = self.answer("keep")
        script.write_text(f'''#!{sys.executable}
import json,sys
from pathlib import Path
prompt=sys.stdin.read()
assert "def add(x,y): return x+y" in prompt
assert '"latency": 2.5' in prompt
assert "middle" in prompt and "effective_identity" in prompt
doc=Path.cwd()/"input/schema_docs/6.realization.md"
doc.read_text()
print(json.dumps({{"type":"assistant","message":{{"content":[{{"type":"tool_use","id":"read","name":"Read","input":{{"file_path":str(doc)}}}}]}}}}))
print(json.dumps({{"type":"user","message":{{"content":[{{"type":"tool_result","tool_use_id":"read","content":"read"}}]}}}}))
print(json.dumps({{"type":"result","subtype":"success","is_error":False,"result":"fixture final","structured_output":json.loads({json.dumps(answer)!r})}}))
''')
        script.chmod(0o755)
        out = self.base / "native"
        environment = {"HOME": str(self.base), "PATH": str(binaries) + os.pathsep + os.environ["PATH"]}
        process = subprocess.run([sys.executable, str(r.CHECKOUT / "schema_optimize/optimize_schema.py"), "--task", str(self.task),
                                  "--schema", str(self.schema), "--kernel", str(self.kernel), "--feedback", str(self.feedback),
                                  "--out", str(out), "--max-calls", "1"], cwd=self.base, env=environment, text=True, capture_output=True)
        self.assertEqual(process.returncode, 0, process.stderr + (out / "notes.md").read_text())
        self.assertEqual(process.stdout, str(out / "result.json") + "\n")
        self.assertEqual(json.loads((out / "result.json").read_text())["decision"], "keep")
        self.assertEqual(r.tree_hashes(self.schema), self.original)


if __name__ == "__main__":
    unittest.main()
