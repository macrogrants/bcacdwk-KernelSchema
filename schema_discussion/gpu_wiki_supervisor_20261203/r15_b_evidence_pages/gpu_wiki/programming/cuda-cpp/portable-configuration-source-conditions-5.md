# PORTABLE · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-70b658ccc7acc"></a> `library`。tile 调度方式 `TileSchedulerSuffixes` 取 `{TileSchedulerType.Default: '', TileSchedulerType.Persistent: '', TileSchedulerType.StreamK: '_stream_k'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1071)

<a id="rule-344e2d5130984"></a> `racecheck_repro_1d_bulk`。tile 配置 `(N_BLKS, TILE)` 取 `(4, 128)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L19)

<a id="rule-401ad6e3468bc"></a> `racecheck_repro_1d_tensor`。tile 配置 `(N_BLKS, TILE)` 取 `(4, 128)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L19)

<a id="rule-7ddc73cfee700"></a> `example_gemm_trace`。tile 配置 `(TILE_M, TILE_N)` 取 `(128, 192)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/examples/example_gemm_trace.py#L16)

<a id="rule-9f46e1ec7acae"></a> `test_gemm_256x512`。tile 配置 `(TILE_M, TILE_N)` 取 `(256, 512)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L19)

<a id="rule-25be4838835ce"></a> `utils`。tile 配置 `CTA_TILE_Q` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L116)

<a id="rule-3d1babf42205b"></a> `utils`。tile 配置 `CTA_TILE_Q` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L131)

<a id="rule-d0ecb97bfab6e"></a> `utils`。tile 配置 `CTA_TILE_Q` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L126)

<a id="rule-97adfa5491ba0"></a> `utils`。tile 配置 `CTA_TILE_Q` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L121)

<a id="rule-742260f6d3355"></a> `hgemm_mma`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L346)

<a id="rule-e8464377bec33"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1936)

<a id="rule-e7422f71d54e7"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2103)

<a id="rule-a06a6421ca2fc"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2222)

<a id="rule-3a3b7771aa9f3"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2348)

<a id="rule-86dd4e8aad3be"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2479)

<a id="rule-882197e4b4204"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2611)

<a id="rule-2ace8084e0ec6"></a> `hgemm_mma_stage_tn`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L394)

<a id="rule-1e943e1c26b5b"></a> `hgemm_mma_stage_tn`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L572)

<a id="rule-02adeb6c3c1c3"></a> `hgemm_mma_stage_swizzle`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L633)

<a id="rule-29be13a507bb2"></a> `hgemm_mma_stage_swizzle`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L823)

<a id="rule-21663c14e37a9"></a> `hgemm_mma_stage_tn_swizzle`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L467)

<a id="rule-0840be9b502de"></a> `hgemm_mma_stage_tn_swizzle`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L649)

<a id="rule-bcf4645b1e08d"></a> `hgemm_mma_stage_tn_swizzle_x2`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L654)

<a id="rule-7b1fea7688ea4"></a> `hgemm_mma_stage_tn_swizzle_x2`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L836)

<a id="rule-313b807298021"></a> `hgemm_mma_stage_tn_swizzle_x4`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L686)

<a id="rule-c9a31e2a92c05"></a> `hgemm_mma_stage_tn_swizzle_x4`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L907)

<a id="rule-39bbee5e0a642"></a> `hgemm_mma_swizzle`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L558)

<a id="rule-e66825ad6daf2"></a> `hgemm_mma_swizzle`。tile 配置 `MMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L588)

<a id="rule-a11b7742ecf33"></a> `hgemm_mma`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L347)

<a id="rule-f9c1139de4ffd"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1937)

<a id="rule-7187c11970a71"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2104)

<a id="rule-661513a53c4a5"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2223)

<a id="rule-f869df5e9758e"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2349)

<a id="rule-55b9286d93dc4"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2480)

<a id="rule-c8c59c313b044"></a> `hgemm_mma_stage`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2612)

<a id="rule-7abbd41f0f55d"></a> `hgemm_mma_stage_tn`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L395)

<a id="rule-9db0c8142cd3b"></a> `hgemm_mma_stage_tn`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L573)

<a id="rule-0834c39267548"></a> `hgemm_mma_stage_swizzle`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L634)

<a id="rule-e7be99b740d38"></a> `hgemm_mma_stage_swizzle`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L824)

<a id="rule-f14948fcaa5e2"></a> `hgemm_mma_stage_tn_swizzle`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L468)

<a id="rule-8d8ad409b5d84"></a> `hgemm_mma_stage_tn_swizzle`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L650)

<a id="rule-bf1700ccfc7a7"></a> `hgemm_mma_stage_tn_swizzle_x2`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L655)

<a id="rule-a7586fd5161c8"></a> `hgemm_mma_stage_tn_swizzle_x2`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L837)

<a id="rule-1b83e5721f253"></a> `hgemm_mma_stage_tn_swizzle_x4`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L687)

<a id="rule-6ab290d66773a"></a> `hgemm_mma_stage_tn_swizzle_x4`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L908)

<a id="rule-29677283dd1aa"></a> `hgemm_mma_swizzle`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L559)

<a id="rule-02d27b923410b"></a> `hgemm_mma_swizzle`。tile 配置 `MMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L589)

