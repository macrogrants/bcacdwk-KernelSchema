"""CPU storage check on the actual Python wrapper and a host stand-in for the CUDA kernel."""
import ast
import sys
from pathlib import Path
from typing import Optional
import torch


class HostMerge:
    @staticmethod
    def merge_state_in_place(v, s, other, other_s, mask):
        old = s.clone()
        merged = torch.logaddexp2(old, other_s)
        mask = mask[:, None]
        v.copy_(torch.where(mask[..., None],
                 torch.exp2(old - merged)[..., None] * v + torch.exp2(other_s - merged)[..., None] * other,
                 v))
        s.copy_(torch.where(mask, merged, s))


path = Path(sys.argv[1]) / "flashinfer" / "cascade.py"
fn = next(x for x in ast.parse(path.read_text()).body if getattr(x, "name", "") == "merge_state_in_place")
fn.decorator_list = []
scope = dict(torch=torch, get_cascade_module=lambda: HostMerge, Optional=Optional)
exec(compile(ast.Module([fn], []), str(path), "exec"), scope)
for dtype in (torch.float32, torch.bfloat16):
    s = torch.zeros((2, 32), dtype=dtype)
    v = torch.full((2, 32, 128), 2, dtype=torch.bfloat16)
    ret = scope["merge_state_in_place"](v, s, torch.full_like(v, 4),
                                        torch.ones_like(s), torch.tensor([True,False]))
    print(dtype, "return", ret, "v", v[:,0,0].tolist(), "s", s[:,0].tolist())
mask = torch.tensor([True, True, False, False])[::2]
as_consecutive_bytes = mask.as_strided(mask.shape, (1,))
print("mask stride", mask.stride(), "logical mask", mask.tolist(),
      "mask_ptr[pos] reads", as_consecutive_bytes.tolist())
