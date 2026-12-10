# SM120 · 内核配置如何取值（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ec33af5d3b217"></a> `VLoader`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L44)

<a id="rule-d4ed791b83c96"></a> `WarpGroupConstants`。参与组或分组 `kWarpsPerGroup` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/warpgroup.cuh#L28)

<a id="rule-8449506d4e22c"></a> `WarpGroupConstants`。线程数 `kThreadsPerGroup` 取 `kThreadsPerWarp * kWarpsPerGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/warpgroup.cuh#L29)

<a id="rule-0cc892b7c58b6"></a> `WarpGroupConstants`。线程数 `kThreadsPerWarp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/warpgroup.cuh#L27)

<a id="rule-54ef260112064"></a> `_FullyFusedDeltaRuleSm120.__call__`。数据类型 `dtype_bytes` 取 `self.dtype.width // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1537)

<a id="rule-3101ee40e1568"></a> `_FullyFusedDeltaRuleSm120.can_implement`。对齐要求 `alignment` 取 `16 // element_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L103)

<a id="rule-cf6d9998cba94"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。几何形状 `tile_shape_newv` 取 `(d, blk_kv, blk_kv)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L740)

<a id="rule-57836000f9c32"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。几何形状 `tile_shape_o1` 取 `(d, blk_q, d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L737)

<a id="rule-510c18edacd02"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。几何形状 `tile_shape_o2` 取 `(d, blk_q, blk_kv)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L738)

<a id="rule-44983127b5704"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。几何形状 `tile_shape_qk` 取 `(blk_q, blk_kv, d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L735)

<a id="rule-8b3f49b5cae3a"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。几何形状 `tile_shape_sk` 取 `(d, blk_kv, d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L739)

<a id="rule-2ccd17c296da1"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。线程布局 `kk_thread_idx` 取 `thread_idx % cutlass.Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L728)

<a id="rule-a89bdd2e6ddb8"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。线程布局 `qk_thread_idx` 取 `thread_idx % cutlass.Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L729)

<a id="rule-30ad5a0b9fadf"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。线程布局 `thread_idx` 取 `tidx - cutlass.Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L727)

<a id="rule-e20432bff17bd"></a> `_FullyFusedDeltaRuleSm120.get_register_requirements`。寄存器项 `load_registers` 取 `40 - 2 * reg_alloc_granularity`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L63)

<a id="rule-9822ef6d0b01e"></a> `_FullyFusedDeltaRuleSm120.get_register_requirements`。寄存器项 `total_registers` 取 `round_down(64 * 1024 // min_blocks_per_multiprocessor, max_threads_per_block * reg_alloc_granularity) // threads_per_warp_group`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L64)

<a id="rule-ace4886b7a3c3"></a> `_FullyFusedDeltaRuleSm120.kernel`。参与组或分组 `NUM_LOAD_WARP_GROUPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1667)

<a id="rule-c6750fe006288"></a> `_FullyFusedDeltaRuleSm120.kernel`。参与组或分组 `NUM_MMA_WARP_GROUPS` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1668)

<a id="rule-90396cc444887"></a> `_FullyFusedDeltaRuleSm120.kernel`。参与组或分组 `WARPS_PER_WARP_GROUP` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1670)

<a id="rule-99b6f44ea4e02"></a> `_FullyFusedDeltaRuleSm120.kernel`。块配置 `MIN_BLOCKS_PER_MP` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1671)

<a id="rule-9635239f526ed"></a> `_FullyFusedDeltaRuleSm120.kernel`。块配置 `num_blocks` 取 `(work_desc.seq_len + cutlass.Int32(self.BLK_KV) - cutlass.Int32(1)) // cutlass.Int32(self.BLK_KV)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1704)

<a id="rule-10322e08ccd19"></a> `_FullyFusedDeltaRuleSm120.kernel`。线程数 `MAX_THREADS_PER_BLOCK` 取 `(NUM_LOAD_WARP_GROUPS + NUM_MMA_WARP_GROUPS) * THREADS_PER_WARP_GROUP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1672)

<a id="rule-d6ca93825c974"></a> `_FullyFusedDeltaRuleSm120.kernel`。线程数 `THREADS_PER_WARP_GROUP` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1669)

<a id="rule-272bfed4793fc"></a> `_check_inputs`。缩放项 `expected_v_scale` 取 `(batch, num_heads, head_dim, seq_len // 16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L275)

<a id="rule-a3ff136a5ff62"></a> `_convert_layout_acc_mn`。分支 `cutlass.const_expr(transpose)`。几何形状 `shape` 取 `(shape[1], shape[0], *shape[2:])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L160)

<a id="rule-840e60b522fe3"></a> `_convert_layout_acc_mn`。分支 `cutlass.const_expr(transpose)`。步幅 `stride` 取 `(stride[1], stride[0], *stride[2:])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L161)