<a id="rule-d906ce4abbb76"></a> `hgemm_mma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K * WARP_TILE_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L650)

<a id="rule-cfb3d87a5ee38"></a> `hgemm_mma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K * WARP_TILE_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1073)

<a id="rule-aaddcd14e67db"></a> `hgemm_mma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K * WARP_TILE_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1477)

<a id="rule-9625408949c50"></a> `hgemm_mma_stage_swizzle`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K * WARP_TILE_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L187)

<a id="rule-71038c99448c8"></a> `hgemm_mma_stage_tn_swizzle_x2`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K * WARP_TILE_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L214)

<a id="rule-05f168be85952"></a> `hgemm_mma_stage_tn_swizzle_x4`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K * WARP_TILE_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L219)

<a id="rule-9b775d612afce"></a> `hgemm_mma`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L84)

<a id="rule-62553d37dcfdb"></a> `hgemm_mma`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L173)

<a id="rule-a5f193bedf719"></a> `hgemm_mma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L133)

<a id="rule-ddd18020eb54d"></a> `hgemm_mma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L350)

<a id="rule-c1a8289d5bb01"></a> `hgemm_mma_stage_tn`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L136)

<a id="rule-b2869fbc88e60"></a> `hgemm_mma_stage_tn_swizzle`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L212)

<a id="rule-5b1a6245cb42f"></a> `hgemm_mma_swizzle`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L84)

<a id="rule-0e31800770582"></a> `hgemm_mma_swizzle`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L173)

<a id="rule-145bb38e2bd8e"></a> `hgemm_mma_swizzle`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L312)

<a id="rule-7fe329d925a23"></a> `hgemm_mma_swizzle`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L406)

<a id="rule-efc5fb86318ef"></a> `mma_simple_swizzle`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, MMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mma_simple_swizzle.cu#L96)

<a id="rule-d0af2fe51edc9"></a> `hgemm_wmma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K * WARP_TILE_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L743)

<a id="rule-52c3e4444bf25"></a> `hgemm_wmma`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L49)

<a id="rule-eeaf111ed7c6e"></a> `hgemm_wmma`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L86)

<a id="rule-8263a5d62e528"></a> `hgemm_wmma`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L167)

<a id="rule-fa87ece4e53b6"></a> `hgemm_wmma`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L283)

<a id="rule-80b4b8f0e3a25"></a> `hgemm_wmma`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L459)

<a id="rule-52f4a54d389d5"></a> `hgemm_wmma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L69)

<a id="rule-08239a6c3b249"></a> `hgemm_wmma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L293)

<a id="rule-0ba6fd7fe54d6"></a> `hgemm_wmma_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L521)

<a id="rule-0dcf3de9e563e"></a> `sgemm_wmma_tf32_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L84)

<a id="rule-7a923c8448391"></a> `sgemm_wmma_tf32_stage`。tile 配置 `NUM_K_TILES` 取 `div_ceil(K, WMMA_K)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L283)

<a id="rule-2030443d5d88d"></a> `ffpa_attn_fwd`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L129)

<a id="rule-5dc27dea949a0"></a> `ffpa_attn_fwd`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1338)

<a id="rule-4d008bbe367e6"></a> `flash_attn_mma_share_kv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L105)

<a id="rule-641c341d30609"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L106)

<a id="rule-11b983c11ccf7"></a> `flash_attn_mma_share_qkv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L105)

<a id="rule-e4eab0959136a"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L106)

<a id="rule-0aa5790a25a2b"></a> `flash_attn_mma_split_kv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L61)

<a id="rule-93f09f06cfe14"></a> `flash_attn_mma_split_q`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L85)

<a id="rule-3937839f2f991"></a> `flash_attn_mma_tiling_qk`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L111)

<a id="rule-e28906413763f"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L112)

<a id="rule-114274dc9750e"></a> `flash_attn_mma_tiling_qkv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L110)

<a id="rule-542704f68f62d"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L111)

<a id="rule-303c0edb2eee4"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L106)

<a id="rule-60f88cb87f19d"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L107)

<a id="rule-d060936714c48"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L101)

<a id="rule-f56829af050b0"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L112)

<a id="rule-9b89b88760aa4"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L164)

<a id="rule-82297ab34d308"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L164)

<a id="rule-b4f5d101159b3"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L164)

<a id="rule-2e33c4e024e49"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L164)

<a id="rule-14c374fdb552a"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L164)

<a id="rule-1ee1a63100bfd"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L162)

<a id="rule-d147141c039a5"></a> `flash_attn_mma_tiling_qk_swizzle_q`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L248)

<a id="rule-1092421ef6f20"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L248)

<a id="rule-d502e3ea56d43"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L248)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
