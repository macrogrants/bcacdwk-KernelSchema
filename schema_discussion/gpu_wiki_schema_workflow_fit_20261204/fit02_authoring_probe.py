"""One offline comparison. No writer, model, Agate client or GPU is called."""
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as NS
import csv
import hashlib
import json
import shutil
import statistics
import sys

K = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(K))
from schema_design.tools import runner as design
from schema_extract.tools.inputs import SourceTree
from schema_extract.tools.reading import read_evidence
from schema_implement import implement_kernel as imp
from schema_implement.tools import coder
from schema_optimize.tools import runner as optimize
from schema_template.tools.rules import values
from schema_workflow import workflow

W = K / "gpu_wiki"
V = K / "schema_workflow/examples/vector_add"
F = K / "schema_template/examples/fa4_prefill"
copy_page = next((W / "programming/cute-dsl").glob("E70003-*.md"))
prefill = next((W / "programming/cute-dsl").glob("E70008-*.md"))
card = next((W / "hardware/nvidia").glob("E10001-*.md"))
profile = next(W.glob("profile/**/E40002*.md"))
table = next(profile.parent.glob("E40002*.tsv"))
step = W / "examples/profiling/ncu_action.py"
pin = "dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2"
tree = SourceTree(K, pin)
sha = lambda b: hashlib.sha256(b).hexdigest()


def source(file):
    relative = file.relative_to(K).as_posix()
    return f"KernelSchema@{pin}:{relative}", tree.read(relative)


def dump(file, value):
    file.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def given_writers(run, prompt, *_):
    run.captured_prompt = prompt
    return {"missing": ["offline stop"], "notes": "no author called"}


def package(out, task, refs):
    out.mkdir()
    run = design.Run(NS(task=task, reference=refs, out=out, max_calls=1), "design")
    run.call = lambda *args: given_writers(run, *args)
    design.execute(run)
    rows = list(run.inputs.records.values())
    fixed = [out / rel for rel in run.inputs.bindings.get("explicit_reference_files", [])]
    assert all(str(f) in run.captured_prompt for f in fixed)
    return run, fixed, [r for r in rows if Path(r["source"]).is_relative_to(W)]


def implementation(out, task, schema, refs):
    out.mkdir()
    state = {"manifest": {}, "config": {"gpu":"L20D"}, "feedback_ids": [], "feedback_paths": []}
    args = NS(task=task, schema=schema, eval_task=V / "eval", gpu="L20D",
              kernel=None, feedback=[], reference=refs)
    imp.initialize(out, args, state)
    assert all(str(out / rel) in imp.prompt(out, state, out / "attempts/01") for rel in state["reference_paths"])
    return state


def exact_quote(file, anchor, start, end):
    locator, blob = source(file)
    data = blob.splitlines(keepends=True)
    assert f'<a id="{anchor}"></a>'.encode() in blob
    block = b"".join(data[start - 1:end])
    return {"original": locator, "file_sha256": sha(blob), "anchor": anchor,
            "lines": [start, end], "excerpt_sha256": sha(block), "excerpt_utf8": block.decode()}


