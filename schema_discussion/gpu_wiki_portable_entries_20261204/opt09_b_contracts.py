import ast,csv,re,types,warnings,collections
from pathlib import Path
import torch
from opt09_b_trace_sources import D,W,F,trace,original
from typing import Optional,Union
torch.set_num_threads(1)
obs=[]
def record(case,value):obs.append((case,str(value)))
def probe(f,ns,selected):
    nodes=[x for x in ast.parse(f.read_text()).body if isinstance(x,ast.FunctionDef) and x.name in selected]
    for x in nodes:x.decorator_list=[]
    assert len(nodes)==len(selected)
    exec(compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),str(f),'exec'),ns)
frames={}
for r in trace:
    src,api,n,f=original(r);s=(W/r['wiki']).read_text()
    piece=s.split('<a id="fi-trace-'+r['anchor']+'"></a>',1)[1]
    piece=re.split(r'\n<a id=|\n## 相关条目',piece,maxsplit=1)[0]
    assert piece.startswith('\n\n## '+src['name'])
    assert ('`'+api+'`') in piece
    code=piece.split('```python\n')[1].split('\n```')[0]
    node=ast.parse(code).body[0]
    assert node.name==n.name and [a.arg for a in node.args.args]==[a.arg for a in n.args.args if a.arg!='self']
    inp,out={},{}
    for role,name,desc in re.findall(r'^\| (输入|输出) \| (\w+) \| (.*?) \|$',piece,re.M):
        dst=inp if role=='输入' else out;assert name not in dst;dst[name]=desc
    for snapshot,group in [('inputs',inp),('outputs',out)]:
        assert group.keys()==src[snapshot].keys()
        for k,v in src[snapshot].items():
            expected='['+', '.join(v['shape'])+']' if v['shape'] is not None else 'shape:null'
            assert group[k].startswith(expected+' · '+v['dtype'])
    frames[src['name']]=src
record('92 anchor headings, real public signatures, 92 first I/O tables incl. dtype/shape',92)
def fn(code,name):
    ns={};exec(code,ns);return next(v for k,v in ns.items() if callable(v) and k.endswith(name))
def getref(name):return fn(frames[name]['reference'],'_reference')
quantref=getref('rmsnorm_quant_h7168');fusedref=getref('fused_add_rmsnorm_quant_h7168')
class Kernels:
    def rmsnorm_quant(self,out,x,w,s,eps,pdl):
        self.check(out,s);out.copy_(quantref(x,w,s))
    def fused_add_rmsnorm_quant(self,out,x,r,w,s,eps,pdl):
        self.check(out,s);q,rnew=fusedref(x,r,w,s);out.copy_(q);r.copy_(rnew)
    def check(self,out,s):
        assert s.shape==(1,) and s.is_contiguous() and s.dtype==torch.float32 and out.dtype==torch.float8_e4m3fn
    def softmax(self,work,logits,tensor,scalar,pdl):
        return getref('softmax_v32000')(logits,tensor if tensor is not None else scalar)
mod=Kernels();ns={'torch':torch,'warnings':warnings,'Optional':Optional,'Union':Union,'get_norm_module':lambda:mod,'_USE_CUDA_NORM':True,'get_sampling_module':lambda:mod,'_get_cache_buf':lambda *a:None}
probe(F/'flashinfer/norm/__init__.py',ns,{'rmsnorm_quant','fused_add_rmsnorm_quant','_normalize_scale_tensor'})
probe(F/'flashinfer/sampling.py',ns,{'_to_tensor_scalar_tuple','softmax'})
for name in ['rmsnorm_quant','fused_add_rmsnorm_quant']:
    s=frames[name+'_h7168'];ini=fn(s['init'],'_init');kw=ini(batch_size=2,device='cpu');x=kw['input'].clone()
    for scale in [torch.tensor(2.,dtype=torch.float64),torch.tensor([2.]),2.]:
        a={k:v.clone() for k,v in kw.items()};a['scale']=scale
        with warnings.catch_warnings():warnings.simplefilter('ignore',FutureWarning);ret=ns[name](**a,enable_pdl=False)
        assert ret is None and torch.equal(a['input'],x)
        vals= (fusedref(kw['input'],kw['residual'],kw['weight'],scale) if 'fused' in name else (quantref(kw['input'],kw['weight'],scale),))
        assert a['out'].dtype==torch.float8_e4m3fn and torch.equal(a['out'].view(torch.uint8),vals[0].view(torch.uint8))
        if len(vals)>1:assert torch.equal(a['residual'],vals[1])
    record(name+' original wrapper + actual init + CPU reference substituted at backend',str(a['out'].dtype)+'; out preallocated; None; residual_mutated='+str('fused' in name))
    try:ns[name](**{**kw,'scale':torch.tensor([1.,2.])},enable_pdl=False)
    except ValueError as ex:record(name+' per-row scale rejected',ex)
    else:raise AssertionError(name)
z=torch.tensor([[0.,2.],[0.,2.]]);r=ns['softmax'](z,torch.tensor([1.,2.]),enable_pdl=False)
assert torch.allclose(r[:,1],torch.tensor([.880797,.731059]),atol=1e-6)
record('per-row softmax (actual wrapper + CPU ref at backend)',r[:,1].tolist())
for k in ('_DISPATCH_CASE_FP8_E4M3','_DISPATCH_CASE_FP8_E5M2'):assert k in (F/'csrc/tvm_ffi_utils.h').read_text().split('#define DISPATCH_DLPACK_DTYPE_TO_CTYPE_FP8(',1)[1].split('#define',1)[0]
assert (F/'csrc/norm.cu').read_text().count('DISPATCH_DLPACK_DTYPE_TO_CTYPE_FP8(output.dtype()')==2
record('native FFI branches both quant entries','out dtype dispatch E4M3/E5M2 under compiled flags; CUDA source inspected')
def only_topk(a,k):idx=a.topk(k).indices;return idx,torch.ones(k)/k
test=torch.tensor([2.,1.,0.,-1.]);v,idx=test.topk(2)
default=test.softmax(-1)[idx];subset=v.softmax(-1);naive=default/default.sum();unif=only_topk(test,2)[1]
assert default.sum()<1 and torch.allclose(subset,naive) and not torch.allclose(unif,subset)
record('MoE defaults, subset softmax, full then renormalize, uniform',str([a.tolist() for a in (default,subset,naive,unif)]))
with (D/'opt09_b_contracts.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['case','observed']);w.writerows(obs)
print(*obs,sep='\n')
