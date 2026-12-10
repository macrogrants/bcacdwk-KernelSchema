import re,subprocess,tempfile,csv
from pathlib import Path
from opt09_b_trace_sources import H,D
F=H/'atrex-kernel-agent/reference-projects/flash-attention'
def extract(f,n):
    s=f.read_text();m=re.search(r'^void '+n+r'\([^\n]*\) \{',s,re.M);assert m,n
    return s[m.start():s.index('\n}',m.end())+2]
api=F/'hopper/flash_api.cpp';legacy=F/'csrc/flash_attn/flash_api.cpp'
for fname in ['run_mha_fwd_constexpr','run_mha_fwd','run_mha_fwd_combine','run_mha_bwd_constexpr']:
    assert extract(api,fname)==extract(F/'hopper/flash_api_stable.cpp',fname).replace('STD_TORCH_CHECK','TORCH_CHECK')
cc=''' 
#include <cassert>
#include <cstdio>
#include <stdexcept>
#include "static_switch.h"
using cudaStream_t=int;
struct Flash_fwd_params { bool is_fp32{},is_bf16{},is_e4m3{},is_causal{},is_local{}; int d{},dv{},d_rounded{},num_splits=1; };
using Flash_bwd_params=Flash_fwd_params;
namespace cutlass {struct half_t{static constexpr char tag='h';};struct bfloat16_t{static constexpr char tag='b';};struct float_e4m3_t{static constexpr char tag='e';};}
#define TORCH_CHECK(c,...) if (!(c)) throw std::runtime_error("build disabled")
template<typename T> char dtype(){if constexpr(std::is_same_v<T,float>)return 'f';else return T::tag;}
int width=-1,value=-1,arch=-1;char type='?',kind='?';
template<int A,class T,int Q,int V,int S,bool P,bool H,bool G> void run_mha_fwd_(Flash_fwd_params&,int){arch=A;type=dtype<T>();width=Q;value=V;kind='F';}
template<class T,class U,int V> void run_mha_fwd_combine_(Flash_fwd_params&,int,bool){static_assert(std::is_same_v<U,float>);value=V;type=dtype<T>();kind='C';}
template<int A,class T,int D,bool H> void run_mha_bwd_(Flash_bwd_params&,int){arch=A;type=dtype<T>();width=D;kind='B';}
'''
cc+='\ntemplate<int Arch,int Split,bool PagedKVNonTMA,bool PackGQA,bool Has_softcap>\n'+extract(api,'run_mha_fwd_constexpr')
cc+='\ntemplate<int Arch,bool Has_softcap>\n'+extract(api,'run_mha_bwd_constexpr')+'\n'+extract(api,'run_mha_fwd_combine')+'\n'
cc+='''namespace legacy {
#define FP16_SWITCH(cond, ...) [&]{using elem_type=cutlass::half_t;return __VA_ARGS__();}()
#undef HEADDIM_SWITCH
#define HEADDIM_SWITCH(cond, ...) [&]{constexpr int kHeadDim=64;return __VA_ARGS__();}()
template<class T,int D,bool C> void run_mha_fwd_(Flash_fwd_params&,int){kind='G';}
template<class T,int D,bool C> void run_mha_fwd_splitkv_dispatch(Flash_fwd_params&,int){kind='S';}
'''+extract(legacy,'run_mha_fwd')+'\n}\n'
cc+='''
int main(){
 Flash_fwd_params p;
 for(int a:{80,86,90})for(char dt:{'h','b','e'})for(int d:{32,64,65,96,97,128,129,192,193,256})for(int v:{32,64,65,96,128,129,256,257,512}){
 p.is_bf16=(dt=='b');p.is_e4m3=(dt=='e');p.d=d;p.dv=v;width=-1;value=-1;type='?';arch=-1;
 if(a==90)run_mha_fwd_constexpr<90,0,false,false,false>(p,0);else if(a==86)run_mha_fwd_constexpr<86,0,false,false,false>(p,0);else run_mha_fwd_constexpr<80,0,false,false,false>(p,0);
 std::printf("F %d %c %d %d %c %d %d %d\\n",a,dt,d,v,type,arch,width,value);
 }
 for(bool f:{false,true})for(bool b:{false,true})for(int v:{64,96}){p.is_fp32=f;p.is_bf16=b;p.dv=v;run_mha_fwd_combine(p,0);std::printf("C %d %d %d %c %d\\n",int(f),int(b),v,type,value);}
 for(bool b:{false,true})for(int d:{64,96,128,192,256}){p.is_bf16=b;p.d_rounded=d;type='?';width=-1;run_mha_bwd_constexpr<90,false>(p,0);std::printf("B %d %d %c %d\\n",int(b),d,type,width);}
 for(int n:{0,1,2})for(bool f:{false,true}){p.num_splits=n;legacy::run_mha_fwd(p,0,f);std::printf("L %d %d %c\\n",n,int(f),kind);}
}'''
table=D/'opt09_b_dispatch_tests.tsv'
with tempfile.TemporaryDirectory() as td,table.open('w') as ff:
    dest=Path(td);(dest/'main.cpp').write_text(cc);w=csv.writer(ff,delimiter='\t',lineterminator='\n');w.writerow(['build_macros','entry','inputs','observed','expected'])
    for disabled in [set(),{'HDIM64','HDIM96'},{'HDIMDIFF64','HDIMDIFF192'}]:
        flags=['-DFLASHATTENTION_DISABLE_'+x for x in sorted(disabled)]
        subprocess.run(['g++','-std=c++17','-I'+str(F/'hopper'),*flags,'main.cpp','-o','probe'],cwd=dest,check=True)
        for line in subprocess.check_output(['./probe'],cwd=dest,text=True).splitlines():
            k,*x=line.split()
            if k=='F':
                a,dt,d,v=int(x[0]),x[1],int(x[2]),int(x[3]);q=next(t for t in (64,96,128,192,256) if d<=t and 'HDIM'+str(t) not in disabled);p=q
                if a==90 and q==64 and dt!='e' and 'HDIMDIFF64' not in disabled:p=64 if v<=64 else 256 if v<=256 else 512
                if a==90 and q==192 and v<=128 and 'HDIMDIFF192' not in disabled:p=128
                b=4;expect=[dt,str(90 if dt=='e' else a),str(q),str(p)]
            elif k=='C':
                b=3;expect=['f' if x[0]=='1' else 'b' if x[1]=='1' else 'h','64' if int(x[2])<=64 else '128']
            elif k=='B':
                b=2;expect=['?' if 'HDIM'+x[1] in disabled else 'b' if x[0]=='1' else 'h','-1' if 'HDIM'+x[1] in disabled else x[1]]
            else:b=2;expect=['G' if int(x[0])<=1 and x[1]=='0' else 'S']
            assert x[b:]==expect,line
            w.writerow([','.join(sorted(disabled)) or 'all enabled',k,' '.join(x[:b]),' '.join(x[b:]),' '.join(expect)])
print(sum(1 for _ in table.open())-1,'actual host control-flow observations')
