"""Same independent PTX source on three pinned redistributions. Binaries used transiently in RAM."""
import csv
import functools
import io
import itertools
import json
import os
import tarfile
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from r08_a_build import TARGETS, ROOT, DISC, ROWS, table, sha, assemble

opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def fetch(url):
    with opener.open(url,timeout=90) as r:return r.read()
def getexe(arc,member,expected,folder):
    data=fetch(arc)
    assert sha(data)==expected
    with tarfile.open(fileobj=io.BytesIO(data),mode="r:xz") as t:
        binary=t.extractfile(member).read()
    exe=Path(folder)/Path(member).name
    exe.write_bytes(binary);exe.chmod(0o700)
    return exe,sha(binary)

def run(r):
    v=r["toolkit"];ptx="8.8" if v.startswith("12") else "9.2"
    selected=[p for p in ROWS if p[0].startswith(("tcgen05.mma","mma-","tcgen05.shift","alloc-","redux.","tmem-load","tma-")) or p[0].endswith(".f32x2")]
    jobs=list(itertools.product(TARGETS,selected))
    with tempfile.TemporaryDirectory(prefix="r8-a-tool-") as work:
        asbin,h=getexe(r["archive"],r["member"],r["archive_sha256"],work)
        assert h==r["member_sha256"]
        manifest=json.loads(fetch(r["manifest"]))
        obj=manifest["cuda_nvdisasm"]["linux-x86_64"]
        m=obj["relative_path"].split("/")[-1].replace(".tar.xz","")+"/bin/nvdisasm"
        dis,dh=getexe("https://developer.download.nvidia.com/compute/cuda/redist/"+obj["relative_path"],m,obj["sha256"],work)
        from subprocess import check_output
        disversion=" ".join(check_output([dis,"--version"],text=True).splitlines()[-2:])
        with ThreadPoolExecutor(max_workers=4) as pool:
            out=list(pool.map(functools.partial(assemble,assembler=str(asbin),disassembler=str(dis),ptx_version=ptx,root=ROOT/("cuda-"+v)),jobs))
    return [[v,ptx,*x] for x in out],[v,r["manifest"],r["archive_sha256"],h,obj["relative_path"],obj["sha256"],dh,disversion]
if __name__=="__main__":
    comp=list(csv.DictReader((DISC/"r07_a_compilers.tsv").open(),delimiter="\t"))
    result=[];tool=[]
    for c in comp:
        raw,t=run(c);result.extend(raw);tool.append(t)
    cols=(DISC/"r08_a_builds.tsv").read_text().splitlines()[0].split("\t")
    table(DISC/"r08_a_version_builds.tsv",["toolkit","isa",*cols],result)
    table(DISC/"r08_a_version_tools.tsv",["toolkit","nvidia_manifest","ptxas_archive_sha256","ptxas_sha256","disasm_archive_under_redist","disasm_archive_sha256","disasm_sha256","disasm_version"],tool)
