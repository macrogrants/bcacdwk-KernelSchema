# PORTABLE · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a6a25ddd31f62"></a> `gqa_decode`。MMA 组织 `mma_dice` 取 `(None, None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L33)

<a id="rule-627b65372d965"></a> `_utils`。tile 配置 `SM80_BWD_DKDV_TILE_M` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L40)

<a id="rule-cdd1f78f2ff5a"></a> `_utils`。tile 配置 `SM80_BWD_DKDV_TILE_N` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L41)

<a id="rule-3f7490ed26a1c"></a> `_utils`。tile 配置 `SM80_BWD_DQ_TILE_M` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L49)

<a id="rule-22befb5e236fa"></a> `_utils`。tile 配置 `SM80_BWD_DQ_TILE_N` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L50)

<a id="rule-c7848589d65ef"></a> `_utils`。tile 配置 `SM80_FWD_TILE_M` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L34)

<a id="rule-e995020b67be3"></a> `_utils`。tile 配置 `SM80_FWD_TILE_N` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L35)

<a id="rule-dacbc4f1b0707"></a> `_utils`。tile 配置 `SM90_BWD_TILE_M` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L28)

<a id="rule-6df0895af6fa4"></a> `_utils`。tile 配置 `SM90_BWD_TILE_N` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L29)

<a id="rule-f47f744f68c6a"></a> `_utils`。tile 配置 `SM90_FWD_TILE_M` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L26)

<a id="rule-2f2bfdf0df7c0"></a> `_utils`。tile 配置 `SM90_FWD_TILE_N` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L27)

<a id="rule-00ab3d8b225bd"></a> `mma_atom`。tile 配置 `cta_tiler` 取 `(128, 128, 8)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L9)

<a id="rule-4b6d751a8dcc7"></a> `pipelining`。tile 配置 `cta_tiler` 取 `(128, 128, 8)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L9)

<a id="rule-d930d72044f79"></a> `mma_atom`。tile 配置 `mma_tiler` 取 `(16, 16)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L10)

<a id="rule-15235504f2d90"></a> `pipelining`。tile 配置 `mma_tiler` 取 `(16, 16)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L10)

<a id="rule-b14e10ebf2955"></a> `quantization_cute_dsl_utils`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L43)

<a id="rule-3742743c7bb69"></a> `examples`。warp 数 `WARPS_PER_BLOCK` 取 `THREADS // 32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L16)

<a id="rule-d0508a78c095b"></a> `gqa_decode`。参与组或分组 `warpgroup_warps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L35)

<a id="rule-c3c23bbf4ecc3"></a> `test_score_mod`。向量宽度或组织 `TEST_PAIRS_WITH_AUX_TENSORS_VECTORIZED` 取 `[(score_mod_10, score_mod_10_vectorized), (score_mod_11, score_mod_11_vectorized)]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L88)

<a id="rule-38cde4f0610da"></a> `test_score_mod`。向量宽度或组织 `TEST_PAIRS_WITH_AUX_TENSORS_VECTORIZED` 取 `[(score_mod_10, score_mod_10_vectorized), (score_mod_11, score_mod_11_vectorized)]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L82)

<a id="rule-ccdd6bc89ef7e"></a> `examples`。块配置 `BLOCKS_PER_SM` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L17)

<a id="rule-8780b9dc24c81"></a> `test_mask_mod_varlen`。块配置 `BLOCK_SPARSE_MASK_NAMES` 取 `['causal', 'block_diagonal', 'mini_causal', 'prefix_lm', 'sliding_window', 'dilated_sliding_window', 'document', 'ima']`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L877)

<a id="rule-d5d8728f66a20"></a> `test_mask_mod_varlen`。块配置 `BLOCK_SPARSE_SEQLEN_CONFIGS` 取 `[([128, 192, 256], [128, 192, 256]), ([64, 128], [64, 128]), ([256, 512, 256], [256, 512, 256]), ([128, 192, 256], [64, 128, 192])]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L888)

<a id="rule-bd83a3f89c156"></a> `quantization_cute_dsl_utils`。块配置 `SF_BLOCKS_PER_WARP_SMALL` 取 `WARP_SIZE // THREADS_PER_SF_SMALL`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L53)

<a id="rule-13bf4d49d174a"></a> `quantization_cute_dsl_utils`。块配置 `SF_BLOCKS_PER_WARP` 取 `WARP_SIZE // THREADS_PER_SF`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L48)

