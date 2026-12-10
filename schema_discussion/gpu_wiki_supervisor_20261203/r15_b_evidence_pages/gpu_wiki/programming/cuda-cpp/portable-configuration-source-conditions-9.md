# PORTABLE · 内核配置如何取值（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-29d6d6d72851c"></a> `notes-v2`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L258)

<a id="rule-1a8ad3c35f4b6"></a> `notes-v2`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L286)

<a id="rule-e0788935ffbba"></a> `notes-v2`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L314)

<a id="rule-b0a4983585077"></a> `layer_norm`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L36)

<a id="rule-14fa56d62326a"></a> `layer_norm`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L147)

<a id="rule-8a60fd3b0d3f9"></a> `layer_norm`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L164)

<a id="rule-d3b1678fe3d44"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L38)

<a id="rule-6ff1eeec14331"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L66)

<a id="rule-3d14506cd4858"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L117)

<a id="rule-904ea19a30e83"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L143)

<a id="rule-7f04a01058678"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L170)

<a id="rule-c4089171ee007"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L199)

<a id="rule-ef0dc9f974953"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L228)

<a id="rule-a70122bf1f90a"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L265)

<a id="rule-cd2181369b85a"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L326)

<a id="rule-4c7e05b0a5162"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L355)

<a id="rule-9ca92de9e7a90"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L383)

<a id="rule-cb1ed175ec6e7"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L414)

<a id="rule-4dad6b1d9a409"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L444)

<a id="rule-69ec7cd6d1044"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L482)

<a id="rule-f8c77220687b0"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L548)

<a id="rule-ff15442712f40"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L578)

<a id="rule-2f21a9f5331d0"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L609)

<a id="rule-6d58796844ba3"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L645)

<a id="rule-f68e0dab8e9ab"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L701)

<a id="rule-b34414b18b88f"></a> `block_all_reduce`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L726)

<a id="rule-7f3f70af8ef9d"></a> `rms_norm`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L36)

<a id="rule-b6a0a0979c671"></a> `rms_norm`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L129)

<a id="rule-fd55d6e36c576"></a> `rms_norm`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L146)

<a id="rule-f0384731092da"></a> `gdn_decode_bf16_state`。warp 数 `NUM_WARPS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L109)

<a id="rule-5e7da7d750b1b"></a> `hgemv`。warp 数 `NUM_WARPS` 取 `NUM_THREADS / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L190)

<a id="rule-d148f511ee859"></a> `sgemv`。warp 数 `NUM_WARPS` 取 `NUM_THREADS / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.cu#L188)

<a id="rule-0b74ca6810fd2"></a> `chunk_bwd`。warp 数 `NUM_WARPS` 取 `[2, 4] if IS_NVIDIA_HOPPER else [2, 4, 8]`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_bwd.py#L48)

<a id="rule-bf939d53c07cd"></a> `mxfp8_quantize`。warp 数 `_DEFAULT_WARPS` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L87)

<a id="rule-5abcc966c0611"></a> `mxfp4_quantize`。warp 数 `_LINEAR_WARPS_PER_BLOCK` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L87)

<a id="rule-8e9ae78101e47"></a> `nvfp4_quantize`。warp 数 `_LINEAR_WARPS_PER_BLOCK` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L96)

<a id="rule-d283d5355325c"></a> `mxfp8_quantize`。warp 数 `_MAX_WARPS` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L86)

<a id="rule-d5ae0a3dd407f"></a> `mxfp8_quantize`。warp 数 `_MIN_WARPS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L85)

<a id="rule-470e048912fe5"></a> `nvfp4_quantize`。warp 数 `_PER_TOKEN_WARPS` 取 `_PER_TOKEN_THREADS // WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L593)

<a id="rule-27e66c85082db"></a> `nvfp4_quantize`。warp 数 `_TMA_NUM_CONSUMER_WARPS` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L805)

<a id="rule-221f24727b096"></a> `mha`。warp 数 `gemm1WarpsPerGrp` 取 `exactDiv(headElems, warpTile.x)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L92)

<a id="rule-613aa37098c95"></a> `ffpa_attn_fwd`。warp 数 `kNumWarps` 取 `kNumThreads / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L812)

<a id="rule-7c33efd83aa17"></a> `gpu_pipe_microbench`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L72)

<a id="rule-6db153bdc22f7"></a> `mha`。warp 数 `nbWarpsPerCta` 取 `ctaShapeInWarps.x * ctaShapeInWarps.y * ctaShapeInWarps.z`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L79)

<a id="rule-ad1b79d38a6b4"></a> `catch2_test_warp_scan_api`。warp 数 `num_warps` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L17)

<a id="rule-0d64420da36ea"></a> `catch2_test_warp_reduce`。warp 数 `total_warps` 取 `4u`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L32)

<a id="rule-a0c923b021525"></a> `global_memory_coalescing`。warp 配置 `PERM_WARP_INTERLEAVE` 取 `3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L332)

