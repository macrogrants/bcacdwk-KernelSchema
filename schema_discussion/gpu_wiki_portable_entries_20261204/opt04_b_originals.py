"""Editorial audit only. Run with torch on CPU and explicitly supply read-only original references."""
import argparse
from hashlib import sha256
import importlib.util
from pathlib import Path
import torch

def load(path):
    spec = importlib.util.spec_from_file_location(path.parent.parent.name + path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("operator_dir", type=Path)
parser.add_argument("classifier", type=Path)
parser.add_argument("published_examples", type=Path)
args = parser.parse_args()
print("host torch", torch.__version__, "device=cpu")
torch.set_num_threads(1)
base = args.operator_dir
i32 = lambda values: torch.tensor(values, dtype=torch.int32)
for name, dtype, with_sink in (("fmha_bf16",torch.bfloat16,2.671875),("fmha_fp16",torch.float16,2.666015625)):
    path = base / "fmha" / name / "problem/reference.py"
    model = load(path).Model()
    print(name, "reference_sha256", sha256(path.read_bytes()).hexdigest())
    for sink, paired, expected_o, expected_lse in ((None,True,4.0,1.0),(0.0,False,with_sink,1.5849624872207642)):
        q = torch.ones((1,1,1), dtype=dtype)
        out, lse = torch.full_like(q,float('nan')),torch.full((1,1),float('nan'))
        k = torch.zeros((1,1,2,1),dtype=dtype)
        v = torch.tensor([2.,6.],dtype=dtype).reshape_as(k)
        got = model(q,(k,v),torch.empty(0),i32([[0]]),i32([2]),1,2,1.,1.,1,i32([0,1]),i32([0,2]),
                    out=out,lse=lse,return_lse=paired,sinks=None if sink is None else torch.tensor([sink]))
        assert (got[0] is out and got[1] is lse) if paired else got is out
        assert (out.item(),lse.item()) == (expected_o,expected_lse)
        print(name,"sink",sink,"return",("same pair" if paired else "same out"),"out",out.item(),"LSE",lse.item())

path = base / "fmha/fmha_fp8_per_token_head/problem/reference.py"
model = load(path).Model()
print("fp8_KV reference_sha256", sha256(path.read_bytes()).hexdigest())
for second, vscale, expected in ((0.,1.,4.),(0.,2.,7.),(-0.5,1.,3.5)):
    q = torch.ones((1,1,1),dtype=torch.bfloat16)
    out = torch.full_like(q,float('nan'))
    vals = lambda x,y: torch.tensor((x,y)).reshape(1,2,1,1).to(torch.float8_e4m3fn)
    kscale,vscales = torch.ones((1,2,1)),torch.tensor((1.,vscale)).reshape(1,2,1)
    got = model(q,vals(0,second),vals(2,6),out,i32([0,1]),1,i32([2]),2,1.,True,(-1,-1),i32([[0]]),
                0.,None,None,None,k_scale_cache=kscale,v_scale_cache=vscales,kv_quant_mode=3)
    assert got is None and out.item() == expected
    print("fp8_KV","second_K",second,"second_vscale",vscale,"out",out.item(),"return",got)

# The public signature accepts these options, but normalized() fixes them internally.
out.fill_(float('nan'))
got=model(q,vals(0,0),vals(2,6),out,i32([0,1]),1,i32([2]),2,1.,False,(0,0),i32([[0]]),
          0.,None,None,None,k_scale_cache=kscale,v_scale_cache=torch.ones_like(kscale),
          kv_quant_mode=3,sinks=torch.tensor([7.]))
assert got is None and out.item()==4.
print("fp8_KV supplied sink=7 causal=False window=(0,0) still produced",out.item(), "returned",got)
path = base / "moe/bf16_fused_moe/problem/reference.py"
ref = load(path)
print("moe reference_sha256",sha256(path.read_bytes()).hexdigest())
for scores, expected in (((.3,),.330078125), ((.3,.7),1.09375)):
    experts,hidden = len(scores),4
    y = torch.full((1,hidden),float('nan'),dtype=torch.bfloat16)
    l1 = torch.zeros((experts,16,hidden),dtype=torch.bfloat16)
    l1[:,0,:2] = torch.tensor([1.,.5])
    l1[:,8,0] = 1.
    l2 = torch.zeros((experts,hidden,8),dtype=torch.bfloat16)
    l2[:,0,0] = 1.5
    args_moe = dict(y=y,l1_weights=l1,l2_weights=l2,shared_l1_weights=None,shared_l2_weights=None,
                    cumulative_local_expert_recv_stats=None,sym_buffer=torch.zeros(32*1024**2,dtype=torch.uint8),
                    sym_buffer_ptrs=[0],rank_idx=0,num_max_tokens_per_rank=1,num_experts=experts,num_topk=len(scores),
                    activation="swiglu",activation_clamp_opt=None,fast_math=False,activation_alpha=1.,activation_beta=0.)
    x,_,ids,routes = ref.views(args_moe)
    x[0,:2] = torch.tensor([1.,1/128]); ids[0] = torch.arange(experts)
    routes[0] = torch.tensor(scores)
    got = ref.Model()(**args_moe)
    assert got is None and y[0].tolist() == [expected,0.,0.,0.]
    print("moe scores",scores,"y",y[0].tolist(),"returned",got)

ids.fill_(-1)
y.fill_(9)
assert ref.Model()(**args_moe) is None and y.eq(0).all()
print("MoE all negative routes replace old y with zeros",y[0].tolist())
path = base / "gemm/dense/mxfp4_gemm/problem/reference.py"
mx=load(path)
print("MXFP4 reference_sha256",sha256(path.read_bytes()).hexdigest())
ar = [0xa2]*16+[0x42]+[0]*111
br = [0x22]*16+[0x52]+[0]*111
ma,nb=129,128
a=(torch.tensor(ar,dtype=torch.uint8).repeat(ma,1),torch.tensor([1.,2.]+[1.]*6).repeat(ma,1))
b=(torch.tensor(br,dtype=torch.uint8).repeat(nb,1),torch.tensor([1.,2.]+[1.]*6).repeat(nb,1))
for alpha,alias,expected in ((None,False,28),(.5,False,14),(.5,True,15)):
    d=torch.ones((ma,nb),dtype=torch.bfloat16)
    got=mx.Model()(a,b,d,c=d if alias else None,alpha=alpha)
    assert got is None and (d==expected).all() and d.numel()==16512
    print("MXFP4",alpha,alias,expected,"all",d.numel())
# Make both axes observable at the legal outer shape: halve only the last A row's
# second K32 scale, double only the first B row's second K32 scale.
a[1][-1,1]=1
b[1][0,1]=4
d = torch.ones((ma,nb),dtype=torch.bfloat16)
mx.Model()(a,b,d)
assert d[0,0]==56 and d[0,-1]==28 and d[-1,0]==28 and d[-1,-1]==14
print("MXFP4 four corners with distinct scales", d[0,0].item(), d[0,-1].item(), d[-1,0].item(), d[-1,-1].item())
path = args.classifier
print("original classifier_sha256",sha256(path.read_bytes()).hexdigest())
orig = load(path)
ours = load(args.published_examples / "profiling/ncu_classifier.py")
for label, extra in (("fallback",{}),("C",dict(load_sectors=6,load_reqs=1)),("D",dict(store_bytes_per_sector=15)),
                     ("D equality",dict(store_bytes_per_sector=16)),("E/M",dict(long_scoreboard=4,dram_read=40)),
                     ("H",dict(short_scoreboard=3)),("G",dict(atom_sectors=1,lg_throttle=2)),
                     ("K",dict(regs=129)),("M",dict(long_scoreboard=2.5,dram_read=40)),
                     ("C equality",dict(load_sectors=5,load_reqs=1)),("H equality",dict(short_scoreboard=2))):
    raw = {ours.METRICS[k]:v for k,v in dict(sm=20,mem=40,**extra).items()}
    expected = [(row[0],row[2]) for row in orig.classify(raw)]
    assert ours.diagnose(raw)==expected
    print("threshold",label,expected)
