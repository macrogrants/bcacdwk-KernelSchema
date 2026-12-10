# BLACKWELL · 算法实参和分发对象（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-423c74109aecaa3"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1843)

<a id="operand-6947bf46ea7faa0"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1983)

<a id="operand-f40c0645bcbf542"></a> `Sm100BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `self.cta_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2212)

<a id="operand-9cfd2ed7daabf20"></a> `compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1576)

<a id="operand-309fe7b2ba23fb0"></a> `compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1511)

<a id="operand-b7229b5d8c479eb"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L474)

<a id="operand-8f1ae97f5837486"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L481)

<a id="operand-e994839668574e0"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L340)

<a id="operand-8dad31c29b73fd9"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L347)

<a id="operand-f124ede15bccc61"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L417)

<a id="operand-6853e011b399b0c"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L426)

<a id="operand-422ac767fb8ea54"></a> `host_function`。向上对齐到给定粒度后再分配或切块。实参 `cute.ceil_div((*c.layout.shape, 1), mma_tiler_mnk[:2]), cluster_shape_mnl`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L447)

<a id="operand-c4736fab78a9e36"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L481)

<a id="operand-abce113e03b0f5c"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L490)

<a id="operand-2b5a1c287c330f6"></a> `host_function`。向上对齐到给定粒度后再分配或切块。实参 `cute.ceil_div((*c.layout.shape, 1), (mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1])), cluster_shape_mnl`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L512)

<a id="operand-c0a3f6b529c046e"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L623)

<a id="operand-793258aafcee7ef"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L632)

<a id="operand-28b08a5d836f4d2"></a> `host_function`。向上对齐到给定粒度后再分配或切块。实参 `cute.ceil_div((*c.layout.shape, 1), (mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1])), cluster_shape_mnl`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L644)

<a id="operand-edef2e9f6ffe134"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L699)

<a id="operand-159e1170517601b"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L708)

<a id="operand-998520dcf1637ae"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L761)

<a id="operand-2c71ad6f8c2edca"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L770)

<a id="operand-bf540957dfacdf6"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L597)

<a id="operand-fd7f0a7a218f51f"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L606)

<a id="operand-3dc245fe220c3c2"></a> `host_function`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L640)

<a id="operand-e8f65b80bf42346"></a> `host_function`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout_one_stage, mma_tiler_mnk, tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L649)

<a id="operand-2953d41e4fd0860"></a> `initialize_tensor`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/utils.h#L35)

<a id="operand-c51d59c35060f71"></a> `initialize_tensor`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/utils.h#L35)

<a id="operand-3505314423ac982"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L150)

<a id="operand-f4d5db1a3790d42"></a> `kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L187)

<a id="operand-eab38dc2620faf5"></a> `kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition.x64`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L290)

<a id="operand-e2ad1415e8998f0"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L132)

<a id="operand-8c35f66ca2618a9"></a> `kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition.x64`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L226)

<a id="operand-2b7abf7bb2a4ded"></a> `kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L125)

<a id="operand-2eaac801c0c8cca"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L151)

<a id="operand-dc748c587cdccd2"></a> `kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition.x64`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L263)

<a id="operand-3872cb1257602cf"></a> `kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L142)

<a id="operand-98ff5e38073756e"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L168)

<a id="operand-300e739c1c2e4d6"></a> `kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L393)

<a id="operand-7e963b2ffdad8f5"></a> `kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L144)

<a id="operand-ba279cff26e391d"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L181)

<a id="operand-65fde21351f556b"></a> `kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L366)

<a id="operand-82727d8686e6e8a"></a> `kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L483)

<a id="operand-8d80c73f8efccf7"></a> `kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L500)

<a id="operand-bd0363ed00b6239"></a> `kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L153)

<a id="operand-efc51be919f914d"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L190)

<a id="operand-dcf1dabd5c8a4c4"></a> `kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L269)

<a id="operand-bb033d7edc78cc0"></a> `kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L541)

<a id="operand-b129470e6d6641c"></a> `kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L562)

<a id="operand-17c9f04f76927f7"></a> `kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L164)

<a id="operand-d362e2ea639524e"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L201)

<a id="operand-c4e9d4082c9f58f"></a> `kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L281)

<a id="operand-0e8640513ad4712"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=epilog_sync_bar_id, num_threads=32 * len(epilogue_warp_id)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L551)

<a id="operand-2810f5038fecb32"></a> `kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L601)

<a id="operand-5e87a3a3475727f"></a> `kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L621)

<a id="operand-7e08d0aba7c9626"></a> `kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L134)

<a id="operand-10957f69d7aeb61"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L175)

<a id="operand-6b5595d2d3c5c4f"></a> `kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=num_c_stage, producer_group=pipeline.CooperativeGroup(pipeline.Agent.Thread, threads_per_cta)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L249)

<a id="operand-f35abfba798286c"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=epilog_sync_bar_id, num_threads=32 * len(epilogue_warp_id)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L478)

<a id="operand-3641a244a6d6aab"></a> `kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L511)

<a id="operand-a8c90eaeb3e61a6"></a> `kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L143)

