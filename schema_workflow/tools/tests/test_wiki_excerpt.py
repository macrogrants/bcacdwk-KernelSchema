import hashlib
import json
import os
import shutil
import subprocess
import sys

import pytest

from schema_workflow.tools import wiki_excerpt


@pytest.mark.parametrize("origin", [None, "https://private-fixture@github.com/other/KernelSchema.git",
                                    "https://github.com/bcacdwk/KernelSchema.git"],
                         ids=["no-origin", "same-name-fork", "official-origin"])
def test_commit_and_dirty_worktree_keep_distinct_bytes(tmp_path, origin):
    checkout = tmp_path / "KernelSchema"
    cli = checkout / "schema_workflow/tools/wiki_excerpt.py"
    cli.parent.mkdir(parents=True)
    shutil.copyfile(wiki_excerpt.__file__, cli)

    def run(args):
        return subprocess.run([sys.executable, "-B", str(cli), *args], cwd=tmp_path.parent,
                              env={**os.environ, "PYTHONPATH": str(wiki_excerpt.CHECKOUT)}, capture_output=True)

    name = "行 [x].tsv"
    src = checkout / name
    blocks = ["列\t单位\r\nⅠ\u2028Ⅱ\tµs\n".encode(), "末行".encode()]
    original = b"".join(blocks)
    src.write_bytes(original)
    (checkout / "link").symlink_to(src)
    previous_json = checkout / "previous.json"
    previous_json.write_bytes(b"{}")

    def git(*args):
        return subprocess.check_output(["git", "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid",
                                        "-c", "core.autocrlf=false", "-c", "core.hooksPath=/dev/null",
                                        "-C", str(checkout), *args], text=True).strip()

    git("init", "-q")
    if origin is not None:
        git("remote", "add", "origin", origin)
    git("add", "--", name, "link", previous_json.name)
    git("commit", "-qm", "first version")
    commit = git("rev-parse", "HEAD")
    src.write_bytes(b"new revision\n")
    git("add", "--", name)
    git("commit", "-qm", "second version")
    src.write_bytes(b"dirty\rwindow\r")
    (checkout / "new.md").write_bytes(b"[open](missing.md)\n")
    out = tmp_path / "material.json"
    run(["--ref", "HEAD", "--lines", name, "1", "1", "--out", str(out)]).check_returncode()
    latest, = json.loads(out.read_bytes())["files"]
    assert latest["original"] == f"{git('rev-parse', 'HEAD')}:{name}"
    assert "github.com" not in out.read_text() and "private-fixture" not in out.read_text()
    assert latest["excerpts"][0]["text"] == "new revision\n"
    run(["--ref", commit[:12], "--lines", name, "1", "2", "--lines", name, "3", "3", "--out", str(out)]).check_returncode()
    file, = json.loads(out.read_bytes())["files"]
    assert file["original"] == f"{commit}:{name}"
    assert file["sha256"] == hashlib.sha256(original).hexdigest()
    for excerpt, bounds, raw in zip(file["excerpts"], [[1, 2], [3, 3]], blocks, strict=True):
        assert excerpt == {"lines": bounds, "sha256": hashlib.sha256(raw).hexdigest(), "text": raw.decode()}

    run(["--worktree", "--lines", name, "2", "2", "--lines", "new.md", "1", "1", "--out", str(out)]).check_returncode()
    dirty, new = json.loads(out.read_bytes())["files"]
    assert dirty["original"] == f"worktree:{name}"
    assert dirty["sha256"] == hashlib.sha256(src.read_bytes()).hexdigest()
    assert dirty["excerpts"][0]["text"] == "window\r"
    assert new["original"] == "worktree:new.md"
    assert new["excerpts"][0]["text"] == "[open](missing.md)\n"
    assert commit not in out.read_text()
    for filename in ("new.md", "link", "."):
        invalid = run(["--ref", "HEAD", "--lines", filename, "1", "1", "--out", str(out)])
        assert invalid.returncode == 2
        assert b"no regular file" in invalid.stderr
    previous_json.unlink()
    previous_json.symlink_to("missing-target")
    invalid = run(["--ref", "HEAD", "--lines", previous_json.name, "1", "1", "--out", str(previous_json)])
    assert invalid.returncode == 2
    assert b"overwrite source" in invalid.stderr
    assert previous_json.is_symlink()


@pytest.mark.parametrize(("mode", "filename", "first", "last", "message"), [
    (["--worktree"], "pages", "1", "1", "regular file"),
    (["--worktree"], "absent", "1", "1", "regular file"),
    (["--worktree"], "bad", "1", "1", "not UTF-8"),
    (["--worktree"], "../outside", "1", "1", "invalid relative path"),
    (["--worktree"], "page.md", "1", "three", "integer line numbers"),
    (["--worktree"], "page.md", "0", "1", "requested 0 through 1"),
    (["--worktree"], "page.md", "2", "1", "requested 2 through 1"),
    (["--worktree"], "page.md", "1", "3", "has 2 lines"),
    (["--ref", "missing-revision"], "page.md", "1", "2", "missing-revision"),
])
def test_invalid_selection_preserves_output(tmp_path, monkeypatch, capsys, mode, filename, first, last, message):
    monkeypatch.setattr(wiki_excerpt, "CHECKOUT", tmp_path)
    (tmp_path / "pages").mkdir()
    (tmp_path / "bad").write_bytes(b"valid first line\n\xff")
    (tmp_path / "page.md").write_bytes(b"one\ntwo")
    out = tmp_path / "keep.json"
    out.write_bytes(b"{}")
    with pytest.raises(SystemExit) as stop:
        wiki_excerpt.main([*mode, "--lines", "page.md", "1", "1", "--lines", filename, first, last, "--out", str(out)])
    assert stop.value.code == 2
    assert message in capsys.readouterr().err
    assert out.read_bytes() == b"{}"


def test_output_cannot_replace_an_input(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(wiki_excerpt, "CHECKOUT", tmp_path)
    src = tmp_path / "source.json"
    src.write_bytes(b"{}")
    link = tmp_path / "linked.json"
    os.link(src, link)
    for out in (src, link):
        with pytest.raises(SystemExit):
            wiki_excerpt.main(["--worktree", "--lines", src.name, "1", "1", "--out", str(out)])
        assert "overwrite source file" in capsys.readouterr().err
        assert out.read_bytes() == b"{}"


def test_two_ranges_share_one_worktree_read(tmp_path, monkeypatch):
    monkeypatch.setattr(wiki_excerpt, "CHECKOUT", tmp_path)
    source = tmp_path / "table.tsv"
    source.write_bytes(b"header\nold row\n")
    read = wiki_excerpt.SourceTree.read

    def read_then_edit(tree, name):
        data = read(tree, name)
        source.write_bytes(b"new header\nnew row\n")
        return data

    monkeypatch.setattr(wiki_excerpt.SourceTree, "read", read_then_edit)
    out = tmp_path / "table.json"
    wiki_excerpt.main(["--worktree", "--lines", source.name, "1", "1", "--lines", source.name, "2", "2", "--out", str(out)])
    file, = json.loads(out.read_bytes())["files"]
    assert file["sha256"] == hashlib.sha256(b"header\nold row\n").hexdigest()
    assert [part["text"] for part in file["excerpts"]] == ["header\n", "old row\n"]
