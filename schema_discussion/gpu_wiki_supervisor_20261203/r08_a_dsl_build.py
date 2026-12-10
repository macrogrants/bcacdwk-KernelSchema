"""Execute R7's licensed CuTe DSL specimen with fake tensors; inspect artifacts from precisely that call."""
import os
import re
import sys
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from r08_a_build import DISC,ROOT,table,sha
def run(cfg):
    arch,vs,m=cfg
    p=ROOT/'dsl'/arch/f'vs{vs}-m{m}';p.mkdir(parents=True,exist_ok=True)
    setup=os.environ.copy();setup.update(PYTHONDONTWRITEBYTECODE='1',CUTE_DSL_ARCH=arch,CUTE_DSL_DUMP_DIR=str(p))
    out=subprocess.run([sys.argv[1],str(DISC/'r08_a_dsl_probe.py'),arch,str(vs),str(m)],capture_output=True,env=setup,text=True)
    log=out.stdout+out.stderr;(p/'build.log').write_text(log)
    base=[arch,vs,m,128,768,1,[x for x in log.splitlines() if x.startswith('gate ')],out.returncode]
    if out.returncode:
        return base+['','','','','','','',next((x.strip()[:400] for x in log.splitlines() if 'common.OpError:' in x),log.strip().splitlines()[-1]),str(p.relative_to(ROOT))]
    pt=list(p.glob('*.ptx'));cb=list(p.glob('*.cubin'))
    assert len(pt)==len(cb)==1 and 'COMPILED CudaDialectJitCompiledFunction' in log
    text=pt[0].read_text();sass=subprocess.check_output(['nvdisasm','-c',cb[0].name],cwd=p,text=True);(p/'disassembly.sass').write_text(sass)
    ptx=[f"L{i} "+x.strip() for i,x in enumerate(text.splitlines(),1) if 'tcgen05.mma.' in x]
    pcs=[x.strip() for x in sass.splitlines() if re.search(r'\bUTCOMMA(?:\.|\s)',x)]
    assert ptx and pcs
    return base+[",".join(x.strip() for x in text.splitlines() if x.strip().startswith((".version",".target")))," | ".join(ptx)," | ".join(pcs),sha(text.encode()),sha(cb[0].read_bytes()),sha(sass.encode()),sha((DISC/'r08_a_dsl_probe.py').read_bytes()),'same DSL compile emitted .ptx and .cubin; no launch, device data or numerics',str(p.relative_to(ROOT))]
if __name__=="__main__":
    jobs=[('sm_103a',32,128),('sm_103a',16,128),('sm_103a',32,256),('sm_103f',32,128),('sm_103',32,128)]
    with ThreadPoolExecutor(max_workers=3) as pool:rows=list(pool.map(run,jobs))
    table(DISC/'r08_a_dsl.tsv',['requested_target','scale_vector','M','N','K','L','example_gates','return_code','ptx_header','MMA_ptx_and_line','same_object_opcode_and_pc','ptx_sha256','cubin_sha256','disasm_sha256','test_sha256','stage_and_limit','archive_relative'],rows)
    pk=subprocess.check_output([sys.argv[1],'-c','import importlib.metadata as m; print("\\n".join(sorted(d.metadata["Name"]+"=="+d.version for d in m.distributions())))'],text=True)
    (ROOT/'dsl'/'versions.txt').write_text(pk)