<a id="rule-f4aa163a426f5"></a> `_prepare_mxfp8`。坐标布局 `sflayout` 取 `SfLayout.layout_128x4 if swizzled else SfLayout.layout_linear`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8_sm120.py#L28)

<a id="rule-5eedc228b37e7"></a> `_reference_attention`。缩放项 `sm_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_nvfp4_attention_sm120.py#L74)

<a id="rule-1f74f311197e1"></a> `_select_default_mma_tiler_mn`。tile 配置 `coarse_tile` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2513)

<a id="rule-620224c120d02"></a> `_select_default_mma_tiler_mn`。tile 配置 `coarse_tiles` 取 `(m + coarse_tile[0] - 1) // coarse_tile[0] * ((n + coarse_tile[1] - 1) // coarse_tile[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2530)

<a id="rule-c887a0ea30216"></a> `_select_default_mma_tiler_mn`。分支 `m <= 128 and coarse_tiles < max(1, sm_count // 2)`。tile 配置 `medium_tile` 取 `(128, 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2545)

<a id="rule-82b1208892b4a"></a> `_select_default_mma_tiler_mn`。分支 `m <= 128 and coarse_tiles < max(1, sm_count // 2)`。tile 配置 `medium_tiles` 取 `(m + medium_tile[0] - 1) // medium_tile[0] * ((n + medium_tile[1] - 1) // medium_tile[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2546)

<a id="rule-4f9de40de396d"></a> `bench_config`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(config.head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L318)

<a id="rule-1b7fc89cd32da"></a> `bench_sparse_mla_sm120`。块配置 `num_blocks` 取 `16384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L144)

<a id="rule-d77a4ac1fb617"></a> `bench_sparse_mla_sm120`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L172)

<a id="rule-38024e942441c"></a> `bench_sparse_mla_sm120_dsv3_2`。块配置 `num_blocks` 取 `16384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L321)

<a id="rule-89bdc1e2b4215"></a> `bench_sparse_mla_sm120_dsv3_2`。块配置 `page_block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L318)

<a id="rule-5fa34bb2a6df3"></a> `bench_sparse_mla_sm120_dsv3_2`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L348)

<a id="rule-0c6d8a42bc7c5"></a> `bench_sparse_mla_sm120_dsv4_dual`。块配置 `main_blocks` 取 `16384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L246)

<a id="rule-b4447b0593032"></a> `bench_sparse_mla_sm120_dsv4_dual`。缩放项 `sm_scale` 取 `d_qk ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L274)

<a id="rule-644a92a2abc3f"></a> `dequantize_kv_dsv3_2`。尺寸 `(d_nope, d_rope, tile_size, num_tiles)` 取 `(512, 64, 128, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L190)

<a id="rule-c8b138364b617"></a> `dequantize_kv_dsv3_2`。缩放项 `scale_bytes` 取 `num_tiles * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L191)

<a id="rule-6516f45def941"></a> `dequantize_kv_dsv4`。尺寸 `(d_nope, d_rope, tile_size, num_tiles)` 取 `(448, 64, 64, 7)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L101)

<a id="rule-7284eaf0a5ebc"></a> `dequantize_kv_dsv4`。步幅 `data_stride` 取 `d_nope + d_rope * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L102)

<a id="rule-25c56d21d533a"></a> `dequantize_kv_dsv4`。缩放项 `scale_bytes` 取 `num_tiles + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L103)

<a id="rule-a4b967df68eb6"></a> `dequantize_kv_dsv4`。缩放项 `scale_off` 取 `bs * data_stride + tok * scale_bytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L111)

<a id="rule-16f4024619cd5"></a> `detail`。数据类型 `SF_DTYPE` 取 `dl_uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mxfp8_gemm_cutlass_sm120.cu#L91)

<a id="rule-95aef99239e3f"></a> `flashinfer`。tile 配置 `DSV3_2_QK_N_TILES` 取 `DSV3_2_ENTRIES_PER_WARP / 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L51)

<a id="rule-ae2b65f7205d5"></a> `flashinfer`。tile 配置 `DSV4_QK_N_TILES` 取 `DSV4_ENTRIES_PER_WARP / 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L44)

<a id="rule-49cf16c4c669e"></a> `flashinfer`。tile 配置 `kTileK_M64` 取 `(GranK == 32) ? 64 : 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/cute_sm120_mxfp8_runner.cu#L87)

<a id="rule-9821773b90566"></a> `flashinfer`。warp 数 `DSV3_2_IO_WARPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L42)

