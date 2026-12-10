# SM103 · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-beee251a2a1ff"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。几何形状 `mma_iter_SFB_shape` 取 `((mnBasicBlockShape, MMA_N_SF // 128), kBasicBlockShape_single)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1133)

<a id="rule-2f2474c6b74d4"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。几何形状 `mnBasicBlockShape` 取 `(32, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1125)

<a id="rule-4ec5694b4edac"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。几何形状 `sSFA_iter_shape` 取 `(mma_iter_SFA_shape, 1, MMA_K_SF // self.sf_vec_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1131)

<a id="rule-ec132a6b60136"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。几何形状 `sSFB_iter_shape` 取 `(mma_iter_SFB_shape, 1, MMA_K_SF // self.sf_vec_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1137)

<a id="rule-4821e7171a36c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。步幅 `sf_stride` 取 `6 if self.sf_vec_size == 16 else 3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1187)

<a id="rule-be377a96c6279"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。缓冲区 `MmasPerSfBuffer` 取 `8 // self.sf_buffers_per_tile_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1186)

<a id="rule-c98de3febe165"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 0, ab_full0.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1259)

<a id="rule-f9cc0829fa0df"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 1, ab_full1.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1354)

<a id="rule-64906f9284aec"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 2, ab_full2.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1473)

<a id="rule-71c32ee6c4fa6"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 3, ab_full0.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1280)

<a id="rule-4f80ebdbbc128"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 4, ab_full1.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1398)

<a id="rule-9c6c21674f36b"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 5, ab_full2.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1493)

<a id="rule-56024a9ef3c63"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 6, ab_full0.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1331)

<a id="rule-991c983580001"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_cur` 取 `(None, 0, 7, ab_full1.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1426)

<a id="rule-c6a000e04a957"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full0.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1260)

<a id="rule-5be04eead19b3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full0.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1281)

<a id="rule-c8bcf97a1005b"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full1.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1332)

<a id="rule-9ddce9b3e13d9"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full1.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1355)

<a id="rule-b24eef4bb16bc"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full1.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1399)

<a id="rule-45312d839fe64"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full2.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1427)

<a id="rule-aaf492434b684"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full2.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1474)

<a id="rule-4609d2127e434"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `k_block_coord_next` 取 `(None, 0, 0, ab_full2.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1494)

<a id="rule-03ca16145d386"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 0 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1261)

<a id="rule-9a56e17f09543"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 1 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1282)

<a id="rule-19a1d409c5abc"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 2 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1333)

<a id="rule-6c1aec747645e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 3 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1356)

<a id="rule-08482640f2d61"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 4 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1400)

<a id="rule-fc493247922e0"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 5 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1428)

<a id="rule-382dc3baf3618"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 6 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1475)

<a id="rule-06fec8042071d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, 7 % MmasPerSfBuffer * sf_stride)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1495)

<a id="rule-e3d729c3be083"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_ab_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L928)

<a id="rule-c35244810f698"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_ab_warp_id`。缓冲区 `buffers_per_k_tile` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L923)

<a id="rule-b86dd17e3442c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_sf_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0], cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1018)

<a id="rule-bec66f4b36a64"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`。tile 配置 `mma_sfa_tiler` 取 `(mma_shape_mk[0][0] * mma_shape_mk[1], mma_shape_mk[0][1] * mma_shape_mk[2] // k_divisor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1882)

<a id="rule-a4f215239d426"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`。tile 配置 `mma_sfb_tiler` 取 `(mma_tiler[1], mma_tiler[2] // k_divisor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1927)

<a id="rule-3dd2431013a42"></a> `torch_ext`。数据类型 `SF_DTYPE` 取 `dl_uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_gemm_cutlass_sm103.cu#L88)

[返回SM103 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-7a94cf2df)
