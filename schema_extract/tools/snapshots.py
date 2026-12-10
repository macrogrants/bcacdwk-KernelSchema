"""Freeze source bytes separately from the current extraction rules/runtime."""

from __future__ import annotations

import errno
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
from uuid import uuid4

from .common import ExtractError, digest, fsync_directory, read_json, regular_file, rules_root, seal, sha256, sync_tree, verify_manifest, write_json
from .inputs import SourceTree, source_git_environment


def executor_files(repo: Path) -> set[Path]:
    return set((repo / "schema_extract").glob("*.py")) | {
        path for path in (repo / "schema_extract/tools").rglob("*.py") if "tests" not in path.relative_to(repo).parts}


def rule_files(repo: Path, *, require_specs: bool = True) -> list[str]:
    paths = {repo / "README.md", repo / "EXTRACT_SCHEMA.md", repo / "schema_template/README.md",
             repo / "schema_template/tools/README.md",
             repo / "schema_template/starter.yaml", repo / "schema_template/check_yaml.py",
             repo / "schema_extract/README.md", repo / "schema_extract/REVIEW.md",
             repo / "schema_extract/tools/README.md", repo / "schema_extract/issues/README.md"}
    if require_specs or (repo / "schema_template/dispatch.yaml").is_file():
        paths.add(repo / "schema_template/dispatch.yaml")
    paths.update((repo / "schema_docs").glob("*.md"))
    paths.update((repo / "schema_extract/prompt").rglob("*.md"))
    paths.update(executor_files(repo))
    paths.update(p for p in (repo / "schema_template/tools").rglob("*.py") if "tests" not in p.relative_to(repo).parts)
    if require_specs and (not (repo / "schema_docs/0.common.md").is_file() or
                          not (repo / "schema_docs/1.contract.algorithm_requirement.md").is_file()):
        raise ExtractError("missing current schema specifications")
    return sorted(p.relative_to(repo).as_posix() for p in paths)


def _head(tree: SourceTree) -> str | None:
    if tree.commit:
        return tree.commit
    try:
        return tree.git("rev-parse", "--verify", "HEAD").decode().strip()
    except ExtractError:
        return None


def _private_commit(directory: Path, files: dict[str, str]) -> str:
    """Create only a private bare source repository, never touch the user's index."""
    git_dir = directory.parent / "source.git"
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update({"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_AUTHOR_NAME": "Schema Extract", "GIT_AUTHOR_EMAIL": "schema-extract@localhost",
                "GIT_COMMITTER_NAME": "Schema Extract", "GIT_COMMITTER_EMAIL": "schema-extract@localhost",
                "GIT_AUTHOR_DATE": "2000-01-01T00:00:00Z", "GIT_COMMITTER_DATE": "2000-01-01T00:00:00Z"})
    def git(*args, data=None):
        result = subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull,
                                 "-c", "commit.gpgsign=false", *args], env=env, input=data, capture_output=True)
        if result.returncode:
            raise ExtractError("private source Git snapshot failed: " + result.stderr.decode(errors="replace"))
        return result.stdout.decode().strip()
    git("-c", "init.defaultBranch=snapshot", "init", "--bare", "--quiet", str(git_dir))
    env["GIT_INDEX_FILE"] = str(directory.parent / ".source-index")
    base = ["--git-dir=" + str(git_dir), "--work-tree=" + str(directory)]
    # Bypass attributes, clean filters and line-ending conversion: these objects
    # must contain the bytes the worker actually reads, including untracked files.
    for name in files:
        blob = git(*base, "hash-object", "-w", "--stdin", "--no-filters", data=(directory / name).read_bytes())
        git(*base, "update-index", "--add", "--cacheinfo", "100644", blob, name)
    tree_id = git(*base, "write-tree")
    commit = git(*base, "commit-tree", tree_id, "-m", "Fixed extraction source bytes")
    git(*base, "update-ref", "refs/heads/snapshot", commit)
    Path(env["GIT_INDEX_FILE"]).unlink()
    fixed = SourceTree(git_dir, commit)
    for name, expected in files.items():
        if sha256(fixed.read(name)) != expected:
            raise ExtractError(f"private Git source differs from frozen bytes: {name}")
    return commit


def _version(tree: SourceTree, files: dict[str, str], frozen: Path, bindings=None) -> dict:
    head = _head(tree)
    dirty = []
    if not tree.commit:
        committed = SourceTree(tree.root, head) if head else None
        for name, expected in files.items():
            try:
                same = committed is not None and sha256(committed.read(name)) == expected
            except ExtractError:
                same = False
            if not same:
                dirty.append(name)
    identity = {"files": files, "origin_repository": str(tree.root), "origin_commit": head,
                "dirty_files": dirty}
    if bindings is not None:
        identity["bindings"] = bindings
    if bindings is not None and dirty:
        identity["ref"] = _private_commit(frozen, files)
        identity["ref_kind"] = "private_snapshot_commit"
        identity["repository_id"] = "SchemaExtractSource_" + digest(files)[:12]
    else:
        identity["ref"] = head if head and not dirty else "worktree-sha256-" + digest(identity)
        identity["ref_kind"] = "git_commit" if head and not dirty else "content_snapshot"
        identity["repository_id"] = tree.root.name
    identity["id"] = digest(identity)
    return identity


