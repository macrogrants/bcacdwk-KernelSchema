"""Build a short DOC2 navigation menu from the host checkout."""
from __future__ import annotations

from pathlib import Path
import re

from .rules.hardware import SOTA_ROOTS, VIRTUAL_ROOT
from .schema import wiki_directory


def wiki_directory_catalog(checkout: Path, task: str = "", *, operator: str = "") -> str:
    """List checkout directories. Earlier callers may still supply task and operator hints."""
    checkout = Path(checkout).resolve()

    def children(directory):
        if directory.is_dir() and not directory.is_symlink() and directory.resolve().is_relative_to(checkout):
            return sorted(p for p in directory.iterdir()
                          if not p.name.startswith(".") and not p.is_symlink() and p.is_dir())
        return []

    def levels(directory, depth):
        yield directory
        if depth:
            for entry in children(directory):
                yield from levels(entry, depth - 1)

    lines = ["按任务和固定来源确认设备、栈与采集条件，选择适用目录。仅确定上级时用真实上级目录。Sota 的两个入口固定如下。"]

    def section(label, paths, descriptions=None):
        routes = []
        for path in dict.fromkeys(paths):
            route = VIRTUAL_ROOT + path.relative_to(checkout).as_posix()
            if wiki_directory(route, checkout=checkout) is not None:
                detail = (descriptions or {}).get(path)
                routes.append(route + (" · " + detail if detail else ""))
        if routes:
            lines.append(label + "\n" + "\n".join("- " + route for route in routes))

    gpu = checkout / "gpu_wiki"
    hardware = gpu / "hardware"
    vendors = children(hardware)
    descriptions = {}
    for vendor in vendors:
        index = vendor / "README.md"
        if index.is_file() and not index.is_symlink():
            # Use just the local contents-table labels (e.g. A100), never the technical pages.
            cards = re.findall(r"^(?:\| )?\[(?:E[0-9]+ )?([^\]\n]+)\]\(E[0-9]+-", index.read_text(encoding="utf-8"), re.M)
            descriptions[vendor] = "、".join(dict.fromkeys(cards))
    section("Hardware · 厂商与收录型号", [hardware, *vendors], descriptions)
    section("Programming · 语言、模板库与指令层", levels(gpu / "programming", 1))
    section("Microbench · 厂商与测量设备", levels(gpu / "microbench", 2))
    section("Profile · 工具、平台与采集版本", levels(gpu / "profile", 3))

    example = checkout / "schema_workflow/examples/vector_add"
    excerpt = example / "triton_3_7_1_language.json"
    if excerpt.is_file() and not excerpt.is_symlink() and example.resolve().is_relative_to(checkout):
        section("专项编程摘录 · 仅适用 Triton 3.7.1 的 scalar/tensor-pointer masked load/store；其他版本或 API 应另查对应资料", [example])

    for field, route in SOTA_ROOTS.items():
        kind = "实现" if field == "Kernel" else "设计"
        section(f"Sota.{field} · 固定填写{kind}库根目录，库内案例自行选择",
                [checkout / route.removeprefix(VIRTUAL_ROOT)])
    return "\n\n".join(lines) + "\n"
