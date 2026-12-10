"""Capture both production author requests for three supplementary-reference controls, on CPU."""
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

from fit02_consumer_probe import EXAMPLE, LANG, fixed_feedback, imp, initialize, opt
from fit04_a_probe import from_cli, PAGE, TABLE


def controls(area, refs):
    area.mkdir()
    i, o = area / "implement", area / "optimize"
    state = initialize(i, refs)
    request = imp.prompt(i, state, i / "attempts/01")
    (i / "request.txt").write_text(request)
    assert "references cannot replace CONTRACT" in request
    assert "When comparing a measured value" in request
    assert len(state["reference_paths"]) == len(refs)
    for ref, root in zip(refs, state["reference_paths"], strict=True):
        assert str(i / root) in request and (i / root / ref.name).read_bytes() == ref.read_bytes()
    attempt = fixed_feedback(i, state)
    raw = json.loads((attempt / "feedback.json").read_bytes())
    assert not raw["cases"] and raw["job"] is None
    assert len(raw["materials"]) == len(refs)

    class WindowCaptured(BaseException):
        pass

    def capture(run, prompt, _schema, phase):
        assert phase == "optimize" and run.result["calls_used"] == 0
        assert "When comparing a measured value" in prompt
        assert "比较实测数值时，再核对该观察" in prompt
        assert "current kernel, case, job and latency" in prompt
        (o / "request.txt").write_text(prompt)
        raise WindowCaptured

    args = ["--task", str(EXAMPLE / "task.md"), "--schema", str(EXAMPLE / "schema"),
            "--kernel", str(attempt / "kernel"), "--feedback", str(i / "result.json"), "--out", str(o)]
    try:
        with patch.object(opt.Run, "call", capture):
            opt.main(args)
    except WindowCaptured:
        pass
    manifest = json.loads((o / "input/manifest.json").read_bytes())
    roots = manifest["bindings"].get("references", [])
    assert len(roots) == len(refs)
    for ref, root in zip(refs, roots, strict=True):
        assert (o / root["snapshot"] / ref.name).read_bytes() == ref.read_bytes()
        assert ref.read_text() in (o / "request.txt").read_text()
    schema = (EXAMPLE / "schema/root.yaml").read_bytes()
    assert b"<wiki-profile@pending:L20D/>" in schema
    assert (i / "inputs/schema/root.yaml").read_bytes() == schema
    assert (o / manifest["bindings"]["schema"]["snapshot"] / "root.yaml").read_bytes() == schema
    print(area.name, "Implement/Optimize roots", len(state["reference_paths"]), len(roots))


if __name__ == "__main__":
    area = Path(tempfile.mkdtemp(prefix="ks-fit05-claim-"))
    print("CPU windows", area, flush=True)
    profile = from_cli(area, "profile.json", [(PAGE, 1, 7), (PAGE, 17, 17), (TABLE, 1, 1), (TABLE, 22, 22)])
    for label, refs in [("no-reference", []), ("only-language", [LANG]), ("only-profile", [profile])]:
        controls(area / label, refs)
