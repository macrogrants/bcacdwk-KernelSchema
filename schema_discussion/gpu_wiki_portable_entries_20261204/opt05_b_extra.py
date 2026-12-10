"""Direct CPU reference and CTA-path controls on artificial inputs; no device execution."""
from pathlib import Path
import runpy,torch,importlib.util
torch.set_num_threads(1)
W=Path.home()/'KernelSchema/kernel_wiki/aka-cuda-operators-20261030/operators'
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki/examples/operators'
def load(rel):
    return runpy.run_path(str(W/rel))
t=lambda x:torch.tensor(x,dtype=torch.int32)
for name,dtype in [('fmha_bf16',torch.bfloat16),('fmha_fp16',torch.float16)]:
    model=load('fmha/'+name+'/problem/reference.py')['Model']()
    q=torch.ones((1,1,1),dtype=dtype);k=torch.zeros((1,1,2,1),dtype=dtype);v=torch.tensor([2,6],dtype=dtype).reshape_as(k)
    for present in (False,True):
        for pair in (False,True):
            out=torch.full_like(q,float('nan'));lse=torch.full((1,1),float('nan')) if present else None
            got=model(q,(k,v),torch.empty(0),t([[0]]),t([2]),1,2,1.,1.,1,t([0,1]),t([0,2]),out=out,lse=lse,return_lse=pair,sinks=torch.tensor([0.]))
            assert (got[0] is out and got[1] is lse) if pair else got is out
            assert out.item()==(2.671875 if dtype==torch.bfloat16 else 2.666015625)
            assert lse is None or lse.item()==1.5849624872207642
            print(name,'present',present,'pair',pair,'out',out.item(),'lse',lse.item() if present else None)
mx=load('gemm/dense/mxfp4_gemm/problem/reference.py')['Model']()
def operand(n,first,next_):
    p=torch.tensor([first]*16+[next_]+[0]*111,dtype=torch.uint8).repeat(n,1)
    s=torch.tensor([1.,2.]+[1.]*6).repeat(n,1)
    return p,s
a,b=operand(129,0xa2,0x42),operand(128,0x22,0x52);a[0][-1,16]=0x62
d=torch.full((129,128),2.,dtype=torch.bfloat16);assert mx(a,b,d,c=d,alpha=.25) is None
assert torch.all(d[:-1]==9).item() and torch.all(d[-1]==15).item()
print('MXFP4 reference body',d[:-1].numel(),9,'tail',d[-1].numel(),15)
moe=load('moe/bf16_fused_moe/problem/reference.py')
l1=torch.zeros((2,16,4),dtype=torch.bfloat16);l1[:,0,:2]=torch.tensor([1.,.5]);l1[:,8,0]=1.
l2=torch.zeros((2,4,8),dtype=torch.bfloat16);l2[:,0,0]=1.5
y=torch.full((1,4),float('nan'),dtype=torch.bfloat16)
kw=dict(y=y,l1_weights=l1,l2_weights=l2,shared_l1_weights=None,shared_l2_weights=None,cumulative_local_expert_recv_stats=None,sym_buffer=torch.zeros(32*1024**2,dtype=torch.uint8),sym_buffer_ptrs=[0],rank_idx=0,num_max_tokens_per_rank=1,num_experts=2,num_topk=2,activation='swiglu',activation_clamp_opt=None,fast_math=False,activation_alpha=1.,activation_beta=0.)
x,_,idx,r=moe['views'](kw)
x[0,:2]=torch.tensor([1.,1/128]);idx[0]=torch.tensor([0,1])
for scores,expected,control,omitted in [((.05,.3),.384765625,.3828125,'round_hidden'),((.05,.35),.4375,.439453125,'round_fc2')]:
    r[0]=torch.tensor(scores)
    assert moe['Model']()(**kw) is None and y.tolist()==[[expected,0,0,0]]
    g=runpy.run_path(str(P/'moe_rounding.py'));out=[float('nan')];g['write_token'](out,scores,**{omitted:False});assert out==[control]
    print('MoE reference',scores,expected,'omit',omitted,control)
