# PORTABLE · 内核配置如何取值（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3b143d14a931c"></a> `test_fp4_quantize_padding`。块配置 `BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L32)

<a id="rule-b6283a0381ad1"></a> `bench_attention_decode_fp8`。块配置 `BLOCK_SIZE` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L40)

<a id="rule-4c151b0687995"></a> `test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8`。块配置 `BSA_BLOCK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L13)

<a id="rule-437bdd43668d2"></a> `test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8`。块配置 `BSA_BLOCK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L13)

<a id="rule-91e4b8f1e96f9"></a> `hgemv_cute`。块配置 `BlockK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L27)

<a id="rule-dd871b88efb14"></a> `hgemv_cute`。块配置 `BlockK` 取 `HgemvConfig_::BlockK`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L204)

<a id="rule-3fb2eacba3030"></a> `hgemv_cute`。块配置 `BlockM` 取 `16 * NWarpPerBlock`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L25)

<a id="rule-1976b1e6ba3d4"></a> `hgemv_cute`。块配置 `BlockM` 取 `HgemvConfig_::BlockM`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L202)

<a id="rule-08440961bd036"></a> `hgemv_cute`。块配置 `BlockN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L26)

<a id="rule-0ba034f7a6cc5"></a> `hgemv_cute`。块配置 `BlockN` 取 `HgemvConfig_::BlockN`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L203)

<a id="rule-939483784a4b4"></a> `test_stem_qkpertoken_perhead_vperhead`。块配置 `INITIAL_BLOCKS` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L35)

<a id="rule-fd03321453cc7"></a> `test_stem_qpertoken_perhead_kvpertensor`。块配置 `INITIAL_BLOCKS` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L31)

<a id="rule-445d7f1bffdcc"></a> `test_stem_qkpertoken_perhead_vperhead`。块配置 `K_BLOCK_NUM_BIAS_LARGE` 取 `30`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L40)

<a id="rule-90df9d18380e6"></a> `test_stem_qpertoken_perhead_kvpertensor`。块配置 `K_BLOCK_NUM_BIAS_LARGE` 取 `30`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L36)

<a id="rule-a0169b5f5d2a1"></a> `test_stem_qkpertoken_perhead_vperhead`。块配置 `K_BLOCK_NUM_BIAS_MEDIUM` 取 `30`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L38)

<a id="rule-4d9af5f3f42d5"></a> `test_stem_qpertoken_perhead_kvpertensor`。块配置 `K_BLOCK_NUM_BIAS_MEDIUM` 取 `30`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L34)

<a id="rule-4bfc65c85ad81"></a> `test_stem_qkpertoken_perhead_vperhead`。块配置 `K_BLOCK_NUM_RATE_LARGE` 取 `0.1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L39)

<a id="rule-91962268e9bbb"></a> `test_stem_qpertoken_perhead_kvpertensor`。块配置 `K_BLOCK_NUM_RATE_LARGE` 取 `0.1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L35)

<a id="rule-958b9e14bf04a"></a> `test_stem_qkpertoken_perhead_vperhead`。块配置 `K_BLOCK_NUM_RATE_MEDIUM` 取 `0.2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L37)

<a id="rule-e2712c77ed75b"></a> `test_stem_qpertoken_perhead_kvpertensor`。块配置 `K_BLOCK_NUM_RATE_MEDIUM` 取 `0.2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L33)

<a id="rule-a2153b16d1253"></a> `trtllm_ar`。块配置 `MAX_ALL_REDUCE_BLOCKS` 取 `24`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L427)

