"""Real final publication with current stage gates and deterministic review input."""

from copy import deepcopy
from contextlib import contextmanager, redirect_stdout
from io import StringIO
from pathlib import Path
import shutil
import unittest
from unittest.mock import patch

from schema_extract.tools import cli
from schema_extract.tools.artifacts import check_complete, load_yaml, write_yaml
from schema_extract.tools.common import ExtractError, SupervisorBusy, manifest, read_json, rules_root, write_json
from schema_extract.tools.publication import publish
from schema_extract.tools.runner import run
from schema_extract.tools.runtime import verify_execution
from schema_extract.tools.tests import test_stage_flow


def native_fixture(f, nodes):
    import json
    import os
    import sys
    from schema_extract.tools.agent import AgentCLI
    from schema_extract.tools.runner import DEFAULT_CONFIG
    from schema_extract.tools.snapshots import freeze_inputs
    from schema_extract.tools.store import Store
    binary = f.directory / "native-fixture"
    binary.write_text("#!" + sys.executable + "\n" + """import json, sys
from uuid import uuid4
if '--version' in sys.argv:
    print('offline-proposal-fixture')
    raise SystemExit()
value = json.load(sys.stdin)
session = sys.argv[sys.argv.index('--resume') + 1] if '--resume' in sys.argv else str(uuid4())
print(json.dumps({'type':'system', 'subtype':'init', 'session_id':session}))
print(json.dumps({'type':'assistant', 'session_id':session, 'message':{'model':'fixture-service', 'content':[]}}))
print(json.dumps({'type':'result','subtype':'success','is_error':False,'session_id':session,
    'structured_output':value['fixture_response'], 'result_index':0,
    'usage':{'input_tokens':4,'cache_read_input_tokens':2,'cache_creation_input_tokens':0,'output_tokens':3},
    'model_usage_since_last_result':{'fixture':{'inputTokens':4,'cacheReadInputTokens':2,
       'cacheCreationInputTokens':0,'outputTokens':3,'costUSD':0.0}}}))
""")
    binary.chmod(0o755)
    config = {**DEFAULT_CONFIG, "agent_binary": str(binary)}
    f.store = Store(f.directory / "state")
    f.store.initialize()
    f.lock = freeze_inputs(f.store.root, f.source, f.bindings, ["kernel.py"], config)
    f.state = f.store.create(f.lock, f.directory / "output")
    author = test_stage_flow.FixtureBackend(f.lock,
        [{"id": node, "instance": "kernel.py::copy(instance=" + node + ")"} for node in nodes],
        [{"id": node, "wait_for": []} for node in nodes if node != "root"])
    class NativeFixture:
        def run(self, *, attempt, prompt, schema, cancel_event=None):
            if attempt["role"] == "worker":
                author.write(attempt)
            response = author.proposal(attempt)
            # Fixture semantics are predetermined. The process, exact
            # proposal schema, native stream and scoped cwd are real.
            return AgentCLI(backend="claude", executable=str(binary), model=config["model"]).run(
                attempt=attempt, prompt=json.dumps({"frozen_prompt":prompt, "fixture_response":response}),
                schema=schema, cancel_event=cancel_event)
    private = f.directory / "private-configuration"
    private.mkdir()
    with patch.dict(os.environ, {"CLAUDE_CONFIG_DIR":str(private)}):
        f.state = run(f.store, f.state["run_id"], transport=NativeFixture())
    assert f.state["published"], f.state.get("reason")


