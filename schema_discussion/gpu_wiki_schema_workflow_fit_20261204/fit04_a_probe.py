"""Exercise the shipped excerpt CLI and author inputs. All actor outputs stay in a new temporary directory."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
from types import SimpleNamespace

K = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(K))
from schema_design.tools import runner as design
from schema_implement import implement_kernel as implement
from schema_optimize.tools import runner as optimize

PIN = "dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2"
PROFILE = "gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-"
PAGE, TABLE = PROFILE + "medians.md", PROFILE + "times.tsv"
COPY = "gpu_wiki/programming/cute-dsl/E70003-async-copy-and-pipeline-completion.md"
VECTOR = K / "schema_workflow/examples/vector_add"


def from_cli(directory, filename, ranges):
    out = directory / filename
    command = [sys.executable, "-B", str(K / "schema_workflow/tools/wiki_excerpt.py"), "--ref", PIN]
    for name, first, last in ranges:
        command.extend(["--lines", name, str(first), str(last)])
    subprocess.run([*command, "--out", str(out)], cwd=directory, check=True)
    remaining = list(ranges)
    for file in json.loads(out.read_bytes())["files"]:
        locator = file["original"]
        assert locator.startswith(f"{PIN}:")
        name = locator.split(":", 1)[1]
        blob = subprocess.check_output(["git", "-C", str(K), "show", f"{PIN}:{name}"])
        assert file["sha256"] == sha256(blob).hexdigest()
        for part in file["excerpts"]:
            first, last = part["lines"]
            remaining.remove((name, first, last))
            raw = b"".join(blob.splitlines(keepends=True)[first - 1:last])
            assert raw == part["text"].encode()
            assert sha256(raw).hexdigest() == part["sha256"]
    assert not remaining and str(directory) not in out.read_text()
    print(filename, out.stat().st_size, sha256(out.read_bytes()).hexdigest())
    return out


def receipts(directory, refs):
    directory.mkdir()
    d, i, o = (directory / stage for stage in ("design", "implement", "optimize"))
    for stage in (d, i, o):
        stage.mkdir()
    run = design.Run(SimpleNamespace(task=VECTOR / "task.md", out=d, reference=refs, max_calls=1), "design")

    def stop_at_writer(prompt, _schema, phase):
        assert phase == "write"
        assert "bindings.explicit_reference_files" in prompt
        for ref in refs:
            assert ref.read_text() in prompt
        (d / "writer-request.txt").write_text(prompt)
        return {"missing": ["offline stop before candidate generation"], "notes": "CPU transport check"}

    run.call = stop_at_writer
    design.execute(run)
    manifest = json.loads((d / "input/manifest.json").read_bytes())
    design_files = [d / p for p in manifest["bindings"].get("explicit_reference_files", [])]

    state = {"manifest": {}, "config": {"gpu": "L20D"}, "feedback_ids": [], "feedback_paths": []}
    args = SimpleNamespace(task=VECTOR / "task.md", schema=VECTOR / "schema", eval_task=VECTOR / "eval",
                           gpu="L20D", reference=refs, kernel=None, feedback=[])
    implement.initialize(i, args, state)
    request = implement.prompt(i, state, i / "attempts/01")
    marker = next(line for line in request.splitlines() if line.startswith("Fixed supplementary references ("))
    fixed_dirs = [Path(path) for path in json.loads(marker.split(": ", 1)[1])]
    assert fixed_dirs == [i / p for p in state["reference_paths"]]
    (i / "coder-request.txt").write_text(request)
    implement_files = [f for root in fixed_dirs for f in root.rglob("*") if f.is_file()]

    inputs = optimize.Inputs(o)
    for ref in refs:
        inputs.closure(ref)
    inputs.save()
    optimize_files = [o / record["snapshot"] for record in inputs.records.values()]
    expected = {ref.name: ref.read_bytes() for ref in refs}
    for actual in (design_files, implement_files, optimize_files):
        assert len(actual) == len(expected)
        assert {p.name: p.read_bytes() for p in actual} == expected
    print(directory.name, "Design / Implement / Optimize", len(design_files), len(implement_files), len(optimize_files))


def main():
    directory = Path(tempfile.mkdtemp(prefix="ks-fit04-a-"))
    print("CPU artifacts", directory, flush=True)
    profile = from_cli(directory, "e40002.json", [(PAGE, 1, 7), (PAGE, 17, 17), (PAGE, 26, 26),
                                                   (TABLE, 1, 1), (TABLE, 22, 22)])
    copy = from_cli(directory, "e70003.json", [(COPY, 1, 5), (COPY, 19, 23)])
    table = json.loads(profile.read_bytes())["files"][1]
    row, = csv.DictReader([part["text"] for part in table["excerpts"]], delimiter="\t")
    assert (row["operator"], row["case"]) == ("fmha_fp8", "0")
    windows = [sum(map(int, row[f"capture_{n}_launch_ns"].split(","))) for n in range(5)]
    assert windows == list(map(int, row["capture_sums_ns"].split(",")))
    assert statistics.median(windows) / 1000 == float(row["median_us"])
    print("public example", windows, "ns, median", row["median_us"], "µs")
    for label, refs in [("none", []), ("environment", [VECTOR / "environment.json"]),
                        ("profile", [profile]), ("programming", [copy])]:
        receipts(directory / label, refs)


if __name__ == "__main__":
    main()