<a id="rule-00eaaaf07f55d"></a> `examples`。块配置 `TOTAL_BLOCKS` 取 `16`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L18)

<a id="rule-1f4fc0332cf67"></a> `test_mask_mod_varlen`。块配置 `VARLEN_BLOCK_SPARSE_SPLITKV_MASKS` 取 `['all_true', 'causal', 'sliding_window', 'prefix_lm', 'block_diagonal']`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1054)

<a id="rule-950c6ccd33e82"></a> `test_mask_mod_varlen`。块配置 `VARLEN_BLOCK_SPARSE_SPLITKV_SEQLENS` 取 `[([128], [2048]), ([96], [1536]), ([128, 64], [2048, 1024]), ([1, 128], [256, 2048])]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1047)

<a id="rule-057c8db3eac83"></a> `compute_block_sparsity`。块配置 `compute_block_sparsity.compile_cache` 取 `{}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L378)

<a id="rule-f81a91a00dc0d"></a> `compute_block_sparsity`。块配置 `compute_block_sparsity.compile_cache` 取 `{}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L551)

<a id="rule-927ceaa3c612e"></a> `quantization_cute_dsl_utils`。尺寸 `ROW_TILE_SIZE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L59)

<a id="rule-309d76017b1c9"></a> `test_multi_gpu_cute_dsl_blockscaled_gemm_fusion`。屏障 `barrier_flag_local_handle_list` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_multi_gpu_cute_dsl_blockscaled_gemm_fusion.py#L32)

<a id="rule-1d410d0bf9f57"></a> `gqa_decode`。所选模式 `mma_modes` 取 `(0, 1, 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L32)

<a id="rule-fb69a2cf19c0b"></a> `mask_mod_definitions`。掩码或有效范围 `EXTRA_SCALAR_MASKS` 取 `{'packed_aux': cute_packed_mask_aux}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L723)

<a id="rule-ac99484fc8775"></a> `copy_utils`。掩码或有效范围 `Sm100MmaPeerBitMask` 取 `4278190079`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L24)

<a id="rule-9b14216011d19"></a> `nvmmh_heuristic`。数据类型 `_TORCH_DTYPE_TO_NVMMH_PRECISION` 取 `{torch.bfloat16: 'BSB', torch.float16: 'HSH', torch.float32: 'SSS'}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/nvmmh_heuristic.py#L81)

<a id="rule-4a1e879d4eda5"></a> `bench_utils`。数据类型 `_TORCH_TO_CUDNN_DTYPE` 取 `{torch.float16: 'HALF', torch.bfloat16: 'BFLOAT16', torch.float32: 'FLOAT', torch.int32: 'INT32', torch.int64: 'INT64'}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/bench_utils.py#L70)

<a id="rule-c8409b53c8c79"></a> `bench_utils`。数据类型 `_TORCH_TO_CUDNN_DTYPE` 取 `{torch.float16: 'HALF', torch.bfloat16: 'BFLOAT16', torch.float32: 'FLOAT', torch.int32: 'INT32', torch.int64: 'INT64'}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/bench_utils.py#L117)

<a id="rule-e22eb4b04325a"></a> `batch_decode`。数据类型 `_TORCH_TO_CUTLASS_DTYPE` 取 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float8_e5m2: cutlass.Float8E5M2, torch.float8_e4m3fn: cutlass.Float8E4M3FN}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L40)

<a id="rule-1568492c0b474"></a> `cute_dsl_utils`。数据类型 `torch2cute_dtype_map` 取 `{torch.float16: Float16, torch.bfloat16: BFloat16, torch.float32: Float32, torch.int32: Int32, torch.int64: Int64}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cute_dsl_utils.py#L56)

<a id="rule-440350e113597"></a> `cute_dsl_utils`。数据类型 `torch2cute_dtype_map` 取 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float32: cutlass.Float32}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/cute_dsl_utils.py#L27)

<a id="rule-76793e7ce837d"></a> `interface`。数据类型 `torch2cute_dtype_map` 取 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float32: cutlass.Float32}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L248)

<a id="rule-0d19c9dec4ac9"></a> `interface`。数据类型 `torch2cute_dtype_map` 取 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float32: cutlass.Float32}`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L142)

<a id="rule-7995f83e64687"></a> `_utils`。数据类型 `torch2cute_dtype_map` 取 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16}`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L77)

<a id="rule-8a9e15448b9d8"></a> `rounding`。步幅 `EPILOGUE_SR_SEED_BATCH_STRIDE` 取 `17`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rounding.py#L34)

