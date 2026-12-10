import ast,sys
from pathlib import Path
from types import SimpleNamespace as N
from typing import Optional
from dataclasses import dataclass
from functools import lru_cache
src=Path(sys.argv[1])/"flash_attn/cute"
def body(p):return ast.parse(p.read_text()).body
def apply(nodes,scope):exec(compile(ast.fix_missing_locations(ast.Module(nodes,[])),"<pinned>","exec"),scope)
def get(p,name):return next(n for n in body(src/p) if getattr(n,"name","")==name)
f=get("interface.py","_flash_attn_bwd")
selector=next(n for n in ast.walk(f) if isinstance(n,ast.If) and n.lineno==1387)
sm90=get("interface.py","_tile_size_bwd_sm90")
cfg=next(x for x in body(src/"interface.py") if isinstance(x,ast.ClassDef) and x.name in ast.unparse(sm90))
config=next(n for n in ast.walk(f) if isinstance(n,ast.If) and ast.unparse(n.test)=="deterministic" and "dq_write_order is None" in ast.unparse(n))
norm=get("block_sparsity.py","normalize_block_sparse_config_bwd")
for arch in (90,103):
    for sparse in (None,160,256):
        for disable in (False,True):
            for sk in (256,257,385):
                bs=N(block_size=(sparse,128)) if sparse else None
                s=dict(dataclass=dataclass,lru_cache=lru_cache,Optional=Optional,arch=arch,head_dim=128,head_dim_v=128,causal=False,local=False,
                       block_sparse_tensors=bs,cu_seqlens_q=None,cu_seqlens_k=None,seqused_q=None,seqused_k=None,
                       sparse_q=sparse if arch==90 else None,seqlen_q=512,seqlen_k=sk,utils=N(_get_disable_2cta_default=lambda: disable))
                apply([cfg,sm90],s)
                apply([selector],s)
                apply([x for x in f.body if 1431<=x.lineno<=1432 or 1456<=x.lineno<=1462],s)
                state="dense"
                if sparse:
                    s.update(tensors=bs,block_size=(s["m_block_size"],s["n_block_size"]))
                    try:apply([x for x in norm.body if 595<=x.lineno<=608],s)
                    except ValueError:state="size rejected"
                    else:state="size passed"
                    assert (state=="size rejected")==(arch==103 and sparse==160)
                print(arch,sparse,disable,sk,s["m_block_size"],s["n_block_size"],s["cluster_size"],s["seqlen_k_rounded"],state)
for order,full,full_order,spt in [(None,None,None,None),(1,1,None,1),(1,None,None,None),(1,None,None,False)]:
    s=dict(deterministic=True,normalized_block_sparse_tensors=N(dq_write_order=order,full_block_cnt=full,dq_write_order_full=full_order,spt=spt))
    try:apply([config],s)
    except ValueError as e:print(str(e))
    else:assert spt is False;print("all required metadata present")