<a id="rule-c2ceab1e85812"></a> `kda_decode`。块配置 `MAX_NUM_BLOCKS_PER_STATE_SMALL` 取 `8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L57)

<a id="rule-2fb797e96af7e"></a> `all_gather`。块配置 `MinWarpPerBlock` 取 `4`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_gather.cuh#L166)

<a id="rule-864fc0346c173"></a> `all_reduce`。块配置 `MinWarpPerBlock` 取 `4`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_reduce.cuh#L312)

<a id="rule-767e66c8b769b"></a> `reduce_scatter`。块配置 `MinWarpPerBlock` 取 `4`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/reduce_scatter.cuh#L281)

<a id="rule-4ad9f7a6b628f"></a> `kda_decode`。块配置 `N4_NUM_BLOCKS_PER_STATE_SMALL` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L58)

<a id="rule-94f5d7cdb573e"></a> `launch_scan`。块配置 `NBLOCKS` 取 `8`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/launch_scan.cu#L70)

<a id="rule-ca938f815fc19"></a> `gdn_decode_nontranspose`。块配置 `NUM_BLOCKS_PER_STATE_SMALL_NT` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L42)

<a id="rule-73dda9bb0f835"></a> `kda_decode`。块配置 `NUM_BLOCKS_PER_STATE_SMALL` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L56)

<a id="rule-3d636cac4aa51"></a> `la_decode`。块配置 `NUM_BLOCKS_PER_STATE` 取 `8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L65)

<a id="rule-9c99d66f91c7f"></a> `gdn_decode_pretranspose`。块配置 `NUM_BLOCKS_PER_STATE` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L40)

<a id="rule-18eb0cebdcee9"></a> `histogram`。块配置 `NUM_BLOCKS` 取 `(N + 256 - 1) / 256`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/histogram/histogram.cu#L64)

<a id="rule-a4b681b7dba6b"></a> `chunk_delta_h`。块配置 `NUM_V_BLOCKS` 取 `2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/chunk_delta_h.py#L107)

<a id="rule-57cb4f5e0421a"></a> `fp4_kv_dequantization`。块配置 `NVFP4_BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L29)

<a id="rule-05612936c0f00"></a> `fp4_kv_quantization`。块配置 `NVFP4_BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L29)

<a id="rule-d75f726b68857"></a> `hgemv_cute`。块配置 `NWarpPerBlock` 取 `NWarpPerBlock_`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L22)

<a id="rule-09f778f449ffa"></a> `global_memory_coalescing`。块配置 `PERM_BLOCK_REVERSE` 取 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L331)

<a id="rule-d4362dc46e212"></a> `test_stem_qkpertoken_perhead_vperhead`。块配置 `STEM_BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L31)

<a id="rule-04c21f96fdf98"></a> `test_stem_qpertoken_perhead_kvpertensor`。块配置 `STEM_BLOCK_SIZE` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L27)

<a id="rule-6c0a78dfc3de9"></a> `mxfp4_quantize`。块配置 `_4T_SF_BLOCKS_PER_TB` 取 `_LINEAR_WARPS_PER_BLOCK * _4T_SF_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L93)

<a id="rule-c7ff11c17d3e6"></a> `mxfp4_quantize`。块配置 `_BLOCKS_PER_SM` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L77)

<a id="rule-08a250fff1c8b"></a> `mxfp8_quantize`。块配置 `_BLOCKS_PER_SM` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L78)

<a id="rule-89997e0c20229"></a> `nvfp4_quantize`。块配置 `_BLOCKS_PER_SM` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L86)

<a id="rule-6f5eabbe98c57"></a> `mxfp4_quantize`。块配置 `_LINEAR_SF_BLOCKS_PER_TB` 取 `_LINEAR_WARPS_PER_BLOCK * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L88)

<a id="rule-ad7dbe92b7cce"></a> `nvfp4_quantize`。块配置 `_LINEAR_SF_BLOCKS_PER_TB` 取 `_LINEAR_WARPS_PER_BLOCK * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L97)

<a id="rule-1cf7efe6e54f5"></a> `fp4_quantization`。块配置 `_NVFP4_BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1861)

<a id="rule-6ec6ee595d7e3"></a> `test_complex`。块配置 `_SMEM_BLOCK_ELEMS` 取 `_SMEM_THREADS * _SMEM_ELEMS_PER_THREAD`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L111)

<a id="rule-9f9f48b834e11"></a> `nms`。块配置 `blockId` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.cu#L19)

