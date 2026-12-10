"""Current proposal identity, directory decisions and exact evidence boundaries."""

from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
from uuid import uuid4

from schema_extract.tools.artifacts import validate_plan, write_yaml
from schema_extract.tools.audit import _receipt_response
from schema_extract.tools.common import ExtractError, manifest
from schema_extract.tools.reading import read_evidence
from schema_extract.tools.receipts import ReceiptFormatError, normalize_response, proposal_schema, validate_receipt
from schema_extract.tools.stages import DOCUMENT_CONCLUSIONS, node_signature, required_conclusions
from schema_extract.tools.tests import test_artifact_transactions as artifact_fixture


class ProposalTests(unittest.TestCase):
    def setUp(self):
        self.fixture = artifact_fixture.ArtifactTransactions(methodName="runTest")
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.root = self.fixture.directory
        self.source = self.root / "source"
        self.source.mkdir()
        (self.root / "rules").symlink_to(artifact_fixture.REPO, target_is_directory=True)
        (self.source / "kernel.py").write_text("def route(x): return x\n")
        self.artifacts = self.fixture.task("artifacts")
        self.selected = artifact_fixture.selection("root")
        self.lock = {"snapshot": str(self.root), "source": {"id": "fixed-source", "files": manifest(self.source),
                     "bindings": {"host": {"path": "kernel.py", "symbol": "route"}}}}
        self.attempt = {"run_id": str(uuid4()), "attempt_id": str(uuid4()), "input_fingerprint": "fixed-input",
                        "stage": "P2", "role": "reviewer", "node": "root", "plan_revision": 0,
                        "base_checkpoint": "base", "dependency_digests": manifest(self.artifacts),
                        "mode": "normal", "generation": 0, "node_signature": "", "writable_files": [],
                        "response_format": "schema_extract.proposal.v1"}
        def anchor(path, **extra):
            return {"path": path, "line_start": 1, "line_end": 1, "quote_offset": 0,
                    "note": "The selected route preserves the task.", **extra}
        self.proposal = {"format": "schema_extract.proposal.v1", "attempt_id": self.attempt["attempt_id"],
                         "decision": "approve", "summary": "The compact routing description is faithful.",
                         "source_evidence": [anchor("kernel.py", category="host")],
                         "artifact_evidence": [anchor(name) for name in ("root.yaml", "dispatch.yaml")],
                         "conclusions": self.conclusions(), "plan": deepcopy(self.selected),
                         "checks": [], "checks_note": "Runner uses the current stage gate.", "issues": [],
                         "framework_candidates": [], "handoff": "Follow the selected concrete design.", "reopen": None}

    def conclusions(self):
        return [{"subject": subject, "text": "Checked this property of the current submission.",
                 "evidence": [] if subject in DOCUMENT_CONCLUSIONS else [0]}
                for subject in required_conclusions(self.attempt)]

    def state(self):
        return {"run_id": self.attempt["run_id"], "input_fingerprint": self.attempt["input_fingerprint"],
                "accepted_receipts": {}, "active_attempts": {self.attempt["stage"]: self.attempt["attempt_id"]},
                "selected_designs": self.selected, "plan_draft": self.proposal.get("plan"),
                "pending_rechecks": [], "revision_scope": []}

    def normalize(self, proposal=None):
        return normalize_response(self.proposal if proposal is None else proposal,
                                  self.lock, self.attempt, self.artifacts)

    def p4_plan(self):
        self.selected = artifact_fixture.selection("root", "branch")
        plan = [{"id": "branch", "wait_for": ["root"]}]
        self.attempt.update(stage="P4", role="worker", writable_files=["dispatch.yaml"],
                            selection_signature=validate_plan("P2", self.selected, parser_root=artifact_fixture.REPO),
                            dependency_digests=manifest(self.artifacts))
        self.proposal.update(decision="complete", plan=plan, conclusions=self.conclusions())
        artifact_fixture.write_scalar_index(self.artifacts, ["branch", "root"])
        return (self.artifacts / "dispatch.yaml").read_text()

    def validate_p4(self, text):
        (self.artifacts / "dispatch.yaml").write_text(text)
        receipt = self.normalize()
        return validate_receipt(receipt, self.state(), self.lock, self.attempt, self.artifacts, ["dispatch.yaml"])

    def test_p4_index_and_writing_graph_are_independent(self):
        index = self.p4_plan()
        for text in (index, index + "coverage:\n  - details: Each call copies one scalar\n"):
            self.assertEqual(self.validate_p4(text)["decision"], "complete")
        self.proposal["plan"][0]["wait_for"] = ["missing"]
        with self.assertRaisesRegex(ExtractError, "wait_for"):
            self.validate_p4(index)

    def test_p4_selected_ids_and_index_fields_are_checked(self):
        index = self.p4_plan()
        for text in (index.replace("  branch:", "  missing:"), index.replace("  root:", "  other:"),
                     index.replace("method:", "summary:"), index + "plans: {}\n", index + "# old note\n"):
            with self.subTest(text=text), self.assertRaisesRegex(ExtractError, "dispatch"):
                self.validate_p4(text)

    def p6_plan(self):
        self.p4_plan()
        write_yaml(self.artifacts / "branch.yaml", self.fixture.branch("branch"), parser_root=artifact_fixture.REPO)
        artifact_fixture.write_scalar_index(self.artifacts, ["branch", "root"])
        self.attempt.update(stage="P6", role="reviewer", writable_files=[], dependency_digests=manifest(self.artifacts))
        self.proposal.pop("plan")
        self.proposal.update(decision="approve", affected_nodes=["root", "branch"], revision_scope=[], handoff="",
                             conclusions=self.conclusions())
        self.proposal["conclusions"][0]["evidence"] = []
        self.proposal["artifact_evidence"].append(
            {"path": "branch.yaml", "line_start": 1, "line_end": 1, "quote_offset": 0,
             "note": "Checked this current final document."})
        state = self.state()
        state["pending_rechecks"] = ["root", "branch"]
        return state

    def test_p6_directory_can_use_complete_artifact_evidence(self):
        state = self.p6_plan()
        receipt = self.normalize()
        self.assertEqual(validate_receipt(receipt, state, self.lock, self.attempt, self.artifacts, []), receipt)
        self.assertEqual(receipt["conclusions"][0]["evidence"], [])

    def test_p6_requires_each_document_judgment_and_current_file_coverage(self):
        state = self.p6_plan()
        original = deepcopy(self.proposal)
        for subject in DOCUMENT_CONCLUSIONS:
            with self.subTest(subject=subject):
                self.proposal = deepcopy(original)
                self.proposal["conclusions"] = [item for item in self.proposal["conclusions"] if item["subject"] != subject]
                with self.assertRaisesRegex(ReceiptFormatError, "missing supported stage conclusions"):
                    validate_receipt(self.normalize(), state, self.lock, self.attempt, self.artifacts, [])
        self.proposal = deepcopy(original)
        self.proposal["artifact_evidence"] = [item for item in self.proposal["artifact_evidence"] if item["path"] != "branch.yaml"]
        with self.assertRaises(ExtractError):
            validate_receipt(self.normalize(), state, self.lock, self.attempt, self.artifacts, [])

    def test_p2_cumulative_review_is_required_before_design_is_complete(self):
        self.assertEqual(validate_receipt(self.normalize(), self.state(), self.lock, self.attempt,
                                         self.artifacts, [])["decision"], "approve")
        self.proposal["conclusions"] = [item for item in self.proposal["conclusions"] if item["subject"] not in DOCUMENT_CONCLUSIONS]
        with self.assertRaisesRegex(ReceiptFormatError, "document_self_contained"):
            validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])

    def test_missing_evidence_obligations_require_model_resubmission(self):
        original = deepcopy(self.proposal)
        self.proposal["source_evidence"][0]["category"] = "implementation"
        with self.assertRaisesRegex(ReceiptFormatError, "missing source evidence categories: host"):
            validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])
        self.proposal = deepcopy(original)
        (self.source / "entry.py").write_text("def route(x): return x\n")
        self.lock["source"]["files"] = manifest(self.source)
        self.lock["source"]["bindings"]["host"]["path"] = "entry.py"
        with self.assertRaisesRegex(ReceiptFormatError, "missing bound host entry anchor"):
            validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])
        self.lock["source"]["bindings"]["host"]["path"] = "kernel.py"
        self.proposal["conclusions"][0]["evidence"] = [1]
        with self.assertRaisesRegex(ReceiptFormatError, "evidence index"):
            validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])
        self.proposal = deepcopy(original)
        for conclusion in self.proposal["conclusions"]:
            conclusion["evidence"] = [0]
        self.proposal["artifact_evidence"].pop()
        with self.assertRaisesRegex(ReceiptFormatError, "cite all stage artifacts"):
            validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])

    def test_p6_directory_evidence_does_not_replace_source_judgments(self):
        state = self.p6_plan()
        original = deepcopy(self.proposal)
        self.proposal["artifact_evidence"].pop()
        with self.assertRaisesRegex(ExtractError, "missing supported stage conclusions: .*directory"):
            validate_receipt(self.normalize(), state, self.lock, self.attempt, self.artifacts, [])
        self.proposal = original
        self.proposal["conclusions"][1]["evidence"] = []
        with self.assertRaisesRegex(ExtractError, "missing supported stage conclusions: selection"):
            validate_receipt(self.normalize(), state, self.lock, self.attempt, self.artifacts, [])

    def test_p6_rejects_unselected_files_even_when_cited(self):
        state = self.p6_plan()
        (self.artifacts / "extra.yaml").write_text("extra: file\n")
        self.proposal["artifact_evidence"].append(
            {"path": "extra.yaml", "line_start": 1, "line_end": 1, "quote_offset": 0, "note": "Observed this extra file."})
        self.attempt["dependency_digests"] = manifest(self.artifacts)
        with self.assertRaisesRegex(ExtractError, "missing supported stage conclusions: directory"):
            validate_receipt(self.normalize(), state, self.lock, self.attempt, self.artifacts, [])

    def test_compact_approval_retains_raw_response_and_full_receipt_gate(self):
        raw = deepcopy(self.proposal)
        receipt = self.normalize()
        state = {key: self.attempt[key] for key in ("run_id", "input_fingerprint")}
        state.update(accepted_receipts={}, active_attempts={"P2": self.attempt["attempt_id"]},
                     plan_draft=self.proposal["plan"])
        self.assertEqual(validate_receipt(receipt, state, self.lock, self.attempt, self.artifacts, []), receipt)
        self.assertEqual(self.proposal, raw)
        self.assertNotEqual(receipt, raw)
        _receipt_response({"response": raw}, receipt, self.attempt, lock=self.lock, artifacts=self.artifacts)
        changed = deepcopy(receipt)
        changed["summary"] = "A different conclusion."
        with self.assertRaises(ExtractError):
            _receipt_response({"response": raw}, changed, self.attempt, lock=self.lock, artifacts=self.artifacts)

    def test_nonce_is_required_even_when_other_fields_need_repair(self):
        for nonce in (None, str(uuid4())):
            value = {"format": "schema_extract.proposal.v1"}
            if nonce:
                value["attempt_id"] = nonce
            with self.subTest(nonce=nonce), self.assertRaises(ExtractError) as caught:
                self.normalize(value)
            self.assertNotIsInstance(caught.exception, ReceiptFormatError)

    def test_explicit_machine_claims_are_never_repaired(self):
        for field in ("identity", "changed_files", "artifacts"):
            value = {**self.proposal, field: "wrong", "summary": ""}
            with self.subTest(field=field), self.assertRaises(ExtractError) as caught:
                self.normalize(value)
            self.assertNotIsInstance(caught.exception, ReceiptFormatError)
        value = deepcopy(self.proposal)
        value["source_evidence"][0]["quote"] = "invented text"
        with self.assertRaises(ExtractError):
            self.normalize(value)

    def test_source_and_reviewer_artifact_changes_are_rejected(self):
        for path in (self.source / "kernel.py", self.artifacts / "root.yaml"):
            data = path.read_bytes()
            path.write_bytes(data + b"changed\n")
            with self.subTest(path=path.name), self.assertRaises(ExtractError) as caught:
                self.normalize()
            self.assertNotIsInstance(caught.exception, ReceiptFormatError)
            path.write_bytes(data)

    def test_long_line_evidence_can_select_a_late_declaration_losslessly(self):
        line = json.dumps({"padding": "x" * 1800, "relative_to": "candidate"}) + "\n"
        (self.source / "acceptance.json").write_text(line)
        offset = line.index('"relative_to"')
        anchor = read_evidence(self.source, "acceptance.json", 1, 1, quote_offset=offset)
        self.assertIn('"relative_to": "candidate"', anchor["quote"])
        self.assertNotIn("relative_to", read_evidence(self.source, "acceptance.json", 1, 1)["quote"])
        with self.assertRaises(ValueError):
            read_evidence(self.source, "acceptance.json", 1, 1, quote_offset=len(line))

    def test_multiline_evidence_preserves_ranges_and_exact_short_quotes(self):
        source = self.source / "kernel.py"
        source.write_text(source.read_text() + "# Relevant fixed source context\n" * 37)
        self.lock["source"]["files"] = manifest(self.source)
        for end in (13, 38):
            with self.subTest(end=end):
                for key in ("source_evidence", "artifact_evidence"):
                    self.proposal[key][0].update(line_end=end, quote_offset=7)
                original = deepcopy(self.proposal)
                receipt = self.normalize()
                self.assertEqual(validate_receipt(receipt, self.state(), self.lock, self.attempt,
                                                 self.artifacts, []), receipt)
                self.assertEqual(self.proposal, original)
                self.assertEqual(receipt["source_evidence"][0]["source_id"], self.lock["source"]["id"])
                for key, root, hashes in (("source_evidence", self.source, self.lock["source"]["files"]),
                                          ("artifact_evidence", self.artifacts, self.attempt["dependency_digests"])):
                    anchor = receipt[key][0]
                    selected = "\n".join((root / anchor["path"]).read_text().splitlines()[:end])
                    self.assertEqual((anchor["line_start"], anchor["line_end"]), (1, end))
                    self.assertEqual(anchor["sha256"], hashes[anchor["path"]])
                    self.assertEqual(anchor["quote"], selected[7:327])
                    self.assertLessEqual(len(anchor["quote"]), 320)

    def test_evidence_requires_real_bounds_and_valid_offsets(self):
        receipt = self.normalize()
        for key, root in (("source_evidence", self.source), ("artifact_evidence", self.artifacts)):
            path = self.proposal[key][0]["path"]
            lines = (root / path).read_text().splitlines()
            for start, end in ((0, 1), (2, 1), (1, len(lines) + 1)):
                with self.subTest(key=key, start=start, end=end):
                    proposal = deepcopy(self.proposal)
                    proposal[key][0].update(line_start=start, line_end=end)
                    with self.assertRaises(ReceiptFormatError) as caught:
                        self.normalize(proposal)
                    self.assertIn(f"{key}[0] {path}:{start}-{end}", str(caught.exception))
                    self.assertIn(f"file has {len(lines)} lines", str(caught.exception))
                    invalid = deepcopy(receipt)
                    invalid[key][0].update(line_start=start, line_end=end)
                    with self.assertRaisesRegex(ExtractError, f"file has {len(lines)} lines"):
                        validate_receipt(invalid, self.state(), self.lock, self.attempt, self.artifacts, [])
            for offset in (-1, len(lines[0]), True, 0.5):
                with self.subTest(key=key, offset=offset):
                    proposal = deepcopy(self.proposal)
                    proposal[key][0]["quote_offset"] = offset
                    with self.assertRaisesRegex(ExtractError, "quote_offset"):
                        self.normalize(proposal)
                    with self.assertRaisesRegex(ValueError, "quote_offset"):
                        read_evidence(root, path, 1, 1, quote_offset=offset)
        for start, end in ((True, 1), (1, 1.0)):
            with self.subTest(start=start, end=end), self.assertRaisesRegex(ValueError, "invalid evidence range"):
                read_evidence(self.source, "kernel.py", start, end)

    def test_evidence_requires_allowed_sources_and_authentic_quotes(self):
        for key, root in (("source_evidence", self.source), ("artifact_evidence", self.artifacts)):
            (root / "unlisted.txt").write_text("Unlisted evidence\n")
            proposal = deepcopy(self.proposal)
            proposal[key][0]["path"] = "unlisted.txt"
            with (self.subTest(key=key), self.assertRaisesRegex(ReceiptFormatError, "allowed values"),
                  patch("schema_extract.tools.receipts.read_evidence", side_effect=AssertionError("unlisted path read"))):
                self.normalize(proposal)
            (root / "unlisted.txt").unlink()
        (self.source / "linked.py").symlink_to(self.source / "kernel.py")
        for path in ("../source/kernel.py", str(self.source / "kernel.py"), "linked.py"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                read_evidence(self.source, path, 1, 1)
        receipt = self.normalize()
        for key in ("source_evidence", "artifact_evidence"):
            for field, value in (("quote", "invented excerpt"), ("quote", "x" * 321),
                                 ("quote", " "), ("sha256", "0" * 64)):
                invalid = deepcopy(receipt)
                invalid[key][0][field] = value
                with self.subTest(key=key, field=field, value=value), self.assertRaises(ExtractError):
                    validate_receipt(invalid, self.state(), self.lock, self.attempt, self.artifacts, [])

    def test_handoff_schema_is_private_and_gate_counts_unicode_and_nonempty_lines(self):
        schema = proposal_schema(self.attempt)
        description = schema['properties']['handoff']['description']
        self.assertIn('1200 Unicode characters', description)
        self.assertIn('20 nonempty lines', description)
        schema['properties']['handoff']['description'] = 'mutated copy'
        self.assertEqual(proposal_schema(self.attempt)['properties']['handoff']['description'], description)
        self.assertNotIn('1200', proposal_schema({**self.attempt, 'stage': 'P5'})['properties']['handoff']['description'])
        for value in ('界' * 1200, 'a\n\n' * 20):
            self.proposal['handoff'] = value
            self.assertEqual(validate_receipt(self.normalize(), self.state(), self.lock, self.attempt,
                                             self.artifacts, [])['handoff'], value)
        for value, actual in (('界' * 1201, '1201 Unicode characters'), ('a\n' * 21, '21 nonempty lines'), (' \n ', '0 nonempty lines')):
            self.proposal['handoff'] = value
            with self.assertRaisesRegex(ReceiptFormatError, actual):
                validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])

    def test_same_file_host_does_not_replace_implementation_and_any_allowed_locator_suffices(self):
        (self.source / 'other.py').write_text('def route(x): return x\n')
        self.lock['source']['files'] = manifest(self.source)
        self.lock['source']['bindings']['host'] = [{'path': 'other.py', 'symbol': 'route'},
                                                   {'path': 'kernel.py', 'symbol': 'route'}]
        self.assertEqual(validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])['decision'], 'approve')
        self.attempt.update(stage='P3', node_signature=node_signature(self.selected[0]))
        self.proposal.pop('plan')
        self.proposal['conclusions'] = self.conclusions()
        self.lock['source']['bindings']['entrypoint'] = {'path': 'kernel.py', 'symbol': 'route'}
        with self.assertRaisesRegex(ReceiptFormatError, 'missing source evidence categories: implementation'):
            validate_receipt(self.normalize(), self.state(), self.lock, self.attempt, self.artifacts, [])
        self.proposal['source_evidence'].append({**self.proposal['source_evidence'][0], 'category': 'implementation'})
        receipt = self.normalize()
        self.assertEqual(validate_receipt(receipt, self.state(), self.lock, self.attempt, self.artifacts, []), receipt)

    def test_stage_decision_handoff_matrix_uses_the_same_independent_gate(self):
        original = deepcopy(self.proposal)
        self.lock['source']['bindings'] = {name: {'path': 'kernel.py', 'symbol': 'route'} for name in
                                          ('entrypoint', 'host', 'io', 'input', 'reference', 'acceptance', 'scope')}
        for stage in ('P1', 'P2', 'P3', 'P4', 'P5', 'P6'):
            for decision in ('complete', 'continue', 'approve', 'revise', 'blocked'):
                with self.subTest(stage=stage, decision=decision):
                    attempt = {**self.attempt, 'stage': stage, 'role': 'worker' if decision in {'complete', 'continue'} else 'reviewer'}
                    shape = proposal_schema(attempt)
                    value = {key: deepcopy(original[key]) for key in original if key in shape['properties']}
                    value.update(decision=decision, handoff='界' * 1201)
                    if stage == 'P1': value['comparisons'] = []
                    if stage == 'P4': value['plan'] = []
                    if stage == 'P6': value.update(affected_nodes=[], revision_scope=[])
                    value['source_evidence'][0]['line_end'] = 2
                    with self.assertRaises(ReceiptFormatError) as caught:
                        normalize_response(value, self.lock, attempt, self.artifacts)
                    self.assertEqual('handoff:' in str(caught.exception), stage in {'P2', 'P3', 'P4'} and decision == 'approve')

    def test_independent_diagnostics_keep_original_indices_and_real_counts(self):
        value = deepcopy(self.proposal)
        value['source_evidence'][0].update(category='implementation', line_end=2)
        value['artifact_evidence'][1]['quote_offset'] = 999
        value['conclusions'][0]['evidence'] = [99]
        value['handoff'] = '界' * 1201
        with self.assertRaises(ReceiptFormatError) as caught:
            self.normalize(value)
        text = str(caught.exception)
        for expected in ('source_evidence[0]', 'file has 1 lines', 'artifact_evidence[1]', 'selected length',
                         'conclusions[0].evidence[0]', 'count 1; valid indices 0..0',
                         'missing source evidence categories: host', '1201 Unicode characters', 'not checked:'):
            self.assertIn(expected, text)
        self.assertEqual(len(caught.exception.diagnostics), 5)
        value = deepcopy(self.proposal)
        value['source_evidence'] *= 30
        for item in value['source_evidence']: item['line_end'] = 2
        with self.assertRaises(ReceiptFormatError) as caught:
            self.normalize(value)
        self.assertEqual(len(caught.exception.diagnostics), 30)
        self.assertIn('source_evidence[29]', caught.exception.diagnostics[29])
        self.assertIn('omitted 18 diagnostics', str(caught.exception))
        for item in value['source_evidence']: item['line_end'] = 1
        self.assertEqual(len(self.normalize(value)['source_evidence']), 30)

    def test_invalid_containers_do_not_read_files_and_fixed_source_drift_stays_hard(self):
        value = deepcopy(self.proposal)
        value.update(source_evidence='not an array', artifact_evidence=[None], handoff=10)
        with (patch('schema_extract.tools.receipts.read_evidence', side_effect=AssertionError('unsafe file read')),
              self.assertRaises(ReceiptFormatError) as caught):
            self.normalize(value)
        for expected in ('proposal.source_evidence', 'proposal.artifact_evidence[0]', 'proposal.handoff', 'not checked:'):
            self.assertIn(expected, str(caught.exception))
        value = deepcopy(self.proposal)
        value['source_evidence'][0]['line_end'] = 2
        (self.source / 'kernel.py').write_text('changed source\n')
        with self.assertRaises(ExtractError) as caught:
            self.normalize(value)
        self.assertNotIsInstance(caught.exception, ReceiptFormatError)

    def test_audit_checkpoint_identity_is_stable_across_processes(self):
        # Isolate storage IO; keep the real audit selection and serialization.
        # Changing a process hash seed must not change an archive's identity.
        script = """
import json
from types import SimpleNamespace
from schema_extract.tools import audit
from schema_extract.tools import runtime
state = {"run_id": "run", "status": "ready", "checkpoint": "a" * 64, "merged_checkpoint": "b" * 64}
audit._inputs = lambda *args: {}
audit._checkpoint = lambda store, state, identity, files: {"id": identity, "files": {}}
audit._state = lambda *args: state
runtime.verify_execution = lambda *args, **kwargs: {}
store = SimpleNamespace(writer_status=lambda _: "available")
files = SimpleNamespace(file=lambda *args, **kwargs: None)
print(json.dumps(audit._verify(store, state, [], files, whole_run=True), sort_keys=True))
"""
        outputs = [subprocess.check_output([sys.executable, "-B", "-c", script],
                    cwd=Path(__file__).resolve().parents[3], env={**os.environ, "PYTHONHASHSEED": seed})
                   for seed in ("1", "2", "3")]
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0], outputs[2])
        verified = json.loads(outputs[0])
        self.assertEqual(verified["status"], "verified")
        self.assertEqual(verified["checkpoint_ids"], [
            {"origin_run_id": "run", "checkpoint": letter * 64} for letter in ("a", "b")])


if __name__ == "__main__":
    unittest.main()
