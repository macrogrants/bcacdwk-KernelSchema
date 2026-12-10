# SM103 · 算法实参和分发对象

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-705c9f750b44d29"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.mma_inst_shape_mn[1], 128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L185)

<a id="operand-6301d0358207161"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `cute.size(self.cta_tile_shape_mnk[1]), blk_mn`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L214)

<a id="operand-b23d2cb0945c350"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_ab`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.append(layout[0][0], layout[1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2455)

<a id="operand-4369697810f730c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_ab`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.append(layout[0][1], layout[2])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2456)

<a id="operand-67f1a519b808727"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_ab`。组合外/内布局及偏移形成新的坐标映射。实参 `composed_layout.inner, composed_layout.offset, result`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2459)

<a id="operand-ff6feeca43eb992"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_sf`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.append(layout[0][0], layout[1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2469)

<a id="operand-cebc68858fe8a36"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_sf`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.append(layout[0][1], layout[2])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2470)

<a id="operand-657c26aad1c5f02"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.append(layout[0][0], layout[1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2441)

<a id="operand-feb129fb21f6682"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.append(layout[0][1], layout[2])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2442)

<a id="operand-e61e11e64db04c8"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L636)

<a id="operand-5d800bec50aa1c8"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_alloc_sync_bar_id, num_threads=32 * len((self.mma_warp_id, *self.epilogue_warp_id))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L702)

<a id="operand-366468c3e480c39"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_dealloc_sync_bar_id, num_threads=32 * len(self.epilogue_warp_id)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L708)

<a id="operand-e0f4e7634aa2827"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAcc_base`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1112)

<a id="operand-37c8e2c983ad3a2"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAcc_base`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1149)

<a id="operand-e033d8e647d01b2"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtSFA`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1150)

<a id="operand-2df2dc7cfaeb6cc"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1572)

<a id="operand-9cd35bbb773bf92"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1636)

<a id="operand-c35902409e1953f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `self.cta_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1996)

<a id="operand-c3a3858f9490480"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L197)

<a id="operand-b7c179a1100330c"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `64`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L197)

<a id="operand-a3e1bff0156eb1f"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L198)

<a id="operand-892f52a52a0d427"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L203)

<a id="operand-07d8d38e969e67d"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L203)

<a id="operand-95324fe0baf3f8c"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L204)

<a id="operand-2376bfcc611a5c9"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L209)

<a id="operand-4422a9b40906257"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L210)

<a id="operand-695ec7e5e225124"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L215)

<a id="operand-c05ef22a31bbad1"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L215)

<a id="operand-cb8de4a284e25c5"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L216)

<a id="operand-b31d0c4f8e67ced"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L221)

<a id="operand-dcc69ecb4698cb9"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `768`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L222)

<a id="operand-68642946fb86056"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L227)

<a id="operand-2d7648a40b3deb6"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `192`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L227)

<a id="operand-515c0c8b192b86c"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `768`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L228)

<a id="operand-2ea3e10710f4a4e"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L233)

<a id="operand-791a4ae1d426e5b"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L233)

<a id="operand-300be6b4196617f"></a> `dispatchNVFP4xNVFP4GemmCTAShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `768`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L234)

<a id="operand-bec64f0aa2b13e5"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L54)

<a id="operand-3eb3485af46b5ac"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L55)

<a id="operand-f256d05f9d2d62a"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L60)

<a id="operand-a88b420e3952f2f"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L60)

<a id="operand-a984991a7f0aff1"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L61)

<a id="operand-1bbae20b47971d7"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L66)

<a id="operand-3306a863c222f6f"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L66)

<a id="operand-4d0956c45840ca8"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L67)

<a id="operand-4ae33d1632acfbd"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L72)

<a id="operand-c273526d81f4467"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L73)

<a id="operand-d63460885912fbd"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L78)

<a id="operand-70a40e8d1dc676a"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L78)

<a id="operand-de8bb3c577ae651"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L79)

<a id="operand-4f336b4ed7e856c"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L84)

<a id="operand-f8c421982c0d2b1"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L84)

<a id="operand-f38b5c4ad2e1445"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L85)

<a id="operand-cdfafb106b08b9b"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L90)

<a id="operand-61381c1357b45f5"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L90)

<a id="operand-6d6cc81abd03bfb"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L91)

<a id="operand-73520ce1edee995"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L96)

<a id="operand-bd1f5adcbb340f4"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L97)

<a id="operand-8cb16deaf65cbe6"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L102)

<a id="operand-3fbb32c318b97cf"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L102)

<a id="operand-f42b75096693153"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm100`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L103)

<a id="operand-5d3ffb8bdd0b030"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L123)

<a id="operand-083973d52020296"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L124)

<a id="operand-4213fb9662b9856"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L129)

<a id="operand-4a876285ad8a2a1"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L130)

<a id="operand-218ae8458324ea1"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L135)

<a id="operand-290c3e5742aa686"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L136)

<a id="operand-08099bd8b9013d4"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L136)

<a id="operand-5a38ee020d3db3c"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L141)

<a id="operand-c093c9ab6f8e8c3"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L142)

<a id="operand-59d26e32dc1a2a2"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L142)

<a id="operand-1337a15fcc07488"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L147)

<a id="operand-f359b9f44af2a60"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L148)

<a id="operand-b5be6ac59dddcdb"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L148)

<a id="operand-288a17222369a00"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L153)

<a id="operand-be1884060103b15"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L154)

<a id="operand-3dfd7d31f0bf1d3"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L154)

<a id="operand-8068e2a74c7edd7"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L159)

<a id="operand-cfbfc3737065e38"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L160)

<a id="operand-4e04e82a26db122"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L160)

<a id="operand-2587d27c6f3aeb9"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L165)

<a id="operand-7be85da82710f5f"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L166)

<a id="operand-ca753164031890b"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L166)

<a id="operand-e89bff4ba47cff2"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L171)

<a id="operand-fcfc35183365f1b"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L172)

[返回SM103 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-d4f1de9ea)
