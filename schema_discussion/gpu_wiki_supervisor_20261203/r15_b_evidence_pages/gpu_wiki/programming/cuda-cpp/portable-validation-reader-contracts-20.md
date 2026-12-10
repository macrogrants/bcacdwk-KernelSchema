# PORTABLE · 调用与编译的必要条件（20）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ee982a7e7a6bab"></a> `residual_in.shape != input.shape`。当 `residual_in.shape` 不等于 `input.shape` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L638)

<a id="read-950bcf200614fc"></a> `residual_out.device != device`。当 `residual_out.device` 不等于 `device` 成立时，拒绝或抛错。 [__init__.py 第 979 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L979)

<a id="read-d00e13a71e6519"></a> `residual_out.dtype != torch.bfloat16`。当 `residual_out.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [__init__.py 第 977 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L977)

<a id="read-49fbd33d7d2e59"></a> `residual_out.shape != input.shape`。当 `residual_out.shape` 不等于 `input.shape` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L654)

<a id="read-ce5a7e7069c0e2"></a> `residual_out.shape != input.shape`。当 `residual_out.shape` 不等于 `input.shape` 成立时，拒绝或抛错。 [__init__.py 第 972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L972)

<a id="read-6ab99c5bd2ae72"></a> `resolved_archive_file is None`。当 `resolved_archive_file` 对象是 `None` 成立时，拒绝或抛错。 [pretrained.py 第 56 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/utils/pretrained.py#L56)

<a id="read-79c88496a92178"></a> `resolved_archive_file is None`。当 `resolved_archive_file` 对象是 `None` 成立时，拒绝或抛错。 [pretrained.py 第 56 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/pretrained.py#L56)

<a id="read-ffcd782bbfdf7d"></a> `role not in WORKSPACE_LAYOUTS`。当 `role` 不属于 `WORKSPACE_LAYOUTS` 成立时，拒绝或抛错。 [campaign.py 第 240 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/campaign.py#L240)

<a id="read-b8e8fd345c0ecb"></a> `routing_replay_out.dtype != torch.int16`。当 `routing_replay_out.dtype` 不等于 `torch.int16` 成立时，拒绝或抛错。 [fused_routing_dsv3.py 第 47 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/fused_routing_dsv3.py#L47)

<a id="read-bbe5c4424c5ded"></a> `routing_replay_out.dtype != torch.int16`。当 `routing_replay_out.dtype` 不等于 `torch.int16` 成立时，拒绝或抛错。 [core.py 第 2754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L2754)

<a id="read-4120600a1ed00c"></a> `routing_replay_out.ndim != 2`。当 `routing_replay_out.ndim` 不等于 `2` 成立时，拒绝或抛错。 [core.py 第 2758 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L2758)

<a id="read-d11717454f7026"></a> `routing_replay_out.shape[0] < num_tokens or routing_replay_out.shape[1] != topk`。当 （`routing_replay_out.shape[0]` 小于 `num_tokens`） 或 （`routing_replay_out.shape[1]` 不等于 `topk`） 成立时，拒绝或抛错。 [fused_routing_dsv3.py 第 51 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/fused_routing_dsv3.py#L51)

<a id="read-15f977f7daf6be"></a> `routing_replay_out.shape[1] != top_k`。当 `routing_replay_out.shape[1]` 不等于 `top_k` 成立时，拒绝或抛错。 [core.py 第 2762 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L2762)

<a id="read-3e8d70f9a61db6"></a> `s.dtype != r.dtype`。当 `s.dtype` 不等于 `r.dtype` 成立时，拒绝或抛错。 [communicator.py 第 1877 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L1877)

<a id="read-cd92b437d8dae3"></a> `s.dtype != r.dtype`。当 `s.dtype` 不等于 `r.dtype` 成立时，拒绝或抛错。 [communicator.py 第 1947 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L1947)

<a id="read-374d38fce969bc"></a> `s.dtype != r.dtype`。当 `s.dtype` 不等于 `r.dtype` 成立时，拒绝或抛错。 [communicator.py 第 2050 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L2050)

<a id="read-250aee09b21ad5"></a> `s.dtype != r.dtype`。当 `s.dtype` 不等于 `r.dtype` 成立时，拒绝或抛错。 [communicator.py 第 2108 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L2108)

<a id="read-5318dae5063a04"></a> `s.dtype != r.dtype`。当 `s.dtype` 不等于 `r.dtype` 成立时，拒绝或抛错。 [communicator.py 第 2249 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L2249)

<a id="read-05917062e56117"></a> `scale < 0.5 or scale > 10.0`。当 （`scale` 小于 `0.5`） 或 （`scale` 大于 `10.0`） 成立时，返回预设值。 [test_mm_mxfp8.py 第 24 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L24)

<a id="read-e15c9380b0c954"></a> `scale is None`。当 `scale` 对象是 `None` 成立时，转到局部返回分支。 [prefill.py 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L96)

<a id="read-351742e5acf96e"></a> `scale.dtype != torch.float8_e4m3fn`。当 `scale.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [utils.py 第 759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L759)

