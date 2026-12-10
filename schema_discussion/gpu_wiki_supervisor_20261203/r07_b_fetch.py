"""Fetch the pinned B300 sample for offline verification; no GPU calls."""
import base64
import csv
import hashlib
import io
import json
import tarfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEST = Path.home() / "gpu_wiki_collect_20261203" / "h3"
DISC = Path(__file__).resolve().parent
MORAL = ("Antoniomv7/gb300-microbench", "b6d72b970142dbed778212e25b1e73cb0abf3a38")
NAPKIN = ("gpu004/napkin-math-gpu", "f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7")
CYCLE = ("CycleScope-project/CycleScope", "8cc965b1593e5e050b178bb62fbbdc9be0d184e8")
STUDY = "study-20261021T202311Z"
ARCHIVE = "data/" + STUDY + ".tar.gz"
ARCHIVE_SHA = "8d410c2230ffad11be094df427c53394ed6145782d7a5890b6378c649a81254f"
BASE = "runs/" + STUDY + "/"
GEMM = "gemm-profile-hot/00_4096x4096x4096_persistent_2cta"
INPUTS = {
    MORAL: ["LICENSE", "README.md", "VERSIONS.env", "docs/methodology.md", "docs/provenance.md", "data/README.md", ARCHIVE + ".sha256", ARCHIVE],
    NAPKIN: ["LICENSE", "profiles/b300.measured.json", "profiles/nvbandwidth/b300x2/nvbandwidth.json", "profiles/nvbandwidth/b300x2/run.json", "profiles/nvbandwidth/b300x2/topo.txt"],
    CYCLE: ["LICENSE", "THIRD_PARTY_NOTICES.md", "configs/capture_environment.json", "examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json", "suites/blackwell/full_gpu/reference.tsv", "python/cyclescope/reference/ncu_runner.py", "configs/mechanism_tree/blackwell/sources.json", "tools/microbench/memlat/protocol.json", "tools/microbench/tma_forms/protocol-v3.json"],
}
SAMPLE = {BASE + s for s in ["gemm-profile-hot/metadata.json", GEMM + ".ncu-rep", GEMM + ".csv", GEMM + ".worker.json", "campaign-1/metadata.json", "campaign-1/raw/memory_paths.csv", "campaign-1/raw/umma_throughput.csv", "analysis/memory_paths.csv", "analysis/umma_power.csv", "analysis/umma_throughput.csv", "analysis/gemm_profile.csv", "precision/metadata.json", "analysis/precision_cutedsl_vs_cublaslt.csv"]}

def request(url):
    error = None
    for _ in range(3):
        try:
            with urllib.request.urlopen(url, timeout=25) as stream:
                return stream.read()
        except OSError as exc:
            error = exc
    raise error

def remote(source, path):
    repo, commit = source
    info = json.loads(request(f"https://api.github.com/repos/{repo}/contents/{path}?ref={commit}"))
    blob = info if info.get("content") else json.loads(request(info["git_url"]))
    data = base64.b64decode(blob["content"])
    git_sha = hashlib.sha1(b"blob " + str(len(data)).encode() + bytes([0]) + data).hexdigest()
    assert git_sha == info["sha"]
    return data, git_sha

def table(name, cols, rows):
    with (DISC / name).open("w", newline="") as stream:
        w = csv.writer(stream, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)

def fetch(pair):
    source, path = pair
    data, git_sha = remote(source, path)
    repo, commit = source
    root = DEST / repo / commit
    digest = hashlib.sha256(data).hexdigest()
    files = []
    members = []
    if path == ARCHIVE and source == MORAL:
        assert digest == ARCHIVE_SHA
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
            for entry in tar:
                if not entry.isfile():
                    continue
                raw = tar.extractfile(entry).read()
                sha = hashlib.sha256(raw).hexdigest()
                keep = entry.name in SAMPLE
                members.append([entry.name, len(raw), sha, "sample" if keep else "remote"])
                if keep:
                    files.append((entry.name, raw, f"{path}!{entry.name}"))
        assert SAMPLE == {name for name, _, _ in files}
    else:
        files.append((path, data, path))
    rows = []
    for name, raw, origin in files:
        dest = root / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        rows.append([repo, commit, origin, git_sha, hashlib.sha256(raw).hexdigest(), len(raw), dest.relative_to(DEST), "BSD-3-Clause" if source == MORAL else "MIT"])
    return rows, members

if __name__ == "__main__":
    assets = []
    members = []
    jobs = [(source, p) for source, paths in INPUTS.items() for p in paths]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for records, inventory in pool.map(fetch, jobs):
            assets.extend(records)
            members.extend(inventory)
    table("r07_b_assets.tsv", ["publisher/repository", "commit", "fixed_origin", "git_blob_or_container_blob", "sha256", "bytes", "local_relative_to_h3", "project_license"], assets)
    table("r07_b_study_members.tsv", ["member_in_verified_archive", "bytes", "sha256", "retention"], sorted(members))
