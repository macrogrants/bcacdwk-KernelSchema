import csv,subprocess,hashlib
from pathlib import Path
from itertools import product
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent
H=Path.home()
v=[('37f3a01e',H/'atrex-kernel-agent/reference-projects/cute-gemm','3rd/cutlass/include','cute::GMMA'),('e8ecfad7',H/'atrex-kernel-agent/reference-projects/cutlass','include','cute::SM90::GMMA')]
def check(cfg):
    (short,p,inc,ns),sel,ma,mb=cfg
    rev=subprocess.check_output(['git','-C',str(p),'rev-parse','HEAD'],text=True).strip()
    assert rev.startswith(short)
    code=f'''#include <cute/tensor.hpp>
#include <cute/arch/mma_sm90.hpp>
using Candidate = decltype({ns}::{sel}_op_selector<uint8_t,int8_t,int32_t,cute::Shape<cute::_64,cute::_64,cute::_32>,{ns}::Major::{ma},{ns}::Major::{mb}>());
static_assert(sizeof(Candidate)>0);'''
    proc=subprocess.run(['g++','-std=c++17','-x','c++','-fsyntax-only','-I/usr/local/cuda/include','-I/usr/local/cuda/include/cccl','-I'+str(p/inc),'-'],input=code,text=True,capture_output=True)
    succeeds=(proc.returncode==0);expected=ma==mb=='K';diag=' | '.join(l.split('static assertion failed:')[-1].strip() for l in proc.stderr.splitlines() if 'static assertion failed:' in l)
    assert succeeds==expected and (succeeds or ('Major' in diag or 'K-major' in diag)),(cfg,diag,proc.stderr[:300])
    return (rev,sel,'u8*s8 -> s32','64x64x32',ma,mb,'accept' if succeeds else 'reject',diag,hashlib.sha256(code.encode()).hexdigest())
cases=[(ver,sel,a,b) for ver,sel in product(v,['ss','rs']) for a,b in [('K','K'),('K','MN'),('MN','K')]]
with (D/'r18_a_selector.tsv').open('w') as f,ThreadPoolExecutor(max_workers=3) as e:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['revision','selector','types','shape','major_A','major_B','static_result','diagnostic','input_sha256']);w.writerows(e.map(check,cases))
