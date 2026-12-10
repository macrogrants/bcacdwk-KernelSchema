# __shfl_xor_sync · 调用时的参数与作用域（1）

在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6edbe5a28ce729"></a> mask为 `0xffffffff`，本 lane 的值为 `best_key`，delta 或异或掩码为 `offset`。 [fused_sampler.cu 第 540 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L540)

<a id="args-b3c7ddd040268c"></a> mask为 `0xffffffff`，本 lane 的值为 `best_score`，delta 或异或掩码为 `offset`。 [fused_sampler_temperature.cu 第 222 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L222)

<a id="args-a142ef313f8d51"></a> mask为 `0xffffffff`，本 lane 的值为 `best_tok`，delta 或异或掩码为 `offset`。 [fused_sampler.cu 第 541 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L541)

<a id="args-a9cfe593c47543"></a> mask为 `0xffffffff`，本 lane 的值为 `cost_index.packed`，delta 或异或掩码为 `offset`。 [plan.cuh 第 39 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/plan.cuh#L39)

<a id="args-26c71ec3ce8216"></a> mask为 `0xffffffff`，本 lane 的值为 `cur_max`，delta 或异或掩码为 `1`。 [splitkv_mla.cuh 第 359 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L359)

<a id="args-9653bebba69295"></a> mask为 `0xffffffff`，本 lane 的值为 `cur_max`，delta 或异或掩码为 `2`。 [splitkv_mla.cuh 第 360 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L360)

<a id="args-bc419290d93b4e"></a> mask为 `0xffffffff`，本 lane 的值为 `k`，delta 或异或掩码为 `offset`。 [fused_sampler_temperature.cu 第 254 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L254)

<a id="args-d7315926d59889"></a> mask为 `0xffffffff`，本 lane 的值为 `lm0`，delta 或异或掩码为 `1`。 [online_softmax.cuh 第 47 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L47)

<a id="args-3bea3b3f0a47ac"></a> mask为 `0xffffffff`，本 lane 的值为 `lm0`，delta 或异或掩码为 `2`。 [online_softmax.cuh 第 48 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L48)

<a id="args-a96e3b4cccd16e"></a> mask为 `0xffffffff`，本 lane 的值为 `lm1`，delta 或异或掩码为 `1`。 [online_softmax.cuh 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L49)

<a id="args-048bda73cd33e0"></a> mask为 `0xffffffff`，本 lane 的值为 `lm1`，delta 或异或掩码为 `2`。 [online_softmax.cuh 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L50)

<a id="args-c8f827c081447e"></a> mask为 `0xffffffff`，本 lane 的值为 `ls0`，delta 或异或掩码为 `1`。 [online_softmax.cuh 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L58)

<a id="args-f907312eb35aab"></a> mask为 `0xffffffff`，本 lane 的值为 `ls0`，delta 或异或掩码为 `2`。 [online_softmax.cuh 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L59)

<a id="args-1558fab4875873"></a> mask为 `0xffffffff`，本 lane 的值为 `ls1`，delta 或异或掩码为 `1`。 [online_softmax.cuh 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L60)

<a id="args-f9403e4dd0e198"></a> mask为 `0xffffffff`，本 lane 的值为 `ls1`，delta 或异或掩码为 `2`。 [online_softmax.cuh 第 61 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/online_softmax.cuh#L61)

<a id="args-2bacfff2d3a976"></a> mask为 `0xffffffff`，本 lane 的值为 `my_s`，delta 或异或掩码为 `offset`。 [fused_sampler_temperature.cu 第 295 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L295)

<a id="args-21a6166ecdfdc0"></a> mask为 `0xffffffff`，本 lane 的值为 `my_t`，delta 或异或掩码为 `offset`。 [fused_sampler_temperature.cu 第 296 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L296)

<a id="args-2f7e88b0d9ef52"></a> mask为 `0xffffffff`，本 lane 的值为 `sum`，delta 或异或掩码为 `1`。 [dsv3_router_gemm.cuh 第 130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L130)

<a id="args-b311ca00c193d7"></a> mask为 `0xffffffff`，本 lane 的值为 `sum`，delta 或异或掩码为 `16`。 [dsv3_router_gemm.cuh 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L126)

<a id="args-d5786db3a2eac8"></a> mask为 `0xffffffff`，本 lane 的值为 `sum`，delta 或异或掩码为 `2`。 [dsv3_router_gemm.cuh 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L129)

<a id="args-d6dc65ce9c6b26"></a> mask为 `0xffffffff`，本 lane 的值为 `sum`，delta 或异或掩码为 `4`。 [dsv3_router_gemm.cuh 第 128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L128)

<a id="args-e97c579a73c00c"></a> mask为 `0xffffffff`，本 lane 的值为 `sum`，delta 或异或掩码为 `8`。 [dsv3_router_gemm.cuh 第 127 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L127)

<a id="args-d91d1c42025566"></a> mask为 `0xffffffff`，本 lane 的值为 `v`，delta 或异或掩码为 `offset`。 [fused_sampler_temperature.cu 第 255 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L255)

<a id="args-d57c143784745f"></a> mask为 `0xffffffff`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`。 [sgemv.cu 第 23 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.cu#L23)

<a id="args-12de9992223388"></a> mask为 `0xffffffff`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`，可选 width为 `kWarpSize`。 [notes-v2.cu 第 185 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L185)

<a id="args-b3d5a1a558beba"></a> mask为 `0xffffffff`，本 lane 的值为 `val`，delta 或异或掩码为 `offset`。 [common.cuh 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/arch/common.cuh#L77)

<a id="args-f9e57397691216"></a> mask为 `0xffffffff`，本 lane 的值为 `val_f16`，delta 或异或掩码为 `mask`。 [block_all_reduce.cu 第 525 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L525)

<a id="args-25cda5eafbd6ec"></a> mask为 `0xffffffff`，本 lane 的值为 `val_f32`，delta 或异或掩码为 `mask`。 [rms_norm.cu 第 121 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L121)

<a id="args-610c81c303c08b"></a> mask为 `0xffffffff`，本 lane 的值为 `val_i32`，delta 或异或掩码为 `mask`。 [block_all_reduce.cu 第 682 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L682)

<a id="args-b765edeed03857"></a> mask为 `0xffffffffu`，本 lane 的值为 `v_0`，delta 或异或掩码为 `offset`。 [sm90_fp8_mqa_logits.cuh 第 302 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L302)

<a id="args-bcacfff1c76e22"></a> mask为 `0xffffffffu`，本 lane 的值为 `v_1`，delta 或异或掩码为 `offset`。 [sm90_fp8_mqa_logits.cuh 第 303 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L303)

<a id="args-7422b8b35deb93"></a> mask为 `FINAL_MASK`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [fp8_blockscale_gemm_kernel.cuh 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L103)

<a id="args-e11a1900350213"></a> mask为 `FINAL_MASK`，本 lane 的值为 `val[i]`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [trtllm_allreduce_fusion.cuh 第 394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L394)

<a id="args-4477f265487307"></a> mask为 `mask`，本 lane 的值为 `data`，delta 或异或掩码为 `i`。 [warp_shuffle.pass.cpp 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L110)

<a id="args-54f6de1755357d"></a> mask为 `mask`，本 lane 的值为 `data`，delta 或异或掩码为 `i`，可选 width为 `Value`。 [warp_shuffle.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L37)

<a id="args-1cbec686aa44c7"></a> mask为 `mask2`，本 lane 的值为 `data`，delta 或异或掩码为 `i`，可选 width为 `Value`。 [warp_shuffle.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L47)

<a id="args-8a320f445ed8ba"></a> mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `1`。 [fp4_kv_quantization.cu 第 101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L101)

<a id="args-5d629c4afd3d21"></a> mask为 `uint32_t(-1)`，本 lane 的值为 `localMax`，delta 或异或掩码为 `2`。 [fp4_kv_quantization.cu 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L103)

<a id="args-7ff21900298124"></a> mask为 `uint32_t(-1)`，本 lane 的值为 `max_lse`，delta 或异或掩码为 `offset`。 [combine.cu 第 87 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L87)

<a id="args-25fad3fd4ae409"></a> mask为 `uint32_t(-1)`，本 lane 的值为 `sum_lse`，delta 或异或掩码为 `offset`。 [combine.cu 第 96 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L96)

<a id="args-4992e422f11a71"></a> mask为 `uint32_t(-1)`，本 lane 的值为 `total_num_blocks`，delta 或异或掩码为 `offset`。 [get_decoding_sched_meta.cu 第 57 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/get_decoding_sched_meta/get_decoding_sched_meta.cu#L57)

<a id="args-ac1a7474faea51"></a> mask为 `~0U`，本 lane 的值为 `rowMaxLog2e[i]`，delta 或异或掩码为 `xorMask`。 [mla_sm120.cuh 第 61 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cuh#L61)

<a id="args-0de89abe989e29"></a> mask为 `~0U`，本 lane 的值为 `rowSum[i]`，delta 或异或掩码为 `mask`。 [mha_components.cuh 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_components.cuh#L160)

<a id="args-357a9b00564bd9"></a> `AccumLambdaIteratorSimt`：mask为 `0xffffffff`，本 lane 的值为 `myValue`，delta 或异或掩码为 `bit`。 [mma_accum_lambda_iterator.h 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L248)

<a id="args-e08dc88ed62be7"></a> `AccumLambdaIteratorSm70`：mask为 `0xffffffff`，本 lane 的值为 `myValue`，delta 或异或掩码为 `1 << 1`。 [mma_accum_lambda_iterator.h 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L173)

<a id="args-12d31571c2d398"></a> `AccumLambdaIteratorSm70`：mask为 `0xffffffff`，本 lane 的值为 `myValue`，delta 或异或掩码为 `1 << 3`。 [mma_accum_lambda_iterator.h 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L176)

<a id="args-88f57ea5b13148"></a> `AccumLambdaIteratorSm80`：mask为 `0xffffffff`，本 lane 的值为 `myValue`，delta 或异或掩码为 `1`。 [mma_accum_lambda_iterator.h 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L110)

<a id="args-8e269a8aa80388"></a> `AccumLambdaIteratorSm80`：mask为 `0xffffffff`，本 lane 的值为 `myValue`，delta 或异或掩码为 `2`。 [mma_accum_lambda_iterator.h 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L112)

<a id="args-ba76fdd6588dd4"></a> `Allreduce`：mask为 `uint32_t(-1)`，本 lane 的值为 `x`，delta 或异或掩码为 `1`。 [attention_updater.cuh 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L50)

<a id="args-c9b178e3ebac90"></a> `Allreduce`：mask为 `uint32_t(-1)`，本 lane 的值为 `x`，delta 或异或掩码为 `OFFSET`。 [attention_updater.cuh 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/attention_updater.cuh#L41)

<a id="args-6381b5006cc8c5"></a> `Arguments`：mask为 `(uint32_t)-1`，本 lane 的值为 `acc`，delta 或异或掩码为 `i`，可选 width为 `kNumThreadsD`。 [fmha_kernel_bwd_sum_OdO.hpp 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L124)

<a id="args-9eba3c4f4b14cd"></a> `Arguments`：mask为 `0xFFFFFFFF`，本 lane 的值为 `accum`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [gemv.h 第 612 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv.h#L612)

<a id="args-4ae5e312d0445e"></a> `Arguments`：mask为 `0xffffffff`，本 lane 的值为 `lse_max`，delta 或异或掩码为 `offset`。 [sm100_fmha_mla_reduction.hpp 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L145)

<a id="args-9f80254da1c5e5"></a> `Arguments`：mask为 `0xffffffff`，本 lane 的值为 `sum_lse`，delta 或异或掩码为 `offset`。 [sm100_fmha_mla_reduction.hpp 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L158)

<a id="args-53d6f2a59ac1b8"></a> `Bf16x8`：mask为 `kLaneMask`，本 lane 的值为 `col_sum`，delta 或异或掩码为 `1`。 [mhc_pre_big_fuse.cu 第 139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L139)

<a id="args-8b2ae24fcc8dd9"></a> `Bf16x8`：mask为 `kLaneMask`，本 lane 的值为 `col_sum`，delta 或异或掩码为 `2`。 [mhc_pre_big_fuse.cu 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L140)

<a id="args-4ff070673793b7"></a> `BlockScaleRowHelper`：mask为 `0xffffffff`，本 lane 的值为 `z_row_scaled.data.elt[0]`，delta 或异或掩码为 `1`。 [ln_silu_headers.cuh 第 1915 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1915)

<a id="args-6c2816f2a409ba"></a> `BlockScaleRowHelper`：mask为 `0xffffffff`，本 lane 的值为 `z_row_scaled.data.elt[i]`，delta 或异或掩码为 `1`。 [ln_silu_headers.cuh 第 1911 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1911)

<a id="args-78ad0626de14e6"></a> `BytesToType`：mask为 `FINAL_MASK`，本 lane 的值为 `*reinterpret_cast<type*>(val.array)`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [reduceKernelUtils.cuh 第 176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/reduceKernelUtils.cuh#L176)

<a id="args-8a043f64e4c763"></a> `BytesToType`：mask为 `FINAL_MASK`，本 lane 的值为 `val`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [reduceKernelUtils.cuh 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/reduceKernelUtils.cuh#L83)

<a id="args-bbc84b66e8cbf3"></a> `BytesToType`：mask为 `FINAL_MASK`，本 lane 的值为 `val[i]`，delta 或异或掩码为 `mask`，可选 width为 `32`。 [reduceKernelUtils.cuh 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/reduceKernelUtils.cuh#L192)

<a id="args-331eccdb0c2547"></a> `Callbacks`：mask为 `0xFFFFFFFF`，本 lane 的值为 `value`，delta 或异或掩码为 `i`。 [visitor_store.hpp 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L204)

<a id="args-fab23dd78fbc83"></a> `CheckpointingSsuStorage`：mask为 `constants::MASK_ALL_LANES`，本 lane 的值为 `my_packed[0][p]`，delta 或异或掩码为 `1`。 [kernel_checkpointing_ssu.cuh 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L230)

<a id="args-a699e6273f0b23"></a> `CheckpointingSsuStorage`：mask为 `constants::MASK_ALL_LANES`，本 lane 的值为 `my_packed[1][p]`，delta 或异或掩码为 `1`。 [kernel_checkpointing_ssu.cuh 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L231)

<a id="args-b7d766aa87ee97"></a> `CheckpointingSsuStorage8bit`：mask为 `constants::MASK_ALL_LANES`，本 lane 的值为 `per_thread_amax[i]`，delta 或异或掩码为 `1`。 [kernel_checkpointing_ssu_8bit.cuh 第 488 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L488)

[返回__shfl_xor_sync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