def _reuse_snapshot(lock: dict, *, lock_name="inputs.lock.json") -> dict:
    destination = Path(lock["snapshot"])
    existing = read_json(destination / lock_name)
    if existing != lock:
        raise ExtractError("snapshot identity collision")
    verify_snapshot(existing)
    for path in (destination, *destination.rglob("*")):
        if path.is_symlink() or path.stat().st_mode & 0o222:
            raise ExtractError("shared snapshot is not immutable: " + str(path))
    # A concurrent publisher may have stopped immediately after its rename.
    fsync_directory(destination.parent)
    fsync_directory(destination.parent.parent)
    return existing


def freeze_inputs(state_root: Path, tree: SourceTree, bindings: dict, names: list[str],
                  config: dict, *, rules_repo: Path | None = None) -> dict:
    """Read actual worktree bytes; never substitute HEAD for uncommitted code."""
    rules_repo = (rules_repo or rules_root()).resolve()
    state_root = state_root.resolve()
    snapshots = state_root / "snapshots"
    snapshots.mkdir(parents=True, exist_ok=True)
    temporary = snapshots / (".building-" + uuid4().hex)
    temporary.mkdir()
    try:
        versions = {}
        for kind, origin, selected in (("source", tree, names),
                                       ("rules", SourceTree(rules_repo), rule_files(rules_repo))):
            hashes = {}
            for name in selected:
                data = origin.read(name)
                target = temporary / kind / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                hashes[name] = sha256(data)
            if not origin.commit:
                for name, expected in hashes.items():
                    if sha256(origin.read(name)) != expected:
                        raise ExtractError(f"{kind} changed during snapshot: {name}")
            versions[kind] = _version(origin, hashes, temporary / kind, bindings if kind == "source" else None)
        fingerprint = digest({"source": versions["source"]["id"], "rules": versions["rules"]["id"],
                              "config": config, "policy": "skip-hardware"})
        destination = snapshots / fingerprint
        lock = {"format": "schema_extract.inputs.v2", "fingerprint": fingerprint,
                **versions, "config": config, "check_policy": "skip-hardware",
                "snapshot": str(destination)}
        if destination.exists():
            return _reuse_snapshot(lock)
        write_json(temporary / "inputs.lock.json", lock)
        seal(temporary)
        sync_tree(temporary)
        try:
            os.rename(temporary, destination)
        except OSError as error:
            # Platforms report an already published sealed directory as
            # ENOTEMPTY, EEXIST, or even EACCES/EPERM. Only a complete, identical
            # immutable winner turns that race into successful reuse.
            if error.errno not in {errno.EEXIST, errno.ENOTEMPTY, errno.EACCES, errno.EPERM} or not destination.is_dir():
                raise
            return _reuse_snapshot(lock)
        fsync_directory(snapshots)
        fsync_directory(state_root)
        return lock
    finally:
        if temporary.exists():
            for path in temporary.rglob("*"):
                path.chmod(0o755 if path.is_dir() else 0o644)
            temporary.chmod(0o755)
            shutil.rmtree(temporary)


def verify_snapshot(lock: dict) -> None:
    root = Path(lock["snapshot"])
    if lock.get("format") == "schema_extract.executor.v1":
        identity = {key: value for key, value in lock.items() if key not in {"snapshot", "fingerprint"}}
        if (digest(identity) != lock["fingerprint"] or digest(lock["rules"]["files"]) != lock["rules"]["id"] or
                read_json(root / "executor.lock.json") != lock):
            raise ExtractError("executor snapshot identity changed")
        verify_manifest(root / "rules", lock["rules"]["files"])
        return
    if read_json(root / "inputs.lock.json") != lock:
        raise ExtractError("input lock changed")
    if lock.get("format") != "schema_extract.inputs.v2" or lock.get("check_policy") != "skip-hardware":
        raise ExtractError("unsupported input lock format or check policy")
    for kind in ("source", "rules"):
        version = lock[kind]
        if digest({k: v for k, v in version.items() if k != "id"}) != version["id"]:
            raise ExtractError(f"{kind} version digest mismatch")
        verify_manifest(root / kind, version["files"])
    expected = digest({"source": lock["source"]["id"], "rules": lock["rules"]["id"],
                       "config": lock["config"], "policy": "skip-hardware"})
    if expected != lock["fingerprint"]:
        raise ExtractError("input fingerprint mismatch")
    if lock["source"]["ref_kind"] == "private_snapshot_commit":
        bare, ref = root / "source.git", lock["source"]["ref"]
        if bare.is_symlink() or not bare.is_dir() or not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", ref):
            raise ExtractError(f"missing private source Git tree or full commit: {bare}")
        tree = SourceTree(bare, ref)
        if tree.git("rev-parse", "--is-bare-repository").strip() != b"true":
            raise ExtractError(f"private source is not a bare Git repository: {bare}")
        if {name: sha256(tree.read(name)) for name in tree.files(".")} != lock["source"]["files"]:
            raise ExtractError("private source Git tree differs from source manifest")


