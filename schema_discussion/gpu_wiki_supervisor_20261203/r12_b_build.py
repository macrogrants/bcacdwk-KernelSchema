"""Offline recompile a pinned public CUTLASS example, check full function names, emit hashes only."""
import csv
import hashlib
import re
import subprocess
import tempfile
from pathlib import Path

D = Path(__file__).resolve().parent
ROOT = Path.home() / "atrex-kernel-agent/reference-projects/cutlass"
REV = "e8ecfad75b44d1ad56264f5001d877e9e47fe080"
SOURCE = "examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def run(*args):
    return subprocess.run(args, capture_output=True)

def sites(content, function_pattern, instruction_pattern):
    out = {}
    function = None
    for line in content.splitlines():
        if match := re.search(function_pattern, line):
            function = match[1]
        if match := re.search(instruction_pattern, line):
            assert function is not None
            out.setdefault(function, []).append(match.groups())
    return out

def main():
    assert run("git","-C",ROOT,"rev-parse","HEAD").stdout.decode().strip() == REV
    assert run("git","-C",ROOT,"diff","--quiet",REV,"--","include","tools/util/include","examples/common",SOURCE).returncode == 0
    compiler = run("nvcc","--version").stdout.decode()
    assert "V13.1.115" in compiler
    args = ["nvcc","-std=c++17","--expt-relaxed-constexpr","--expt-extended-lambda","-I"+str(ROOT/"include"),"-I"+str(ROOT/"tools/util/include"),"-I"+str(ROOT/"examples/common")]
    results = []
    for target in ("sm_103f", "sm_103a", "sm_103"):
        with tempfile.TemporaryDirectory() as tmpdir:
            ptx,cubin = (Path(tmpdir)/s for s in ("example.ptx","example.cubin"))
            first = run(*args, "-arch="+target.replace("sm_","compute_"), "-ptx", ROOT/SOURCE, "-o",ptx)
            if first.returncode:
                code = first.stderr.decode()
                assert target == "sm_103" and "not supported" in code,code[-600:]
                results.append([target,"nvcc 拒","",sha(ptx.read_bytes()) if ptx.exists() else "", "", "", "", "", "", "",sha(code.encode())])
                continue
            p = ptx.read_bytes()
            second = run("ptxas", "-arch="+target, "-O3", ptx,"-o",cubin)
            if second.returncode:
                results.append([target,"ptxas 拒","",sha(p),"","","","","","",sha(second.stderr)])
                continue
            s = subprocess.check_output(["cuobjdump","--dump-sass",cubin],text=True)
            pgrp = sites(p.decode(),r"\.entry\s+(\S+?)\(",r"\b(tcgen05\.mma\.cta_group::[12]\.kind::mxf4nvf4\.block_scale\.block16)\b")
            sgrp = sites(s,r"^\s*Function : (\S+)",r"/\*([a-fA-F0-9]+)\*/\s+(?:@!?\w+\s+)?(UTCOMMA(?:\.2CTA)?\.BLOCK16)\b")
            assert set(sgrp) == set(pgrp)
            if not pgrp:
                results.append([target,"可编译；目标指令/函数未生成","",sha(p),sha(cubin.read_bytes()),"","","","","",sha(s.encode())])
            for fn,loc in sorted(sgrp.items()):
                ins = set(x[0] for x in pgrp[fn]); ops=set(x[1] for x in loc)
                assert len(ins)==len(ops)==1
                results.append([target,"同函数 PTX/cubin；静态",sha(fn.encode()),sha(p),sha(cubin.read_bytes()),ins.pop(),len(pgrp[fn]),ops.pop(),len(loc),",".join("0x"+x[0] for x in loc),sha(s.encode())])
    with (D/"r12_b_build.tsv").open("w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n");w.writerow("target result function_sha256 ptx_sha256 cubin_sha256 ptx_instruction ptx_sites sass_instruction sass_sites relative_pcs disassembly_or_error_sha256".split());w.writerows(results)
    for r in results: print(r[0],r[1],r[6],r[7],r[9])
if __name__ == "__main__": main()