<a id="rule-7932636a1842e"></a> `catch2_test_block_load_to_shared`。块配置 `block_dim_x` 取 `ThreadsInBlock / 4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L160)

<a id="rule-cdd78db39464e"></a> `catch2_test_block_load_to_shared`。块配置 `block_dim_y` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L161)

<a id="rule-466f45acfea68"></a> `catch2_test_block_load_to_shared`。块配置 `block_dim_z` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L162)

<a id="rule-219590fc71459"></a> `example`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/basic/example.cu#L35)

<a id="rule-d09cadc1334b4"></a> `mat_transpose`。块配置 `block_x` 取 `(blockIdx.x + blockIdx.y) % gridDim.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L80)

<a id="rule-99ae1b81f077c"></a> `mat_transpose`。块配置 `block_y` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L79)

<a id="rule-45efcfc1fcb5a"></a> `fp4_kv_dequantization`。块配置 `elts_per_block` 取 `BLOCK_SIZE * ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L80)

<a id="rule-e36922efa1166"></a> `launch_templates`。块配置 `kMaxDForSmallBlockTile` 取 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L12)

<a id="rule-344069043e31c"></a> `common`。块配置 `kMinHistoryTokensPerBlock` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common.h#L65)

<a id="rule-44e239b025b46"></a> `mha_fwd_kvcache`。块配置 `max_num_blocks_per_seq` 取 `!paged_KV ? 0 : block_table.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L325)

<a id="rule-344d7ed95c284"></a> `dense_decode`。块配置 `max_num_blocks_per_seq` 取 `block_table.size(1)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L63)

<a id="rule-ddfce98c1ed02"></a> `ln_fwd_silu_kernel`。块配置 `mxfp8_block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_fwd_silu_kernel.cuh#L7)

<a id="rule-6fe2221ed3564"></a> `sym_kernels`。块配置 `ncclSymkMaxBlocks` 取 `64`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/sym_kernels.h#L25)

<a id="rule-65d743131c8f4"></a> `mha_fwd_kvcache`。块配置 `num_blocks` 取 `!paged_KV ? 0 : kcache.size(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L326)

<a id="rule-22839c93a5b42"></a> `dense_decode`。块配置 `num_blocks` 取 `kcache.size(0)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L64)

<a id="rule-b3f82ccecddb9"></a> `ln_fwd_silu_kernel`。块配置 `nvfp4_block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_fwd_silu_kernel.cuh#L8)

<a id="rule-17bfbc81406ef"></a> `mha_fwd_kvcache`。块配置 `page_block_size` 取 `!paged_KV ? 1 : kcache.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L327)

<a id="rule-751e2bd93d669"></a> `bench_batch_decode`。块配置 `page_block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_batch_decode.py#L23)

<a id="rule-d2fd872f82c88"></a> `dense_decode`。块配置 `page_block_size` 取 `kcache.size(1)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L65)

<a id="rule-d11a9a573d5cb"></a> `mha`。块配置 `rowsPerBlock` 取 `M_TILESIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.h#L40)

<a id="rule-7e3cbcb63ae5e"></a> `ampere_sparse_tensorop_gemm_with_visitor`。对齐要求 `AlignmentInputA` 取 `128 / cutlass::sizeof_bits<ElementInputA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L75)

<a id="rule-988fc7a0e0eae"></a> `ampere_sparse_tensorop_gemm_with_visitor`。对齐要求 `AlignmentInputA` 取 `128 / cutlass::sizeof_bits<ElementInputA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L75)

<a id="rule-3bfa770f46f30"></a> `ampere_sparse_tensorop_gemm_with_visitor`。对齐要求 `AlignmentInputB` 取 `128 / cutlass::sizeof_bits<ElementInputB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L76)

