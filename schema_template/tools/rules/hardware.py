"""Hardware field structure; only an explicit caller request skips this region."""
from __future__ import annotations

from functools import partial
import re

from .values import hardware_identity, identity, known_text, named, record, reject


VIRTUAL_ROOT = "/KernelSchema/"
SOTA_ROOTS = {"Kernel": "/KernelSchema/kernel_wiki", "Schema": "/KernelSchema/schema_wiki"}
TEMPLATE_IDENTITY = "Stack.Template"
_AMBIGUOUS = re.compile(r"[\\:@#?*\[\]<>]|%[0-9a-fA-F]{2}")


def wiki_path_parts(value):
    parts = (value[len(VIRTUAL_ROOT):].split("/")
             if isinstance(value, str) and value.startswith(VIRTUAL_ROOT) else [])
    if any(not part.isprintable() or not part or part in (".", "..", ".git")
           or part != part.strip() or _AMBIGUOUS.search(part) for part in parts):
        return []
    return parts


def wiki_rule(check_directory=None):
    def wiki(value, path, errors, *, required_root=None):
        parts = wiki_path_parts(value)
        if required_root is not None and value != required_root:
            reject(errors, path, f"expected the catalog root {required_root}")
        elif not parts:
            reject(errors, path, "expected one /KernelSchema/<repository directory> path")
        elif check_directory is not None:
            check_directory(parts, path, errors)

    wiki.string_paths = ((),)
    programming = record({"Language": wiki},
                         {name: wiki for name in ("Template", "Virtual_ISA", "Machine_ISA")})
    return record({
        "Hardware": wiki, "Microbench": wiki, "Profile": wiki,
        "Sota": record({key: partial(wiki, required_root=root) for key, root in SOTA_ROOTS.items()}),
        "Programming": programming,
    })


def template_pair(hardware, path, errors):
    stack = hardware.get("Stack")
    has_template = isinstance(stack, dict) and "Template" in stack
    has_directory = "Template" in hardware["Wiki"]["Programming"]
    if has_template != has_directory:
        missing = "Wiki.Programming.Template" if has_template else TEMPLATE_IDENTITY
        reject(errors, f"{path}.{missing}",
               "Stack.Template and Wiki.Programming.Template are required together", missing=True)
    elif has_template:
        known_text(stack["Template"], f"{path}.{TEMPLATE_IDENTITY}", errors)


def hardware_rule():
    # Device/Architecture retain their existing raw-field 50/1 budgets.
    device_name = partial(identity, characters=None)
    stack = record({"Language": known_text, "Toolchain": known_text}, {"Template": known_text})
    return record({
        "Device": device_name, "Architecture": device_name,
        "Execution": named(known_text, key=hardware_identity), "Feature": named(known_text, key=hardware_identity),
        "Stack": stack, "Wiki": wiki_rule(),
    })
