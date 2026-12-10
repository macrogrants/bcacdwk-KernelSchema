"""Replay an SM 10.3 occupancy estimate with NVIDIA's offline Nsight Compute model."""
import csv
from pathlib import Path
import sys

module_path = Path("/opt/nvidia/nsight-compute/2025.4.1/extras/python")
sys.path.insert(0, str(module_path))
import ncu_occupancy as ncu

gpu = ncu.get_gpu_data(10, 3)
calculator = ncu.OccupancyCalculator(10, 3)
assert (gpu["reg_allocation_unit_size"], gpu["warps_allocation_granularity"]) == (256, 4)
rows = []
for regs, threads in [(138, 384), (138, 416), (138, 448), (128, 416), (128, 448), (138, 512)]:
    params = ncu.OccupancyParameters(shared_mem_size=233472, threads_per_block=threads,
                                     registers_per_thread=regs, shared_mem_per_block=0,
                                     num_block_barriers=1)
    result = calculator.get_resource_utilization(params)
    resources = result["resource_utilization"]
    warp_size = gpu["threads_per_warp"]
    reg_unit = gpu["reg_allocation_unit_size"]
    warp_unit = gpu["warps_allocation_granularity"]
    warps = (threads + warp_size - 1) // warp_size
    regs_per_warp = ((regs * warp_size + reg_unit - 1) // reg_unit) * reg_unit
    assumed_regs = ((warps + warp_unit - 1) // warp_unit) * warp_unit * regs_per_warp
    assert resources["registers"]["resource_per_block"] == regs_per_warp * warps
    rows.append([gpu["sm_version"], regs, threads, regs * threads,
                 params.shared_mem_size, params.shared_mem_per_block, params.num_block_barriers,
                 gpu["registers_per_sm"], gpu["reg_allocation_granularity"],
                 gpu["reg_allocation_unit_size"], gpu["warps_allocation_granularity"],
                 resources["registers"]["resource_per_block"], regs_per_warp, assumed_regs, result["allocated_blocks"],
                 result["sm_occupancy"], ",".join(x.name for x in calculator.get_occupancy_limiters(params))])
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["model_target", "regs_thread", "threads_block", "unrounded_product", "smem_config_B",
                 "requested_smem_block_B", "block_barriers", "registers_sm", "reg_unit_at",
                 "reg_allocation_unit", "warp_allocation_granularity", "model_registers_block",
                 "cuda_header_regs_warp", "cuda_header_regs_assumed_CTA", "model_allocated_blocks_SM",
                 "model_occupancy_pct", "model_limiters"])
writer.writerows(rows)