<a id="rule-d736f6fe6923c"></a> `hgemv`。warp 配置 `ROW_PER_WARP` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L189)

<a id="rule-b8d20bafcedcb"></a> `sgemv`。warp 配置 `ROW_PER_WARP` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.cu#L187)

<a id="rule-fd959bac6748b"></a> `gdn_decode_nontranspose`。warp 配置 `V_PER_WARP_NT` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L45)

<a id="rule-0cca33847f511"></a> `kda_decode`。warp 配置 `V_PER_WARP` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L61)

<a id="rule-96a4d862c5a19"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_K` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1421)

<a id="rule-987a2f2eb9774"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1940)

<a id="rule-4e103eaa6ca5f"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2352)

<a id="rule-829228f0c446d"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2483)

<a id="rule-74eff3dfd5785"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2615)

<a id="rule-7bb2310700bd3"></a> `hgemm_mma_stage_swizzle`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L637)

<a id="rule-35503d0646890"></a> `hgemm_mma_stage_swizzle`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L827)

<a id="rule-84250abef3934"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L658)

<a id="rule-a034e5fde96d8"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L840)

<a id="rule-cc12b8839b98e"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L690)

<a id="rule-a4530c9dbbd8d"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `WARP_TILE_K` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L911)

<a id="rule-aaef9907d10c3"></a> `hgemm_wmma`。warp 配置 `WARP_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L712)

<a id="rule-36d5693a2a2ef"></a> `hgemm_wmma`。warp 配置 `WARP_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L747)

<a id="rule-56818b867625c"></a> `hgemm_wmma`。warp 配置 `WARP_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L782)

<a id="rule-87e5e5885fd89"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1039)

<a id="rule-c126612401581"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1161)

<a id="rule-bde1850ff057d"></a> `sgemm_wmma_tf32_stage`。warp 配置 `WARP_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L604)

<a id="rule-f7be9d6332ced"></a> `sgemm_wmma_tf32_stage`。warp 配置 `WARP_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L688)

<a id="rule-3fc8ef55153ef"></a> `hgemm_mma`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L348)

<a id="rule-92990a08d1ad1"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1938)

<a id="rule-0968e9435a1eb"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2105)

<a id="rule-d9570136b5314"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2224)

<a id="rule-ddd217586d1ce"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2350)

<a id="rule-f0013a1b71835"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2481)

<a id="rule-74b87299826d9"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2613)

<a id="rule-a7531c540889e"></a> `hgemm_mma_stage_tn`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L396)

<a id="rule-65f33dffc2590"></a> `hgemm_mma_stage_tn`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L574)

<a id="rule-ea53802d7e325"></a> `hgemm_mma_stage_swizzle`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L635)

<a id="rule-588ee59b1e1ca"></a> `hgemm_mma_stage_swizzle`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L825)

<a id="rule-524b13d967196"></a> `hgemm_mma_stage_tn_swizzle`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L469)

<a id="rule-e8f4d0dd8f7f9"></a> `hgemm_mma_stage_tn_swizzle`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L651)

<a id="rule-2f6e901e77206"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L656)

<a id="rule-e613884a148f3"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L838)

<a id="rule-0adf699d620b7"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L688)

<a id="rule-e1baefc2adfd4"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L909)

<a id="rule-d55bc3aba5420"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1299)

<a id="rule-caba38c9a2d76"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1419)

<a id="rule-81ceb72e0e84c"></a> `hgemm_mma_swizzle`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L560)

<a id="rule-a54265f46135d"></a> `hgemm_mma_swizzle`。warp 配置 `WARP_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L590)

<a id="rule-4c7ac22cdf903"></a> `hgemm_mma`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L349)

<a id="rule-2a7a034eaa78b"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1939)

<a id="rule-7a0e8fc8bf144"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2106)

<a id="rule-12e5c0faf5c1f"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2225)

<a id="rule-004e351f6805e"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2351)

<a id="rule-57c09cb0f3228"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2482)

<a id="rule-ecfddba34f452"></a> `hgemm_mma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2614)

<a id="rule-35c051127f58c"></a> `hgemm_mma_stage_tn`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L397)

<a id="rule-56642064bb838"></a> `hgemm_mma_stage_tn`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L575)

<a id="rule-f6f9b92b3cd9d"></a> `hgemm_mma_stage_swizzle`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L636)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
