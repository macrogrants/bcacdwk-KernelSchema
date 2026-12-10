from r16_b2_core import *
from r16_b2_control_archive import save_object
from concurrent.futures import ThreadPoolExecutor
cases={
'stmatrix-x1':'stmatrix.sync.aligned.x1.m8n8.shared.b16 [%r0], {%r1};',
'ldmatrix-x1':'ldmatrix.sync.aligned.m8n8.x1.shared.b16 {%r1}, [%r0];',
'setmaxnreg-128':'setmaxnreg.inc.sync.aligned.u32 128;',
'setmaxnreg-255':'setmaxnreg.inc.sync.aligned.u32 255;',
'cluster-rank':'mov.u32 %r1, %cluster_ctarank;',
'wait-parity':'mbarrier.try_wait.parity.shared::cta.b64 %p, [%r0], %r1;',
'cp-ca4':'cp.async.ca.shared.global [%r0], [%rd0], 4; cp.async.commit_group; cp.async.wait_group 0;',
'cp-cg4':'cp.async.cg.shared.global [%r0], [%rd0], 4; cp.async.commit_group; cp.async.wait_group 0;',
'cp-cg16':'cp.async.cg.shared.global [%r0], [%rd0], 16; cp.async.commit_group; cp.async.wait_group 0;',
'bare-tcgen-commit':'tcgen05.commit.cta_group::1;',
'tcgen-wait-load':'tcgen05.wait::ld.sync.aligned;',
'cta-reduce':'bar.red.popc.u32 %r1, 1, %p;',
'lop3':'lop3.b32 %r1, %r1, %r2, %r3, 0x96;',
'bad-store-vector':'st.global.v4.u32 [%rd0], {%r0,%r1};',
}
def trial(v):
    arch,n=v;ptxas='/usr/local/cuda/bin/ptxas';src='.version 8.8\n.target '+arch+'\n.address_size 64\n.visible .entry trial(.param .u64 addr){\n.shared .align 16 .b8 scratch[1024]; .reg .u32 %r<4>; .reg .u64 %rd<2>; .reg .pred %p;\nld.param.u64 %rd0,[addr]; mov.u32 %r0, scratch; mov.u32 %r1,%tid.x; mov.u32 %r2,1; mov.u32 %r3,2; setp.eq.u32 %p,%r0,%r1;\n'+cases[n]+'\nst.global.u32 [%rd0], %r1; ret; }\n'
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/'trial.ptx';o=Path(t)/'trial.cubin';p.write_text(src);res=subprocess.run([ptxas,'-arch='+arch,str(p),'-o',str(o)],capture_output=True,text=True)
        sass= subprocess.check_output(['/usr/local/cuda/bin/cuobjdump','--dump-sass',o],text=True) if res.returncode==0 else ''
        save_object('old-selectors',arch,n,p,o,sass,res.stderr)
        ops=','.join(dict.fromkeys(re.findall(r'/\*[0-9a-f]{4,}\*/\s+(?:@!?P\w+\s+)?([A-Z][A-Z0-9_.]+)',sass)));diagnostic=bounded(res.stderr.replace(str(p),'trial.ptx'))
        return n,arch,res.returncode,hash_text(src),cases[n],ops,diagnostic,hashlib.sha256(o.read_bytes()).hexdigest() if o.exists() else ''
def bounded(s):return ' '.join(s.split())
def run():
    arch=['sm_75','sm_80','sm_90','sm_90a','sm_100a','sm_103a','sm_120a']
    with ThreadPoolExecutor(5) as pool:out=list(pool.map(trial,((a,n) for n in cases for a in arch)))
    dump('r16_b2_old_ptx_controls.tsv','test target exit source_sha256 tested_instruction sass_opcodes diagnostics cubin_sha256',out);print(len(out),Counter(x[2] for x in out))
if __name__=='__main__':run()
