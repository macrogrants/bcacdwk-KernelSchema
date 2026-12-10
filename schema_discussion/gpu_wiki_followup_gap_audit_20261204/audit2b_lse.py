"""Actual host buffer selection and return with a recorder in place of the CUDA launch."""
import ast, math, sys
from pathlib import Path
from typing import Optional, Sequence, Tuple
import torch

fi=Path(sys.argv[1])/"flashinfer"
def body(p):return ast.parse(p.read_text()).body
def compile_block(nodes,scope):exec(compile(ast.fix_missing_locations(ast.Module(nodes,[])),"<pinned>","exec"),scope)
ns=dict(torch=torch,math=math,Optional=Optional,Tuple=Tuple,Sequence=Sequence)
compile_block([x for x in body(fi/"utils.py") if getattr(x,"name","") in {"FP4Tensor","check_shape_dtype_device","round_up","ceil_div"}],ns)
fp4=ns["FP4Tensor"]
for m,fn,starts in [("prefill","trtllm_batch_context_with_kv_cache",4373),("decode","trtllm_batch_decode_with_kv_cache",2886)]:
    f,=[n for n in body(fi/(m+".py")) if getattr(n,"name","")==fn]
    blocks=[s for n in ast.walk(f) if isinstance(n,ast.If) for s in (n.body,n.orelse)]+[f.body]
    stages,=[s for s in blocks if any(x.lineno==starts for x in s)]
    out_branch,=[x for x in stages if isinstance(x,ast.If) and "out_dtype == 'nvfp4' or" in ast.unparse(x.test)]
    last=next(i for i,x in enumerate(stages) if x.lineno==starts)
    tail=stages[last:]
    # Keep the original call's last three arguments and omit inputs unrelated to LSE.
    call,=[s.value for s in tail if isinstance(s,ast.Expr) and isinstance(s.value,ast.Call) and ast.unparse(s.value.func)=="run_func"]
    assert [ast.unparse(x) for x in call.args[-3:]]==["lse","lse_stride_tokens","lse_stride_heads"]
    call.args=call.args[-3:]
    probe=ast.parse("def probe(query, out_dtype, out, o_sf_scale, o_sf_vec_size, lse, return_lse, run_func): pass").body[0]
    probe.body=[out_branch,*tail]
    compile_block([probe],ns)
    for dtype,fmt in [(torch.float16,None),(torch.float8_e4m3fn,"nvfp4")]:
        q=torch.empty((4,8,128),dtype=dtype)
        packed=torch.empty((4,8,64),dtype=torch.uint8)
        sf=torch.empty((128,64),dtype=torch.float8_e4m3fn)
        for use_old in (False,True):
            old=(fp4(packed,sf,124) if fmt else torch.empty_like(q)) if use_old else None
            for supply,want in [(False,False),(False,True),(True,False),(True,True)]:
                given=torch.full((8,4),float("nan")).T if supply else None
                args=[]
                def run(lse,st,sh):
                    args.extend((lse,st,sh))
                    if lse is not None:lse.fill_(7)
                ret=ns["probe"](q,None if use_old else fmt,old,300 if fmt else None,None,given,want,run)
                assert (isinstance(ret,tuple))==want
                out=ret[0] if want else ret
                assert args[1:]==([1,4] if supply else [8,1] if want else [0,0])
                assert (args[0] is None)==(not supply and not want)
                if supply:assert given is args[0] and given.eq(7).all()
                if want:assert ret[1] is args[0]
                if fmt:
                    assert out.data.dtype==torch.uint8 and out.scale.dtype==torch.float8_e4m3fn
                    assert out.scale_start_index==(124 if use_old else 0)
                    if use_old:assert old is not out and out.data is packed and out.scale is sf
                elif use_old:assert out is old
            print(m,str(dtype),"reuse" if use_old else "allocate","4 LSE states; recorder only")
    try:fp4(packed,sf,125)
    except ValueError:print(m,"T=4 start=125/128 rejected by constructor")
    else:raise AssertionError("bounds")
