from r08_a_build import ROOT,DISC,TARGETS,sha,table
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess
cutlass=Path.home()/"atrex-kernel-agent/reference-projects/cutlass"
lock="e8ecfad75b44d1ad56264f5001d877e9e47fe080"
def run(target):
    assert subprocess.check_output(["git","-C",cutlass,"rev-parse","HEAD"],text=True).strip()==lock
    p=ROOT/"cuda-cute"/target;p.mkdir(parents=True,exist_ok=True)
    src=DISC/"r08_a_cute.cu"
    inc=cutlass/"include"
    args=["nvcc","-std=c++17","--expt-relaxed-constexpr","-ptx","-arch="+target.replace("sm_","compute_"),"-I"+str(inc),str(src),"-o","probe.ptx"]
    r=subprocess.run(args,cwd=p,text=True,capture_output=True)
    (p/"driver.log").write_text(" ".join(args)+"\n"+r.stderr+r.stdout)
    if r.returncode:
        assert target=="sm_103" and "not supported on .target" in r.stderr
        pt=(p/"probe.ptx").read_text()
        return [["combined module",target,", ".join(x for x in pt.splitlines() if x.startswith((".version",".target"))),"VS16/32 and pair Ultra blockscale in emitted PTX","rejected in nvcc PTX verification; no cubin; see driver.log",sha(src.read_bytes()),sha(pt.encode()),"","",str(p.relative_to(ROOT)),lock]]
    subprocess.run(["ptxas","-O3","-arch="+target,"probe.ptx","-o","probe.cubin"],cwd=p,check=True)
    sass=subprocess.check_output(["nvdisasm","-c","probe.cubin"],cwd=p,text=True)
    (p/"probe.sass").write_text(sass)
    pt=(p/"probe.ptx").read_text(); result=[]
    for fn in ("vs16","vs32","vs32_pair","packed_add"):
        q=pt.split(".entry "+fn+"(")[1].split(".visible .entry ")[0]
        ptxops=[x.strip() for x in q.splitlines() if any(op in x for op in ("tcgen05.mma.","add.rn.f32x2","trap;","brkpt;","__assertfail"))]
        body=sass.split("\n"+fn+":")[1].split(".size")[0]
        pcs=[x.strip() for x in body.splitlines() if re.search(r"\b(?:UTCOMMA|FADD2|BPT|TRAP|CALL)(?:\.|\s)",x)]
        result.append([fn,target,",".join(x for x in pt.splitlines() if x.startswith((".version",".target"))),", ".join(ptxops),"; ".join(pcs),sha(src.read_bytes()),sha(pt.encode()),sha((p/"probe.cubin").read_bytes()),sha(sass.encode()),str(p.relative_to(ROOT)),lock])
    return result
if __name__=="__main__":
 with ThreadPoolExecutor() as pool:
    data=[r for tab in pool.map(run,TARGETS) for r in tab]
 table(DISC/"r08_a_cute_builds.tsv",["function","target","ptx_header","ptx_instruction_or_guard","sass_pc","selfwritten_cu_sha256","emitted_ptx_sha256","assembled_cubin_sha256","disassembly_sha256","archive_relative","cutlass_commit"],data)
