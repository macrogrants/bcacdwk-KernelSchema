"""Compile host selector instantiations from original headers, changing only B layout."""
import os, re, subprocess,tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
home=Path.home()/'atrex-kernel-agent/reference-projects'
cases=[]
for rev,root,ns in [('37f3a01',home/'cute-gemm/3rd/cutlass/include','cute::GMMA'),('e8ecfad',home/'cutlass/include','cute::SM90::GMMA')]:
    for kind in ['ss','rs']:
        for b in ['K','MN']:
            cases.append((rev,root,ns,kind,b))
def test(t):
    rev,root,ns,kind,b=t
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'probe.cu';p.write_text(f"""#include <cute/tensor.hpp>
#include <cute/arch/mma_sm90.hpp>
namespace G={ns};
int main() {{
    auto a = G::{kind}_op_selector<int8_t,uint8_t,int32_t,cute::Shape<cute::_128,cute::_64,cute::_32>,G::Major::K,G::Major::{b}>();
    (void)a;
}}
""")
        r=subprocess.run(['nvcc','-std=c++17','-arch=sm_90a','-I'+str(root),str(p),'-c','-o',str(Path(tmp)/'probe.o')],capture_output=True,text=True)
        err='; '.join(next(iter([l.strip()[:250] for l in r.stderr.splitlines() if 'MajorB must' in l]),'') for x in [0])
        valid=not r.returncode if b=='K' else (r.returncode!=0 and 'MajorB must' in err)
        if not valid:raise RuntimeError((t,r.stderr[:1500]))
        return (rev,kind,b,'accept' if not r.returncode else 'reject',err)
with ThreadPoolExecutor(max_workers=2) as ex:
    for row in ex.map(test,cases):print(*row,sep='\t',flush=True)
