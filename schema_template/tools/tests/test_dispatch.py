"""Index fields, direct parent edges and baseline objects in the available designs."""
from copy import deepcopy

from .. import schema, yaml_source
from ..diagnostics import encode_value
from ..rules import dispatch
from .support import TaskCase, add_child

GUIDE = {"method": "Copy the scalar", "workload": "All scalar inputs"}
INDEX = {"designs": {"root": GUIDE}}
CHANGE = {"type": "local", "baselines": {"root": "CONTRACT.Algorithm_requirement::x"}, "details": "Change the input encoding"}


class DispatchTests(TaskCase):
    def doc(self, value):
        return yaml_source.loads(encode_value(value), "dispatch", path=self.directory / "dispatch.yaml")

    def test_closed_keys_types_and_nonempty_collections(self):
        valid = {**INDEX, "changes": {"encoding": CHANGE}, "coverage": [{"details": ["No extra inputs"]}]}
        self.assertFalse(dispatch.validate(self.doc(valid), {"root"}))
        bad = [
            ([], key, {}) for key in ("plans", "variants", "Designs", "selected_for", "select_for")
        ] + [
            (["designs", "root"], "summary", "Old name"),
            (["designs", "root"], "method", ["Only a single string"]),
            (["designs", "root"], "workload", "   "),
            (["designs", "root"], "workload", "使用中文描述"),
            (["designs", "root"], "method", "用 CTA 处理输入"),
            (["designs", "root"], "parents", {}),
            (["designs"], "root.yaml", GUIDE),
            (["changes"], "Not_lower", CHANGE),
            (["changes", "encoding"], "type", "Local"),
            (["changes", "encoding"], "details", []),
            (["changes", "encoding"], "workload", None),
            (["changes", "encoding"], "baselines", {}),
            (["coverage", 0], "details", [True]),
            ([], "coverage", {}),
            ([], "code_selects", [{"condition": "Choose two slots"}]),
            ([], "code_selects", []),
        ] + [(["changes", "encoding"], key, "Old spelling") for key in (
            "kind", "change_kind", "at", "affected_objects", "delta", "basis", "supported_by",
            "condition", "applies_when", "routes")]
        for parent, key, value in bad:
            with self.subTest(parent=parent, key=key, value=value):
                index = deepcopy(valid)
                field = index
                for part in parent:
                    field = field[part]
                field[key] = value
                self.assertTrue(dispatch.validate(self.doc(index), {"root"}))

    def test_each_field_uses_decoded_character_and_logical_line_limits(self):
        cases = [
            (lambda s: {"designs": {"root": {**GUIDE, "method": s}}}, 150, 1, "method"),
            (lambda s: {"designs": {"root": {**GUIDE, "workload": s}}}, 150, 1, "workload"),
            (lambda s: {**INDEX, "changes": {"a": {**CHANGE, "details": [s]}}}, 300, 2, "details"),
            (lambda s: {**INDEX, "changes": {"a": {**CHANGE, "workload": s}}}, 300, 2, "workload"),
            (lambda s: {**INDEX, "coverage": [{"details": s}]}, 300, 2, "details"),
            (lambda s: {**INDEX, "code_selects": [{"details": s}]}, 300, 2, "details"),
            (lambda s: {"designs": {"root": GUIDE, "child": {**GUIDE, "parents": {"root": s}}}}, 300, 2, "parents"),
            (lambda s: {**INDEX, "changes": {"a": {**CHANGE, "baselines": {"root": s}}}}, 300, 1, "baselines"),
        ]
        for make, size, lines, field in cases:
            for text, good in [(("a" * (size - 2) + "\nb") if lines == 2 else "x" * size, True),
                               ("x" * (size + 1), False), ("x\n" * lines + "y", False)]:
                with self.subTest(field=field, size=size, lines=lines, text=text):
                    index = make(text)
                    errors = dispatch.validate(self.doc(index), index["designs"])
                    self.assertEqual(not errors, good, errors)
                    if errors:
                        self.assertIn(field, errors[0].path)
        for n in (50, 51):
            key = "_" * n
            for index in ({"designs": {"root": GUIDE, key: GUIDE}},
                          {**INDEX, "changes": {key: CHANGE}}):
                self.assertEqual(bool(dispatch.validate(self.doc(index), index["designs"])), n > 50)
        for obj in ("x\n", "x\r", "x\u2028"):
            value = {**INDEX, "changes": {"a": {**CHANGE, "baselines": {"root": obj}}}}
            self.assertIn("line breaks", str(dispatch.validate(self.doc(value), {"root"})[0]))

    def test_direct_parents_stay_independent_of_region_providers_and_order(self):
        designs = {"third": {**GUIDE, "parents": {"root": "Change the root copy", "second": ["Use its mapping"]}},
                   "root": GUIDE, "second": GUIDE}
        self.assertFalse(dispatch.validate(self.doc({"designs": designs}), designs))
        for value in ("https://example.org/design", "project@v1:code.py"):
            index = deepcopy(designs)
            index["third"]["parents"]["root"] = value
            errors = dispatch.validate(self.doc({"designs": index}), designs)
            self.assertIn("describe the design decision", str(errors))
        for parent, expected in (("third", "cycle"), ("absent", "unknown parent"), ("root", "cycle")):
            index = deepcopy(designs)
            index["third"]["parents"] = {parent: "Change its mapping"}
            if parent == "root":
                index["root"]["parents"] = {"third": "Derive the copy"}
            errors = dispatch.validate(self.doc({"designs": index}), designs)
            self.assertIn(expected, " ".join(str(e) for e in errors))

    def test_direct_objects_checked_in_each_available_effective_node(self):
        data = deepcopy(self.base)
        child = add_child(data, source="root")
        child["DESIGN"]["Math_reshape"] = deepcopy(data["root"]["DESIGN"]["Math_reshape"])
        child["DESIGN"]["Math_reshape"]["Rewrite"][0]["Name"] = "Second copy"
        self.write_task(data)
        effective = schema.resolve_directory(self.directory).effective_task
        baselines = {"root": ["DESIGN.Math_reshape::Copy", "CONTRACT.Algorithm_requirement::x.dtype"],
                     "branch": ["DESIGN.Math_reshape::Second copy", "DESIGN.Tile_pipeline::MAIN.MAIN",
                                "DESIGN.Work_schedule.Step.MAIN::Schedule", "CONTRACT.Algorithm_requirement.Input::x",
                                "DESIGN.Math_reshape.Rewrite::Second copy.Math"]}
        index = {"designs": {"branch": GUIDE, "root": GUIDE}, "changes": {"modify": {**CHANGE, "baselines": baselines}}}
        doc = self.doc(index)
        schema.validate_dispatch(doc, effective, effective)
        self.assertIn("design IDs", str(dispatch.validate(doc, {"root"})[0]))
        for obj, count in (("DESIGN.Math_reshape::Copy", 0), ("Copy the input", 0), ("MAIN", 3),
                           ("DESIGN.Tile_pipeline::MAIN.MISSING", 0), ("DESIGN.Work_schedule::Flow.Launch[0]", 0),
                           ("DESIGN.Tile_pipeline::MAIN.MAIN.", 0), ("CONTRACT.Algorithm_requirement::Input.x.", 0)):
            with self.subTest(obj=obj):
                baselines["branch"] = obj
                doc = self.doc(index)
                schema.validate_dispatch(doc, effective, {"root": effective["root"]})
                with self.assertRaisesRegex(schema.SchemaError, f"matches {count} declarations"):
                    schema.validate_dispatch(doc, effective, effective)
        baselines["other"] = "CONTRACT.Algorithm_requirement::x"
        self.assertIn("unknown baseline", str(dispatch.validate(self.doc(index), effective)[0]))

    def test_directory_and_memory_readers_validate_the_same_selection_and_objects(self):
        index = self.directory / "dispatch.yaml"
        rule = {"details": ["Read the input scalar", "Return the copied value"]}
        index.write_text(encode_value({**INDEX, "changes": {"encoding": CHANGE}, "code_selects": [rule]}))
        nodes, raw_nodes = schema.read_directory(self.directory)
        files, documents = schema.read_directory(self.directory, include_dispatch=True)
        self.assertEqual(set(nodes), set(raw_nodes))
        self.assertEqual(files, {**nodes, "dispatch": index})
        hashes = {}
        snapshot = schema.validate_documents(files, documents, source_hashes=hashes)
        self.assertEqual(hashes, {name: doc.source_sha256 for name, doc in documents.items()})
        self.assertNotIn("dispatch", snapshot.source_files)
        for entry in (index, nodes["root"]):
            self.assertEqual(schema.validate_file(entry)[1], snapshot.effective_task)
            self.assertEqual(schema.validate_resolved_file(entry)[1].source_files, nodes)
        self.assertEqual(schema.validate_directory(self.directory), snapshot.effective_task)