<a id="rule-a7427db00787d"></a> `flashinfer`。warp 数 `DSV3_2_N_TOTAL_WARPS` 取 `DSV3_2_N_WARPS + DSV3_2_IO_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L43)

<a id="rule-bd7e03d843230"></a> `flashinfer`。warp 数 `DSV3_2_N_WARPS` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L41)

<a id="rule-da0800e6a101d"></a> `flashinfer`。warp 数 `DSV4_IO_WARPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L35)

<a id="rule-02a7e89e0a7fb"></a> `flashinfer`。warp 数 `DSV4_N_TOTAL_WARPS` 取 `DSV4_N_WARPS + DSV4_IO_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L36)

<a id="rule-3b40d46e3ead0"></a> `flashinfer`。warp 数 `DSV4_N_WARPS` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L34)

<a id="rule-55569a0af6634"></a> `flashinfer`。warp 配置 `DSV3_2_ENTRIES_PER_WARP` 取 `DSV3_2_BI / DSV3_2_N_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L50)

<a id="rule-3cca09d16b711"></a> `flashinfer`。warp 配置 `DSV4_ENTRIES_PER_WARP` 取 `DSV4_BI / DSV4_N_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L43)

<a id="rule-c6b8b53b7721f"></a> `flashinfer`。线程数 `DSV3_2_BLOCK_THREADS` 取 `DSV3_2_N_TOTAL_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L44)

<a id="rule-0514dbe91cc95"></a> `flashinfer`。线程数 `DSV3_2_IO_THREADS` 取 `DSV3_2_IO_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L46)

<a id="rule-0a1147a6bb17b"></a> `flashinfer`。线程数 `DSV3_2_MATH_THREADS` 取 `DSV3_2_N_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L45)

<a id="rule-c4b1b70ed6d65"></a> `flashinfer`。线程数 `DSV4_BLOCK_THREADS` 取 `DSV4_N_TOTAL_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L37)

<a id="rule-433818d9324b2"></a> `flashinfer`。线程数 `DSV4_IO_THREADS` 取 `DSV4_IO_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L39)

<a id="rule-b33d6ca22ecee"></a> `flashinfer`。线程数 `DSV4_MATH_THREADS` 取 `DSV4_N_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L38)

<a id="rule-0330a9e600241"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L154)

<a id="rule-ffd445b964f85"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L157)

<a id="rule-7a6ce630a2a2c"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。C 的对齐常量 `AlignmentC` 取 `0`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L161)

<a id="rule-c7d215d94a6eb"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L162)

<a id="rule-1fa74200be0f9"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。缩放项 `ScaleGranularity` 取 `Gemm::GemmKernel::CollectiveMainloop::TiledMma::SFVecSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L200)

<a id="rule-b5891120cae09"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L155)

<a id="rule-7625844996888"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L158)

<a id="rule-ff0a3f461fa06"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。C 的对齐常量 `AlignmentC` 取 `0`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L162)

<a id="rule-72690e8f88662"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L163)

<a id="rule-555370fb67bcf"></a> `group_gemm`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。缩放项 `ScaleGranularity` 取 `Gemm::GemmKernel::CollectiveMainloop::TiledMma::SFVecSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L203)

<a id="rule-72a73a657df2c"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L74)

<a id="rule-c020ef51a9b12"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L74)

<a id="rule-142b704ccaa6b"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L84)

<a id="rule-702b86b4000a2"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L84)

<a id="rule-a5686f94cb78f"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L80)

<a id="rule-a2695f50d77b3"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L80)

<a id="rule-c63d4a88fc766"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L73)

<a id="rule-c2d1a5981b81a"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L73)

<a id="rule-cedf158e0df5f"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L74)

<a id="rule-3afa9162d57d8"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L74)

<a id="rule-20b28a75a9307"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L73)

<a id="rule-dfeddf030f681"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L73)

<a id="rule-2f40ea80a1c99"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L81)

<a id="rule-9e643f9049205"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L81)

<a id="rule-666abd5422bc4"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L73)

<a id="rule-5aa189bcb33b8"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L73)

<a id="rule-8d0577cb10034"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L74)

<a id="rule-9ae052486ef73"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L74)

<a id="rule-342215c68d8e9"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L73)

<a id="rule-3908befabea7b"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L73)

<a id="rule-afef570585fb3"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L74)

<a id="rule-99429e93a4605"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L74)

<a id="rule-5eec9fd0fe380"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L73)

<a id="rule-04ecade9dbc0f"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 2 除以 `ElementA` 的逻辑位宽，即该路径按 2 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L73)

<a id="rule-ce069ca0f923b"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L75)

<a id="rule-9772f582b7d47"></a> `kernel_1`。分支 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L75)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
