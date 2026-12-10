# PORTABLE · 读具名调用的输入（4）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-56675d04368cf4"></a> `NumStages`。此处 `NumStages` 的定义为 `4`。常数只在当前模板、文件和编译条件中有效。 [pipeline.md 第 132 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/pipeline.md#L132)

<a id="read-49e865667a4e72"></a> `WarpsInMmaM`。此处 `WarpsInMmaM` 的定义为 `4`。常数只在当前模板、文件和编译条件中有效。 [cutlass_3x_backwards_compatibility.md 第 423 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L423)

<a id="read-597b6055cd9fc4"></a> `WarpsInMmaM`。此处 `WarpsInMmaM` 的定义为 `4`。常数只在当前模板、文件和编译条件中有效。 [cutlass_3x_backwards_compatibility.md 第 421 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L421)

<a id="read-5a557e51f194c2"></a> `WarpsInMmaM`。此处 `WarpsInMmaM` 的定义为 `4`。常数只在当前模板、文件和编译条件中有效。 [cutlass_3x_backwards_compatibility.md 第 421 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L421)

<a id="read-7fe08c819dfc07"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xFFFFFFFF, active`。 [kernels.cuh 第 2187 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L2187)

<a id="read-f6ff5c834629de"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, lane_active && s2d_val != -1`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, rdma_lane_active && rdma_entry_valid`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0u, routed_to_expert`。 [hybrid_ep.cuh 第 1570 行等 8 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1570)

