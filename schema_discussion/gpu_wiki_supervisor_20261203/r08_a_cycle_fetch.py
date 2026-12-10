"""Fetch MIT calibration tables and the two CUDA probes behind the open timing questions."""
import csv
import hashlib
import json
import tarfile
import urllib.request
from pathlib import Path

REV = "8cc965b1593e5e050b178bb62fbbdc9be0d184e8"
REPO = "CycleScope-project/CycleScope"
ROOT = Path.home() / "gpu_wiki_collect_20261203/h3" / REPO / REV
DISC = Path(__file__).resolve().parent
BASE = "configs/mechanism_tree/blackwell/"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

def get(url):
    with opener.open(url, timeout=90) as response:
        return response.read()

def main():
    tree = json.loads(get(f"https://api.github.com/repos/{REPO}/git/trees/{REV}?recursive=1"))
    assert not tree["truncated"]
    keep = {p["path"]: p for p in tree["tree"] if p["type"] == "blob" and (
        p["path"].startswith(BASE) or p["path"] in {
            "tools/microbench/tma_forms/probe/tma_forms.cu", "tools/microbench/tma_forms/protocol-v3.json",
            "tools/microbench/memlat/protocol.json", "tools/microbench/memlat/run_ncu.sh", "tools/microbench/tma_basic/protocol-install-v1.json", "tools/microbench/memlat/model.py", "tools/microbench/memlat/probe/stage27_memlat_memory.cu", "tools/microbench/memlat/probe/stage27_memlat_ops.cu", "tools/microbench/tensor_pipe_forms/probe/umma_factors.cu", "tools/microbench/tma_forms/protocol-v2.json",
            "tools/microbench/tmem_2cta/protocol-timing-v2.json", "tools/microbench/tensor_pipe_forms/protocol.json", "tools/microbench/tensor_pipe/protocol-v2.json", "tools/microbench/ffma2_operands/protocol.json", "tools/microbench/mma_sync/protocol-v2.json", "configs/capture_environment.json",
            "LICENSE", "THIRD_PARTY_NOTICES.md"})}
    seen = []
    with opener.open(f"https://codeload.github.com/{REPO}/tar.gz/{REV}", timeout=90) as stream:
        with tarfile.open(fileobj=stream, mode="r|gz") as archive:
            for member in archive:
                name = member.name.partition("/")[2]
                if name not in keep or not member.isfile():
                    continue
                data = archive.extractfile(member).read()
                digest = hashlib.sha1(b"blob " + str(len(data)).encode() + bytes([0]) + data).hexdigest()
                assert digest == keep[name]["sha"]
                dest = ROOT / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                if dest.exists():
                    assert dest.read_bytes() == data
                else:
                    dest.write_bytes(data)
                seen.append((name, digest, hashlib.sha256(data).hexdigest(), len(data), "MIT; LICENSE + THIRD_PARTY_NOTICES.md at same revision"))
    assert set(keep) == {r[0] for r in seen}
    with (DISC / "r08_a_cycle_assets.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("path_under_fixed_revision", "git_blob", "sha256", "bytes", "rights"))
        writer.writerows(sorted(seen))

if __name__ == "__main__":
    main()
