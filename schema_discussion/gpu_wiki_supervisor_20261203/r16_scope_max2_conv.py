from r16_scope_max2_migration import D, put
from pathlib import Path
import hashlib, subprocess, tempfile
base=Path.home()/'atrex-kernel-agent/reference-projects/cutlass'
sha='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
def g(*a):return subprocess.check_output(['git','-C',str(base),*a],text=True).strip()
assert g('rev-parse','HEAD')==sha and not g('status','--porcelain','--','include')
fp=D/'r16_scope_max2_conv.cu'
with tempfile.TemporaryDirectory(prefix='r16_scope_max2_',dir=D) as folder:
    exe=Path(folder)/'conv'
    subprocess.run(['nvcc','-std=c++17','--expt-relaxed-constexpr','-I'+str(base/'include'),str(fp),'-o',str(exe)],cwd=folder,check=True)
    result=subprocess.check_output([str(exe)],text=True).splitlines()
    assert len(result)==3 and '36' in result[2] and result[0]!=result[1]
    nvcc=subprocess.check_output(['nvcc','--version'],text=True).splitlines()[-2]
    put('conv.tsv','commit probe_sha256 compiler result',[(sha,hashlib.sha256(fp.read_bytes()).hexdigest(),nvcc,v) for v in result])
    print('\n'.join(result))
