"""Retrieve pinned measurements under h3. Verify Git blobs and the previous member manifest."""
import csv
import hashlib
import io
import json
import tarfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from r07_b_fetch import MORAL, NAPKIN, ARCHIVE, ARCHIVE_SHA, DEST, DISC, remote, request, table

MEASURED = MORAL[0], "5f6902c536a2d35183d2d2cbe0ec2561364f4884"
METH = ["docs/methodology.md", "memory_paths/ldgsts.cu", "memory_paths/tma.cu", "memory_paths/memory_common.cuh", "umma_throughput/umma_1sm.cu", "umma_throughput/umma_2sm.cu", "umma_throughput/umma_common.cuh", "scripts/ncu_capture.py", "scripts/profile_gemm.py","analysis/analyze.py"]
NAP = ["BENCHMARKS.md", "VALIDATION.md", "crates/napkin-bench/src/kernels.cu", "crates/napkin-bench/src/main.rs", "crates/napkin-bench/src/cuda.rs", "crates/napkin-bench/src/stats.rs", "crates/napkin-profile/src/nvbandwidth.rs"]

def sha(data): return hashlib.sha256(data).hexdigest()

def keep(path, data):
    if path.exists():
        assert path.read_bytes()==data, path
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)

def tree(pair):
    repo,commit=pair
    doc=json.loads(request(f"https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1"))
    assert not doc["truncated"]
    return {i["path"]:i["sha"] for i in doc["tree"] if i["type"]=="blob"}

def asset(pair_path):
    (repo,commit),p=pair_path
    dst=DEST/repo/commit/p
    if dst.exists():
        data=dst.read_bytes()
        blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    else:
        data,blob=remote((repo,commit),p)
        keep(dst,data)
    return [repo,commit,p,blob,sha(data),len(data),str(dst.relative_to(DEST)), "BSD-3-Clause" if repo==MORAL[0] else "MIT"]

def main():
    mroot=DEST/MORAL[0]/MORAL[1]
    packed=asset((MORAL,ARCHIVE));archive=(mroot/ARCHIVE).read_bytes()
    assert sha(archive)==ARCHIVE_SHA
    with (DISC/"r07_b_study_members.tsv").open() as f:
        baseline={r["member_in_verified_archive"]:r["sha256"] for r in csv.DictReader(f,delimiter="\t")}
    manifest=[]
    with tarfile.open(fileobj=io.BytesIO(archive),mode="r:gz") as t:
        for item in t:
            if item.isfile():
                name=item.name
                assert not Path(name).is_absolute() and ".." not in Path(name).parts
                data=t.extractfile(item).read()
                assert baseline.pop(name)==sha(data)
                keep(mroot/name,data)
                manifest.append([name,sha(data),len(data),str((mroot/name).relative_to(DEST))])
    assert not baseline
    table("r08_b_members.tsv",["moral_tar_member","sha256","bytes","local_relative_to_h3"],sorted(manifest))
    print("archive",len(manifest),flush=True)
    # Accession independently recorded in metadata can be inaccessible in the released tree.
    try:
        src=tree(MEASURED)
        measured=[(MEASURED,p) for p in [*METH,"LICENSE"] if p in src]
        src_status="available"
    except OSError as e:
        measured=[]
        src_status=str(e)
    print("acquisition source:",src_status,flush=True)
    nap=tree(NAPKIN)
    jobs=[(MORAL,p) for p in METH]+[(NAPKIN,p) for p in NAP]+[(NAPKIN,p) for p in nap if p.startswith("profiles/repeats/b300/") or p in ["profiles/b300.json","profiles/b300.measured.json","profiles/nvbandwidth/b300x2/run.json","profiles/nvbandwidth/b300x2/nvbandwidth.json","profiles/nvbandwidth/b300x2/topo.txt","LICENSE"]]+measured
    with ThreadPoolExecutor(max_workers=4) as pool: result=list(pool.map(asset,jobs))
    for r in result:
        if r[0]==NAPKIN[0]:
            assert nap[r[2]]==r[3]
    table("r08_b_assets.tsv",["repo","commit","path","git_blob","sha256","bytes","local_relative_to_h3","root_license"],[packed]+sorted(result))
    print("assets",len(result)+1)

if __name__=="__main__":main()