with TemporaryDirectory(prefix="fit02a-probe-") as name:
    root = Path(name)
    task = root / "task.md"
    task.write_text("FA4 L20D SM103 CuTe DSL 4.6.1 prefill, B=3 Q=[32,32,32] KV=[512,384,256]. Time full forward and check both outputs.\n")
    section = root / "fa4-evidence.json"
    manual = root / "manual.txt"
    pointer = root / "pointer.txt"
    manual.write_text("E70003 async-copy: global-to-shared uses expected transaction bytes at the correct phase; shared-to-global has separate bulk completion. FA4 root MAIN uses Page64 pair TMA; DSL 4.6.1 compile and runtime still need evidence.\n" + source(copy_page)[0] + "\n")
    pointer.write_text(source(profile)[0] + "\n")
    tloc, tbody = source(table)
    lines = tbody.splitlines(keepends=True)
    selected = [r for r in lines if r.startswith(b"fmha_fp8\t0\t")]
    assert len(selected) == 1
    sample = next(csv.DictReader([lines[0].decode(), selected[0].decode()], delimiter="\t"))
    sums = [sum(map(int, sample[f"capture_{i}_launch_ns"].split(","))) for i in range(5)]
    inputs = json.loads(sample["input_kwargs"])
    assert sums == list(map(int, sample["capture_sums_ns"].split(",")))
    assert statistics.median(sums) / 1000 == float(sample["median_us"]) == 20.832
    assert inputs["return_lse"] and (inputs["head_dim"], inputs["page_size"], inputs["heads"]) == (64,16,12)
    example = {"for": "FA4 root, B=3. Programming excerpt checks an existing requirement. Capture example teaches the window only; different operator, shape and outputs.",
               "material": [exact_quote(prefill,"fa4-prefill",19,23),
                            exact_quote(copy_page,"async-copy",19,23),
                            exact_quote(profile,"launch",3,9)],
               "explicit_support": {"original":tloc,"file_sha256":sha(tbody),"composite_key":["fmha_fp8","0"],
                                    "raw_header":lines[0].decode(),"raw_record":selected[0].decode()},
               "links_in_original_excerpt": {
                   table.name: "raw_header and raw_record above, selected by composite_key",
                   "../../../../examples/profiling/ncu_action.py": {"original":source(step)[0], "role":"optional reproduction code; not included"}}}
    dump(section, example)
    for f in (copy_page, prefill, card, profile, table):
        print("sources", f.name, design.git_provenance(f, f.read_bytes())["status"], sha(source(f)[1])[:12])
    byname = {}
    for label, refs in [("none", []), ("raw-card", [card]), ("raw-fragment", [Path(str(profile)+"#launch")]),
                        ("bare", [pointer]), ("ordinary", [V/"environment.json"]),
                        ("hand", [manual]), ("slice", [section])]:
        run, fixed, wfiles = package(root / ("design-" + label), task, refs)
        byname[label] = run
        assert label != "slice" or (len(fixed)==1 and fixed[0].read_bytes()==section.read_bytes() and "capture_4_launch_ns" in run.captured_prompt)
        assert label != "none" or (not fixed and not wfiles)
        if label in {"bare","ordinary","hand","slice"}:
            assert len(fixed)==1 and not wfiles
        print("design", label, "records", len(run.inputs.records), "neighbors", len(run.inputs.bindings["discovered_references"]), "explicit",len(fixed), "bytes", sum(f.stat().st_size for f in fixed), "wiki", len(wfiles), "notes", [n.split("Input is missing:")[0][-90:] for n in run.notes if "omitted" in n])
    cli_fragment = Path(str(profile)+"#launch")
    try: workflow.schema_reference_directory(cli_fragment)
    except workflow.Problem as exc: print("Workflow fragment",exc)
    else: raise AssertionError("a fragment must not act as an input file")
    for given in (card, profile):
        try: coder.snapshot_reference(given, root / ("bad-"+given.stem))
        except coder.Problem as exc: print("Implement raw",given.name,exc.kind,str(exc).split(": ")[-1])
        else: raise AssertionError("expected a missing outgoing local link")
    wiki_key = "root.CONTRACT.Hardware_specification.Wiki.Profile"
    locator = source(profile)[0]
    for name, value in (("plain",locator),("fragment",locator+"#launch"),("pending","<wiki-profile@pending:NVIDIA/>")):
        errors = []
        values.wiki(value,wiki_key,errors)
        plan = {"CONTRACT":{"Hardware_specification":{"Wiki":{"Profile":value}}}}
        errors.extend(values.local_repository_errors({"root":F / "root.yaml"},{"root":NS(value=plan)}))
        assert bool(errors) == (name=="fragment")
        print("schema-locator",name,[str(e) for e in errors])
    _, views, _, hardware = coder.schema_view(F,root/"fa4-fixed")
    assert sorted(views) == ["packed_persistent","root","split_kv"]
    assert hardware["Wiki"]["Profile"] == "<wiki-profile@pending:NVIDIA/>"
    print("FA4 raw identity",views["root"]["effective_identity"])
    try: implementation(root/"fa4-guard", task, F, [section])
    except imp.Problem as exc: assert "Python Model/Triton" in str(exc); print("FA4 probe with syntactically valid eval fixture only", exc)
    else: raise AssertionError("unexpected FA4 admission")
    # Same underlying checkout/revision, temporary supported schema, only one original field changed.
    # The fixture is about available material. It does not propose a new performance source for vector add.
    bound_schema = root/"vector-bound-control-schema"
    shutil.copytree(V/"schema",bound_schema)
    raw_root = bound_schema/"root.yaml"
    old = raw_root.read_text()
    assert old.count("<wiki-profile@pending:L20D/>") == 1
    raw_root.write_text(old.replace("<wiki-profile@pending:L20D/>", locator))
    bound_out = root/"bound-no-refs"
    fixed_state = implementation(bound_out, V/"task.md", bound_schema, [])
    assert fixed_state["reference_paths"]==[] and locator in (bound_out/"inputs/effective.json").read_text()
    assert not list(bound_out.rglob(profile.name)) and not list(bound_out.rglob(table.name))
    print("bound fixture", "locator in effective", "zero fixed reports", fixed_state["effective_identity"]["root"])
    lang = V/"triton_3_7_1_language.json"
    lang_pin = "bb1c9c38c48b160d0271e258f2146adaade444ea"
    lang_rel = lang.relative_to(K).as_posix()
    assert lang.read_bytes() == SourceTree(K,lang_pin).read(lang_rel)
    lang_locator = f"KernelSchema@{lang_pin}:{lang_rel}"
    assert old.count("<wiki-programming@pending:Triton/3.7.1/>") == 1
    raw_root.write_text(old.replace("<wiki-programming@pending:Triton/3.7.1/>",lang_locator))
    lang_out = root/"bound-with-same-reference"
    lang_state = implementation(lang_out, V/"task.md", bound_schema, [lang])
    language_material = lang_out / lang_state["reference_paths"][0] / lang.name
    assert language_material.read_bytes() == lang.read_bytes()
    efftext = (lang_out/"inputs/effective.json").read_text()
    assert lang_locator in efftext and "<wiki-profile@pending:L20D/>" in efftext
    print("already bound real Triton locator and its --reference bytes", sha(language_material.read_bytes()), "Profile pending")
    cases = json.loads((K/"kernel_wiki/aka-four-problems-20261019/fa4_prefill/shapes.json").read_bytes())
    exact = [i for i,c in cases.items() if c["input_kwargs"]["query_start_loc_values"] == [0,32,64,96] and c["input_kwargs"]["seq_lens_values"] == [512,384,256]]
    assert not exact
    print("exact workload matches in shipped shapes", len(exact), "of", len(cases))
    # A verified bounded quote is a provenance primitive, not a ready-made --reference.
    receipt = read_evidence(K,profile.relative_to(K).as_posix(),3,26,expected_sha256=sha(source(profile)[1]))
    assert len(receipt["quote"]) == 320
    raw_receipt = root/"receipt.json"
    dump(raw_receipt,receipt)
    try: coder.snapshot_reference(raw_receipt,root/"bad-receipt")
    except coder.Problem as exc: print("raw Extract receipt in Implement",exc.kind)
    else: raise AssertionError("original relative path was falsely considered fixed")
    # Supported transport control, with one material for each independent permission/type.
    handoff = root/"vector-control"
    refs = [V/"environment.json", pointer, manual, section]
    state = implementation(handoff, V/"task.md", V/"schema", refs)
    attempt = handoff/"attempts/01"
    attempt.mkdir(parents=True)
    fb = imp.feedback(handoff,state,attempt,"offline_fixture","Testing material transport only")
    opt = root/"opt"
    opt.mkdir()
    run = optimize.Run(NS(out=opt,feedback=[attempt/"feedback.json"]),"optimize")
    optimize.read_feedback(run)
    for reference, material in zip(refs,fb["materials"]):
        bound = next((handoff/p) /reference.name for p in state["reference_paths"] if ((handoff/p) /reference.name).exists())
        match = next(r for r in run.inputs.records.values() if Path(r["source"]).resolve() == bound.resolve())
        assert bound.read_bytes()==(opt/match["snapshot"]).read_bytes()==reference.read_bytes()
        assert material["files"][reference.name] == sha(bound.read_bytes())
        if reference == section:
            received = json.loads((opt/match["snapshot"]).read_bytes())
            for item in received["material"]:
                assert sha(item["excerpt_utf8"].encode()) == item["excerpt_sha256"]
            assert received["explicit_support"]["raw_record"].encode() == selected[0]
        print("roundtrip", reference.name, len(bound.read_bytes()), sha(bound.read_bytes())[:16], match["snapshot"])
    assert not fb["job"] and not fb["cases"]
    print("E40002 selected raw lines", 1, lines.index(selected[0])+1, sha(selected[0]), sums, statistics.median(sums))
    # A _clickable_ Task link follows a real file ignoring the fragment, subject to closure expectations.
    detached = root/"detached"; detached.mkdir()
    rp = detached/profile.name; rp.write_bytes(source(profile)[1])
    (detached/table.name).write_bytes(tbody)
    linked = detached/"task.md"; linked.write_text(f"Read [measurement]({rp.name}#launch).\n")
    o = root/"detached-closure"; o.mkdir()
    inputs_builder = design.Inputs(o)
    try: inputs_builder.closure(linked)
    except design.Failure as exc:
        assert "ncu_action.py" in str(exc)
        assert str(detached/table.name) in inputs_builder.records
        assert (o /inputs_builder.records[str(rp)]["snapshot"]).read_bytes()==source(profile)[1]
        print("clickable Task anchor", len(source(profile)[1]), "bytes of whole page", "captured TSV then failed on missing cross-tree helper")
    else: raise AssertionError("expected an unstaged page dependency")
    print("source-less pointer: received only original locator text, no page or TSV file", not any(Path(r).name==table.name for r in run.inputs.records))
