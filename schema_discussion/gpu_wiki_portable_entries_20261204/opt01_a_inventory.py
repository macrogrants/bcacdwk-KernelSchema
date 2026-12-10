"""R01 planning inventory. Use --compare-worktree only while inspecting the original checkout."""
import argparse
import csv
import hashlib
import io
import json
import os
from collections import Counter
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REV = "8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af"
R18 = "schema_discussion/gpu_wiki_supervisor_20261203/r18_final_path_sha256.tsv"
SCOPE = [
    ".gitignore", "AGENTS.md", "DESIGN_SCHEMA.md", "EXTRACT_SCHEMA.md",
    "IMPLEMENT_SCHEMA.md", "OPTIMIZE_SCHEMA.md", "README.md", "pyproject.toml",
    "kernel_wiki", "report", "schema_design", "schema_docs", "schema_extract",
    "schema_implement", "schema_optimize", "schema_template", "schema_wiki", "schema_workflow",
]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fields(data):
    return [v.decode() for v in data.rstrip(b"\0").split(b"\0") if v]


def rg(patterns, literal=False):
    # Explicit roots also include report, checked-in tests, and large data areas.
    flags = ["-F"] if literal else ["-i"]
    cmd = ["rg", "-n", "--no-heading", "--color=never", "--hidden", "--no-ignore",
           "-g", "!**/__pycache__/**", "-g", "!**/*.pyc", *flags, "-f", "-", "--", *SCOPE]
    result = subprocess.run(cmd, input="\n".join(patterns) + "\n", cwd=ROOT,
                            text=True, capture_output=True)
    if result.returncode not in (0, 1):
        raise RuntimeError(result.stderr)
    return [line.split(":", 2)[:2] for line in result.stdout.splitlines()]


def inspect(compare):
    manifest = git("show", f"{REV}:{R18}")
    expected = {row["path"]: row["sha256"]
                for row in csv.DictReader(io.StringIO(manifest.decode()), delimiter="\t")}
    tree = fields(git("ls-tree", "-rz", REV, "--", "gpu_wiki"))
    directories = {"."}
    rows, got = [], {}
    total_ids, all_fences, host_words = Counter(), Counter(), Counter()
    matches = {"kernelschema": [], "kernel_wiki": [], "/tmp/": []}
    duplicate_scoped_ids = 0
    with subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as objects:
        for entry in tree:
            header, prefixed = entry.split("\t", 1)
            mode, kind, oid = header.split()
            assert (mode, kind) == ("100644", "blob")
            path = Path(prefixed).relative_to("gpu_wiki")
            directories.update(str(parent) for parent in path.parents)
            objects.stdin.write(oid.encode() + b"\n")
            objects.stdin.flush()
            answer = objects.stdout.readline().split()
            assert answer[:2] == [oid.encode(), b"blob"]
            raw = objects.stdout.read(int(answer[2]))
            assert objects.stdout.read(1) == b"\n"
            body = raw.decode()
            got[str(path)] = sha(raw)
            headings = re.findall(r"^(#{1,3})[ \t]+(.+)$", body, re.M)
            ids = re.findall(r'<a\s+(?:id|name)="([^"]+)"', body)
            duplicate_scoped_ids += len(ids) - len(set(ids))
            total_ids.update(ids)
            fence = None
            n_fences = 0
            for text in body.splitlines():
                match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", text)
                if match is None:
                    continue
                marker, tail = match.group(1), match.group(2).strip()
                if fence is None:
                    fence = marker, tail
                elif marker[0] == fence[0][0] and len(marker) >= len(fence[0]) and not tail:
                    n_fences += 1
                    all_fences[fence[1]] += 1
                    fence = None
            assert fence is None, path
            for word in matches:
                count = body.lower().count(word)
                if count:
                    matches[word].append(str(path))
                    host_words[word] += count
            rows.append((str(path), oid, sha(raw), len(raw), len(body.splitlines()), len(ids),
                         sum(h == "##" for h, _ in headings), sum(h == "###" for h, _ in headings),
                         n_fences, next((text for h, text in headings if h == "#"), "")))
        objects.stdin.close()
        assert objects.wait() == 0
    assert got == expected
    changed = fields(git("diff", "--no-renames", "--name-only", "-z", REV + "^", REV, "--"))
    facts = dict(
        revision=REV, parent=git("rev-parse", REV + "^").decode().strip(),
        subject=git("show", "-s", "--format=%s", REV).decode().strip(),
        gpu_tree=git("rev-parse", REV + ":gpu_wiki").decode().strip(), r18_sha256=sha(manifest),
        wiki_files=len(rows), unpacked_bytes=sum(row[3] for row in rows),
        changed_wiki_paths=sum(p.startswith("gpu_wiki/") for p in changed),
        changed_other_paths=sum(not p.startswith("gpu_wiki/") for p in changed),
        directories=len(directories), readme_directories=[str(Path(p).parent) for p in got if Path(p).name == "README.md"],
        anchors=sum(total_ids.values()), distinct_id_strings=len(total_ids),
        duplicate_ids_in_one_file=duplicate_scoped_ids, id_strings_used_across_files=sum(n > 1 for n in total_ids.values()),
        fenced_blocks_by_language=all_fences, host_word_counts=host_words, host_word_files=matches,
        scope=SCOPE, scope_tracked_paths=len(fields(git("ls-tree", "-rz", "--name-only", REV, "--", *SCOPE))),
    )
    if compare:
        disk = {str(p.relative_to(ROOT / "gpu_wiki")): sha(p.read_bytes())
                for p in (ROOT / "gpu_wiki").rglob("*") if p.is_file()}
        assert disk == got
        git("diff", "--quiet", REV, "--", *SCOPE)
        old_paths = [p for p in got if p != "README.md"]
        facts["worktree_hash_matches"] = len(disk)
        facts["scope_untracked_paths"] = fields(git("ls-files", "--others", "--exclude-standard",
                                                     "-z", "--", *SCOPE))
        facts["lexical_gpu_wiki_hits"] = rg([r"gpu[-_ ]wiki|gpuwiki|gpu\s*(维基|百科)"])
        facts["old_relative_path_hits"] = rg(old_paths, literal=True)
        facts["old_basename_hits"] = rg(sorted({Path(p).name for p in old_paths}), literal=True)
    with (HERE / "opt01_a_inventory.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(["path", "git_blob", "sha256", "bytes", "lines", "explicit_id",
                         "h2", "h3", "fenced_blocks", "h1"])
        writer.writerows(rows)
    target = "opt01_a_facts.json" if compare else "opt01_a_commit_facts.json"
    (HERE / target).write_text(json.dumps(facts, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compare-worktree", action="store_true")
    inspect(parser.parse_args().compare_worktree)