<a id="rule-1023f9e817878"></a> `ampere_sparse_tensorop_gemm_with_visitor`。对齐要求 `AlignmentInputB` 取 `128 / cutlass::sizeof_bits<ElementInputB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L76)

<a id="rule-40aaaf700d58b"></a> `ampere_sparse_tensorop_gemm_with_visitor`。对齐要求 `AlignmentOutput` 取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L78)

<a id="rule-3ff8d77b7664c"></a> `ampere_sparse_tensorop_gemm_with_visitor`。对齐要求 `AlignmentOutput` 取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L78)

<a id="rule-4dc1b627f5291"></a> `_bench`。对齐要求 `HEAD_DIM_ALIGNMENT` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L94)

<a id="rule-28559cfe4fbfe"></a> `vector_support`。对齐要求 `__complex_alignment_v` 取 `2 * sizeof(_Tp)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__complex/vector_support.h#L38)

<a id="rule-caa561f106f52"></a> `ptr_rebind`。对齐要求 `__max_alignment` 取 `alignof(_Up) > alignof(_Tp) ? alignof(_Up) : alignof(_Tp)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ptr_rebind.h#L47)

<a id="rule-59b4f65f1bb11"></a> `conv2d`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/conv2d.py#L73)

<a id="rule-814786332eac7"></a> `conv2d`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/conv2d.py#L73)

<a id="rule-2c4ee72f36621"></a> `gemm_grouped`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm_grouped.py#L71)

<a id="rule-62c4d360bea2f"></a> `gemm_grouped`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm_grouped.py#L71)

<a id="rule-b2cb7a354cd83"></a> `gemm`。对齐要求 `alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L65)

<a id="rule-46a93f0f29282"></a> `gemm`。对齐要求 `alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L65)

<a id="rule-74fc3df1b7e58"></a> `properties`。对齐要求 `default_cuda_malloc_alignment` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/properties.h#L35)

<a id="rule-018cda7c129e0"></a> `properties`。对齐要求 `default_cuda_malloc_host_alignment` 取 `alignof(::cuda::std::max_align_t)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/properties.h#L38)

<a id="rule-215c5e1a2d0f4"></a> `conv2d_interface`。对齐要求 `type2alignment` 取 `{cutlass.DataType.f16: 8, cutlass.DataType.f32: 4}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/conv2d_interface.py#L220)

<a id="rule-9075cb1bb11b0"></a> `conv2d_interface`。对齐要求 `type2alignment` 取 `{cutlass_cppgen.DataType.f16: 8, cutlass_cppgen.DataType.f32: 4}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/conv2d_interface.py#L220)

<a id="rule-018e817548416"></a> `conv2d_interface`。对齐要求 `type2alignment` 取 `{cutlass_cppgen.DataType.f16: 8, cutlass_cppgen.DataType.f32: 4}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/conv2d_interface.py#L220)

<a id="rule-82641551a6df9"></a> `net`。尺寸 `GPU_BUF_SIZE` 取 `2*1024*1024`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net.cc#L407)

<a id="rule-a1db6c4aca7e5"></a> `flash_attn_mma_share_kv`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L918)

<a id="rule-0a50308084d87"></a> `flash_attn_mma_share_kv_F32F16F16F32`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L930)

<a id="rule-91fe81eda008c"></a> `flash_attn_mma_share_qkv`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L824)

<a id="rule-274d118e951cb"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L833)

<a id="rule-6b45186dbff81"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L914)

<a id="rule-52ada88517fba"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L818)

<a id="rule-a1b1e1ee6217e"></a> `flash_attn_mma_share_qkv_Os2g`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L805)

<a id="rule-12654f5d80c24"></a> `flash_attn_mma_share_kv_swizzle_q`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L995)

<a id="rule-646544dcc0507"></a> `flash_attn_mma_share_qkv_swizzle_q`。尺寸 `K_tile_size` 取 `(Bc * (kHeadDim + kPadK))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L887)

<a id="rule-9d5001bf9e19b"></a> `flash_attn_mma_share_kv_swizzle_qk`。尺寸 `K_tile_size` 取 `(kHeadDim / kMmaAtomK) * Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L1009)

<a id="rule-69a6db86efb64"></a> `flash_attn_mma_share_kv_swizzle_qkv`。尺寸 `K_tile_size` 取 `(kHeadDim / kMmaAtomK) * Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L1029)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
