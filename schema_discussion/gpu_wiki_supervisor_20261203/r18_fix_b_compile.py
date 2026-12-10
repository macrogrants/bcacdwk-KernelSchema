from r18_fix_b_data import *
from concurrent.futures import ThreadPoolExecutor
from itertools import product
import tempfile
def run(case):
 rev,root,ns,op,at,bt,am,bm=case
 src=f"""#include <cute/tensor.hpp>
#include <cute/arch/mma_sm90.hpp>
namespace G = {ns};
int main() {{
  auto op = G::{op}_op_selector<{at},{bt},int32_t,cute::Shape<cute::_128,cute::_64,cute::_32>,G::Major::{am},G::Major::{bm}>();
  (void)op;
}}
"""
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp);(p/'case.cu').write_text(src);rr=subprocess.run(['nvcc','-std=c++17','-arch=sm_90a','-I'+str(root),'-c',str(p/'case.cu'),'-o',str(p/'case.o')],capture_output=True,text=True)
  diags=[line.strip().replace(str(root),'include') for line in rr.stderr.splitlines() if 'static assertion failed' in line]
  ok=am==bm=='K'
  assert (rr.returncode==0)==ok and (ok or any('Major' in v or 'K-major A' in v for v in diags)),(case,rr.stderr[:800])
  return rev,op,at,bt,am,bm,sha(src.encode()),'accept' if ok else 'reject',' | '.join(diags)
if __name__=='__main__':
 roots=[('37f3a01eeef7ac7f404343b2cc67e8f0c21018f2',HOME/'atrex-kernel-agent/reference-projects/cute-gemm/3rd/cutlass/include','cute::GMMA'),('e8ecfad75b44d1ad56264f5001d877e9e47fe080',HOME/'atrex-kernel-agent/reference-projects/cutlass/include','cute::SM90::GMMA')]
 cases=[(*r,*v) for r in roots for v in product(['ss','rs'],['int8_t','uint8_t'],['int8_t','uint8_t'],['K','MN'],['K','MN'])]
 with ThreadPoolExecutor(max_workers=4) as pool:write('selector_compile.tsv','revision selector A_type B_type A_major B_major input_sha256 host_instantiation diagnostic',pool.map(run,cases))
