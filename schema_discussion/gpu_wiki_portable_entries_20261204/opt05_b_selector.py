"""Compile mixed integer form (ordered U8,S8) across both historical selector implementations."""
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tempfile, subprocess
roots = Path.home()/'atrex-kernel-agent/reference-projects'
def examine(item):
    rev, inc, ns, selector, bmajor = item
    src = f"""#include <cute/tensor.hpp>
#include <cute/arch/mma_sm90.hpp>
namespace G = {ns};
int main() {{
  auto a = G::{selector}_op_selector<uint8_t,int8_t,int32_t,cute::Shape<cute::_128,cute::_64,cute::_32>,G::Major::K,G::Major::{bmajor}>();
  (void)a;
}}
"""
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        (d/'probe.cu').write_text(src)
        p=subprocess.run(['nvcc','-std=c++17','-arch=sm_90a','-I'+str(inc),'-c','probe.cu','-o','probe.o'],cwd=d,capture_output=True,text=True)
        diags=[v.split(': error:')[-1].strip() for v in p.stderr.splitlines() if 'static assertion failed' in v]
        assert (p.returncode==0)==(bmajor=='K') and (p.returncode==0 or any('MajorB' in v for v in diags)),(item,p.stderr[:600])
    return rev,selector,'uint8_t','int8_t','K',bmajor,p.returncode,diags[:1]
full=[(rev,inc,ns,op,bm) for rev,inc,ns in [('37f3a01e',roots/'cute-gemm/3rd/cutlass/include','cute::GMMA'),('e8ecfad7',roots/'cutlass/include','cute::SM90::GMMA')] for op in ('ss','rs') for bm in ('K','MN')]
with ThreadPoolExecutor(max_workers=2) as pool:
    for row in pool.map(examine, full):print(*row,sep='\t',flush=True)