<a id="read-c3e38be625c7ba"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, problem_ending_tile <= this->tile_idx`。 [moe_problem_visitor.h 第 265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_problem_visitor.h#L265)

<a id="read-5b5924d00bfce1"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, problem_ending_tile <= this->tile_idx`。 [grouped_problem_visitor.h 第 305 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/grouped_problem_visitor.h#L305)

<a id="read-c63c7edfdd5251"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, problem_ending_tile <= this->tile_idx`。 [grouped_problem_visitor.h 第 305 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/grouped_problem_visitor.h#L305)

<a id="read-ab61f6b2bfb0f4"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, problem_ending_tile <= this->tile_idx`。 [grouped_problem_visitor.h 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/grouped_problem_visitor.h#L305)

<a id="read-5215a77e57bfa5"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `WARP_MASK, valid`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `WARP_MASK, finish`。 [ll128Proto.cuh 第 56 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/ll128Proto.cuh#L56)

<a id="read-770147a98cabce"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `member_mask, (pred_key != inclusive_output.key)`。 [warp_scan_shfl.cuh 第 597 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_scan_shfl.cuh#L597)

<a id="read-3236b28ad0a671"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `member_mask, flag`。 [warp_reduce_smem.cuh 第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_smem.cuh#L196)

<a id="read-89825204d1ea20"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `member_mask, flag`。 [warp_reduce_shfl.cuh 第 535 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_shfl.cuh#L535)

<a id="read-bc05d232c7dd48"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `ncclCoopGetLaneMask(coalesced), found`。 [core__funcs.h 第 178 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/core__funcs.h#L178)

<a id="read-61f96e69fa2937"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `want_mask, (value_j & LOOKBACK_GLOBAL_MASK) == 0`。 [agent_radix_sort_onesweep.cuh 第 302 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L302)

<a id="read-22246e4773de8e"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0U, laneId() == 0`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0U, xTileRowMax[i] != globalRowMax[i]`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0U, xTileRowMax[i] > globalRowMaxOld[i]`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0U, xTileRowMax[i] < globalRowMaxOld[i]`。 [mha.cu 第 2390 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2390)

<a id="read-199810577e4bcb"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0u, ((flags & RoleWaitRecv) && (flags & NetDeviceUnpack)) ? 1 : 0`。 [prims_simple.h 第 659 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_simple.h#L659)

<a id="read-0e097a18336f4b"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0u, hasWork`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0u, nWorks*(lane+1) <= nWarps`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0u, (lane+1)*nWarpPerWork <= wid`。 [sendrecv.h 第 89 行等 3 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/sendrecv.h#L89)

<a id="read-f979f5c5ca69cf"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `__c.real()`。 把 BF16 数值扩展为 FP32。实际传入 `__c.imag()`。 [nvbf16.h 第 241 行等 8 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__complex/nvbf16.h#L241)

<a id="read-0528010419a573"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `__float2bfloat16_rn(silu(g)) * u`。 把 BF16 数值扩展为 FP32。实际传入 `value`。 [activation.cu 第 58 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L58)

<a id="read-586b561e67428d"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `__hmax(localMax.x, localMax.y)`。 [fused_dit_layernorm.cuh 第 340 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L340)

<a id="read-53ba4b40924c06"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `__v`。 [cast.h 第 320 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__floating_point/cast.h#L320)

<a id="read-36af93f60ed604"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `__v`。 [sincos.h 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/sincos.h#L121)

<a id="read-046d670d5775a4"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `__x`。 [min_max.h 第 95 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/min_max.h#L95)

<a id="read-4ca50fe7a2885d"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `__x`。 [fma.h 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/fma.h#L107)

<a id="read-fefc124b4277bb"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `a.x`。 把 BF16 数值扩展为 FP32。实际传入 `a.y`。 把 BF16 数值扩展为 FP32。实际传入 `localMax.x`。 把 BF16 数值扩展为 FP32。实际传入 `max_single`。 [fp4_kv_quantization.cu 第 40 行等 6 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L40)

<a id="read-e08fa2a58b4bd5"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `a`。 把 BF16 数值扩展为 FP32。实际传入 `b`。 [vec_dtypes.cuh 第 76 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L76)

<a id="read-a83a3dbbbc05fa"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `bf16_ptr[i]`。 [dsv3_router_gemm.cuh 第 38 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L38)

<a id="read-dd55d5f33dfcd6"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `lhs`。 [comparison.h 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/c.math/comparison.h#L46)

<a id="read-4d0c1f09c21a1a"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `lhs`。 [agent_sub_warp_merge_sort.cuh 第 134 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L134)

<a id="read-db318ae3386bc9"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `max_level`。 把 BF16 数值扩展为 FP32。实际传入 `sample`。 [kernel_histogram.cuh 第 181 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_histogram.cuh#L181)

<a id="read-3d049b0e85ab76"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `q_src[i]`。 把 BF16 数值扩展为 FP32。实际传入 `q_src[i + kQKHeadDim / 2]`。 把 BF16 数值扩展为 FP32。实际传入 `k_src[i]`。 把 BF16 数值扩展为 FP32。实际传入 `k_src[i + kQKHeadDim / 2]`。 [rope.cu 第 238 行等 8 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L238)

<a id="read-28512cea962caa"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `reinterpret_cast<const __nv_bfloat16*>(attn_bias)[offset]`。 [prefill.cuh 第 430 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L430)

<a id="read-04edf685383dd3"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `sh_bias[tm - mib]`。 把 BF16 数值扩展为 FP32。实际传入 `sh_bias[tm + 8 - mib]`。 [tinygemm2.cu 第 385 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L385)

<a id="read-9bb632944f76fd"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `v[i]`。 [utils.cuh 第 94 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L94)

<a id="read-22b88804666a64"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `v[i]`。 把 BF16 数值扩展为 FP32。实际传入 `logits_batch[col]`。 [fused_sampler.cu 第 63 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L63)

<a id="read-b41526e2113d3e"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `v[i]`。 把 BF16 数值扩展为 FP32。实际传入 `row[col]`。 [fused_sampler_temperature.cu 第 50 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L50)

<a id="read-46e4a7f795786e"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [vllm_custom_all_reduce.cuh 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L110)

<a id="read-eb40d52cd0da93"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [trtllm_mnnvl_allreduce.cuh 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L126)

<a id="read-a3263b53f39cc3"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [cudaTypeUtils.cuh 第 379 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaTypeUtils.cuh#L379)

<a id="read-d36c733954c35b"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [trtllm_moe_allreduce_fusion.cuh 第 162 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L162)

<a id="read-a514a22a6b9fed"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [fuse_allreduce_rmsnorm_low_latency.h 第 103 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L103)

<a id="read-e5b6a4d0526793"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [trtllm_allreduce_fusion.cuh 第 164 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L164)

<a id="read-b40533821a0302"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [thread_search.cuh 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_search.cuh#L197)

<a id="read-ba9703b19be7ae"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [conversion.cuh 第 16 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L16)

<a id="read-fcec0d44be030e"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 [cudaTypeUtils.cuh 第 379 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaTypeUtils.cuh#L379)

<a id="read-c271938c84e75c"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `val`。 把 BF16 数值扩展为 FP32。实际传入 `sum`。 [block_all_reduce.cu 第 310 行等 4 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L310)

<a id="read-399f468c1f82b4"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x.elts()[0]`。 [vector__funcs.h 第 482 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L482)

<a id="read-23ad8d5f4ec8c4"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x[token_h + offset]`。 把 BF16 数值扩展为 FP32。实际传入 `residual[token_hc_h + 0 * static_cast<size_t>(H) + offset]`。 把 BF16 数值扩展为 FP32。实际传入 `residual[token_hc_h + 1 * static_cast<size_t>(H) + offset]`。 把 BF16 数值扩展为 FP32。实际传入 `residual[token_hc_h + 2 * static_cast<size_t>(H) + offset]`。 把 BF16 数值扩展为 FP32。实际传入 `residual[token_hc_h + 3 * static_cast<size_t>(H) + offset]`。 [mhc_post.cu 第 273 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L273)

<a id="read-4b8493904c8162"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x`。 [common.h 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.limits/limits/numeric.limits.members/common.h#L121)

<a id="read-46fe2cd3c6ae98"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x`。 [dtype_traits.cuh 第 42 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/dtype_traits.cuh#L42)

<a id="read-e76398e7c93ad3"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x`。 [api_log_stats.cu 第 47 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/api_log_stats.cu#L47)

<a id="read-de685199850ac5"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x`。 把 BF16 数值扩展为 FP32。实际传入 `a`。 把 BF16 数值扩展为 FP32。实际传入 `d`。 [cudaBf16Fallbacks.cuh 第 102 行等 8 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L102)

<a id="read-9ad0372086cb13"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x`。 把 BF16 数值扩展为 FP32。实际传入 `a`。 把 BF16 数值扩展为 FP32。实际传入 `d`。 [cudaBf16Fallbacks.cuh 第 102 行等 8 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L102)

<a id="read-10ba46524ed13c"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x`。 把 BF16 数值扩展为 FP32。实际传入 `val`。 把 BF16 数值扩展为 FP32。实际传入 `fromPack<__nv_bfloat16>(a)`。 [reduce_kernel.h 第 436 行等 7 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L436)

<a id="read-99292f2e07015e"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [block_all_reduce.cu 第 330 行等 8 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L330)

<a id="read-f70e8f049df287"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `-1.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `10.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `-10.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `2.71828f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `3.14159f`。 [bit_cast.pass.cpp 第 308 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/bit/bit.cast/bit_cast.pass.cpp#L308)

<a id="read-cb2c8d8d6cf024"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::__lerp(__bfloat162float(__a), __bfloat162float(__b), __bfloat162float(__t))`。 [lerp.h 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/lerp.h#L83)

<a id="read-fa754556fef81d"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::acosf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::asinf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::atanf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::atan2f(__bfloat162float(__x), __bfloat162float(__y))`。 [inverse_trigonometric_functions.h 第 108 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/inverse_trigonometric_functions.h#L108)

<a id="read-892773c8220cc4"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::acoshf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::asinhf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::atanhf(__bfloat162float(__x))`。 [inverse_hyperbolic_functions.h 第 106 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/inverse_hyperbolic_functions.h#L106)

<a id="read-4ffcce64c7ebda"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::ceil(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::floor(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::nearbyintf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::nextafterf(__bfloat162float(__x), __bfloat162float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::nexttowardf(__bfloat162float(__x), __y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::rint(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::roundf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::trunc(__bfloat162float(__x))`。 [rounding_functions.h 第 101 行等 8 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/rounding_functions.h#L101)

<a id="read-548470fb288700"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::cosf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::sinf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::tanf(__bfloat162float(__x))`。 [trigonometric_functions.h 第 125 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/trigonometric_functions.h#L125)

<a id="read-ae265ed3205a89"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::coshf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::sinhf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::tanhf(__bfloat162float(__x))`。 [hyperbolic_functions.h 第 106 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/hyperbolic_functions.h#L106)

<a id="read-af9d6ca53bd97c"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::erf(::__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::erfc(::__bfloat162float(__x))`。 [error_functions.h 第 104 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/error_functions.h#L104)

<a id="read-0c6f3a7c4752ea"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::expf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::frexpf(__bfloat162float(__x), __e)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::ldexpf(__bfloat162float(__x), __e)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::exp2f(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::expm1f(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::scalblnf(__bfloat162float(__x), __y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::scalbnf(__bfloat162float(__x), __y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::powf(__bfloat162float(__x), __bfloat162float(__y))`。 [exponential_functions.h 第 133 行等 8 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/exponential_functions.h#L133)

<a id="read-15255c469088e7"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fdim(::__bfloat162float(__x), ::__bfloat162float(__y))`。 [fdim.h 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/fdim.h#L104)

<a id="read-115919efde4c91"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fma(::__bfloat162float(__x), ::__bfloat162float(__y), ::__bfloat162float(__z))`。 [fma.h 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/fma.h#L106)

<a id="read-22c42895d10b38"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fmax(::__bfloat162float(__x), ::__bfloat162float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fmin(::__bfloat162float(__x), ::__bfloat162float(__y))`。 [min_max.h 第 95 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/min_max.h#L95)

<a id="read-9c535be6cd61fe"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fmod(::__bfloat162float(__x), ::__bfloat162float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [modulo.h 第 108 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/modulo.h#L108)

<a id="read-fc449dbbc2fcb9"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::hypotf(__bfloat162float(__x), __bfloat162float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::__hypot(__bfloat162float(__x), __bfloat162float(__y), __bfloat162float(__z))`。 [hypot.h 第 113 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/hypot.h#L113)

<a id="read-c1d12dbcfe54f1"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::lgammaf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::tgammaf(__bfloat162float(__x))`。 [gamma.h 第 106 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/gamma.h#L106)

<a id="read-e174d4408e26c4"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::logf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::log10f(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::log1pf(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::log2f(__bfloat162float(__x))`。 [logarithms.h 第 131 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/logarithms.h#L131)

<a id="read-bfa68834c8c568"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::remainder(__bfloat162float(__x), __bfloat162float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::remquo(__bfloat162float(__x), __bfloat162float(__y), __quotient)`。 [remainder.h 第 107 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/remainder.h#L107)

<a id="read-43b8676a8c499c"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::sqrt(__bfloat162float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::cbrt(__bfloat162float(__x))`。 [roots.h 第 99 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/roots.h#L99)

<a id="read-a83d4e7f35de2f"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) + __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) * __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `fn.isMinNotMax ? fminf(__bfloat162float(x), __bfloat162float(y)) : fmaxf(__bfloat162float(x), __bfloat162float(y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(fromPack<__nv_bfloat16>(a)) * fn.scalar`。 [reduce_kernel.h 第 436 行等 5 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L436)

<a id="read-d2c993bedabe45"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) + __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) - __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) * __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) * __bfloat162float(y) + __bfloat162float(z)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(a) + __bfloat162float(b) + __bfloat162float(c)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(a) + __bfloat162float(b) + __bfloat162float(c) + __bfloat162float(d)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(a) * __bfloat162float(b) * __bfloat162float(c)`。 [cudaBf16Fallbacks.cuh 第 102 行等 7 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L102)

<a id="read-03001fc6c51f16"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) + __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) - __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) * __bfloat162float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(x) * __bfloat162float(y) + __bfloat162float(z)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(a) + __bfloat162float(b) + __bfloat162float(c)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(a) + __bfloat162float(b) + __bfloat162float(c) + __bfloat162float(d)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(a) * __bfloat162float(b) * __bfloat162float(c)`。 [cudaBf16Fallbacks.cuh 第 102 行等 7 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L102)

<a id="read-90cb416769e81a"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__fmaf_ieee_rn(fa, fb, -0.0f)`。 [vec_dtypes.cuh 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L79)

<a id="read-581014e112517d"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__result_float.sin`。 [sincos.h 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/sincos.h#L122)

<a id="read-6978f40f272c05"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__v`。 [cast.h 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__floating_point/cast.h#L61)

<a id="read-4b17493b5cc8b8"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__value`。 [nvbf16.h 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__complex/nvbf16.h#L106)

<a id="read-77f53fe8ddf1ba"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc2`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc3`。 [mhc_post.cu 第 304 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L304)

<a id="read-509a5ae290caad"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[0] + bias_lo`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[1] + bias_lo`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[2] + bias_hi`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[3] + bias_hi`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[0]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[1]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[2]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `accum[3]`。 [tinygemm2.cu 第 388 行等 8 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L388)

<a id="read-658b7a42196b19"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `b`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__half2float(val)`。 [cudaTypeUtils.cuh 第 126 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaTypeUtils.cuh#L126)

<a id="read-a3a0c752f835c5"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `b`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__half2float(val)`。 [cudaTypeUtils.cuh 第 126 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaTypeUtils.cuh#L126)

<a id="read-d93bfd64850ca0"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `data[r * 2]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `data[r * 2 + 1]`。 [rope.cu 第 268 行等 4 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L268)

<a id="read-51ae4055e72d60"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `float(1.0/comm->nRanks)`。 [enqueue.cc 第 2437 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L2437)

<a id="read-090a51836596e4"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `fx`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `fy`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [fp4_kv_quantization.cu 第 42 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L42)

<a id="read-7f9014823687cc"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `input`。 [conversion.cuh 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L83)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
