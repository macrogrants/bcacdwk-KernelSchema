"""Run pinned host branches with CPU-only shape metadata. Pass reference-projects."""
from __future__ import annotations

import ast
import math
import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Optional, Sequence, Tuple

root = Path(sys.argv[1])
fi = root / "flashinfer" / "flashinfer"
fa = root / "flash-attention" / "flash_attn" / "cute"


def nodes(path):
    return ast.parse(path.read_text()).body


def execute(statements, scope):
    wrapper = ast.Module(body=statements, type_ignores=[])
    exec(compile(ast.fix_missing_locations(wrapper), "<pinned source>", "exec"), scope)


class Tensor:
    def __init__(self, shape, dtype, device="shape-only"):
        self.shape = tuple(shape)
        self.dtype = dtype
        self.device = device


t = SimpleNamespace(Tensor=Tensor, Size=tuple, uint8="uint8", float8_e4m3fn="e4m3", empty=Tensor)
scope = dict(torch=t, math=math, Optional=Optional, Tuple=Tuple, Sequence=Sequence)
ut = nodes(fi / "utils.py")
execute([x for x in ut if getattr(x, "name", "") in
         {"FP4Tensor", "ceil_div", "round_up", "check_shape_dtype_device"}], scope)
fp4 = scope["FP4Tensor"]
q = Tensor((3, 8, 128), t.float8_e4m3fn)
for module, routine in [("prefill", "trtllm_batch_context_with_kv_cache"),
                        ("decode", "trtllm_batch_decode_with_kv_cache")]:
    func = next(x for x in nodes(fi / (module + ".py")) if getattr(x, "name", "") == routine)
    branch = next(x for x in ast.walk(func) if isinstance(x, ast.If) and
                  "out_dtype == 'nvfp4' or" in ast.unparse(x.test)
                  and isinstance(x.body[0], ast.Assert))
    for name, supplied, fmt in [
        ("allocate", None, "nvfp4"),
        ("reuse_125", fp4(Tensor((3,8,64), t.uint8), Tensor((128,64), t.float8_e4m3fn), 125), None),
        ("reuse_126", fp4(Tensor((3,8,64), t.uint8), Tensor((256,64), t.float8_e4m3fn), 126), None),
        ("wrong_width", fp4(Tensor((3,8,64), t.uint8), Tensor((128,63), t.float8_e4m3fn), 0), None),
        ("raw_tensor", Tensor((3,8,64), t.uint8), "nvfp4"),
    ]:
        s = scope | dict(query=q, out=supplied, out_dtype=fmt, o_sf_vec_size=None, o_sf_scale=300)
        try:
            execute([branch], s)
        except ValueError as error:
            assert name in ("raw_tensor", "wrong_width")
            print(module, name, type(error).__name__)
        else:
            assert name not in ("raw_tensor", "wrong_width")
            assert s["out_dtype"] == "nvfp4" and s["out"].shape == (3,8,64)
            print(module, name, s["out"].shape, s["out_scale_factor"].shape,
                  s["o_sf_start_index"], "aliases" if supplied and s["out"] is supplied.data else "allocated")
try:
    fp4(Tensor((3,8,64), t.uint8), Tensor((128,64), t.float8_e4m3fn), 126)
except ValueError as error:
    print("FP4Tensor", str(error))
else:
    raise AssertionError("constructor missed a scale overrun")


def part(path, funcname):
    return next(x for x in nodes(path) if getattr(x, "name", "") == funcname)


bwd = part(fa / "interface.py", "_flash_attn_bwd")
norm = part(fa / "block_sparsity.py", "normalize_block_sparse_config_bwd")
for arch, sparse, disable, sk in [(103,None,False,257),(103,None,True,257),(103,(160,128),False,257),
                                   (103,(256,128),False,257)]:
    tensors = SimpleNamespace(block_size=sparse) if sparse else None
    s = dict(arch=arch, head_dim=128, head_dim_v=128, block_sparse_tensors=tensors,
             sparse_q=None, seqlen_q=257, seqlen_k=sk,
             utils=SimpleNamespace(_get_disable_2cta_default=lambda: disable))
    select = next(x for x in ast.walk(bwd) if isinstance(x,ast.If) and x.lineno == 1387)
    execute(select.orelse, s)
    execute([x for x in bwd.body if 1431 <= x.lineno <= 1432 or 1456 <= x.lineno <= 1462], s)
    result = "dense"
    if sparse:
        s.update(tensors=tensors, block_size=(s["m_block_size"],s["n_block_size"]))
        try:
            execute([x for x in norm.body if 595 <= x.lineno <= 608],s)
            result="sparse-size-pass"
        except ValueError as error:
            result=str(error)
    print("FA", arch, sparse, disable, s["m_block_size"], s["n_block_size"], s["cluster_size"],
          s["use_2cta_instrs"], "k_round",s["seqlen_k_rounded"],result)
