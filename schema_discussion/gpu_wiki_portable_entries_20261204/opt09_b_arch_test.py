from pathlib import Path
import csv,re,subprocess,tempfile
from opt09_b_trace_sources import D,W,H
FA=H/'atrex-kernel-agent/reference-projects/flash-attention';FI=FA.parent/'flashinfer';matrix=list(csv.DictReader((W/'programming/cuda-cpp/E50031-flashattention-specializations.tsv').open(),delimiter='\t'))
def function(f,n):
    s=f.read_text();m=re.search(r'^void '+n+r'\([^\n]*\) \{',s,re.M);return s[m.start():s.index('\n}',m.end())+2]
src=['#include <iostream>','#include <stdexcept>','#include "static_switch.h"','struct Flash_bwd_params {bool is_causal,is_local;}; using cudaStream_t=int;','template<int A,typename T,auto... X> void run_mha_bwd_dispatch(Flash_bwd_params&,int){ ((std::cout<<" "<<int(X)),...);std::cout<<"\\n";}']
for h in (64,96,128,192,256):
    src+=['template<int Arch,typename T,bool Has_softcap>',function(FA/'hopper/flash_bwd_launch_template.h','run_mha_bwd_hdim'+str(h))]
f=FI/'csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu'
src+=['struct Flash_fwd_params {int d;bool is_bf16;};','namespace cutlass{struct bfloat16_t{};struct half_t{}; struct float_e2m1_t{};template<class T>struct nv_float4_t{};}','namespace nvfp4_attention{template<class Q,int D, class O> void run_mha_fwd_(Flash_fwd_params&,int){std::cout<<D<<" "<<std::is_same_v<O,cutlass::bfloat16_t><<"\\n";}}','struct Error{template<class C>Error& operator<<(C){return *this;}~Error()noexcept(false){throw std::invalid_argument("head_dim");}};', '#define TVM_FFI_ICHECK(x) if(x){} else Error()', 'template<bool IsBF16>',function(f,'run_mha_fwd_dispatch_dtype'),function(f,'run_mha_fwd'),'int main(){']
for h in (64,96,128,192,256):
    for a in (80,86,89,90):
        for c,l in ((0,0),(1,0),(0,1)):
            for sc in (0,1):
                inp=f'{h} {a} {c} {l} {sc}';src.append('{Flash_bwd_params p{'+f'{c},{l}'+'};std::cout<<"B '+inp+'";run_mha_bwd_hdim'+f'{h}<{a},float,{sc}>(p,0);'+'}')
for d in (63,64,96,128,129):
    for b in (0,1):src.append('{Flash_fwd_params p{'+f'{d},{b}'+'};std::cout<<"N '+f'{d} {b}'+' ";try{run_mha_fwd(p,0);}catch(std::invalid_argument&){std::cout<<"reject\\n";}}')
src.append('}')
out=[]
with tempfile.TemporaryDirectory() as tmp:
    cwd=Path(tmp);(cwd/'probe.cpp').write_text('\n'.join(src));subprocess.run(['g++','-std=c++17','-I'+str(FA/'hopper'),'probe.cpp','-o','probe'],cwd=cwd,check=True)
    res=subprocess.check_output(['./probe'],cwd=cwd,text=True)
for l in res.splitlines():
    k,*x=l.split();x=list(x)
    if k=='B':
        h,a,c,loc,sc=map(int,x[:5]);env=dict(Arch=a,Is_causal=c,Is_local=loc,Has_softcap=sc)
        arr=[r for r in matrix if r['caller']=='run_mha_bwd_hdim'+str(h) and eval(re.sub(r'!(?!=)',' not ',r['selection'].replace('&&',' and ').replace('||',' or ')),{'__builtins__':{}},env)];assert len(arr)==1
        z=arr[0];vals=[env.get(op,{'true':1,'false':0}.get(op,op)) for op in z['template_operands_in_order'].split(', ')[2:]]
        assert list(map(str,vals))==x[5:],(z,l);out.append([k,' '.join(x[:5]),' '.join(x[5:]),z['source_at_declared_revision']])
    else:
        d,b=map(int,x[:2]);z=[v for v in matrix if v['caller'].startswith('FlashInfer SM120::') and re.search(r'params.d == (\d+)',v['selection'])[1]==str(d)]
        if z:assert x[2:]==[str(d),str(b)] and len(z)==1
        else:assert x[2:]==['reject']
        out.append([k,' '.join(x[:2]),' '.join(x[2:]),z[0]['source_at_declared_revision'] if z else 'head dimension rejected'])
with (D/'opt09_b_arch_tests.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['kind','(h,arch,causal,local,softcap) or (d,is_bf16)','observed ordered dispatch operands or rejection','source']);w.writerows(out)
print(len(out),'C++ branch / selector checks')
