from pathlib import Path
from subprocess import run
import re,tempfile,hashlib,sys
wiki=Path('/tmp/gpu-wiki-followup-r2-02wskdt3/gpu_wiki'); d=Path(__file__).parent
ptx=(wiki/'examples/disassembly/multimem_fp32.ptx').read_text()
print(run(['ptxas','--version'],capture_output=True,text=True).stdout.splitlines()[-2],flush=True)
with tempfile.TemporaryDirectory(dir=d) as short:
    scratch=Path(short)
    for sm in ['sm_103a','sm_100','sm_90a']:
        for order in ['relaxed','acquire','release']:
            f=scratch/'mc.ptx'; cubin=scratch/'mc.cubin'
            f.write_text(ptx.replace('sm_103a',sm).replace('ld_reduce.acquire','ld_reduce.'+order))
            pc=run(['ptxas','-arch='+sm,str(f),'-o',str(cubin)],capture_output=True,text=True)
            if order=='release':
                assert pc.returncode and "Illegal modifier '.release'" in pc.stderr
                print(sm,order,'rejected',pc.returncode);continue
            assert pc.returncode==0,pc.stderr
            sass=run(['cuobjdump','-sass',str(cubin)],capture_output=True,text=True,check=True).stdout
            hits=[re.search(r'/\*(\w+)\*/\s*(\S+)',x).groups() for x in sass.splitlines() if re.search(r'\b(LDGMC|CCTL|STG)\.',x)]
            assert any('LDGMC' in op for _,op in hits) and any('STG' in op for _,op in hits)
            assert any('CCTL' in op for _,op in hits)==(order=='acquire'),(sm,order,hits)
            print(sm,order,hits)
    inc='/tmp/opt09a-work/jail/vendor/include'
    hdr=Path(inc)/'cutlass/detail/sm103_blockscaled_layout.hpp'
    assert hashlib.sha256(hdr.read_bytes()).hexdigest()=='93361bd8264d5856cf8fdff08643bf56564a2deda2a54f7e5b4d39209e611982'
    run(['g++','-std=c++17','-I'+inc,'-I/usr/local/cuda/include','-I/usr/local/cuda/include/cccl',str(d/'audit3b_scale.cc'),'-o',str(scratch/'layout')],check=True)
    for k,l in [(96,2),(144,3),(17,3),(192,2)]:
        print(run([str(scratch/'layout'),str(k),str(l)],check=True,capture_output=True,text=True).stdout,end='')
        print(run([sys.executable,str(wiki/'examples/layout/scale_layout.py'),'--k',str(k),'--batches',str(l)],capture_output=True,text=True).stdout.strip()[:460])
