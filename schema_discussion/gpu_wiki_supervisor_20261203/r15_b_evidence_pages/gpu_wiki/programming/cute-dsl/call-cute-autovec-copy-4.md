# cute.autovec_copy · 调用时的参数与作用域（4）

根据两侧视图可证明的连续性和对齐选择向量搬运。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-965a1a53c263ad"></a> `gdn_wide_vec_kernel`：`ht0_pre`，`r_hb0`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1052 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1052)

<a id="args-65d837421712d5"></a> `gdn_wide_vec_kernel`：`ht1`，`r_hb1`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1241)

<a id="args-44a01030b8ce33"></a> `gdn_wide_vec_kernel`：`ht1_pre`，`r_hb1`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1057 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1057)

<a id="args-5cf9d77e488250"></a> `gdn_wide_vec_kernel`：`ht2`，`r_hb2`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1246)

<a id="args-033c8f25e7251c"></a> `gdn_wide_vec_kernel`：`ht2_pre`，`r_hb2`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1062 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1062)

<a id="args-ce87561f915acc"></a> `gdn_wide_vec_kernel`：`ht3`，`r_hb3`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1251)

<a id="args-9dbb9815a6228d"></a> `gdn_wide_vec_kernel`：`ht3_pre`，`r_hb3`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1067 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1067)

<a id="args-3efa42ca32b17b"></a> `gdn_wide_vec_kernel`：`k_tile_pre`，`r_k_bf16`。 [gdn_decode_bf16_state.py 第 1119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1119)

<a id="args-0076907b168815"></a> `gdn_wide_vec_kernel`：`q_tile_pre`，`r_q_bf16`。 [gdn_decode_bf16_state.py 第 1115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1115)

<a id="args-141b03473c9fc7"></a> `gdn_wide_vec_kernel`：`r_hb0`，`ht_w0`。 [gdn_decode_bf16_state.py 第 1607 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1607)

<a id="args-75a5bffff2477a"></a> `gdn_wide_vec_kernel`：`r_hb0`，`it0`。 [gdn_decode_bf16_state.py 第 1577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1577)

<a id="args-33b0c82129b0e4"></a> `gdn_wide_vec_kernel`：`r_hb1`，`ht_w1`。 [gdn_decode_bf16_state.py 第 1608 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1608)

<a id="args-8f8f00a0916010"></a> `gdn_wide_vec_kernel`：`r_hb1`，`it1`。 [gdn_decode_bf16_state.py 第 1578 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1578)

<a id="args-6a68ab2416374c"></a> `gdn_wide_vec_kernel`：`r_hb2`，`ht_w2`。 [gdn_decode_bf16_state.py 第 1609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1609)

<a id="args-b46fbaf018887d"></a> `gdn_wide_vec_kernel`：`r_hb2`，`it2`。 [gdn_decode_bf16_state.py 第 1579 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1579)

<a id="args-2a7a77b46dc799"></a> `gdn_wide_vec_kernel`：`r_hb3`，`ht_w3`。 [gdn_decode_bf16_state.py 第 1610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1610)

<a id="args-25321dda87aca0"></a> `gdn_wide_vec_kernel`：`r_hb3`，`it3`。 [gdn_decode_bf16_state.py 第 1580 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1580)

<a id="args-4d53de77475a32"></a> `gdn_wide_vec_kernel`：`r_o4_bf16`，`o_slice`。 [gdn_decode_bf16_state.py 第 1536 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1536)

<a id="args-7a500287f6be2a"></a> `gdn_wide_vec_kernel_t1`：`ht0`，`r_hb0`。 [gdn_decode_bf16_state.py 第 2195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2195)

<a id="args-e2f280833d3c20"></a> `gdn_wide_vec_kernel_t1`：`ht1`，`r_hb1`。 [gdn_decode_bf16_state.py 第 2196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2196)

<a id="args-80679218dffcc4"></a> `gdn_wide_vec_kernel_t1`：`ht2`，`r_hb2`。 [gdn_decode_bf16_state.py 第 2197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2197)

<a id="args-ec108f9ab04555"></a> `gdn_wide_vec_kernel_t1`：`ht3`，`r_hb3`。 [gdn_decode_bf16_state.py 第 2198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2198)

<a id="args-f6a6cf534f6855"></a> `gdn_wide_vec_kernel_t1`：`k_tile_pre`，`r_k_bf16`。 [gdn_decode_bf16_state.py 第 2089 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2089)