<a id="read-a195ecdcd0defe"></a> `scale.shape[0] % 128 != 0`。当 `scale.shape[0] % 128` 不等于 `0` 成立时，拒绝或抛错。 [utils.py 第 761 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L761)

<a id="read-075714ed7bed98"></a> `scale_cuda.shape != scale_cute.shape`。当 `scale_cuda.shape` 不等于 `scale_cute.shape` 成立时，转到局部返回分支。 [bench_mxfp4_quantize_backend_comparison.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L132)

<a id="read-88e52d0f28b825"></a> `scale_cuda.shape != scale_cute.shape`。当 `scale_cuda.shape` 不等于 `scale_cute.shape` 成立时，转到局部返回分支。 [bench_nvfp4_quantize_backend_comparison.py 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L169)

<a id="read-fefd84cbb485fa"></a> `scale_cuda.shape != scale_cute.shape`。当 `scale_cuda.shape` 不等于 `scale_cute.shape` 成立时，转到局部返回分支。 [bench_mxfp8_quantize_backend_comparison.py 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L102)

<a id="read-2abcd967df96cf"></a> `scale_out is None`。当 `scale_out` 对象是 `None` 成立时，拒绝或抛错。 [allreduce.py 第 792 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L792)

<a id="read-61a5dd480c4709"></a> `scale_out.dtype != torch.float8_e4m3fn`。当 `scale_out.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 732 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L732)

<a id="read-0a95f3e2d69644"></a> `scale_out.dtype != torch.int32`。当 `scale_out.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [allreduce.py 第 812 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L812)

<a id="read-97ed0b9c1d4c52"></a> `scale_out.numel() < expected_scale_out_numel`。当 `scale_out.numel()` 小于 `expected_scale_out_numel` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L728)

<a id="read-6f002550f8e71a"></a> `scale_out.shape != expected_shape`。当 `scale_out.shape` 不等于 `expected_shape` 成立时，拒绝或抛错。 [allreduce.py 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L804)

<a id="read-6a780584ebd3d9"></a> `scale_out.stride() != expected_stride`。当 `scale_out.stride()` 不等于 `expected_stride` 成立时，拒绝或抛错。 [allreduce.py 第 808 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L808)

<a id="read-f3706feb45b050"></a> `scale_start_index + data.shape[0] > scale.shape[0]`。当 `scale_start_index + data.shape[0]` 大于 `scale.shape[0]` 成立时，拒绝或抛错。 [utils.py 第 770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L770)

<a id="read-c0ab6411c25ec9"></a> `scale_start_index < 0 or scale_start_index >= scale.shape[0]`。当 （`scale_start_index` 小于 `0`） 或 （`scale_start_index` 至少为 `scale.shape[0]`） 成立时，拒绝或抛错。 [utils.py 第 765 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L765)

<a id="read-41a0afd9d6cfdd"></a> `scales.dim() != 3`。当 `scales.dim()` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L731)

