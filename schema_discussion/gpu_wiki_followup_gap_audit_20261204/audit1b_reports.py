"""Inspect matching 2025.4.0.0 reports with the Nsight SDK; argument is the study root."""
from pathlib import Path
import csv
import hashlib
import sys
import ncu_report

fields = [
    "launch__grid_dim_x", "launch__block_dim_x", "launch__cluster_dim_x",
    "launch__registers_per_thread", "launch__registers_per_thread_allocated",
    "launch__shared_mem_per_block_allocated", "sm__maximum_warps_per_active_cycle_pct",
    "gpu__time_duration.sum", "dram__bytes_read.sum", "dram__bytes_write.sum",
    "sm__cycles_elapsed.avg.per_second", "sm__cycles_elapsed.sum.per_second",
]
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["campaign", "report", "sha256", "range", "action", "kernel",
                 "reg_instance_id_value"] + fields)
for p in sorted(Path(sys.argv[1]).glob("campaign-*/ncu/*.ncu-rep")):
    rep = ncu_report.load_report(str(p))
    assert rep.num_ranges() == 1
    selected = rep.range_by_idx(0)
    assert selected.num_actions() == 1
    action = selected.action_by_idx(0)
    regs = action["launch__registers_per_thread"]
    ids = regs.correlation_ids()
    pairs = [(ids.value(i), regs.value(i)) for i in range(regs.num_instances())]
    values = [action[n].value() if n in action.metric_names() else "NA" for n in fields]
    writer.writerow([p.parents[1].name, p.name, hashlib.sha256(p.read_bytes()).hexdigest(),
                     0, 0, action.name(), pairs] + values)
