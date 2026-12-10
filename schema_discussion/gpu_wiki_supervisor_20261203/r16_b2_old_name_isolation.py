from r16_b2_core import *
from r16_b2_control_archive import save_object
def run():
    nv='/usr/local/cuda/bin/';q="""extern "C" __global__ void prototype(float* out,const float* a,const float* b,int m,int n,int k){
int x=blockIdx.x*blockDim.x+threadIdx.x,y=blockIdx.y*blockDim.y+threadIdx.y;
if(x>=n||y>=m)return;
float acc=0;for(int j=0;j<k;++j)acc=__fmaf_rn(a[y*k+j],b[j*n+x],acc);out[y*n+x]=acc;
}""";out=[]
    with tempfile.TemporaryDirectory() as tmp:
        z=Path(tmp);p=z/'proto.cu';p.write_text(q)
        for arch in ['sm_100','sm_103a']:
            b=z/'proto.ptx';subprocess.run([nv+'nvcc','-O3','-arch='+arch,'--ptx',p,'-o',b],check=True);base=b.read_text();assert '.entry prototype(' in base
            for nm in ['gemm','cutlass_gemm','control_gemm']:
                sp=z/'in.ptx';cu=z/'a.cubin';s=base.replace('.entry prototype(','.entry '+nm+'(');assert s.replace('.entry '+nm+'(','.entry prototype(')==base;sp.write_text(s)
                subprocess.run([nv+'ptxas','-O3','-arch='+arch,sp,'-o',cu],check=True,capture_output=True)
                sass=subprocess.check_output([nv+'cuobjdump','--dump-sass',cu],text=True);parts=re.split(r'Function\s*:\s*(\S+)',sass);body=dict(zip(parts[1::2],parts[2::2]))[nm];inst=[r.strip() for r in body.splitlines() if re.match(r'\s*/\*[0-9a-f]{4,}\*/',r)];assert len(inst)>10
                save_object('entry-name',arch,nm,sp,cu,sass,'',q)
                out.append((arch,nm,hash_text(base),hash_text(s),cu.stat().st_size,len(inst),hash_text('\n'.join(inst)),hashlib.sha256(cu.read_bytes()).hexdigest()))
    dump('r16_b2_isolated_ptx_name_comparison.tsv','target entry single_ptx_sha256 input_sha256 cubin_bytes selected_sass_lines sass_sha256 cubin_sha256',out);print([(a,b,e,f,g[:12]) for a,b,c,d,e,f,g,h in out])
if __name__=='__main__':run()
