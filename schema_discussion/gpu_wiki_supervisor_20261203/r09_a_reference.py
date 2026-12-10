"""Link the 500 already-retained Blackwell NCU summary rows to the author's case IDs.
Only derived indexes and checksums go into discussion. Remote fixed manifests are read in memory.
"""
import base64
import csv
import hashlib
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DISC = Path(__file__).resolve().parent
REV = "8cc965b1593e5e050b178bb62fbbdc9be0d184e8"
REPO = "CycleScope-project/CycleScope"
FRONT = "suites/blackwell/full_gpu/"
LOCAL = Path.home() / "gpu_wiki_collect_20261203/h3" / REPO / REV
SUITES = ("cublas", "cutlass", "deepgemm", "flashattention", "flashinfer", "flashmla", "triton")
def compact(x):
    return json.dumps(x, separators=(",", ":"), ensure_ascii=False)
def remote(url):
    return json.loads(subprocess.check_output(["curl", "-4", "-fsSL", "--retry", "3", "--max-time", "45", url]))
def fetch(name):
    path = FRONT + "cases_" + name + ".json"
    meta = remote(f"https://api.github.com/repos/{REPO}/contents/{path}?ref={REV}")
    content = meta.get("content") or remote(meta["git_url"])["content"]
    data = base64.b64decode(content)
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + bytes([0]) + data).hexdigest()
    assert blob == meta["sha"]
    cases = json.loads(data)["cases"]
    idx = {case["id"]: (n,case) for n,case in enumerate(cases)}
    assert len(idx) == len(cases)
    return name, path, blob, hashlib.sha256(data).hexdigest(), idx
def write(name, rows):
    with (DISC / name).open("w", newline="") as f:
        csv.writer(f,delimiter="\t",lineterminator="\n").writerows(rows)
def main():
    with ThreadPoolExecutor(max_workers=7) as workers:
        data = list(workers.map(fetch, SUITES))
    cases = {key: (suite, path, n, case) for suite,path,blob,digest,idx in data for key,(n,case) in idx.items()}
    env = json.loads((LOCAL / "configs/capture_environment.json").read_text())["devices"]
    device = next(v for v in env.values() if "B300" in v["gpu"])
    public = [k for k in ("gpu","driver","cuda","ncu") if k in device]
    refs = list(csv.DictReader((LOCAL / FRONT / "reference.tsv").open(), delimiter="\t"))
    assert len(refs) == len({r["case"] for r in refs}) == 500
    rows = [["case","suite","reference_source_line","case_manifest_path_and_pointer","probe_identity_and_input","other_manifest_keys","kernel","ordinal","grid_block_cluster","sm__cycles_active.max_median","min","max","repeats","sm_clock_khz","cache_control","clock_control","evidence_scope","disposition_and_primary"]]
    for line,r in enumerate(refs,2):
        key = r["case"]
        suite,path,n,c = cases[key]
        assert r["status"] == "success" and r["sm_clock_source"] == "ncu"
        assert int(r["cycles_min"]) <= int(r["cycles_median"]) <= int(r["cycles_max"])
        # Omit fitted predictions and source-code/reference names unrelated to the observation.
        include = ("kind","fn","runner","dtype","shape","shape_tag","dense","layout","batch","beta","epilogue","cta_group","cluster","sms","params","args","warmups","calls","entry","kernel","family","stratum")
        cond = {k:c[k] for k in include if k in c}
        dup = key in {"CUF-DSL-DENSE-F16-2CTA-C02","CUF-DSL-BS-SM103-C04"}
        evidence = ("suite " + "; ".join(device[k] for k in public)
                    + "；source=cyclescope reference，单行未列每次 session/cubin。")
        if key=="CUF-DSL-DENSE-F16-2CTA-C02":
            evidence += " 同 case 另见 examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json。"
        action = ("R7 第48/49行并到本原表对应行，原机计量案例。" if dup else
                  "其他算子 profile 参考行，只按 case、窗口和具名指标回引，需要独立工程问题才写入正文。")
        if suite == "triton":
            action += " 仅性能工具窗口供索引；其前端编程内容在本任务范围外。"
        rows.append([key,suite,FRONT+"reference.tsv:"+str(line),path+"#/cases/"+str(n),compact(cond),
                     ",".join(k for k in c if k not in cond),r["kernel"],r["launch_ordinal"],
                     "/".join(r[k] for k in ("grid","block","cluster")),r["cycles_median"],r["cycles_min"],
                     r["cycles_max"],r["repeats"],r["sm_clock_khz"],r["cache_control"],r["clock_control"],
                     evidence,action])
    write("r09_a_reference.tsv",rows)
    write("r09_a_reference_sources.tsv",[["pinned_url","git_blob","sha256","declared_cases","matched_reference_rows","usage"]]+[
        [f"https://github.com/{REPO}/blob/{REV}/{path}",blob,digest,len(idx),sum(x[1]==suite for x in rows[1:]),"MIT；同版 LICENSE 和 THIRD_PARTY_NOTICES 随既有 H3 原件；仅取自写索引及具名 case 参数。"]
        for suite,path,blob,digest,idx in data])
if __name__ == "__main__":
    main()