<a id="operand-a33533b112f9d35"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L184)

<a id="operand-e790dd2a63ed4a2"></a> `kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=num_c_stage, producer_group=pipeline.CooperativeGroup(pipeline.Agent.Thread, threads_per_cta)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L258)

<a id="operand-74b53b77407fe53"></a> `kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=epilog_sync_bar_id, num_threads=32 * len(epilogue_warp_id)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L514)

<a id="operand-9d35caef797f2a9"></a> `kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L549)

<a id="operand-2d321418e61cc3a"></a> `make_fused_smem_layout_epi`。组合外/内布局及偏移形成新的坐标映射。实参 `cute.make_swizzle(0, 4, 3), 0, cute.make_layout((epi_tile[0].shape, 8), stride=(1, epi_tile[0].shape + pad)), loc=loc, ip=ip`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L435)

<a id="operand-390ab8afe027a7e"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, ComposedLayout{gather_layout, offset, matrix_layout}`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/gather_tensor.hpp#L140)

<a id="operand-e8e64f1c6de061e"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, shape, stride`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/gather_tensor.hpp#L142)

<a id="operand-84e7edd96c430fb"></a> `run`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `D_torch.float(), ref, atol=tolerance, rtol=tolerance`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L568)

<a id="operand-46e98ccb611519b"></a> `run`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `c_storage.view(torch_dtype(c_dtype)).to(dtype=torch.float32), ref, atol=tolerance, rtol=0.001`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1660)

<a id="operand-9baacc70fb73b82"></a> `run`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `c.to(dtype=torch.float32), ref, atol=tolerance, rtol=0.001`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1986)

<a id="operand-d76d6edc39eb2fe"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L634)

<a id="operand-35f4689ac0b4678"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L536)

<a id="operand-498b577d928286b"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L628)

<a id="operand-29d318621d7600b"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L699)

<a id="operand-928e3239007b3d1"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L804)

<a id="operand-8d8aa03047b5e2c"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L909)

<a id="operand-13519073abe6391"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L971)

<a id="operand-00eaece679524dc"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L833)

<a id="operand-56fed732ca8a5ed"></a> `run_dense_gemm.compare`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `kernel_result, ref_result, atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L922)

<a id="operand-4cd9d5fcce0c3c6"></a> `sm100_4x4x1_kernel_builder.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L447)

<a id="operand-4adbdca3f2dbb3a"></a> `test_tmem_store_shapes`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition.x2`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L35)

<a id="operand-ff7c895a4779ec7"></a> `test_tmem_store_shapes`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=128`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L41)

<a id="operand-c8d4bb8a2d44a2e"></a> `test_tmem_store_shapes`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'TMEM tensor shape: (%d, %d)\n', tmem_rows, tmem_cols`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L68)

<a id="operand-3328a19fd093edf"></a> `test_tmem_store_shapes`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'Register tensor shape: (%d, %d)\n', reg_rows, reg_cols`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L69)

<a id="operand-31de08687956f32"></a> `test_tmem_store_shapes`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'\n'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L70)

<a id="operand-837a6742d2ea46b"></a> `test_tmem_store_shapes`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'tmem_partition (partition_S) inner shape: ((%d, %d), ...)\n', cute.size(tmem_partition, mode=[0, 0]), cute.size(tmem_partition, mode=[0, 1])`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L71)

<a id="operand-070816537810736"></a> `test_tmem_store_shapes`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'reg_partition (partition_D) inner shape: ((%d, %d), ...)\n', cute.size(reg_partition, mode=[0, 0]), cute.size(reg_partition, mode=[0, 1])`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L76)

<a id="operand-1624d0d8de19c0f"></a> `test_tmem_store_shapes`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'inner_m_S = %d, inner_n_S = %d\n', cute.size(tmem_partition, mode=[0, 0]), cute.size(tmem_partition, mode=[0, 1])`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L81)

<a id="operand-4eb0a88bbfb3b67"></a> `test_tmem_store_shapes`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'inner_m_D = %d, inner_n_D = %d\n', cute.size(reg_partition, mode=[0, 0]), cute.size(reg_partition, mode=[0, 1])`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L86)

<a id="operand-5bb4edfe744bb51"></a> `to_underlying_arguments`。向上对齐到给定粒度后再分配或切块。实参 `ceil_div(size<0>(problem_size), size<0>(tile_shape)), size<0>(cluster_shape)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_tile_scheduler.hpp#L121)

<a id="operand-5d36774b061beef"></a> `to_underlying_arguments`。向上对齐到给定粒度后再分配或切块。实参 `ceil_div(size<0>(problem_size), size<0>(tile_shape)), size<0>(cluster_shape)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/fmha_tile_scheduler.hpp#L121)

<a id="operand-f70e125ae495b77"></a> `to_underlying_arguments`。向上对齐到给定粒度后再分配或切块。实参 `ceil_div(size<0>(problem_size), size<0>(tile_shape)), size<0>(cluster_shape)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_tile_scheduler.hpp#L121)

[返回BLACKWELL 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-9a9112e5e)
