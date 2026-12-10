from r16_b2_core import *
from r16_b2_control_archive import save_object
from concurrent.futures import ThreadPoolExecutor
import struct
def rnd(x,f):return struct.unpack(f,struct.pack(f,x))[0]
def chain(xs,f):
    v=0.0
    for x in xs:v=rnd(v+rnd(x,f),f)
    return v
def asm(v):
    ar,ty,op=v;f='.f32' if ty=='f32' else '.b32';src=f""".version 8.8
.target {ar}
.address_size 64
.visible .entry probe(.param .u64 out,.param .u32 taddr){{
.reg .u64 p;
.reg .u32 a;
.reg {f} x,y,z;
ld.param.u64 p,[out]; ld.param.u32 a,[taddr];
tcgen05.ld.red.sync.aligned.32x32b.x2.{ty}.{op} {{x,y}}, z, [a];
tcgen05.wait::ld.sync.aligned;
st.global{f} [p], z;
ret;
}}
"""
    with tempfile.TemporaryDirectory() as t:
        b=Path(t);p=b/'probe.ptx';cu=b/'probe.cubin';p.write_text(src);proc=subprocess.run(['/usr/local/cuda/bin/ptxas','-arch='+ar,p,'-o',cu],capture_output=True,text=True);ops=''
        if cu.exists():
            sass=subprocess.check_output(['/usr/local/cuda/bin/cuobjdump','--dump-sass',cu],text=True);ops=' '.join(dict.fromkeys(re.findall(r'/\*[0-9a-f]{4,}\*/\s+(?:@\S+\s+)?([A-Z][A-Z0-9_.]+)',sass)))
        save_object('load-reduce',ar,ty+'-'+op,p,cu,sass if cu.exists() else '',proc.stderr)
        return ar,ty,op,proc.returncode,ops,proc.stderr.replace(str(p),'probe.ptx').strip(),hash_text(src),hashlib.sha256(cu.read_bytes()).hexdigest() if cu.exists() else ''
def run():
    with ThreadPoolExecutor(4) as e:rs=list(e.map(asm,((ar,ty,op) for ar in ('sm_90a','sm_100a','sm_103','sm_103f','sm_103a','sm_120a') for ty,op in (('f32','max'),('u32','min')))))
    dump('r16_b2_old3_ldred_builds.tsv','target dtype reduction exit cubin_opcodes diagnostic source_sha256 cubin_sha256',rs)
    from math import fsum
    def sums(xs,n):return chain([chain(xs[i:i+n],'e') for i in range(0,len(xs),n)],'f')
    xs=([1.0]*4096, [2048.,1.,-2048.]*1365+[1.0]);data=[]
    for name,ys in zip(('4096 个 1','重复 2048,1,-2048 后补 1'),xs):data.append((name,len(ys),fsum(ys),sums(ys,len(ys)),sums(ys,4),sums(ys,128),chain(ys,'f')))
    dump('r16_b2_old3_accumulation_controls.tsv','input count reference_sum half_each_add interval4_then_fp32 interval128_then_fp32 fp32_each_add',data)
    bytes0=2*16384*131072*4;print('QuACK example',bytes0/5.32e-3/1e12,bytes0/5.32e-3/3.35e12);print(data,[(x[0],x[1],x[3]) for x in rs])
if __name__=='__main__':run()
