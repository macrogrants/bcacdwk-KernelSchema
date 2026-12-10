"""Catalog reading aids are frozen without changing authoritative source roles."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from schema_extract.tools.common import ExtractError, sha256, source_root
from schema_extract.tools.inputs import resolve_request
from schema_extract.tools.snapshots import freeze_inputs, frozen_invocation, verify_snapshot


class CatalogInputTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.repo = self.root / "repository"
        self.wiki = self.repo / "kernel_wiki"
        directory = "fixtures/operators/increment"
        self.entry = {
            "id": "increment",
            "interface": {"forward_target": "Model.forward"},
            "paths": {
                "readme": directory + "/README.md",
                "entrypoint": directory + "/candidate/solution.py",
                "input": directory + "/problem/input.py",
                "reference": directory + "/problem/reference.py",
                **{key: directory + "/problem/task.json"
                   for key in ("metadata", "acceptance", "shape_range", "shape_cases")},
            },
        }
        self.program = "# Original explanation.\nclass Model:\n    def forward(self, x): return x + 1\n"
        for key, name in self.entry["paths"].items():
            path = self.wiki / name
            path.parent.mkdir(parents=True, exist_ok=True)
            text = (self.program if key in {"entrypoint", "reference"} else
                    "def _make_inputs(): return [1]\n" if key == "input" else
                    "{}\n" if path.suffix == ".json" else "Scalar increment.\n")
            path.write_text(text)
        self.annotation = "annotations/increment/solution.py"
        path = self.wiki / self.annotation
        path.parent.mkdir(parents=True)
        path.write_text(self.program.replace("Original explanation.", "Clarified explanation."))

    def resolve(self, **catalog):
        (self.wiki / "catalog.json").write_text(json.dumps({"operators": [self.entry], **catalog}))
        return resolve_request(self.repo, operator_id=self.entry["id"])

    def test_import_hardware_label_is_frozen_only_for_its_own_catalog_batch(self):
        for receipt, include in (("other", False), ("fixtures", True)):
            with self.subTest(batch=receipt):
                (self.wiki / "IMPORT.json").write_text(json.dumps({"batch": receipt, "hardware_label": "fixture"}))
                _, _, names = self.resolve(batch="fixtures")
                self.assertEqual("kernel_wiki/IMPORT.json" in names, include)
        for invalid in ("[]", "truncated import receipt"):
            (self.wiki / "IMPORT.json").write_text(invalid)
            _, _, names = self.resolve(batch="fixtures")
            self.assertNotIn("kernel_wiki/IMPORT.json", names)

    def test_optional_annotation_is_collected_without_rebinding_source_roles(self):
        _, original_bindings, original_files = self.resolve()
        self.assertNotIn("kernel_wiki/" + self.annotation, original_files)
        self.entry["paths"]["annotated_entrypoint"] = self.annotation
        _, bindings, names = self.resolve()
        self.assertEqual(bindings, original_bindings)
        self.assertEqual(set(names) - set(original_files), {"kernel_wiki/" + self.annotation})
        self.assertEqual(bindings["entrypoint"]["path"], "kernel_wiki/" + self.entry["paths"]["entrypoint"])
        self.assertEqual(bindings["host"], bindings["entrypoint"])

    def test_declared_annotation_must_exist_as_a_regular_in_repository_file(self):
        (self.wiki / "annotations/link.py").symlink_to(self.wiki / self.annotation)
        (self.wiki / "annotations/linked_directory").symlink_to(self.wiki / "annotations/increment",
                                                                 target_is_directory=True)
        for name in ("annotations/missing.py", "annotations/increment", "annotations/link.py",
                     "annotations/linked_directory/solution.py"):
            with self.subTest(path=name), self.assertRaisesRegex(ExtractError, "missing annotated_entrypoint input"):
                self.entry["paths"]["annotated_entrypoint"] = name
                self.resolve()

    def test_annotation_path_uses_the_existing_relative_path_boundary(self):
        for name in (None, "", "../outside.py", "/outside.py", "annotations/../../outside.py",
                     "annotations\\solution.py"):
            with self.subTest(path=name), self.assertRaisesRegex(ExtractError, "invalid relative path"):
                self.entry["paths"]["annotated_entrypoint"] = name
                self.resolve()

    def test_source_snapshot_contains_original_and_annotation_as_separate_files(self):
        self.entry["paths"]["annotated_entrypoint"] = self.annotation
        tree, bindings, names = self.resolve()
        rules = self.root / "rules"
        rules.mkdir()
        (rules / "rules.md").write_text("Rules are independent of the source collection under test.\n")
        # Exercise real source sealing and manifests with a tiny unrelated rule set.
        with patch("schema_extract.tools.snapshots.rule_files", return_value=["rules.md"]):
            lock = freeze_inputs(self.root / "runtime", tree, bindings, names, {}, rules_repo=rules)
        fixed = source_root(lock)
        original = "kernel_wiki/" + self.entry["paths"]["entrypoint"]
        annotation = "kernel_wiki/" + self.annotation
        for name in (original, annotation):
            self.assertEqual(lock["source"]["files"][name], sha256((self.repo / name).read_bytes()))
            self.assertEqual((fixed / name).read_bytes(), (self.repo / name).read_bytes())
        self.assertEqual(lock["source"]["bindings"]["entrypoint"]["path"], original)
        self.assertEqual(lock["source"]["bindings"]["host"]["path"], original)
        old_bytes = (fixed / annotation).read_bytes()
        (self.repo / annotation).write_text("Later annotation changes do not edit frozen inputs.\n")
        self.assertEqual((fixed / annotation).read_bytes(), old_bytes)
        verify_snapshot(lock)


class GitSourceInputTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        # Keep fixture writes in their own repositories even when unittest itself runs in a hook.
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(HOME=str(self.root), XDG_CONFIG_HOME=str(self.root), GIT_CONFIG_NOSYSTEM="1")
        self.enterContext(patch.dict(os.environ, env, clear=True))
        self.main = self.root / "main"
        self.linked = self.root / "linked"
        self.caller = self.root / "caller"
        for repo in (self.main, self.caller):
            repo.mkdir()
            self.git(repo, "init", "-q")
            (repo / "src").mkdir()
            (repo / "src/route.py").write_text(f"def route(): return '{repo.name}'\ndef reference(): return 1\n")
            self.git(repo, "add", "src")
            self.git(repo, "commit", "-qm", "Source fixture")
            self.git(repo, "tag", "fixed")
        self.git(self.main, "worktree", "add", "--detach", "-q", str(self.linked), "HEAD")
        self.commit = self.git(self.linked, "rev-parse", "HEAD")
        self.foreign = {"GIT_DIR": str(self.caller / ".git"), "GIT_WORK_TREE": str(self.caller),
                        "GIT_INDEX_FILE": str(self.caller / ".git/index"), "GIT_CONFIG_COUNT": "1",
                        "GIT_CONFIG_KEY_0": "remote.origin.url", "GIT_CONFIG_VALUE_0": "https://github.com/config/override"}
        self.descriptor = self.root / "source.json"
        self.descriptor.write_text(json.dumps({"format": "schema_extract.source.v2", "id": "source",
            "directory": "src", "repository": str(self.linked), "entrypoint": "route.py::route",
            "reference": "route.py::reference", "input": "route.py", "io": "route.py",
            "acceptance": "route.py", "scope": "route.py"}))
        self.entry = "schema_extract/extract_yaml.py"
        self.rules = self.root / "rules"
        (self.rules / self.entry).parent.mkdir(parents=True)
        (self.rules / self.entry).write_text("# Fixed rule for source-only tests.\n")
        self.enterContext(patch("schema_extract.tools.snapshots.rule_files", return_value=[self.entry]))

    def git(self, repo, *args, env=None):
        return subprocess.check_output(["git", "-C", str(repo), "-c", "user.name=Fixture",
                                        "-c", "user.email=fixture@example.invalid", *args], env=env, text=True).strip()

    def freeze(self, state, source=None):
        tree, bindings, names = resolve_request(self.linked, source=source or str(self.descriptor),
                                                bindings=self.descriptor)
        return freeze_inputs(self.root / state, tree, bindings, names, {}, rules_repo=self.rules)

    def test_commit_tag_and_worktree_freeze_the_same_source_in_a_foreign_repository_environment(self):
        for source in (f"git:{self.commit}:src", "git:fixed:src", None):
            with self.subTest(source=source):
                normal = self.freeze("normal", source)
                with patch.dict(os.environ, self.foreign):
                    lock = self.freeze("hook", source)
                    verify_snapshot(lock)
                self.assertEqual(lock["source"], normal["source"])
                self.assertEqual(lock["fingerprint"], normal["fingerprint"])
                self.assertEqual(lock["source"]["ref"], self.commit)
                name = "src/route.py"
                self.assertEqual((source_root(lock) / name).read_bytes(), (self.linked / name).read_bytes())

    def test_private_bare_source_reopens_from_the_caller_and_frozen_executor(self):
        name = "src/route.py"
        path = self.linked / name
        path.write_bytes(path.read_bytes() + b"# Local worktree edit.\n")
        normal = self.freeze("normal")
        with patch.dict(os.environ, self.foreign):
            lock = self.freeze("hook")
            self.assertEqual(lock["source"], normal["source"])
            self.assertEqual(lock["fingerprint"], normal["fingerprint"])
            for item in (normal, lock):
                verify_snapshot(item)
            self.assertEqual(lock["source"]["ref_kind"], "private_snapshot_commit")
            self.assertEqual(lock["source"]["files"][name], sha256(path.read_bytes()))
            _, _, env = frozen_invocation(lock, [])
            bare = Path(lock["snapshot"]) / "source.git"
            blob = self.git(bare, "rev-parse", lock["source"]["ref"] + ":" + name, env=env)
            self.assertEqual(subprocess.check_output(["git", "-C", str(bare), "cat-file", "blob", blob], env=env),
                             path.read_bytes())
            # Removing one private object exercises bare reread beyond the ordinary file manifest.
            obj = bare / "objects" / blob[:2] / blob[2:]
            obj.parent.chmod(0o755)
            obj.unlink()
            with self.assertRaises(ExtractError):
                verify_snapshot(lock)


if __name__ == "__main__":
    unittest.main()
