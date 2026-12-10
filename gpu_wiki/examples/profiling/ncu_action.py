"""Read one action, sum launches within five captures, or run the supplied host examples."""
import argparse
import csv
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import median

STALL = "smsp__pcsamp_warps_issue_stalled_long_scoreboard"
TRAFFIC = ("dram__bytes_read.sum", "dram__bytes_write.sum", "gpu__time_duration.sum")


def nonnegative(value):
    try:
        result = Decimal(str(value))
    except InvalidOperation as error:
        raise ValueError(f"invalid raw number: {value!r}") from error
    if not result.is_finite() or result < 0:
        raise ValueError(f"finite nonnegative value required: {value!r}")
    return result


def decimal_gbs(read_bytes, write_bytes, duration_ns):
    read, write, duration = map(nonnegative, (read_bytes, write_bytes, duration_ns))
    if not duration:
        raise ValueError("a positive duration in ns is required for bandwidth")
    return (read + write) / duration   # B/ns = 10^9 B/s


def print_windows(path):
    totals = {}
    seen = set()
    with path.open(newline="", encoding="utf-8") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != ["capture", "launch", "ns"]:
            raise ValueError("expected CSV header capture,launch,ns")
        for row in rows:
            capture = (row["capture"] or "").strip()
            launch = (row["launch"] or "").strip()
            if not capture or not launch or None in row:
                raise ValueError(f"invalid capture or launch on line {rows.line_num}")
            key = capture, launch
            if key in seen:
                raise ValueError(f"duplicate capture/launch: {key}")
            seen.add(key)
            totals[capture] = totals.get(capture, Decimal(0)) + nonnegative(row["ns"])
    if len(totals) != 5:
        raise ValueError("select exactly five nonempty captures from one case")
    print_totals(totals)


def print_totals(totals):
    us = {capture: ns / 1000 for capture, ns in totals.items()}
    print("capture totals (µs):", ", ".join(f"{key}={val}" for key, val in us.items()))
    print(f"median={median(us.values())} µs")


def print_case(operator, case):
    wiki = Path(__file__).resolve().parents[2]
    table = (wiki / "profile/nsight-compute/nvidia-sm103/2025.4.1.0"
             / "E40002-l20d-capture-times.tsv")
    with table.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if (row["operator"], row["case"]) == (operator, case):
                print(f"{operator} case {case}, input={row['input_kwargs']}")
                totals = {}
                for i in range(5):
                    raw_ns = row[f"capture_{i}_launch_ns"].split(",")
                    totals[i] = sum(map(nonnegative, raw_ns))
                print_totals(totals)
                return
    raise ValueError(f"unlisted operator/case: {operator} {case}")


def pc_counts(metric_name, values, ids):
    # Only this exact source-correlated metric uses absolute PC keys here.
    if metric_name != STALL or ids is None:
        return Counter()
    if len(ids) != len(values):
        raise ValueError("each instance needs its own correlation ID")
    counts = Counter()
    for pc, count in zip(ids, values):
        if type(pc) is not int or not 0 <= pc < 2**64 or type(count) is not int or count < 0:
            raise ValueError("expected unsigned absolute PCs and integral raw sample counts")
        if count:
            counts[pc] += count
    return counts


def print_pcs(counts, instruction_at):
    total = sum(counts.values())
    print(f"long-scoreboard samples={total}, nonzero PCs={len(counts)}")
    for pc, count in counts.most_common(5):
        insn = (instruction_at(pc) or "(no SASS mapping)").strip()
        print(f"  abs_pc={pc:#x} samples={count} share_of_this_reason={count/total:.1%} {insn}")


def show_report(path, range_index, action_index, pc):
    try:
        import ncu_report
    except ImportError as error:
        raise ValueError("add the Nsight Compute SDK extras/python directory to PYTHONPATH") from error
    report = ncu_report.load_report(str(path))
    if not 0 <= range_index < report.num_ranges():
        raise ValueError("range index outside this report")
    selected = report.range_by_idx(range_index)
    if not 0 <= action_index < selected.num_actions():
        raise ValueError("action index outside this range")
    action = selected.action_by_idx(action_index)
    if action.workload_type() != ncu_report.IAction.WorkloadType_KERNEL:
        raise ValueError("select a single kernel action for per-launch bandwidth and PC samples")
    print(f"range={range_index} action={action_index} kernel={action.name()}")
    names = set(action.metric_names())
    raw = []
    for name, unit in zip(TRAFFIC, ("byte", "byte", "ns")):
        if name not in names:
            print(name, "(absent)")
            continue
        field = action[name]
        print(name, field.value(), field.unit())
        if field.unit() == unit:
            raw.append(field.value())
    if len(raw) == 3:
        try:
            print(f"bandwidth={decimal_gbs(*raw):.3f} GB/s")
        except ValueError as error:
            print(f"bandwidth unavailable: {error}")
    else:
        print("bandwidth unavailable: requires read B, write B and duration ns")
    if STALL in names and action[STALL].unit() == "warp" and action[STALL].has_correlation_ids():
        sampled = action[STALL]
        ids = sampled.correlation_ids()
        counts = pc_counts(STALL,
                           [sampled.value(i) for i in range(sampled.num_instances())],
                           [ids.value(i) for i in range(ids.num_instances())])
        print_pcs(counts, action.sass_by_pc)
    else:
        print("long-scoreboard PC samples unavailable (need raw warp counts and their PC IDs)")
    if pc is not None:
        source = action.source_info(pc)
        location = f"{source.file_name()}:{source.line()}" if source else "(unavailable)"
        print(f"abs_pc={pc:#x} SASS={(action.sass_by_pc(pc) or '(unavailable)').strip()}")
        print(f"PTX={(action.ptx_by_pc(pc) or '(unavailable)').strip()} source={location}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("report", type=Path, nargs="?", help="your .ncu-rep (requires Nsight Compute SDK)")
    choice.add_argument("--windows", type=Path, metavar="CSV", help="already selected five captures of one case")
    choice.add_argument("--case", nargs=2, metavar=("OPERATOR", "CASE"),
                        help="look up five measured captures of a listed L20D operator/input")
    parser.add_argument("--range-index", type=int)
    parser.add_argument("--action-index", type=int)
    parser.add_argument("--pc", type=lambda s: int(s, 0), help="absolute PC within the selected report action")
    args = parser.parse_args()
    if not args.report and any(v is not None for v in (args.range_index, args.action_index, args.pc)):
        parser.error("range, action and PC options require a report")
    if args.pc is not None and not 0 <= args.pc < 2**64:
        parser.error("--pc must be an unsigned 64-bit address")
    try:
        if args.report:
            show_report(args.report, args.range_index or 0, args.action_index or 0, args.pc)
        elif args.windows:
            print_windows(args.windows)
        elif args.case:
            print_case(*args.case)
        else:
            for label, values in (("B300 LDGSTS", (17226318080, 5102848, 5534048)),
                                  ("B300 BF16 GEMM", (43549696, 67417088, 84864))):
                print(f"{label}: {decimal_gbs(*values):.3f} GB/s")
            print_windows(Path(__file__).with_name("windows.csv"))
            # Invented absolute PCs in a single imaginary action. Repeated hits at one PC add.
            load, barrier = 0x140000090, 0x1400000a0
            counts = pc_counts(STALL, [2, 5, 3], [barrier, load, barrier])
            print("synthetic action")
            print_pcs(counts, {load: "LDGSTS.E.BYPASS.128", barrier: "UTCBAR"}.get)
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
