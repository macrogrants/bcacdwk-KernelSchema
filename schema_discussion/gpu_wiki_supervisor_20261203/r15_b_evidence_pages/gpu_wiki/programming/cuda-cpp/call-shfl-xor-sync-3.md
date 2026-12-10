# __shfl_xor_sync · 调用时的参数与作用域（3）

在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0e10e4bcc618db"></a> `SoftmaxFused`：mask为 `int32_t(-1)`，本 lane 的值为 `local_exp_max`，delta 或异或掩码为 `1`。 [softmax.cuh 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/softmax.cuh#L172)

<a id="args-9386cdacb7d07f"></a> `SoftmaxFused`：mask为 `int32_t(-1)`，本 lane 的值为 `local_max`，delta 或异或掩码为 `1`。 [softmax.cuh 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/softmax.cuh#L111)

<a id="args-98d4c902256c53"></a> `SoftmaxFused`：mask为 `int32_t(-1)`，本 lane 的值为 `row_sum(mi)`，delta 或异或掩码为 `i`。 [softmax.cuh 第 451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/softmax.cuh#L451)

<a id="args-1db43f463e5329"></a> `SoftmaxFused`：mask为 `int32_t(-1)`，本 lane 的值为 `value`，delta 或异或掩码为 `i`。 [softmax.cuh 第 61 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/softmax.cuh#L61)

<a id="args-e3c906aa6268c1"></a> `Sum`：mask为 `uint32_t(-1)`，本 lane 的值为 `x`，delta 或异或掩码为 `idx`。 [ln_silu_headers.cuh 第 423 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L423)

<a id="args-0b8ae58ace04a7"></a> `SumOp`：mask为 `0xffffffff`，本 lane 的值为 `x`，delta 或异或掩码为 `lane_mask`。 [math.cuh 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/math.cuh#L226)

<a id="args-c5bfd771736fca"></a> `TiledMMA`：mask为 `0xffffffff`，本 lane 的值为 `acc`，delta 或异或掩码为 `i`，可选 width为 `32`。 [tgv_gqa.cuh 第 409 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L409)

<a id="args-da1e48a467a02b"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k`，delta 或异或掩码为 `laneMask`。 [sm90_visitor_topk_softmax.hpp 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L408)

<a id="args-7b1c579568e2cb"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k_[i]`，delta 或异或掩码为 `laneMask`。 [sm90_visitor_topk_softmax.hpp 第 427 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L427)

<a id="args-f719c9afe471f4"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k_arr[0]`，delta 或异或掩码为 `laneMask`。 [sm90_visitor_topk_softmax.hpp 第 418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L418)

<a id="args-f65decf4e0efaa"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k_arr[1]`，delta 或异或掩码为 `laneMask`。 [sm90_visitor_topk_softmax.hpp 第 419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L419)

<a id="args-1328abd6fa317a"></a> `WarpGroupSync`：mask为 `0xffffffff`，本 lane 的值为 `var`，delta 或异或掩码为 `lane_mask`。 [warpgroup.cuh 第 70 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/warpgroup.cuh#L70)

<a id="args-f5f58fc5544b46"></a> `Warpgroup1`：mask为 `0xffffffff`，本 lane 的值为 `cur_max`，delta 或异或掩码为 `1`。 [phase1.cuh 第 150 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L150)

<a id="args-532af69a8ac35f"></a> `Warpgroup1`：mask为 `0xffffffff`，本 lane 的值为 `cur_max`，delta 或异或掩码为 `2`。 [phase1.cuh 第 151 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L151)

<a id="args-7613e15c6da625"></a> `Warpgroup1`：mask为 `0xffffffff`，本 lane 的值为 `rL[0]`，delta 或异或掩码为 `1`。 [phase1.cuh 第 189 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L189)

<a id="args-57f86d43ad964f"></a> `Warpgroup1`：mask为 `0xffffffff`，本 lane 的值为 `rL[0]`，delta 或异或掩码为 `2`。 [phase1.cuh 第 190 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L190)

<a id="args-05bfbbe1aa8eac"></a> `Warpgroup1`：mask为 `0xffffffff`，本 lane 的值为 `rL[1]`，delta 或异或掩码为 `1`。 [phase1.cuh 第 191 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L191)

<a id="args-c005e622e7bea2"></a> `Warpgroup1`：mask为 `0xffffffff`，本 lane 的值为 `rL[1]`，delta 或异或掩码为 `2`。 [phase1.cuh 第 192 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L192)

<a id="args-d8c58a865fd6bc"></a> `__align__`：mask为 `0xffffffff`，本 lane 的值为 `md1.d`，delta 或异或掩码为 `mask`，可选 width为 `kWarpSize`。 [notes-v2.cu 第 513 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L513)

<a id="args-8fc03d188fcee9"></a> `__align__`：mask为 `0xffffffff`，本 lane 的值为 `md1.m`，delta 或异或掩码为 `mask`，可选 width为 `kWarpSize`。 [notes-v2.cu 第 512 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L512)

<a id="args-e4976e0fcf238a"></a> `__align__`：mask为 `0xffffffff`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`。 [softmax.cu 第 51 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L51)

<a id="args-497ec4ebfbe114"></a> `__align__`：mask为 `mask`，本 lane 的值为 `value.d`，delta 或异或掩码为 `stride`。 [softmax.cu 第 34 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L34)

<a id="args-f454d1e62ba328"></a> `__align__`：mask为 `mask`，本 lane 的值为 `value.m`，delta 或异或掩码为 `stride`。 [softmax.cu 第 33 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L33)

<a id="args-107ee9a2f65dc6"></a> `__attribute__`：mask为 `active_mask`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`，可选 width为 `kWARP_SIZE`。 [fuse_allreduce_rmsnorm_low_latency.h 第 394 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L394)

<a id="args-6c67a58819de2b"></a> `__attribute__`：mask为 `kFINAL_MASK`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`，可选 width为 `kWARP_SIZE`。 [fuse_allreduce_rmsnorm_low_latency.h 第 379 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L379)

<a id="args-9d57ad3d1281c5"></a> `alignas`：mask为 `0xffffffff`，本 lane 的值为 `localMax`，delta 或异或掩码为 `1`，可选 width为 `32`。 [nvfp4_attention_sm120_quantize.cu 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_quantize.cu#L292)

<a id="args-3797b59a22fa02"></a> `alignas`：mask为 `__activemask()`，本 lane 的值为 `localAmax`，delta 或异或掩码为 `NUM_THREADS_PER_SF / 2`。 [quantization.cuh 第 918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L918)

<a id="args-223b322f9ce35b"></a> `alignas`：mask为 `~0U`，本 lane 的值为 `rowMax[i]`，delta 或异或掩码为 `xorMask`。 [mha.cu 第 542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L542)

<a id="args-ae9806e87c7a65"></a> `half4`：mask为 `FINAL_MASK`，本 lane 的值为 `val[i]`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [device_utils.h 第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_utils.h#L53)

<a id="args-f7c3c0e080ccfc"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：mask为 `0xffffffff`，本 lane 的值为 `rL[0]`，delta 或异或掩码为 `1`。 [splitkv_mla.cuh 第 1186 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1186)

<a id="args-4f73292754c73e"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：mask为 `0xffffffff`，本 lane 的值为 `rL[0]`，delta 或异或掩码为 `2`。 [splitkv_mla.cuh 第 1187 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1187)

<a id="args-d27d3520bbe9f3"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：mask为 `0xffffffff`，本 lane 的值为 `rL[1]`，delta 或异或掩码为 `1`。 [splitkv_mla.cuh 第 1188 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1188)

<a id="args-e2bd6cff175739"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：mask为 `0xffffffff`，本 lane 的值为 `rL[1]`，delta 或异或掩码为 `2`。 [splitkv_mla.cuh 第 1189 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1189)

<a id="args-949fd0afbc33c7"></a> `if CUDA_VERSION >= 12080 & if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`：mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `1`。 [trtllm_allreduce_fusion.cuh 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L639)

<a id="args-d1d734fdb5df76"></a> `ifdef DG_IN_CUDA_COMPILATION`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `1`。 [math.cuh 第 127 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/math.cuh#L127)

<a id="args-375c85ca6151ef"></a> `ifdef DG_IN_CUDA_COMPILATION`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `16`。 [math.cuh 第 131 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/math.cuh#L131)

<a id="args-826e63453f006c"></a> `ifdef DG_IN_CUDA_COMPILATION`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `2`。 [math.cuh 第 128 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/math.cuh#L128)

<a id="args-d8247808c75b9d"></a> `ifdef DG_IN_CUDA_COMPILATION`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `4`。 [math.cuh 第 129 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/math.cuh#L129)

<a id="args-9cd51bed1b6d9c"></a> `ifdef DG_IN_CUDA_COMPILATION`：mask为 `mask`，本 lane 的值为 `value`，delta 或异或掩码为 `8`。 [math.cuh 第 130 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/math.cuh#L130)

<a id="args-d6470f4b813c66"></a> `ifndef FLASHINFER_FRAG_LAYOUT_SWIZZLE_CUH_`：mask为 `0xffffffff`，本 lane 的值为 `x`，delta 或异或掩码为 `0x1`。 [frag_layout_swizzle.cuh 第 24 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/frag_layout_swizzle.cuh#L24)

<a id="args-e6fdac4ad27ad6"></a> `ifndef FLASHINFER_FRAG_LAYOUT_SWIZZLE_CUH_`：mask为 `0xffffffff`，本 lane 的值为 `x`，delta 或异或掩码为 `0x10`。 [frag_layout_swizzle.cuh 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/frag_layout_swizzle.cuh#L36)

<a id="args-2cf0d6c93aa796"></a> `ifndef FLASHINFER_FRAG_LAYOUT_SWIZZLE_CUH_`：mask为 `0xffffffff`，本 lane 的值为 `x`，delta 或异或掩码为 `0x2`。 [frag_layout_swizzle.cuh 第 26 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/frag_layout_swizzle.cuh#L26)

<a id="args-bea62645a10e8b"></a> `ifndef FLASHINFER_FRAG_LAYOUT_SWIZZLE_CUH_`：mask为 `0xffffffff`，本 lane 的值为 `x`，delta 或异或掩码为 `0x4`。 [frag_layout_swizzle.cuh 第 32 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/frag_layout_swizzle.cuh#L32)

<a id="args-a502a4017d0210"></a> `ifndef FLASHINFER_FRAG_LAYOUT_SWIZZLE_CUH_`：mask为 `0xffffffff`，本 lane 的值为 `x`，delta 或异或掩码为 `0x8`。 [frag_layout_swizzle.cuh 第 34 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/frag_layout_swizzle.cuh#L34)

<a id="args-60801937de424a"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `offset`。 [stem_kernels.cuh 第 1019 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1019)

<a id="args-18b908e133d4e9"></a> `neg_zero`：mask为 `~0`，本 lane 的值为 `val`，delta 或异或掩码为 `1`。 [trtllm_allreduce.cuh 第 347 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L347)

<a id="args-c10bb6898bb40f"></a> `neg_zero`：mask为 `~0`，本 lane 的值为 `val`，delta 或异或掩码为 `16`。 [trtllm_allreduce.cuh 第 343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L343)

<a id="args-6a74754923bfed"></a> `neg_zero`：mask为 `~0`，本 lane 的值为 `val`，delta 或异或掩码为 `2`。 [trtllm_allreduce.cuh 第 346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L346)

<a id="args-56f5aaa34533de"></a> `neg_zero`：mask为 `~0`，本 lane 的值为 `val`，delta 或异或掩码为 `4`。 [trtllm_allreduce.cuh 第 345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L345)

<a id="args-ebfb2458a12861"></a> `neg_zero`：mask为 `~0`，本 lane 的值为 `val`，delta 或异或掩码为 `8`。 [trtllm_allreduce.cuh 第 344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L344)

<a id="args-e765ca3e0b1578"></a> `packed_as`：mask为 `0xffffffff`，本 lane 的值为 `elements[ii].x`，delta 或异或掩码为 `16`。 [fused_qk_rmsnorm_rope.cuh 第 500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L500)

<a id="args-03a4a4b41a41eb"></a> `packed_as`：mask为 `0xffffffff`，本 lane 的值为 `elements[ii].y`，delta 或异或掩码为 `16`。 [fused_qk_rmsnorm_rope.cuh 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L501)

<a id="args-e300ebb53b5551"></a> `packed_as`：mask为 `0xffffffff`，本 lane 的值为 `sumOfSquaresScalar`，delta 或异或掩码为 `step`。 [fused_qk_rmsnorm_rope.cuh 第 426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L426)

<a id="args-1234be6a52f9ae"></a> `packed_as`：mask为 `0xffffffff`，本 lane 的值为 `totalSumOfSquares`，delta 或异或掩码为 `step`。 [fused_qk_rmsnorm_rope.cuh 第 439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L439)

<a id="args-45d938b3497a97"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `1`。 [utils.cuh 第 399 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L399)

<a id="args-c7275486c1bff2"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `16`。 [utils.cuh 第 415 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L415)

<a id="args-fe1b165e5b8e3a"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `2`。 [utils.cuh 第 400 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L400)

<a id="args-ba87b8528bad0a"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `4`。 [utils.cuh 第 413 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L413)

<a id="args-7b4a98cbdb5a42"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `8`。 [utils.cuh 第 414 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L414)

<a id="args-f23617ae7c86cd"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `ioffset`。 [utils.cuh 第 383 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L383)

<a id="args-81f21ab1cdf6b4"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `ioffset`，可选 width为 `width`。 [utils.cuh 第 374 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L374)

[返回__shfl_xor_sync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
