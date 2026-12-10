"""Recompute profiling quantities from the published TSVs using Python 3.9+."""
import csv
from pathlib import Path

REPORTS = Path(__file__).resolve().parents[2] / "profile" / "nsight-compute"


def rows(path):
    with path.open(encoding="utf-8", newline="") as report:
        return list(csv.DictReader(report, delimiter="\t"))


def main():
    b300 = REPORTS / "nvidia-sm103" / "2026.1"
    calibration = rows(b300 / "E40017-metric-calibrations.tsv")
    bank = next(row for row in calibration
                if row["case"] == "matmul_kernel4" and row["quantity"] == "bank_conflicts")
    conflicts = int(bank["numerator_observed"])
    wavefronts = int(bank["denominator_observed"])
    print(f"matmul shared conflict share = {100 * conflicts / wavefronts:.5f}%")

    cases = rows(b300 / "E40019-selftest-cases.tsv")
    mma = next(row for row in cases
               if row["snapshot"] == "after_final" and row["case"] == "C_tensor_sat")
    _, chains, iterations = mma["actual_input"].split()
    warps = int(mma["program_grid_x_for_148_SM"]) * int(mma["program_block_x"]) // 32
    flops = warps * int(chains) * int(iterations) * (2 * 16 * 8 * 16)
    event_ms = flops / (float(mma["application_event_TFLOP_s"]) * 1e9)
    ncu_ms = float(mma["gpu__time_duration.sum_ns"]) / 1e6
    print(f"classic MMA = {flops} FLOP, event ~{event_ms:.3f} ms, NCU {ncu_ms:.6f} ms")

    launches = rows(b300 / "E40019-b300-reference-launches.tsv")
    stride_ns = {row["case"]: int(row["duration_ns"]) for row in launches
                 if row["kernel_filter"] == "smem_bw_kernel"}
    slowdown = stride_ns["smem_32way_conflict"] / stride_ns["smem_conflict_free"]
    print(f"B300 shared stride 32/1 duration = {slowdown:.2f}x")

    a4500 = REPORTS / "nvidia-sm86" / "2023.3.0.0" / "E40018-sample-actions.tsv"
    samples = {row["sample"]: row for row in rows(a4500)}
    ns = "gpu__time_duration.sum"
    plain = int(samples["transposeCoalesced"][ns])
    padded = int(samples["transposeNoBankConflicts"][ns])
    print(f"A4500 transpose = {plain / padded:.3f}x")


if __name__ == "__main__":
    main()