class CurrentDeliveryTests(unittest.TestCase):
    def setUp(self):
        self.fixture = test_stage_flow.StageFlowTests(methodName="runTest")
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)

    def test_public_audit_requires_the_recorded_index_and_checked_nodes(self):
        from schema_extract.tools.audit import audit_delivery
        from schema_extract.tools.common import digest
        source = self.fixture.directory / "public"
        source.mkdir()
        for name in ("root.yaml", "dispatch.md", "dispatch.yaml"):
            (source / name).write_bytes(("historical " + name).encode())
        files = manifest(source)
        receipt = {"format": "schema_extract.user_authorized_minor_fix_delivery.v1", "files": files,
                   "artifact_set_sha256": digest(files), "checks": {"checked_nodes": ["root", "dispatch"]}}
        path = source / ".extraction/receipt.json"
        write_json(path, receipt)
        self.assertEqual(audit_delivery(source)["verification"]["status"], "verified_public_files")
        del files["dispatch.yaml"]
        write_json(path, receipt)
        with self.assertRaisesRegex(ExtractError, "artifact set"):
            audit_delivery(source)
        write_json(path, {"format": "schema_extract.delivery.v2", "files": files,
                          "checked_nodes": ["root", "dispatch"]})
        with self.assertRaisesRegex(ExtractError, "checked design"):
            audit_delivery(source)

    def test_real_complete_publication_conflicts_replay_p6_and_source_identity(self):
        f = self.fixture
        nodes = ("root", "hidden", "math", "schedule", "consumer")
        f.create(nodes, writing=[{"id": "hidden", "wait_for": []}, {"id": "math", "wait_for": ["hidden"]},
                                {"id": "schedule", "wait_for": ["root"]},
                                {"id": "consumer", "wait_for": ["math", "schedule"]}])
        output = Path(f.state["output"])
        f.state = run(f.store, f.state["run_id"], transport=f.backend)
        self.assertEqual(f.state["status"], "ready", f.state.get("reason"))
        self.assertTrue(f.state["published"], f.state.get("publication"))
        raw, checkpoint = f.store.verify_checkpoint(f.state)
        delivered = manifest(output)
        self.assertEqual(set(delivered), {*checkpoint["files"], ".extraction/receipt.json"})
        self.assertFalse(any(name.endswith(".png") for name in delivered))
        self.assertEqual([c["role"] for c in f.backend.calls if c["stage"] == "P6"], ["reviewer"])
        self.assertEqual(set(f.state["nodes"]), set(nodes))
        self.assertEqual(checkpoint["files"]["dispatch.yaml"], delivered["dispatch.yaml"])
        from schema_extract.tools import publication
        original_sync = publication.sync_tree
        for name, change in (("dispatch.yaml", "edit"), ("root.yaml", "edit"), ("hidden.yaml", "edit"),
                             (".extraction/receipt.json", "edit"), ("new.yaml", "add"), ("math.yaml", "delete"),
                             ("empty", "mkdir")):
            refused = f.directory / ("changed-" + Path(name).name)
            def change_after_sync(directory):
                original_sync(directory)
                self.assertEqual(directory.parent.stat().st_mode & 0o777, 0o700)
                path = directory / name
                if change == "delete":
                    path.unlink()
                elif change == "mkdir":
                    path.mkdir()
                else:
                    with path.open("ab") as stream:
                        stream.write(b"\n")
            with self.subTest(name=name), patch.object(publication, "sync_tree", change_after_sync):
                with self.assertRaisesRegex(ExtractError, "changed"):
                    publish(f.store, f.state, refused, export=True)
            self.assertFalse(refused.exists())
        raw_node = raw / "root.yaml"
        before = raw_node.read_bytes()
        def change_checkpoint(directory):
            original_sync(directory)
            raw_node.chmod(0o644)
            raw_node.write_bytes(before + b"\n")
        with patch.object(publication, "sync_tree", change_checkpoint), self.assertRaisesRegex(ExtractError, "root.yaml"):
            publish(f.store, f.state, refused, export=True)
        raw_node.write_bytes(before)
        raw_node.chmod(0o444)
        self.assertFalse(refused.exists())

        raced = f.directory / "changed-after-rename"
        rename = publication.rename_new
        def change_installed(source, target):
            rename(source, target)
            (target / "root.yaml").write_bytes(b"new owner")
        with patch.object(publication, "rename_new", change_installed):
            f.state = publish(f.store, f.state, raced, export=True)
        self.assertEqual(f.state["exports"][-1]["status"], "conflict")
        self.assertEqual((raced / "root.yaml").read_bytes(), b"new owner")
        self.assertEqual(manifest(output), delivered)
        proof = read_json(output / ".extraction/receipt.json")
        self.assertEqual(proof["files"], checkpoint["files"])
        self.assertEqual(proof["checked_nodes"], sorted(nodes))
        self.assertEqual(proof["approval"]["attempt_id"], f.state["stages"]["P6"]["approval"]["attempt_id"])
        self.assertEqual(set(proof["design_sources"]["consumer"]["source_manifest"]),
                         {"root.yaml", "math.yaml", "schedule.yaml", "consumer.yaml"})
        self.assertIn("hidden.yaml", proof["design_sources"]["consumer"]["resolution_manifest"])
        self.assertEqual(proof["design_sources"]["consumer"]["effective_identity"], f.store.source_identity(f.state, "consumer"))
        counts = {key: (item["calls"], item["elapsed_seconds"], item["adjudications"], item["signoffs"])
                  for key, item in f.state["stages"].items()}
        with f.store.writer(f.state["run_id"]):
            f.state = publish(f.store, f.state, output)
        self.assertEqual(manifest(output), delivered)
        self.assertEqual({key: (item["calls"], item["elapsed_seconds"], item["adjudications"], item["signoffs"])
                          for key, item in f.state["stages"].items()}, counts)
        # Existing user content wins; a conflict never mutates the approved raw.
        conflict = f.directory / "conflict"
        conflict.mkdir()
        (conflict / ".gitkeep").touch()
        with f.store.writer(f.state["run_id"]):
            f.state = publish(f.store, f.state, conflict, export=True)
        self.assertEqual(f.state["exports"][-1]["status"], "conflict")
        self.assertEqual(set(manifest(conflict)), {".gitkeep"})
        self.assertEqual((conflict / ".gitkeep").read_bytes(), b"")
        self.assertEqual(manifest(raw), checkpoint["files"])
        # A crash after atomic rename is recovered by the complete output
        # manifest; the same export is recorded only once.
        replay = f.directory / "replay"
        with f.store.writer(f.state["run_id"]):
            with patch.object(f.store, "save", side_effect=OSError("simulated state-write interruption")):
                with self.assertRaises(OSError):
                    publish(f.store, f.state, replay, export=True)
            self.assertEqual(manifest(replay), delivered)
            f.state = f.store.load(f.state["run_id"])
            f.state = publish(f.store, f.state, replay, export=True)
        self.assertEqual(sum(item["target"] == str(replay) for item in f.state["exports"]), 1)
        self.assertEqual(f.state["exports"][-1]["status"], "published")
        stable = deepcopy(f.state)
        for case in ("unsettled", "pending_signoff", "wrong_p6", "unaccepted"):
            with self.subTest(rejected=case):
                bad = deepcopy(stable)
                if case == "unsettled":
                    bad["unsettled_attempts"][proof["approval"]["attempt_id"]] = "dispatched"
                elif case == "pending_signoff":
                    bad["stages"]["P6"].update(status="signoff", mode="signoff")
                elif case == "wrong_p6":
                    bad["stages"]["P6"]["approval"] = deepcopy(bad["stages"]["P4"]["approval"])
                else:
                    bad["accepted_receipts"].pop(proof["approval"]["attempt_id"])
                with self.assertRaises(ExtractError):
                    publish(f.store, bad, f.directory / ("refused-" + case), export=True)
                self.assertFalse((f.directory / ("refused-" + case)).exists())
        # Publication checks the full selected set, including extra valid
        # designs; no intermediate-snapshot exclusion is available.
        candidate = f.directory / "candidate"
        shutil.copytree(raw, candidate)
        for path in candidate.rglob("*"):
            path.chmod(0o644)
        candidate.chmod(0o755)
        extra = load_yaml(candidate, "schedule.yaml", parser_root=rules_root(f.lock))
        extra["META_DATA"]["Dispatch"]["id"] = "extra"
        write_yaml(candidate / "extra.yaml", extra, parser_root=rules_root(f.lock))
        checked = check_complete(candidate, rules_root(f.lock), selected_designs=f.state["selected_designs"])
        self.assertNotEqual(checked["exit_code"], 0)
        self.assertIn("selected designs", " ".join(checked["diagnostics"]))
        source = raw / "math.yaml"
        original = source.read_bytes()
        source.chmod(0o644)
        source.write_bytes(original + b"\n")
        try:
            with self.assertRaisesRegex(ExtractError, "fixed contents changed"):
                publish(f.store, f.state, f.directory / "drift", export=True)
        finally:
            source.write_bytes(original)
            source.chmod(0o444)
        self.assertEqual(manifest(output), delivered)
        # A pause persisted during staging must win before the rename.
        from schema_extract.tools import publication
        sync = publication.sync_tree
        def paused(path):
            sync(path)
            f.store.request_control(f.state["run_id"], "pause")
        refused = f.directory / "paused-export"
        with f.store.writer(f.state["run_id"]), patch.object(publication, "sync_tree", side_effect=paused):
            f.state = publish(f.store, f.state, refused, export=True)
        self.assertFalse(refused.exists())
        self.assertEqual(f.state["exports"][-1]["status"], "controlled")
        self.assertEqual(f.state["control"]["action"], "pause")

    def test_publication_lock_retry_rechecks_new_pause_before_rename(self):
        from uuid import uuid4
        from schema_extract.tools import publication
        f = self.fixture
        f.create()
        f.state.update(status="ready", stage="P6", role="reviewer", merged_checkpoint=f.state["checkpoint"])
        f.state["stages"]["P6"].update(status="approved", approval={"attempt_id": "fixture"})
        f.store.save(f.state)
        _, checkpoint = f.store.verify_checkpoint(f.state)
        attempt_id = str(uuid4())
        attempt = {"stage": "P6", "role": "reviewer", "backend": "claude", "model": "fixture",
                   "effort": "max", "session_scope": {"stage": "P6", "role": "reviewer"}}
        write_json(f.store.run_dir(f.state["run_id"]) / "attempts" / attempt_id / "attempt.json", attempt)
        receipt = {"identity": {"attempt_id": attempt_id}}
        transaction, contended = f.store.supervisor, []
        @contextmanager
        def busy_then_pause():
            if not contended:
                contended.append(True)
                f.store.request_control(f.state["run_id"], "pause")
                raise SupervisorBusy("publication contention")
            with transaction() as ledger:
                yield ledger
        checked = {"exit_code": 0, "excluded_nodes": [], "checked_nodes": [],
                   "design_resolution": {"nodes": {}}, "diagnostics": []}
        with (patch.object(publication, "verify_execution", return_value=f.lock),
              patch.object(f.store, "verify_approval", return_value=(receipt, checkpoint)),
              patch("schema_extract.tools.runner._final_inputs"),
              patch.object(publication, "check_complete", return_value=checked),
              patch.object(publication, "validate_artifact_sources"),
              patch.object(f.store, "supervisor", busy_then_pause),
              patch.object(publication, "rename_new") as rename):
            result = publish(f.store, f.state, Path(f.state["output"]))
        self.assertEqual(result["publication"]["status"], "controlled")
        rename.assert_not_called()
        self.assertFalse(Path(f.state["output"]).exists())
        self.assertEqual(f.store.control_requests(f.state["run_id"])[-1]["action"], "pause")

    def test_native_evidence_archive_uses_preserved_originals_and_is_read_only(self):
        import os
        from schema_extract.tools.audit import audit_run
        f = self.fixture
        native_fixture(f, ["root"])
        before = (f.store.run_dir(f.state["run_id"]) / "state.json").read_bytes()
        archive = f.directory / "evidence.tar"
        report = audit_run(f.store, f.state["run_id"], verify=True, archive=archive)
        self.assertEqual(report["verification"]["status"], "verified", report["verification"])
        self.assertEqual(report["archive"]["status"], "archived", report["archive"])
        self.assertEqual(report["totals"]["provider_usage"]["attempt_count"], len(f.state["attempts"]))
        self.assertEqual((f.store.run_dir(f.state["run_id"]) / "state.json").read_bytes(), before)
        again = audit_run(f.store, f.state["run_id"], verify=True, archive=archive)
        self.assertTrue(again["archive"]["reused"], again["archive"])
        attempt_id = f.state["attempts"][0]
        original = f.store.run_dir(f.state["run_id"]) / "attempts" / attempt_id / "original/root.yaml"
        outside = f.directory / "linked-original.yaml"
        outside.write_bytes(original.read_bytes())
        original.parent.chmod(0o755)
        original.unlink()
        os.link(outside, original)
        read_bytes = Path.read_bytes
        def guarded_read(path):
            if path == original:
                raise AssertionError("audit read linked model bytes before artifact preflight")
            return read_bytes(path)
        with patch.object(Path, "read_bytes", guarded_read):
            rejected = audit_run(f.store, f.state["run_id"], attempt_id=attempt_id, verify=True)
        self.assertEqual(rejected["verification"]["status"], "incomplete")
        self.assertTrue(any("without links" in item["reason"] for item in rejected["verification"]["errors"]))
        self.assertEqual((f.store.run_dir(f.state["run_id"]) / "state.json").read_bytes(), before)

    def test_current_audit_replays_locked_markdown_with_real_dispatch_node(self):
        import os
        import subprocess
        import sys
        import tarfile
        from schema_extract.tools.audit import audit_delivery, audit_run
        from schema_extract.tools.store import Store

        f = self.fixture
        old = f.directory / "frozen-product"
        old.mkdir()
        revision = "2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9"
        archive = f.directory / "rules.tar"
        subprocess.run(["git", "-C", str(test_stage_flow.REPO), "archive", "-o", str(archive), revision,
                        "schema_extract", "schema_template", "schema_docs", "README.md", "EXTRACT_SCHEMA.md"], check=True)
        with tarfile.open(archive) as bundle:
            bundle.extractall(old, filter="data")
        # Load the old normal Runner, stages, templates and fixture through its own import path.
        # Only the native CLI transport fixture comes from this test.
        script = """import runpy, sys
from pathlib import Path
from schema_extract.tools.tests.test_stage_flow import StageFlowTests
case = StageFlowTests('runTest')
case.setUp()
case.directory = Path(sys.argv[2])
runpy.run_path(sys.argv[1])['native_fixture'](case, ['root', 'dispatch'])
print(case.state['run_id'])
"""
        env = {**os.environ, "PYTHONPATH": str(old), "PYTHONDONTWRITEBYTECODE": "1"}
        run_id = subprocess.check_output([sys.executable, "-c", script, __file__, str(f.directory)],
                                         cwd=old, env=env, text=True).strip().splitlines()[-1]
        store = Store(f.directory / "state")
        output = f.directory / "output"
        exported = f.directory / "legacy-export"
        result = subprocess.run([sys.executable, "-B", str(test_stage_flow.REPO / "schema_extract/extract_yaml.py"),
                                 "export", run_id, "--state-root", str(store.root), "--repo", str(test_stage_flow.REPO),
                                 "--output", str(exported)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertEqual(manifest(exported), manifest(output))
        state_bytes = (store.run_dir(run_id) / "state.json").read_bytes()
        proof = read_json(output / ".extraction/receipt.json")
        self.assertEqual(set(proof["files"]), {"root.yaml", "dispatch.yaml", "dispatch.md"})
        self.assertEqual(set(proof["checked_nodes"]), {"root", "dispatch"})
        self.assertEqual(audit_delivery(output)["verification"]["status"], "verified_public_files")
        first = audit_run(store, run_id, verify=True)["verification"]
        self.assertEqual(first["status"], "verified", first)
        import json
        output_text = StringIO()
        with redirect_stdout(output_text):
            self.assertEqual(cli.main(["audit", run_id, "--state-root", str(store.root), "--verify", "--json"]), 0)
        self.assertEqual(json.loads(output_text.getvalue())["verification"], first)
        self.assertEqual((store.run_dir(run_id) / "state.json").read_bytes(), state_bytes)
        original = store.run_dir(run_id) / "attempts" / proof["approval"]["attempt_id"] / "original/dispatch.md"
        original.chmod(0o644)
        original.write_bytes(original.read_bytes() + b"!")
        self.assertEqual(audit_run(store, run_id, verify=True)["verification"]["status"], "incomplete")
        self.assertEqual((store.run_dir(run_id) / "state.json").read_bytes(), state_bytes)

    def test_one_call_audit_archives_setup_failure_and_preflights_original_names(self):
        import json
        import os
        import subprocess
        import sys
        from schema_extract.tools.agent import AgentCLI
        from schema_extract.tools.audit import audit_run
        from schema_extract.tools.recovery import account, confirm_termination, complete_pending_result
        from schema_extract.tools.receipts import proposal_schema
        from schema_extract.tools.runner import DEFAULT_CONFIG, _receive
        from schema_extract.tools.snapshots import freeze_inputs
        from schema_extract.tools.store import Store
        f = self.fixture
        binary = f.directory / "offline-one-call"
        binary.write_text("#!" + sys.executable + "\n" + """import json, sys
from uuid import uuid4
if '--version' in sys.argv:
    print('offline-one-call')
    raise SystemExit()
session = str(uuid4())
print(json.dumps({'type':'system', 'subtype':'init', 'session_id':session}))
print(json.dumps({'type':'result','subtype':'success','is_error':False,'session_id':session,
                  'structured_output':json.load(sys.stdin)}))
""")
        binary.chmod(0o755)
        config = {**DEFAULT_CONFIG, "agent_binary": str(binary), "retry_limit": 2}
        f.store = Store(f.directory / "state")
        f.store.initialize()
        f.lock = freeze_inputs(f.store.root, f.source, f.bindings, ["kernel.py"], config)
        author = test_stage_flow.FixtureBackend(f.lock, [{"id": "root", "instance": "kernel.py::copy(instance=root)"}], [])
        private = f.directory / "private-configuration"
        private.mkdir()
        for mode in ("setup_failure", "completed"):
            with self.subTest(mode=mode), patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(private)}):
                f.state = f.store.create(f.lock, f.directory / mode)
                attempt = f.prepare()
                if mode == "completed":
                    author.write(attempt)
                def invoke():
                    return AgentCLI(backend="claude", executable=str(binary), model=config["model"]).run(
                        attempt=attempt, prompt=json.dumps(author.proposal(attempt)),
                        schema=proposal_schema(attempt, source_files=f.lock["source"]["files"]))
                if mode == "setup_failure":
                    with patch("schema_extract.tools.backends.ClaudeBackend.environment", side_effect=OSError("offline prelaunch failure")):
                        result = invoke()
                    self.assertEqual(result["outcome"], "cli_error")
                else:
                    import time
                    result = invoke()
                    deadline = time.monotonic() + 5
                    while True:
                        termination = confirm_termination(attempt, result)
                        if termination["confirmed"] or time.monotonic() >= deadline:
                            break
                        time.sleep(0.01)
                    self.assertTrue(termination["confirmed"])
                    result = complete_pending_result(f.state, attempt, result, termination)
                    self.assertEqual(result["outcome"], "completed")
                account(f.state, attempt, result["elapsed_seconds"], result=result)
                f.state = _receive(f.store, f.state, f.lock, attempt, result, None)
                f.state["unsettled_attempts"].pop(attempt["attempt_id"], None)
                account(f.state, attempt, result["elapsed_seconds"], result=result, final=True)
                f.store.save(f.state)
                before = (f.store.run_dir(f.state["run_id"]) / "state.json").read_bytes()
                report = audit_run(f.store, f.state["run_id"], attempt_id=attempt["attempt_id"], verify=True,
                                   archive=f.directory / (mode + ".tar.gz"))
                self.assertEqual(report["verification"]["errors"], [])
                self.assertEqual(report["archive"]["status"], "archived", report["archive"])
                self.assertEqual((f.store.run_dir(f.state["run_id"]) / "state.json").read_bytes(), before)
                if mode == "setup_failure":
                    self.assertEqual(report["verification"]["status"], "partial")
                    self.assertFalse((Path(attempt["directory"]) / "events.jsonl").exists())
                    self.assertIsNone(report["attempts"][0]["usage"]["additive_tokens"]["input_tokens"])
                else:
                    original = Path(attempt["directory"]) / "original"
                    original.chmod(0o755)
                    (original / "unexpected.yaml").write_text("untrusted bytes must not be read")
                    read_bytes = Path.read_bytes
                    def guarded_read(path):
                        if path.is_relative_to(original):
                            raise AssertionError("audit read original bytes before complete inventory preflight")
                        return read_bytes(path)
                    with patch.object(Path, "read_bytes", guarded_read):
                        rejected = audit_run(f.store, f.state["run_id"], attempt_id=attempt["attempt_id"], verify=True,
                                             archive=f.directory / "rejected.tar.gz")
                    self.assertEqual(rejected["archive"]["status"], "not_written")
                    self.assertTrue(any("unexpected unexpected.yaml" in item["reason"] for item in rejected["verification"]["errors"]))

    def test_fixed_execution_and_maintenance_cli_do_not_guess_or_migrate(self):
        f = self.fixture
        f.create()
        f.state["status"] = "running"
        f.store.save(f.state)
        self.assertEqual(verify_execution(f.store, f.state), f.lock)
        for changed in ("backend", "source", "executor", "legacy"):
            bad = deepcopy(f.state)
            if changed == "backend":
                bad["config"].pop("backend")
            elif changed == "source":
                bad["source_identity"]["ref"] = "other"
            elif changed == "executor":
                bad["executor"]["digest"] = "0" * 64
            else:
                bad["semantic_revision"] = "old"
            with self.assertRaises(ExtractError):
                verify_execution(f.store, bad)
        tasks = f.directory / "tasks.json"
        write_json(tasks, [{"stage": "P1", "node": "root", "action": "review", "fields": [],
                            "reason": "Check this run's current Contract evidence"}])
        before = (f.store.run_dir(f.state["run_id"]) / "state.json").read_bytes()
        captured = StringIO()
        with patch.object(cli, "_frozen_entry"), patch.object(cli.monitor, "start_background", return_value={"status": "launching"}) as launch:
            with redirect_stdout(captured):
                code = cli.main(["maintain", f.state["run_id"], "--issue-id", "contract-check", "--tasks", str(tasks),
                                 "--repo", str(test_stage_flow.REPO), "--state-root", str(f.store.root)])
        self.assertEqual(code, 0, captured.getvalue())
        self.assertEqual(launch.call_args.kwargs["mode"], "maintenance")
        self.assertEqual((f.store.run_dir(f.state["run_id"]) / "state.json").read_bytes(), before)
        self.assertEqual(f.store.read_supervisor()["maintenance_requests"][f.state["run_id"]]["status"], "requested")


if __name__ == "__main__":
    unittest.main()