<a id="args-fc2971e5bfab04"></a> `gdn_wide_vec_kernel_t1`：`q_tile_pre`，`r_q_bf16`。 [gdn_decode_bf16_state.py 第 2088 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2088)

<a id="args-9ed16878b1ae94"></a> `gdn_wide_vec_kernel_t1`：`r_hb0`，`ht_w0`。 [gdn_decode_bf16_state.py 第 2407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2407)

<a id="args-f6aaba22a8e656"></a> `gdn_wide_vec_kernel_t1`：`r_hb0`，`it0`。 [gdn_decode_bf16_state.py 第 2392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2392)

<a id="args-e1d39706f51f7e"></a> `gdn_wide_vec_kernel_t1`：`r_hb1`，`ht_w1`。 [gdn_decode_bf16_state.py 第 2408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2408)

<a id="args-1e593811d3d639"></a> `gdn_wide_vec_kernel_t1`：`r_hb1`，`it1`。 [gdn_decode_bf16_state.py 第 2393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2393)

<a id="args-c6fb3580b9636f"></a> `gdn_wide_vec_kernel_t1`：`r_hb2`，`ht_w2`。 [gdn_decode_bf16_state.py 第 2409 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2409)

<a id="args-f1f9a7405119b6"></a> `gdn_wide_vec_kernel_t1`：`r_hb2`，`it2`。 [gdn_decode_bf16_state.py 第 2394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2394)

<a id="args-1a7c461a1939f8"></a> `gdn_wide_vec_kernel_t1`：`r_hb3`，`ht_w3`。 [gdn_decode_bf16_state.py 第 2410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2410)

<a id="args-4d12d47615bde9"></a> `gdn_wide_vec_kernel_t1`：`r_hb3`，`it3`。 [gdn_decode_bf16_state.py 第 2395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2395)

<a id="args-974bd4e6f36af9"></a> `get_cute_packed_mask_aux_vec._mod`：`packed_chunk`，`loaded`。 [mask_mod_definitions.py 第 680 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L680)

<a id="args-413bcbfa468f5d"></a> `kernel`：`tCrC`，`tDgC[None, None, i]`。 [dense_gemm_2.py 第 300 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L300)

<a id="args-a453b9d6c1a828"></a> `kernel`：`tCrC`，`tTRgC_tile[None, None, None, i]`。 [dense_gemm_1.py 第 415 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L415)

<a id="args-22f49fdc79a22e"></a> `load_s2r`：`src`，`dst`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 165 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L165)

<a id="args-35ebbc607cf430"></a> `sgemm_kernel`：`tCsA[None, None, mma_k_idx]`，`tCrA[None, None, mma_k_idx]`。 [mma_atom.py 第 94 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L94)

<a id="args-1b85ed08d48156"></a> `sgemm_kernel`：`tCsA_[None, None, 0]`，`tCrA[None, None, 0]`。 [pipelining.py 第 115 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L115)

<a id="args-bbc0a08ccf7f21"></a> `sgemm_kernel`：`tCsA_[None, None, mma_k_next]`，`tCrA[None, None, mma_k_next]`。 [pipelining.py 第 133 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L133)

<a id="args-d36d97c1a7ab55"></a> `sgemm_kernel`：`tCsB[None, None, mma_k_idx]`，`tCrB[None, None, mma_k_idx]`。 [mma_atom.py 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L95)

<a id="args-d2c6d9dcd1f71b"></a> `sgemm_kernel`：`tCsB_[None, None, 0]`，`tCrB[None, None, 0]`。 [pipelining.py 第 116 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L116)

<a id="args-3ea21db096d4e5"></a> `sgemm_kernel`：`tCsB_[None, None, mma_k_next]`，`tCrB[None, None, mma_k_next]`。 [pipelining.py 第 134 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L134)

<a id="args-09bf6a34224d16"></a> `smem_load_bf16x8_sw128`：`smem_t`，`rmem_t`。 [chunk_wy_dqkg_sm100.py 第 140 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L140)

<a id="args-bee7c420ac9b9d"></a> `smem_store_bf16x8_sw128`：`data`，`smem_t`。 [chunk_wy_dqkg_sm100.py 第 171 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L171)

<a id="args-a7236b6fb48a6d"></a> `smem_store_f32x4_sw128`：`data`，`smem_t`。 [chunk_wy_dqkg_sm100.py 第 231 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L231)

[返回cute.autovec_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
