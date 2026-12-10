# BLACKWELL · 内核配置如何取值（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5fd96ed79632a"></a> `kernel`。tile 配置 `subtile_cnt` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L270)

<a id="rule-5a4e983cce774"></a> `kernel`。tile 配置 `subtile_cnt` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L214)

<a id="rule-95d5bf551d115"></a> `kernel`。tile 配置 `subtile_cnt` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L251)

<a id="rule-261d9e7526010"></a> `kernel`。坐标布局 `epi_smem_layout` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L295)

<a id="rule-2b34f71e1f658"></a> `kernel`。坐标布局 `epi_smem_layout` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L335)

<a id="rule-063e88ef2c054"></a> `kernel`。坐标布局 `epi_smem_layout` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L346)

<a id="rule-925d7fe674af1"></a> `kernel`。分支 `cutlass.const_expr(use_tma_store)`。tile 配置 `num_prev_subtiles` 取 `num_tiles_executed * subtile_cnt`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L537)

<a id="rule-8b1bbb6b50313"></a> `kernel`。分支 `warp_idx < mma_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L559)

<a id="rule-1216d19d49c3e"></a> `kernel`。分支 `warp_idx < mma_warp_id；cutlass.const_expr(use_tma_store)`。tile 配置 `num_prev_subtiles` 取 `num_tiles_executed * subtile_cnt`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L595)

<a id="rule-675120f9bb8e5"></a> `kernel`。分支 `warp_idx == 0`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, 0)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L360)

<a id="rule-2d90348cbd26f"></a> `kernel`。分支 `warp_idx == 0`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_consumer_handle.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L269)

<a id="rule-335680da29d3d"></a> `kernel`。分支 `warp_idx == 0`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_full.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L320)

<a id="rule-2c4e3d6696dff"></a> `kernel`。分支 `warp_idx == 0；is_leader_cta`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_full.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L361)

<a id="rule-8d096bd7618fd"></a> `kernel`。分支 `warp_idx == 0；is_leader_cta`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_full.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L439)

<a id="rule-5531d2033df1c"></a> `kernel`。分支 `warp_idx == 0；is_leader_cta`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_full.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L491)

<a id="rule-f913b889aaccf"></a> `kernel`。分支 `warp_idx == mma_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L499)

<a id="rule-e3b4fe40e500c"></a> `kernel`。分支 `warp_idx == mma_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L432)

<a id="rule-c3d3de542253d"></a> `kernel`。分支 `warp_idx == mma_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L458)

<a id="rule-d309d83bdc0a2"></a> `kernel`。分支 `warp_idx == mma_warp_id；is_leader_cta`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_consumer_state.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L450)

<a id="rule-2cce803afcf72"></a> `kernel`。分支 `warp_idx == mma_warp_id；is_leader_cta`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_consumer_state.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L478)

<a id="rule-f17aac7aba814"></a> `kernel`。分支 `warp_idx == mma_warp_id；is_leader_cta`。块配置 `k_block_coord` 取 `(None, None, k_block_idx, ab_full.index)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L526)

<a id="rule-e55f4eaec7467"></a> `kernel`。分支 `warp_idx == tma_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L458)

<a id="rule-511958afe5456"></a> `kernel`。分支 `warp_idx == tma_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L393)

<a id="rule-549c08f024714"></a> `kernel`。分支 `warp_idx == tma_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L407)

<a id="rule-54cdae4f34943"></a> `kernel`。分支 `warp_idx in epilogue_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L485)

<a id="rule-fa354583eb1db"></a> `kernel`。分支 `warp_idx in epilogue_warp_id`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L521)

<a id="rule-cb43b4defb374"></a> `prepare_tensors`。数据类型 `a_storage_dtype` 取 `torch.uint8 if is_fp8_dtype(a_dtype) else torch_dtype(a_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1471)

<a id="rule-925e1924d2e6a"></a> `prepare_tensors`。数据类型 `b_storage_dtype` 取 `torch.uint8 if is_fp8_dtype(b_dtype) else torch_dtype(b_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1472)

<a id="rule-8e93b39f9ea65"></a> `prepare_tensors`。数据类型 `c_storage_dtype` 取 `torch.uint8 if is_fp8_dtype(c_dtype) else torch_dtype(c_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1473)

