"""Reconstruct the portable duration table from this checkout's original captures."""
import argparse
import csv
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

DISCUSSION = Path(__file__).resolve().parent
HOST = DISCUSSION.parents[1]
OPS = HOST / "kernel_wiki/aka-cuda-operators-20261030/operators"
FILENAME = "E40002-l20d-capture-times.tsv"


def file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def window_rows(path):
    with path.open(newline="") as stream:
        reader = csv.reader(stream)
        header = next(row for row in reader if row[:1] == ["ID"])
        units = next(reader)
        time = header.index("gpu__time_duration.sum")
        assert units[time] == "ns", path
        nvtx = next(i for i, x in enumerate(header) if ":Push/Pop_Range:" in x)
        name = header.index("Kernel Name")
        groups = [[] for _ in range(5)]
        ids = set()
        for row in reader:
            if not row or len(row) != len(header):
                continue
            assert row[0].isdigit() and row[0] not in ids, path
            ids.add(row[0])
            ranges = re.findall(r":aka_capture_([0-4]):", row[nvtx])
            assert len(ranges) == 1 and row[name].startswith("aka_capture_"+ranges[0]+"/"), path
            assert all(row[i] in ("", "n/a") for i,h in enumerate(header) if h in {
                "dram__bytes_read.sum", "dram__bytes_write.sum",
                "sm__throughput.avg.pct_of_peak_sustained_elapsed",
                "smsp__pcsamp_warps_issue_stalled_long_scoreboard"}), path
            groups[int(ranges[0])].append((row[name], int(row[time].replace(",", ""))))
        return groups


def build():
    columns = ["operator","case","input_kwargs","launches_per_capture",
               "capture_sums_ns","median_us"] + [f"capture_{i}_launch_ns" for i in range(5)]
    rows = []
    inputs = []
    counts = []
    for path in sorted(OPS.rglob("performance/ncu/result.json")):
        doc = json.loads(path.read_text())
        shape_file = path.parents[2] / "problem/shape_cases.json"
        shapes = json.loads(shape_file.read_text())
        operator = doc["operator"]
        assert doc["repetitions"] == 5 and len(shapes) == len(doc["shapes"]) == 10
        for number in map(str,range(10)):
            shape = shapes[number]
            control = doc["shapes"][number]
            capture = control["capture_controls"]
            assert not shape["init_kwargs"] and control["status"] == "measured"
            assert control["ncu_cache_control"] == "all" and capture["eviction_outside_capture"]
            assert capture["sm_clock_samples_mhz"] == [2032]*5 and capture["l2_eviction_bytes"] == 268435456
            assert capture["arm"] == "candidate" and capture["l2_evictions"] == 5
            raw = path.with_name(number+".csv")
            windows = window_rows(raw)
            launch_ns = [[ns for _,ns in w] for w in windows]
            for i,window in enumerate(windows):
                ref = control["kernels"][i]
                assert len(window) == len(ref) and all(
                    kernel["name"] == name and math.isclose(ns / 1000, kernel["duration_us"],rel_tol=0,abs_tol=1e-8)
                    for (name,ns),kernel in zip(window,ref)),raw
            n = [len(w) for w in windows]
            counts.extend(n)
            assert n == control["kernel_counts"] and len(set(n)) == 1
            totals = list(map(sum,launch_ns))
            median = statistics.median(totals) / 1000
            assert all(math.isclose(ns / 1000, us, rel_tol=0,abs_tol=1e-8)
                       for ns,us in zip(totals,control["samples_us"]))
            assert math.isclose(median, control["kernel_sum_us"],rel_tol=0,abs_tol=1e-8)
            params = {k:v for k,v in shape["input_kwargs"].items() if k != "provenance"}
            kwargs = json.dumps(params, ensure_ascii=False, separators=(",",":"))
            cells = [operator,number,kwargs,str(n[0]),",".join(map(str,totals)),f"{median:.3f}"]
            cells.extend(",".join(map(str,one)) for one in launch_ns)
            rows.append(cells)
            inputs.append((operator,number,file_sha(raw),file_sha(path),file_sha(shape_file),n[0],*totals,median))
    assert (len(rows),len(counts),sum(counts),counts.count(1)) == (200,1000,1900,505)
    return columns,rows,inputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table",type=Path)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    header, rows, inputs = build()
    lines = [header,*rows]
    assert all(not any(c in item for c in "\t\r\n") for line in lines for item in line)
    data = "".join("\t".join(line)+"\n" for line in lines)
    if args.check:
        assert args.table.read_text() == data
    else:
        args.table.write_text(data)
        with (DISCUSSION / "opt09_a_capture_checks.tsv").open("w") as s:
            writer=csv.writer(s,delimiter="\t",lineterminator="\n")
            writer.writerow(["operator","case","raw_csv_sha256","result_json_sha256","shape_cases_sha256",
                             "launches_per_window",*[f"window_{i}_ns" for i in range(5)],"median_us"])
            writer.writerows(inputs)
    print("200 inputs; 1000 captures; 1900 raw launch durations; 200 medians match")