<a id="read-13e50523d98151"></a> `scales.dtype != torch.uint8`。当 `scales.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [core.py 第 735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L735)

<a id="read-07155e47b1fe4e"></a> `sd.time_since_epoch() == days{-10957 + 29}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{-10957 + 29}`。 [op_local_days.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/op_local_days.pass.cpp#L51)

<a id="read-ad4d36e075a95d"></a> `sd.time_since_epoch() == days{-10957 + 29}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{-10957 + 29}`。 [op_sys_days.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/op_sys_days.pass.cpp#L54)

<a id="read-eb08b1cba0c24b"></a> `sd.time_since_epoch() == days{-10957}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{-10957}`。 [op.sys_days.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.sys_days.pass.cpp#L63)

<a id="read-5baa38fe46edd7"></a> `sd.time_since_epoch() == days{-10957}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{-10957}`。 [op.local_days.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.local_days.pass.cpp#L63)

<a id="read-c2d2bf0c32a371"></a> `sd.time_since_epoch() == days{-10958 + 29}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{-10958 + 29}`。 [op_sys_days.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/op_sys_days.pass.cpp#L55)

<a id="read-57478380ac0747"></a> `sd.time_since_epoch() == days{0}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{0}`。 [op.sys_days.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.sys_days.pass.cpp#L45)

<a id="read-f2a66415bbb3b9"></a> `sd.time_since_epoch() == days{0}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{0}`。 [op.local_days.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.local_days.pass.cpp#L45)

<a id="read-edded519962ab2"></a> `sd.time_since_epoch() == days{10957 + 24}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{10957 + 24}`。 [op_sys_days.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/op_sys_days.pass.cpp#L48)

<a id="read-602f9c94100a77"></a> `sd.time_since_epoch() == days{10957 + 30}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{10957 + 30}`。 [op_local_days.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/op_local_days.pass.cpp#L44)

<a id="read-7f064a8a72d803"></a> `sd.time_since_epoch() == days{10957 + 30}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{10957 + 30}`。 [op_sys_days.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/op_sys_days.pass.cpp#L47)

<a id="read-3c72fcb983b22b"></a> `sd.time_since_epoch() == days{10957 + 32}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{10957 + 32}`。 [op.sys_days.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.sys_days.pass.cpp#L53)

<a id="read-e02bb1b0215ece"></a> `sd.time_since_epoch() == days{10957 + 32}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{10957 + 32}`。 [op.local_days.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwd/time.cal.ymwd.members/op.local_days.pass.cpp#L53)

<a id="read-b1085e47f03415"></a> `sd.time_since_epoch() == days{26}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{26}`。 [op_sys_days.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymwdlast/time.cal.ymwdlast.members/op_sys_days.pass.cpp#L41)

<a id="read-2ee5aee99f48ca"></a> `sd.time_since_epoch() == days{30}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{30}`。 [op_local_days.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/op_local_days.pass.cpp#L37)

<a id="read-1f56aca37ff200"></a> `sd.time_since_epoch() == days{30}`。该模板的必要谓词：`sd.time_since_epoch()` 必须等于 `days{30}`。 [op_sys_days.pass.cpp 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/op_sys_days.pass.cpp#L40)

<a id="read-dd9562cd4c02cb"></a> `segment.kv_cache.device != device`。当 `segment.kv_cache.device` 不等于 `device` 成立时，拒绝或抛错。 [_core.py 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L268)

<a id="read-d413a9711fd171"></a> `self._datatype not in _dtype_to_numpy`。当 `self._datatype` 不属于 `_dtype_to_numpy` 成立时，拒绝或抛错。 [typing.py 第 261 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/typing.py#L261)

<a id="read-46bd1a10952e00"></a> `self._kv_layout == <literal>`。当 `self._kv_layout` 等于 `'HND'` 成立时，拒绝或抛错。 [prefill.py 第 3137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3137)

<a id="read-787841675a40a0"></a> `self._temp_storage_alignment is None`。当 `self._temp_storage_alignment` 对象是 `None` 成立时，拒绝或抛错。 [_types.py 第 623 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/_types.py#L623)

<a id="read-c241ce43e990e8"></a> `self.arch > 100`。当 `self.arch` 大于 `100` 成立时，拒绝或抛错。 [generate_kernels.py 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L203)

<a id="read-4c4483d2b880b3"></a> `self.arch >= 90`。当 `self.arch` 至少为 `90` 成立时，转到局部返回分支。 [generate_kernels.py 第 201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L201)

<a id="read-37028b2fd116ae"></a> `self.emission_type == EmissionType.Device`。当 `self.emission_type` 等于 `EmissionType.Device` 成立时，拒绝或抛错。 [gemm_operation.py 第 1565 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1565)

<a id="read-64c2edc67a65ed"></a> `self.emission_type == EmissionType.Device`。当 `self.emission_type` 等于 `EmissionType.Device` 成立时，拒绝或抛错。 [gemm_operation.py 第 1565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1565)

<a id="read-0bd5def44248c4"></a> `self.emission_type == EmissionType.Device`。当 `self.emission_type` 等于 `EmissionType.Device` 成立时，拒绝或抛错。 [gemm_operation.py 第 1558 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1558)

<a id="read-03db2745eb6e63"></a> `self.execution_capabilities is None`。当 `self.execution_capabilities` 对象是 `None` 成立时，拒绝或抛错。 [gateway_command.py 第 37 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_command.py#L37)

<a id="read-2475b516bafc2f"></a> `self.execution_capabilities is None`。当 `self.execution_capabilities` 对象是 `None` 成立时，拒绝或抛错。 [gateway_command.py 第 141 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_command.py#L141)

<a id="read-d23fded62f3998"></a> `self.execution_capabilities is None`。当 `self.execution_capabilities` 对象是 `None` 成立时，拒绝或抛错。 [gateway_command.py 第 220 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_command.py#L220)

<a id="read-ac7df898a99a67"></a> `self.expose_evaluator_shapes`。当 `self.expose_evaluator_shapes` 成立时，返回 None。 [campaign.py 第 238 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/campaign.py#L238)

<a id="read-0a84618dbdbe73"></a> `self.fp8_quantization_type != QuantMode.FP8_BLOCK_SCALE_MXFP8`。当 `self.fp8_quantization_type` 不等于 `QuantMode.FP8_BLOCK_SCALE_MXFP8` 成立时，拒绝或抛错。 [trtllm_gen_fused_moe_utils.py 第 1255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1255)

<a id="read-8f6c3224111252"></a> `self.fp8_quantization_type == QuantMode.FP8_BLOCK_SCALE_DEEPSEEK`。当 `self.fp8_quantization_type` 等于 `QuantMode.FP8_BLOCK_SCALE_DEEPSEEK` 成立时，转到局部返回分支。 [trtllm_gen_fused_moe_utils.py 第 1327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1327)

<a id="read-6c6a930c304acb"></a> `self.fp8_quantization_type == QuantMode.FP8_BLOCK_SCALE_MXFP8`。当 `self.fp8_quantization_type` 等于 `QuantMode.FP8_BLOCK_SCALE_MXFP8` 成立时，转到局部返回分支。 [trtllm_gen_fused_moe_utils.py 第 1329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1329)

<a id="read-dbae539c117ac3"></a> `self.layout_C == LayoutType.TensorNC32HW32`。当 `self.layout_C` 等于 `LayoutType.TensorNC32HW32` 成立时，拒绝或抛错。 [conv2d_operation.py 第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/conv2d_operation.py#L118)

<a id="read-0bcf33cb0d672b"></a> `self.layout_C == LayoutType.TensorNC32HW32`。当 `self.layout_C` 等于 `LayoutType.TensorNC32HW32` 成立时，拒绝或抛错。 [conv2d_operation.py 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/conv2d_operation.py#L118)

<a id="read-d7c8c6d3ab7a49"></a> `self.layout_C == LayoutType.TensorNC32HW32`。当 `self.layout_C` 等于 `LayoutType.TensorNC32HW32` 成立时，拒绝或抛错。 [conv2d_operation.py 第 116 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/conv2d_operation.py#L116)

<a id="read-3c7af24a4c9b7b"></a> `self.minimum_compute_capability >= 90`。当 `self.minimum_compute_capability` 至少为 `90` 成立时，转到局部返回分支。 [library.py 第 1120 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1120)

<a id="read-953e7cf50b7b45"></a> `self.minimum_compute_capability >= 90`。当 `self.minimum_compute_capability` 至少为 `90` 成立时，转到局部返回分支。 [library.py 第 1377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1377)

<a id="read-2c3db1a92ea12a"></a> `self.minimum_compute_capability >= 90`。当 `self.minimum_compute_capability` 至少为 `90` 成立时，转到局部返回分支。 [library.py 第 1462 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1462)

<a id="read-6c0c16722f5bcd"></a> `self.minimum_compute_capability >= 90`。当 `self.minimum_compute_capability` 至少为 `90` 成立时，转到局部返回分支。 [library.py 第 1462 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1462)

<a id="read-b0b61fddefeb65"></a> `self.minimum_compute_capability >= 90`。当 `self.minimum_compute_capability` 至少为 `90` 成立时，转到局部返回分支。 [library.py 第 1486 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1486)

<a id="read-8d2bbc9c6f0ae2"></a> `self.minimum_compute_capability >= 90`。当 `self.minimum_compute_capability` 至少为 `90` 成立时，转到局部返回分支。 [cutlass_library.py 第 1284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L1284)

<a id="read-a583ea11d6f802"></a> `self.operation.precompute_mode == SchedulerMode.Device`。当 `self.operation.precompute_mode` 等于 `SchedulerMode.Device` 成立时，返回 0。 [gemm_operation.py 第 1483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1483)

<a id="read-4f65e24a4e8bff"></a> `self.operation.precompute_mode == SchedulerMode.Device`。当 `self.operation.precompute_mode` 等于 `SchedulerMode.Device` 成立时，返回 0。 [gemm_operation.py 第 1483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1483)

<a id="read-e153904a69bb93"></a> `self.operation.precompute_mode == SchedulerMode.Device`。当 `self.operation.precompute_mode` 等于 `SchedulerMode.Device` 成立时，返回 0。 [gemm_operation.py 第 1476 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1476)

<a id="read-866e33e4d68e42"></a> `self.research_synchronization != <literal>`。当 `self.research_synchronization` 不等于 `'asynchronous'` 成立时，转到局部返回分支。 [journal.py 第 3714 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/host/journal.py#L3714)

<a id="read-b4a62b5adabf61"></a> `self.research_synchronization != <literal>`。当 `self.research_synchronization` 不等于 `'synchronous'` 成立时，返回 None。 [journal.py 第 3695 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/host/journal.py#L3695)

<a id="read-e23582ae69f51b"></a> `self.research_synchronization not in {<literal>, <literal>, <literal>}`。当 `self.research_synchronization` 不属于 `{'independent', 'synchronous', 'asynchronous'}` 成立时，拒绝或抛错。 [supervisor_runtime.py 第 203 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L203)

<a id="read-ff9b0d35264f9e"></a> `self.scaler is None`。当 `self.scaler` 对象是 `None` 成立时，转到局部返回分支。 [ddp_zero2.py 第 36 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/utils/ddp_zero2.py#L36)

<a id="read-c9b382b9148d9d"></a> `self.search is not None and (not isinstance(self.search, SearchOptions))`。当 （`self.search` 对象不同于 `None`） 且 （以下条件不成立（`isinstance(self.search, SearchOptions)`）） 成立时，拒绝或抛错。 [provider.py 第 58 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/provider.py#L58)

<a id="read-c55c3e294f49c7"></a> `self.tile_description.epilogue_schedule is None`。当 `self.tile_description.epilogue_schedule` 对象是 `None` 成立时，转到局部返回分支。 [gemm_operation.py 第 1700 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1700)

<a id="read-2ca025289bf4c8"></a> `self.tile_description.epilogue_schedule is None`。当 `self.tile_description.epilogue_schedule` 对象是 `None` 成立时，转到局部返回分支。 [gemm_operation.py 第 1700 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1700)

<a id="read-5aa5bf8ea6db0e"></a> `self.tile_description.epilogue_schedule is None`。当 `self.tile_description.epilogue_schedule` 对象是 `None` 成立时，转到局部返回分支。 [gemm_operation.py 第 1693 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1693)

<a id="read-12aa3e6cbc6d29"></a> `self.tile_description.kernel_schedule is None`。当 `self.tile_description.kernel_schedule` 对象是 `None` 成立时，转到局部返回分支。 [gemm_operation.py 第 1693 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1693)

<a id="read-05a6648c133f88"></a> `self.tile_description.kernel_schedule is None`。当 `self.tile_description.kernel_schedule` 对象是 `None` 成立时，转到局部返回分支。 [gemm_operation.py 第 1693 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1693)

<a id="read-7d4351ae514374"></a> `self.tile_description.kernel_schedule is None`。当 `self.tile_description.kernel_schedule` 对象是 `None` 成立时，转到局部返回分支。 [gemm_operation.py 第 1686 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1686)

<a id="read-1a00d43e1268dd"></a> `self.tile_description.math_instruction.element_a == self.A.element`。当 `self.tile_description.math_instruction.element_a` 等于 `self.A.element` 成立时，返回预设值。 [generator.py 第 1001 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1001)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
