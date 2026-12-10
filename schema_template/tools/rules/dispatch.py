"""Read the English task index against selected designs."""
from __future__ import annotations

from functools import partial
import re

from . import values
from .common import CheckContext, indexed_values
from .symbols import AREAS, dispatch_object_count
from ..diagnostics import Diagnostic

_BREAKS = re.compile(r"[\n\r\v\f\x1c-\x1e\x85\u2028\u2029]")
# English descriptions may include mathematical notation and external names.
_HAN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")


def _text(value, path, errors, *, size=300, lines=2, reference=False):
    values.known_text(value, path, errors)
    if not isinstance(value, str):
        return
    values.text_budget(value, path, errors, size, lines)
    if reference and _BREAKS.search(value):
        values.reject(errors, path, "object references cannot contain line breaks")
    if not reference and (values.is_repository(value.strip()) or re.match(r"\w+://", value.strip())):
        values.reject(errors, path, "describe the design decision in English")
    if (not reference and _HAN.search(value) and not re.search(r"[A-Za-z]*[a-z]{2}", value)
            and not re.search(r"[/`=]", value)):
        values.reject(errors, path, "write the index description in English")


def _object(value, path, errors):
    _text(value, path, errors, lines=1, reference=True)
    if isinstance(value, str) and "::" in value:
        owner, _, name = value.partition("::")
        if not name or "::" in name or not any(owner == a or owner.startswith(a + ".") for a in AREAS):
            values.reject(errors, path, "use a canonical upstream owner::name for a qualified object")


def _field_rules(*, layout=False):
    # Refuse malformed shapes before any file is written. Ordinary value and
    # budget diagnostics can then point to the strict candidate or written text.
    if layout:
        text = obj = summary = values.text
        identifier = values.predicate(lambda value: isinstance(value, str) and values.LOWER_NAME.fullmatch(value),
                                      "a lowercase identifier")
    else:
        text, obj, summary = _text, _object, partial(_text, size=150, lines=1)
        identifier = values.identifier
    named = partial(values.named, key=identifier)
    facts = values.one_or_many(text)
    design = values.record({"method": summary, "workload": summary}, {"parents": named(facts)})
    change = values.record({"type": values.enum("local", "parameter", "combination"),
                            "baselines": named(values.one_or_many(obj)), "details": facts},
                           {"workload": facts})
    return values.record({"designs": named(design)}, {
        "changes": named(change),
        "coverage": values.sequence(values.record({"details": facts})),
        "code_selects": values.sequence(values.record({"details": facts})),
    })


check_fields = _field_rules()
_layout_fields = _field_rules(layout=True)


def structure(document, *, layout=False):
    errors = [Diagnostic(comment.path, f"YAML comments are not allowed (line {comment.line})")
              for comment in document.comments]
    (_layout_fields if layout else check_fields)(document.value, document.name, errors)
    return errors


def validate(document, selected, effective=None):
    """Check parent links and objects in the effective designs available in this snapshot."""
    errors = structure(document)
    if errors:
        return errors
    index, name = document.value, document.name
    check = CheckContext()
    designs = index["designs"]
    check.require("root" in designs and 1 <= len(designs) <= 10, name + ".designs",
                  "expected 1 to 10 designs including root")
    check.require("dispatch" not in designs, name + ".designs", "dispatch is reserved for the index")
    selected = set(selected)
    if designs.keys() != selected:
        check.require(False, name + ".designs", f"design IDs must match selected nodes; missing "
                      f"{sorted(selected - designs.keys())}, unexpected {sorted(designs.keys() - selected)}")

    graph = {}
    for node, design in designs.items():
        graph[node] = design.get("parents", {})
        for parent in graph[node]:
            location = f"{name}.designs.{node}.parents.{parent}"
            check.require(parent in designs, location, f"unknown parent design {parent}")
    check.acyclic(graph, name + ".designs", {node: f"{name}.designs.{node}.parents" for node in designs})

    effective = effective or {}
    contract = effective.get("root", {}).get("CONTRACT", {})
    for change, row in index.get("changes", {}).items():
        location = f"{name}.changes.{change}"
        for node, objects in row["baselines"].items():
            field = location + ".baselines." + node
            check.require(node in designs, field, f"unknown baseline design {node}")
            if node in effective:
                for obj, item in indexed_values(objects, field):
                    count = dispatch_object_count(obj, effective[node], contract)
                    check.require(count == 1, item, f"baseline {node}: {obj!r} matches {count} declarations; "
                                  "use the unique object name or owner::name in this design")
    return check.errors