def freeze_executor_patch(state_root: Path, original: dict, tree: Path) -> dict:
    """Freeze explicit Python changes while retaining every original semantic byte."""
    verify_snapshot(original)
    tree = tree.resolve()
    names = set(original["rules"]["files"]) | set(rule_files(tree, require_specs=False))
    bodies = {}
    for name in sorted(names):
        path = regular_file(tree, name)
        data = path.read_bytes()
        executable = name.startswith("schema_extract/") and name.endswith(".py")
        if not executable and sha256(data) != original["rules"]["files"].get(name):
            raise ExtractError("executor patch cannot change semantic rules: " + name)
        bodies[name] = data
    if names != set(original["rules"]["files"]) | set(rule_files(tree, require_specs=False)):
        raise ExtractError("executor file inventory changed during snapshot")
    for name, data in bodies.items():
        path = regular_file(tree, name)
        if path.read_bytes() != data:
            raise ExtractError("executor changed during snapshot: " + name)
    files = {name: sha256(data) for name, data in bodies.items()}
    identity = {"format": "schema_extract.executor.v1", "original_input_fingerprint": original["fingerprint"],
                "rules": {"id": digest(files), "files": files}}
    fingerprint = digest(identity)
    parent = state_root.resolve() / "executors"
    parent.mkdir(parents=True, exist_ok=True)
    destination = parent / fingerprint
    lock = {**identity, "fingerprint": fingerprint, "snapshot": str(destination)}
    if destination.exists():
        return _reuse_snapshot(lock, lock_name="executor.lock.json")
    temporary = parent / (".building-" + uuid4().hex)
    try:
        for name, data in bodies.items():
            path = temporary / "rules" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        write_json(temporary / "executor.lock.json", lock)
        seal(temporary)
        sync_tree(temporary)
        try:
            os.rename(temporary, destination)
        except OSError as error:
            if error.errno not in {errno.EEXIST, errno.ENOTEMPTY, errno.EACCES, errno.EPERM} or not destination.is_dir():
                raise
            return _reuse_snapshot(lock, lock_name="executor.lock.json")
        fsync_directory(parent)
        fsync_directory(parent.parent)
    finally:
        if temporary.exists():
            for path in temporary.rglob("*"):
                path.chmod(0o755 if path.is_dir() else 0o644)
            temporary.chmod(0o755)
            shutil.rmtree(temporary)
    return lock


def verify_executor(lock: dict) -> None:
    """Direct API callers also must execute exactly the frozen Python sources."""
    current = rules_root()
    expected = {name: value for name, value in lock["rules"]["files"].items()
                if name.startswith("schema_extract/") and name.endswith(".py")}
    actual = {path.relative_to(current).as_posix(): sha256(path.read_bytes())
              for path in executor_files(current)}
    if actual != expected:
        command, directory, _ = frozen_invocation(lock, [])
        raise ExtractError("executor differs from inputs.lock; run " + shlex.join(command) + " from " + str(directory))


def verify_run_inputs(state: dict, lock: dict) -> None:
    """Bind the lock being adopted to this run before reading its fixed trees."""
    for field, lock_field in (("input_fingerprint", "fingerprint"), ("config", "config"), ("snapshot", "snapshot")):
        if state[field] != lock[lock_field]:
            raise ExtractError(f"run {field} differs from its fixed input lock")
    verify_snapshot(lock)


def frozen_invocation(lock: dict, arguments: list[str]) -> tuple[list[str], Path, dict[str, str]]:
    """Verify before entering a frozen executor; projections need no invocation."""
    verify_snapshot(lock)
    directory = rules_root(lock)
    name = "schema_extract/extract_yaml.py"
    if name not in lock["rules"]["files"]:
        raise ExtractError("snapshot is missing its extraction entrypoint")
    # Historical executors also reopen the private bare source from this process.
    environment = {**source_git_environment(), "PYTHONPATH": str(directory), "PYTHONDONTWRITEBYTECODE": "1"}
    return [sys.executable, "-B", str(directory / name), *arguments], directory, environment


def frozen_reader(lock: dict) -> Path:
    """Locate the reader in a run whose input snapshot has already been verified."""
    name = "schema_extract/tools/reading.py"
    if name not in lock["rules"]["files"]:
        raise ExtractError("snapshot does not contain its frozen reader: " + name)
    return rules_root(lock) / name