<a id="rule-1baae0b02d15d"></a> `rounding`。步幅 `EPILOGUE_SR_SEED_M_STRIDE` 取 `65537`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rounding.py#L32)

<a id="rule-a069dcc4cb136"></a> `rounding`。步幅 `EPILOGUE_SR_SEED_N_STRIDE` 取 `257`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rounding.py#L33)

<a id="rule-6cc727603218e"></a> `rounding`。步幅 `EPILOGUE_SR_SEED_SUBTILE_STRIDE` 取 `7`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rounding.py#L35)

<a id="rule-7a5594356ca3d"></a> `_utils`。流水级数 `SM80_BWD_DKDV_NUM_STAGES_DO` 取 `2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L46)

<a id="rule-420fa5797df4b"></a> `_utils`。流水级数 `SM80_BWD_DKDV_NUM_STAGES_Q` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L45)

<a id="rule-dbb34e506b9bf"></a> `_utils`。流水级数 `SM80_BWD_DQ_NUM_STAGES_DO` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L53)

<a id="rule-0c31a8b4c8a05"></a> `_utils`。流水级数 `SM80_BWD_DQ_NUM_STAGES_Q` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L52)

<a id="rule-2866a4ca3558a"></a> `_utils`。流水级数 `SM80_FWD_NUM_STAGES` 取 `2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L36)

<a id="rule-9a533fe759601"></a> `rmsnorm_config`。流水级数 `_AUTOTUNE_SMEM_STAGES` 取 `(2, 3)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L296)

<a id="rule-779fb9e2e98f4"></a> `pipelining`。流水级数 `num_stages` 取 `3`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L8)

<a id="rule-b2eec6447f7e1"></a> `quantization_cute_dsl_utils`。线程布局 `ELTS_PER_THREAD_SMALL` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L51)

<a id="rule-52065381d7f71"></a> `quantization_cute_dsl_utils`。线程布局 `ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L46)

<a id="rule-9c16d7ffd2815"></a> `quantization_cute_dsl_utils`。线程布局 `MXFP4_ELTS_PER_THREAD` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L80)

<a id="rule-6186217c47f67"></a> `rmsnorm_config`。线程布局 `_CTA_THREAD_SIZE` 取 `(128, 256)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L285)

<a id="rule-eafbf86dafdb5"></a> `core`。线程数 `NUM_THREADS` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L417)

<a id="rule-7756df7bb1d2a"></a> `_utils`。线程数 `SM80_BWD_DKDV_NUM_THREADS` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L47)

<a id="rule-106bdccda741c"></a> `_utils`。线程数 `SM80_BWD_DQ_NUM_THREADS` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L54)

<a id="rule-1c6307f889abf"></a> `_utils`。线程数 `SM80_FWD_NUM_THREADS` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L37)

<a id="rule-55bbb679062ea"></a> `quantization_cute_dsl_utils`。线程数 `THREADS_PER_SF_SMALL` 取 `SF_VEC_SIZE // ELTS_PER_THREAD_SMALL`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L52)

<a id="rule-f165ff592ecf2"></a> `quantization_cute_dsl_utils`。线程数 `THREADS_PER_SF` 取 `SF_VEC_SIZE // ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L47)

<a id="rule-28bf788962b77"></a> `examples`。线程数 `THREADS` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L15)

<a id="rule-572c5666fa10d"></a> `rmsnorm_config`。线程数 `_AUTOTUNE_THREADS_PER_REDUCTION_DIM` 取 `(64, 128, 256)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L292)

<a id="rule-588b10d635640"></a> `rmsnorm_config`。线程数 `_THREADS_PER_REDUCTION_DIM` 取 `(8, 16, 32, 64, 128, 256)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L291)

<a id="rule-3cb2e6ea0ede6"></a> `gqa_decode`。线程数 `warp_threads` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L34)

<a id="rule-d85b6ff4e2a8a"></a> `gqa_decode`。线程数 `warpgroup_threads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L36)

<a id="rule-1ba081643c414"></a> `quantization_cute_dsl_utils`。缩放项 `MXFP4_GLOBAL_SCALE_FACTOR` 取 `448.0 * 6.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L86)

<a id="rule-431b7cafdcfa2"></a> `AddRMSNormFP4QuantKernel.__call__`。tile 配置 `tiler_mn` 取 `(self.rows_per_block, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L313)

