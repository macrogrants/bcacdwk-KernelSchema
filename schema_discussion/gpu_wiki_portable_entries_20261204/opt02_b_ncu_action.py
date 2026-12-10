"""Compute units and join sampled values to instruction PCs for one already selected action."""
from collections import Counter
from decimal import Decimal
from statistics import median

PC_METRIC = "smsp__pcsamp_warps_issue_stalled_long_scoreboard"


def same_launch_gbs(read_bytes, write_bytes, duration_ns):
    if min(read_bytes, write_bytes) < 0 or duration_ns <= 0:
        raise ValueError("need nonnegative byte counts and a positive duration in ns")
    return (Decimal(read_bytes) + Decimal(write_bytes)) / Decimal(duration_ns)


def attach_stall_samples(name, instances, correlation_ids, instruction_at_pc):
    """Only this PC-sampling metric has PC keys under this example's contract."""
    if name != PC_METRIC or correlation_ids is None:
        return []
    if len(instances) != len(correlation_ids):
        raise ValueError("instance and its metric's correlation ID must be paired")
    samples = Counter()
    for pc, value in zip(correlation_ids, instances):
        if not isinstance(value, int) or value < 0:
            raise ValueError("sample counts must be nonnegative integers")
        samples[pc] += value
    return [(pc, samples[pc], instruction_at_pc.get(pc)) for pc in sorted(samples)]


def five_windows(windows_ns):
    if len(windows_ns) != 5 or any(not w for w in windows_ns):
        raise ValueError("five nonempty selected windows required")
    if any(value < 0 for w in windows_ns for value in w):
        raise ValueError("kernel durations cannot be negative")
    totals = [sum(map(Decimal,w))/1000 for w in windows_ns]
    return totals, median(totals)


def main():
    rate = same_launch_gbs(17226318080, 5102848, 5534048)
    assert round(rate,3) == Decimal("3113.710")
    print("B300 LDGSTS, decimal GB/s", round(rate,3))
    gemm_rate = same_launch_gbs(43549696,67417088,84864)
    assert round(gemm_rate,3) == Decimal("1307.584")
    print("B300 4096-cubed BF16 persistent 2CTA, decimal GB/s",round(gemm_rate,3))
    totals, middle = five_windows([[1000,2500],[4000],[1000],[2000,1000],[5000]])
    assert middle == Decimal("3.5")
    print("synthetic five window totals, µs", *totals, "median", middle)
    insns = {0x90:"LDGSTS.E.BYPASS.128", 0xa0:"UTCBAR"}
    mapped = attach_stall_samples(PC_METRIC, [2,5,3], [0xa0,0x90,0xa0], insns)
    assert mapped == [(0x90,5,insns[0x90]), (0xa0,5,insns[0xa0])]
    assert attach_stall_samples("dram__bytes_read.sum", [144], None, insns) == []
    # A launch-ID correlated counter's ID happens to equal an instruction address.
    assert attach_stall_samples("launch__registers_per_thread", [24], [0x90], insns) == []
    print("synthetic sampled PCs", *((hex(pc),v,s) for pc,v,s in mapped))
    assert attach_stall_samples(PC_METRIC, [4], [0xb0], insns) == [(0xb0,4,None)]
    try:
        attach_stall_samples(PC_METRIC, [1,3], [0xa0], insns)
    except ValueError:
        pass
    else:
        raise AssertionError("different lengths must be rejected")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report",nargs="?",help="optional .ncu-rep, requires the Nsight Compute Python SDK")
    parser.add_argument("--range-index",type=int,default=0)
    parser.add_argument("--action-index",type=int,default=0)
    parser.add_argument("--pc",type=lambda v:int(v,0),help="print static information for this absolute PC")
    args = parser.parse_args()
    if args.report is None:
        main()
    else:
        try:
            import ncu_report
        except ImportError:
            parser.error("install the Nsight Compute Python Report Interface for report import")
        report = ncu_report.load_report(args.report)
        if not 0 <= args.range_index < report.num_ranges():
            parser.error("range index outside report")
        selected = report.range_by_idx(args.range_index)
        if not 0 <= args.action_index < selected.num_actions():
            parser.error("action index outside selected range")
        action = selected.action_by_idx(args.action_index)
        print("range",args.range_index,"action",args.action_index,action.name())
        fields = ("dram__bytes_read.sum","dram__bytes_write.sum","gpu__time_duration.sum")
        names = set(action.metric_names())
        vals = []
        for field, unit in zip(fields, ("byte","byte","ns")):
            if field not in names:
                print(field,"absent")
                continue
            metric = action[field]
            print(field,metric.value(),metric.unit(),"has IDs",metric.has_correlation_ids())
            if metric.unit()==unit:
                vals.append(Decimal(str(metric.value())))
        if len(vals)==3:
            print("decimal GB/s",round(same_launch_gbs(*vals),3))
        if PC_METRIC in names and action[PC_METRIC].has_correlation_ids():
            sampled = action[PC_METRIC]
            ids = sampled.correlation_ids()
            addresses = [ids.as_uint64(i) for i in range(ids.num_instances())]
            counts = [sampled.as_uint64(i) for i in range(sampled.num_instances())]
            for pc,value,insn in attach_stall_samples(PC_METRIC,counts,addresses,
                    {pc:action.sass_by_pc(pc) for pc in set(addresses)}):
                print(hex(pc),value,insn)
        else:
            print("no PC-attributable instances of",PC_METRIC)
        if args.pc is not None:
            source = action.source_info(args.pc)
            print(hex(args.pc),action.sass_by_pc(args.pc),action.ptx_by_pc(args.pc),
                  (source.file_name(),source.line()) if source else None)
