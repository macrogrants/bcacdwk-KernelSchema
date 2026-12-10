"""Evaluate scalar NCU diagnostic rules for a single launch.

With no argument, show synthetic threshold cases. With a JSON filename (or '-' for stdin),
read an object keyed by the full NCU metric names. Use unscaled raw numbers.
Results contain rule ID and strength; the rules do not establish hardware causes.
"""

import argparse
import json
import math
import sys


METRICS = {
    "waves": "launch__waves_per_multiprocessor",
    "blocks": "launch__grid_size",
    "sms": "device__attribute_multiprocessor_count",
    "load_sectors": "l1tex__t_sectors_pipe_lsu_mem_global_op_ld.sum",
    "load_reqs": "l1tex__t_requests_pipe_lsu_mem_global_op_ld.sum",
    "store_bytes_per_sector": "smsp__sass_average_data_bytes_per_sector_mem_global_op_st.ratio",
    "long_scoreboard": "smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio",
    "dram_read": "dram__bytes_read.sum.pct_of_peak_sustained_elapsed",
    "fma": "sm__inst_executed_pipe_fma.avg.pct_of_peak_sustained_active",
    "tensor": "sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed",
    "atom_sectors": "l1tex__t_sectors_pipe_lsu_mem_global_op_atom.sum",
    "red_sectors": "l1tex__t_sectors_pipe_lsu_mem_global_op_red.sum",
    "lg_throttle": "smsp__average_warps_issue_stalled_lg_throttle_per_issue_active.ratio",
    "short_scoreboard": "smsp__average_warps_issue_stalled_short_scoreboard_per_issue_active.ratio",
    "barrier": "smsp__average_warps_issue_stalled_barrier_per_issue_active.ratio",
    "theoretical_occ": "sm__maximum_warps_per_active_cycle_pct",
    "achieved_occ": "sm__warps_active.avg.pct_of_peak_sustained_active",
    "local_loads": "smsp__sass_inst_executed_op_local_ld.sum",
    "local_stores": "smsp__sass_inst_executed_op_local_st.sum",
    "regs": "launch__registers_per_thread",
    "fp64": "sm__pipe_fp64_cycles_active.avg.pct_of_peak_sustained_active",
    "active_lanes": "smsp__thread_inst_executed_per_inst_executed.ratio",
    "sm": "sm__throughput.avg.pct_of_peak_sustained_elapsed",
    "mem": "gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed",
}


def diagnose(raw: dict) -> list[tuple[str, str]]:
    m = {}
    for alias, name in METRICS.items():
        try:
            value = raw[name]
            if isinstance(value, bool):
                raise ValueError("boolean metric")
            number = float(value)
            m[alias] = number if math.isfinite(number) else None
        except (KeyError, ValueError, TypeError, OverflowError):
            m[alias] = None

    def above(key: str, limit: float) -> bool:
        return m[key] is not None and m[key] > limit

    def below(key: str, limit: float) -> bool:
        return m[key] is not None and m[key] < limit

    hits = []
    if below("waves", 0.5):
        hits.append(("A", "high"))
    elif m["sms"] is not None and below("blocks", m["sms"]):
        hits.append(("A", "medium"))
    if above("waves", 1):
        slots = math.ceil(m["waves"])
        if (slots - m["waves"]) / slots > 0.15:
            hits.append(("B", "medium"))
    if m["load_sectors"] is not None and above("load_reqs", 0):
        if m["load_sectors"] / m["load_reqs"] > 5:
            hits.append(("C", "high"))
    if below("store_bytes_per_sector", 16):
        hits.append(("D", "medium"))
    if above("long_scoreboard", 3):
        hits.append(("E", "high" if below("dram_read", 10) else "medium"))
    if above("fma", 50) and (m["tensor"] is None or below("tensor", 1)):
        hits.append(("F", "high"))
    if (m["atom_sectors"] or 0) + (m["red_sectors"] or 0) > 0 and above("lg_throttle", 1):
        hits.append(("G", "low"))
    if above("short_scoreboard", 2):
        hits.append(("H", "low"))
    if above("barrier", 2):
        hits.append(("I", "medium"))
    if above("theoretical_occ", 50) and below("achieved_occ", 0.5 * m["theoretical_occ"]):
        hits.append(("J", "medium"))
    if above("local_loads", 0) or above("local_stores", 0):
        hits.append(("K", "high"))
    elif above("regs", 128):
        hits.append(("K", "medium"))
    if above("fp64", 1):
        hits.append(("L", "medium"))
    if above("long_scoreboard", 2) and above("dram_read", 30):
        hits.append(("M", "medium"))
    if below("active_lanes", 24):
        hits.append(("N", "medium"))
    if m["sm"] is not None and above("mem", 30) and above("mem", 1.5 * m["sm"]):
        if all(rule not in {"C", "D", "E", "H"} for rule, _ in hits):
            hits.append(("_mem", "medium"))
    return hits


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON object of raw metric values from one launch")
    args = parser.parse_args()
    if args.input is None:
        cases = (
            ("no other metric", {}),
            ("load sectors/requests=6", {"load_sectors": 18, "load_reqs": 3}),
            ("store bytes/sector=15", {"store_bytes_per_sector": 15}),
            ("store bytes/sector=16", {"store_bytes_per_sector": 16}),
            ("long scoreboard=2.5, DRAM read=40%", {"long_scoreboard": 2.5, "dram_read": 40}),
            ("long scoreboard=4, DRAM read=40%", {"long_scoreboard": 4, "dram_read": 40}),
            ("short scoreboard=3", {"short_scoreboard": 3}),
        )
        print("Synthetic action with SM=20% and memory=40%")
        for label, extra in cases:
            values = {"sm": 20, "mem": 40, **extra}
            labels = diagnose({METRICS[key]: val for key, val in values.items()})
            print(label, "->", ", ".join(f"{rule}-{strength}" for rule, strength in labels))
    else:
        try:
            if args.input == "-":
                raw = json.load(sys.stdin)
            else:
                with open(args.input, encoding="utf-8") as stream:
                    raw = json.load(stream)
            if not isinstance(raw, dict):
                raise ValueError("expected one JSON object keyed by full metric name")
        except (OSError, ValueError) as error:
            parser.exit(2, f"{parser.prog}: {error}\n")
        print(json.dumps(diagnose(raw)))