<a id="rule-3ce27246d4b4e"></a> `AddRMSNormFP4QuantKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L148)

<a id="rule-33063dad85cee"></a> `AddRMSNormFP4QuantKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `H // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L150)

<a id="rule-5f7f202ae6078"></a> `AddRMSNormFP4QuantKernel.__init__`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L138)

<a id="rule-818457d30194e"></a> `AddRMSNormFP4QuantKernel.__init__`。分支 `output_swizzled or output_both_sf_layouts`。tile 配置 `self.num_k_tiles` 取 `(num_col_vecs + 3) // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L155)

<a id="rule-b7bb059840e2b"></a> `AddRMSNormFP4QuantKernel.__init__`。分支 `output_swizzled or output_both_sf_layouts`。步幅 `self.k_tile_stride` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L156)

<a id="rule-150785f094930"></a> `AddRMSNormFP4QuantKernel.__init__`。分支 `scale_format is None`。缩放项 `self.scale_format` 取 `'ue8m0' if block_size == 32 else 'e4m3'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L124)

<a id="rule-11463bdf5115b"></a> `AddRMSNormFP4QuantKernel._estimate_smem_bytes`。tile 配置 `cols_per_tile` 取 `vec_size * num_vec_blocks * threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L222)

<a id="rule-9145775d0080c"></a> `AddRMSNormFP4QuantKernel._estimate_smem_bytes`。tile 配置 `tile_bytes` 取 `rows_per_block * cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L224)

<a id="rule-b9abf0b536a19"></a> `AddRMSNormFP4QuantKernel._estimate_smem_bytes`。块配置 `rows_per_block` 取 `num_threads // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L215)

<a id="rule-adc1fe876172e"></a> `AddRMSNormFP4QuantKernel._make_tv_layout`。几何形状 `shape` 取 `((threads_per_row, rows_per_block), (vec_size, num_vec_blocks))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L241)

<a id="rule-c8f3ca8269d10"></a> `AddRMSNormFP4QuantKernel._make_tv_layout`。步幅 `stride` 取 `((vec_size * rows_per_block, 1), (rows_per_block, rows_per_block * vec_size * threads_per_row))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L245)

<a id="rule-d7486fee247c0"></a> `AddRMSNormFP4QuantKernel._smem_size_in_bytes`。tile 配置 `r_tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L255)

<a id="rule-c57e8f51a3148"></a> `AddRMSNormFP4QuantKernel._smem_size_in_bytes`。tile 配置 `x_tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L254)

<a id="rule-19018b9bd4f5c"></a> `AddRMSNormFP4QuantKernel._smem_size_in_bytes`。分支 `self.cluster_n == 1`。tile 配置 `h_tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L259)

<a id="rule-78dc12213391b"></a> `AddRMSNormFP4QuantKernel._smem_size_in_bytes`。分支 `self.cluster_n == 1`。tile 配置 `w_tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L258)

<a id="rule-ef5a50d6a2e25"></a> `AddRMSNormFP4QuantKernel._smem_size_in_bytes`。分支 `非（self.cluster_n == 1）`。tile 配置 `h_tile_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L263)

<a id="rule-c1f5ef233ea0a"></a> `AddRMSNormFP4QuantKernel._smem_size_in_bytes`。分支 `非（self.cluster_n == 1）`。tile 配置 `w_tile_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L262)

<a id="rule-78c7e09a58d5c"></a> `AddRMSNormFP4QuantKernel.kernel`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L388)

<a id="rule-909da0700c4e3"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M`。线程布局 `num_sf_per_thread` 取 `(num_sf_blocks_per_row + threads_per_row - 1) // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L570)

<a id="rule-56d08af495139"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row`。块配置 `block_start` 取 `sf_idx * block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L578)

<a id="rule-b65e6855f042a"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)`。缩放项 `inv_scale` 取 `fp8_e4m3_to_f32_and_rcp(scale_fp8_u32) * global_scale_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L596)

<a id="rule-5c2f92b955b0e"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)`。缩放项 `scale_float` 取 `global_scale_val * max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L590)

<a id="rule-cd52304118c0a"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L605)

<a id="rule-49ee7cedcaef8"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L606)

<a id="rule-584265c4eb1e3"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)；cutlass.const_expr(self.output_both_sf_layouts)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L607)

<a id="rule-b5478b089971e"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L621)

<a id="rule-57a169ea998c1"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L622)

<a id="rule-4bf2d0519f225"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L623)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