<a id="rule-d49a90efda374"></a> `run`。数据类型 `torch_dtypes` 取 `(to_torch_dtype(ab_dtype), to_torch_dtype(ab_dtype), to_torch_dtype(c_dtype))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L531)

<a id="rule-c72207cdf7b17"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L552)

<a id="rule-10f14ff9f8945"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L418)

<a id="rule-1697241db894c"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L510)

<a id="rule-0c72ed2d1ad78"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L581)

<a id="rule-7a17f709fe27d"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L716)

<a id="rule-33834d2b2bd67"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L805)

<a id="rule-9e7d7c121671e"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L867)

<a id="rule-b502dfbfdfad0"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L737)

<a id="rule-f783bf003651e"></a> `run_dense_gemm.make_tensors`。几何形状 `shape` 取 `(mn, k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L784)

<a id="rule-b81bf781732e6"></a> `sm100_4x4x1_kernel_builder`。cluster 配置 `CLUSTER_SHAPE` 取 `(2, 1, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L109)

<a id="rule-c26a5cde5da63"></a> `sm100_4x4x1_kernel_builder`。warp 数 `NUM_WARPS_PER_CTA` 取 `6`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L115)

<a id="rule-2b9c87ada7684"></a> `sm100_4x4x1_kernel_builder`。几何形状 `GRID_SHAPE` 取 `(math.ceil(M / 128), math.ceil(N / 256), 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L110)

<a id="rule-a036ffb814486"></a> `sm100_4x4x1_kernel_builder`。几何形状 `mma_inst_shape_mnk` 取 `(256, 256, 16) if use_2cta_instrs else (128, 256, 16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L122)

<a id="rule-c4bcdcba07dde"></a> `sm100_4x4x1_kernel_builder.kernel`。MMA 组织 `mma_coord_vmnk` 取 `(cta_m % cluster_layout_v_size, cta_m // cluster_layout_v_size, cta_n)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L168)

<a id="rule-2a202d641f82b"></a> `sm100_4x4x1_kernel_builder.kernel`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L149)

<a id="rule-98556b7b54dcb"></a> `sm100_4x4x1_kernel_builder.kernel`。tile 配置 `mnk_tiler` 取 `(bM, bN, bK)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L156)

<a id="rule-30e5876124190"></a> `sm100_4x4x1_kernel_builder.kernel`。warp 配置 `mma_warp_id` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L338)

<a id="rule-8b02fe24c9b16"></a> `sm100_4x4x1_kernel_builder.kernel`。warp 配置 `tma_load_warp_id` 取 `5`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L339)

<a id="rule-4992fcd30c4ce"></a> `sm100_4x4x1_kernel_builder.kernel`。warp 配置 `tma_store_warp_id` 取 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L337)

<a id="rule-8ea8c69dcfdcb"></a> `test_blackwell_trtllm_gen_context_attention_sink`。块配置 `blocks_per_seq` 取 `(seq_lens + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L152)

<a id="rule-b5ca340e893f9"></a> `test_blackwell_trtllm_gen_context_attention_sink`。块配置 `num_blocks` 取 `(num_tokens + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L162)

<a id="rule-0e480328922a1"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。块配置 `blocks_per_seq` 取 `(seq_lens + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L51)

<a id="rule-cb4c35dd8a37d"></a> `test_blackwell_trtllm_gen_decode_attention_sink`。块配置 `num_blocks` 取 `(num_tokens + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink_blackwell.py#L61)

<a id="rule-a9a8687a4edf0"></a> `test_tmem_store_shapes`。几何形状 `reg_shape` 取 `((reg_rows, reg_cols), 1, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L30)

<a id="rule-6e6559a68a52f"></a> `test_tmem_store_shapes`。几何形状 `tmem_shape` 取 `((tmem_rows, tmem_cols), 1, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L22)

<a id="rule-52901ea28d86e"></a> `triton_w8a8_block_fp8_matmul`。块配置 `(block_n, block_k)` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_gemm_fp8_blackwell.py#L120)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
