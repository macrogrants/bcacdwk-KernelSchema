"""Cross-compile the fixed official example with fake tensor descriptors, without a device allocation or launch."""
import csv
import importlib.util
import os
import sys
from pathlib import Path

target=sys.argv[1];vs=int(sys.argv[2]);M=int(sys.argv[3]) if len(sys.argv)>3 else 128
os.environ['CUTE_DSL_ARCH']=target
os.environ['CUTE_DSL_KEEP_PTX']='1'
os.environ['CUTE_DSL_KEEP_CUBIN']='1'
os.environ['CUTE_DSL_DISABLE_FILE_CACHING']='1'
from cutlass import cute
import cutlass
from cutlass.cute.runtime import make_fake_compact_tensor as T, make_fake_stream
src=next((Path.home()/'gpu_wiki_collect_20261203/h3/nvidia/cutlass/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb').rglob('sm103_dense_blockscaled_gemm_persistent.py'))
spec=importlib.util.spec_from_file_location("r8_official_4_4",src);module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module)
G=module.Sm103BlockScaledPersistentDenseGemmKernel
ab=cutlass.Float4E2M1FN; sf=cutlass.Float8E8M0FNU if vs==32 else cutlass.Float8E4M3FN;c=cutlass.BFloat16
N,K,L=128,768,1;cluster=(2,1) if M==256 else (1,1)
out=Path.home()/'gpu_wiki_collect_20261203/h3/local/r8-sm103/dsl'/target/f"vs{vs}-m{M}"
out.mkdir(parents=True,exist_ok=True);os.chdir(out)
os.environ['CUTE_DSL_DUMP_DIR']=str(out)
check=G.can_implement
for name,options in {
 "base":(ab,sf,vs,c,(M,N),cluster,M,N,K,L,'k','k','n',False),
 "sf_e4m3_vs32":(ab,cutlass.Float8E4M3FN,32,c,(M,N),cluster,M,N,K,L,'k','k','n',False),
 "misaligned_k":(ab,sf,vs,c,(M,N),cluster,M,N,K-1,L,'k','k','n',False),
 "m256_odd_cluster":(ab,sf,vs,c,(256,N),(1,1),M,N,K,L,'k','k','n',False),
 "a_major_m":(ab,sf,vs,c,(M,N),cluster,M,N,K,L,'m','k','n',False),
}.items():
 print('gate',name,check(*options),flush=True)
a=T(ab,(M,K,L),stride_order=(1,0,2),assumed_align=16)
b=T(ab,(N,K,L),stride_order=(1,0,2),assumed_align=16)
# The example reconstructs physical scale layouts from its operand shapes and scale pointers.
# The stand-in flat buffers have enough space for ceil(K/VS/4)*4 scales per 128-row block.
def scales(rows):
 count=((rows+127)//128)*128*((K+4*vs-1)//(4*vs))*4
 return T(sf,(count,),assumed_align=16)
dest=T(c,(M,N,L),stride_order=(1,0,2),assumed_align=32)
fn=G(vs,(M,N),cluster,False)
obj=cute.compile[cute.KeepPTX,cute.KeepCUBIN,cute.GPUArch(target)](fn,a,b,scales(M),scales(N),dest,1,make_fake_stream())
print('COMPILED',type(obj).__name__,flush=True)
for k in ('ptx','cubin','artifacts'):
 v=getattr(obj,k,None)
 if isinstance(v,str) and '.version ' in v:(out/'retained.ptx').write_text(v)
 if isinstance(v,bytes) and v.startswith(b'\x7fELF'):(out/'retained.cubin').write_bytes(v)
 if v is not None:print('RETURNED',k,type(v).__name__)
