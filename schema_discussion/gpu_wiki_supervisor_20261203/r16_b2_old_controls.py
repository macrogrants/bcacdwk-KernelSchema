from r16_b2_core import *
from math import ceil
from concurrent.futures import ThreadPoolExecutor
def compile_names(v):
    name,arch=v
    source='''extern "C" __global__ void KNAME(float *out, const float *a, const float *b, int m, int n, int k){
  int x=blockIdx.x*blockDim.x+threadIdx.x, y=blockIdx.y*blockDim.y+threadIdx.y;
  if(x>=n || y>=m)return;
  float acc=0.0f;
  for(int i=0;i<k;++i)acc=__fmaf_rn(a[y*k+i], b[i*n+x],acc);
  out[y*n+x]=acc;
}'''.replace('KNAME',name)
    with tempfile.TemporaryDirectory() as t:
        base=Path(t);p=base/'same.cu';p.write_text(source);ptx=base/'file.ptx';subprocess.run(['/usr/local/cuda/bin/nvcc','-O3','-arch='+arch,'--ptx',p,'-o',ptx],check=True,capture_output=True);normalized=ptx.read_text().replace(name,'KNAME');normptx=hash_text(normalized)
        f=base/'same.cubin';res=subprocess.run(['/usr/local/cuda/bin/nvcc','-O3','-arch='+arch,'--cubin',p,'-o',f],capture_output=True,text=True);assert res.returncode==0,res.stderr
        raw=subprocess.check_output(['/usr/local/cuda/bin/cuobjdump','--dump-sass',f],text=True)
        parts=re.split(r'Function\s*:\s*(\S+)',raw);symmap=dict(zip(parts[1::2],parts[2::2]));assert name in symmap;whole=raw;raw=symmap[name];ins=[re.sub(r'\s+',' ',l.partition('*/')[2].strip()) for l in raw.splitlines() if re.match(r'\s*/\*[a-f0-9]{4,}\*/',l)]
        assert len(ins)>12;return name,arch,hash_text(source),f.stat().st_size,len(ins),hash_text('\n'.join(ins)),hashlib.sha256(f.read_bytes()).hexdigest(),normptx,','.join(symmap),';'.join(sorted(set(re.findall(r'\b(?:FFMA|IMAD|LDG|STG|FADD|FMUL)[A-Z0-9_.]*',raw))))
def run():
    with ThreadPoolExecutor(4) as pool:out=list(pool.map(compile_names,((n,a) for a in ('sm_100','sm_103a') for n in ('gemm','cutlass_gemm','control_gemm'))))
    dump('r16_b2_old_symbol_control.tsv','kernel target source_sha256 cubin_bytes sass_count sass_instructions_and_encoding_sha256 cubin_sha256 normalized_ptx_sha256 module_symbols selected_operations',out)
    vals=[('FP32 transpose stride32',','.join(str((32*i)%32) for i in range(32))),('FP32 transpose stride33',','.join(str((33*i)%32) for i in range(32))),('FP16 col0 B128 banks',','.join(str((((128*i)^(((128*i)>>3)&0x70))//4)%32) for i in range(8))),('scalar tile register budget',str((40+2*232)*128)),('tile bytes H100',str((128+256)*64*2)),('whole-chip-bandwidth even-share cycles',str(round(49152/(3.35e12/132)*1.6e9,3))),('model stages from corrected cycles',str(ceil(49152/(3.35e12/132)*1.6e9/128)+1)),('Hopper per-thread storage FP32 / F16 input ideal AI',str(2*4096**3/(3*2*4096**2))),('swizzled read volume model ratio',str(4160/576)),('naive B200 utilization both waves',str(156/(2*148))),('phase 2 queue capacity savings',str(64-16)),('old-byteorder-example',(int(0x0123456789abcdef).to_bytes(8,'little').hex()))]
    dump('r16_b2_old_case_arithmetic.tsv','scenario result',vals);print(out)
if __name__=='__main__':run()
