# Python 调用 · 流水、张量和测试实参（5）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-c33fc887f789cc"></a> `DenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L423)

<a id="python-ffad0acc1d8608"></a> `DenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L420)

<a id="python-770bc897193067"></a> `DenseGemmKernel._get_layoutSFA_TV`。在可逆的映射域上构造右逆，使用时需核逻辑与存储坐标所在方向。本处传入 `thr_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L662)

<a id="python-cf8a82b12c28ce"></a> `DenseGemmKernel._get_layoutSFB_TV`。在可逆的映射域上构造右逆，使用时需核逻辑与存储坐标所在方向。本处传入 `thr_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L696)

<a id="python-fbdfbe31654eb7"></a> `DenseGemmKernel._make_cpasync_tiled_copy`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L710)

<a id="python-0fdfb17efcc153"></a> `DenseGemmKernel._make_tma_atoms_and_tensors`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2345)

<a id="python-a56a6ed53953c1"></a> `DenseGemmKernel._make_tma_store_atoms_and_tensors`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2329)

<a id="python-916642f130f12b"></a> `DenseGemmKernel._setup_attributes`。构造具名矩阵运算的基础 atom。本处传入 `mma_op`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L305)

<a id="python-caa03a93a42c63"></a> `DenseGemmKernel.epilogue_tma_store`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1038)

<a id="python-47717461fc25ec"></a> `DenseGemmKernel.epilogue_tma_store`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1048)

<a id="python-1ebef3d36b06cb"></a> `DenseGemmKernel.epilogue_tma_store`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L997)

<a id="python-87c5d538d41fb2"></a> `DenseGemmKernel.epilogue_tma_store`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1007)

<a id="python-40f8e8846d55d0"></a> `DenseGemmKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.a_layout.is_m_major_a()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1179)

<a id="python-034baedfe868d7"></a> `DenseGemmKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.a_layout.is_m_major_a()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1184)

<a id="python-513a0cebe7c11c"></a> `DenseGemmKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.b_layout.is_n_major_b()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1175)

<a id="python-c2c97b883c775f"></a> `DenseGemmKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.b_layout.is_n_major_b()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1188)

<a id="python-60f5ba335431c1"></a> `DenseGemmKernel.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 `_is_m_major`，`2`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1556)

<a id="python-5b366e60349087"></a> `DenseGemmKernel.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 `self.c_layout.is_m_major_c()`，`2`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1567)

<a id="python-03fd4c23527cda"></a> `DenseGemmKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `mainloop_pipeline_producer_group`，消费参与组 `mainloop_pipeline_consumer_group`，该阶段预期事务字节 `tma_copy_bytes`，屏障存储 `mainloop_pipeline_array_ptr`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L918)

<a id="python-673ae27862588e"></a> `DenseGemmKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `directA_mkl`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1053)

<a id="python-619d0b862c9ec2"></a> `DenseGemmKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `directB_nkl`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1059)

<a id="python-f2426c795e3059"></a> `DenseGemmKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `directSFA_mkl`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1065)

<a id="python-869df8518ab6b0"></a> `DenseGemmKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `directSFB_nkl`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1071)

<a id="python-ec6a71f45217ac"></a> `DenseGemmKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `thr_copy_r2s.partition_S(sC)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1591)

<a id="python-1f33374dc39d5a"></a> `DenseGemmKernel.kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L833)

<a id="python-67f52d39e09b79"></a> `DenseGemmKernel.kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L794)

<a id="python-0967569d658532"></a> `DenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L534)

<a id="python-3d367e04ce4dde"></a> `DenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L531)

<a id="python-b937a3d0fbde69"></a> `DenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L549)

<a id="python-a65583fd025230"></a> `DenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L547)

<a id="python-9f7a8751deccc4"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L191)

<a id="python-2d08155d005e15"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L396)

<a id="python-2f8a8158738f78"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L364)

<a id="python-88b8c8716738c8"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PFull)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1227)

<a id="python-bb78647bc65898"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1516)

<a id="python-ee0b832725b4a8"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_A.data_ptr()`，环形缓冲级数 `self.A_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_a`，该阶段预期事务字节 `self.tma_copy_bytes['A']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L574)

<a id="python-d5205cd8961f00"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_K.data_ptr()`，环形缓冲级数 `self.K_persist_chunks`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_wg1`，该阶段预期事务字节 `self.tma_copy_bytes['KV']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L555)

<a id="python-0618e866f70148"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_V.data_ptr()`，环形缓冲级数 `self.V_persist_chunks`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_wg2`，该阶段预期事务字节 `self.tma_copy_bytes['KV']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L564)

<a id="python-ac6ddb0089da6e"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1326)

<a id="python-598071eef8b36a"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L540)

<a id="python-34ae483d686ebb"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L482)

<a id="python-456715a6c9b6a6"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PFull)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1663)

<a id="python-fd74128fb6604b"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2033)

<a id="python-dc789bb008dbad"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`。组合外/内布局及偏移形成新的坐标映射。本处传入 `sA_tail_base_layout.inner`，`sA_tail_base_layout.offset`，`cute.make_layout(sA_tail_base_layout.outer.shape, stride=(sA_tail_base_layout.outer.stride[0], sA_tail_base_layout.outer.stride[1], (0, self.tile_m * self.d_chunk)))`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L172)

<a id="python-08b44d6630ce98"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`。组合外/内布局及偏移形成新的坐标映射。本处传入 `sK_persist_tail_base_layout.inner`，`sK_persist_tail_base_layout.offset`，`cute.make_layout(sK_persist_tail_base_layout.outer.shape, stride=(sK_persist_tail_base_layout.outer.stride[0], sK_persist_tail_base_layout.outer.stride[1], (0, self.tile_n * self.d_chunk)))`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L200)

<a id="python-1384d91347e5b6"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`。组合外/内布局及偏移形成新的坐标映射。本处传入 `sV_persist_tail_base_layout.inner`，`sV_persist_tail_base_layout.offset`，`cute.make_layout(sV_persist_tail_base_layout.outer.shape, stride=(sV_persist_tail_base_layout.outer.stride[0], sV_persist_tail_base_layout.outer.stride[1], (0, self.tile_n * self.d_chunk)))`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L228)

<a id="python-a8556da865a09c"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_A.data_ptr()`，环形缓冲级数 `self.A_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_a`，该阶段预期事务字节 `self.tma_copy_bytes['A_tail']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L767)

<a id="python-e0808aa8520e93"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_K.data_ptr()`，环形缓冲级数 `self.K_persist_chunks`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_wg1`，该阶段预期事务字节 `self.tma_copy_bytes['KV_tail']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L748)

<a id="python-d50d3ff9e0428e"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_V.data_ptr()`，环形缓冲级数 `self.V_persist_chunks`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_wg2`，该阶段预期事务字节 `self.tma_copy_bytes['KV_tail']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L757)

<a id="python-51ec6679405e3e"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1802)

<a id="python-2f3f4aac565c9e"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L172)

<a id="python-7a1777d2840979"></a> `FFPAAttnBwdDQSm90SplitD.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L419)

<a id="python-ae20d0b96e5bcd"></a> `FFPAAttnBwdDQSm90SplitD.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L377)

<a id="python-89553795e86597"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PFull)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1271)

<a id="python-bd025e200c5b53"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dSEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1320)

<a id="python-d59b238d89e824"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1642)

<a id="python-fe060efb3fb852"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dSFull)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1647)

<a id="python-8419e807a6ef86"></a> `FFPAAttnBwdDQSm90SplitD.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_A.data_ptr()`，环形缓冲级数 `self.A_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_8warp`，该阶段预期事务字节 `self.tma_copy_bytes['A']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L558)

<a id="python-b63e49b5008a4f"></a> `FFPAAttnBwdDQSm90SplitD.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_B.data_ptr()`，环形缓冲级数 `self.B_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_8warp`，该阶段预期事务字节 `self.tma_copy_bytes['B']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L566)

<a id="python-2f908f3549efd4"></a> `FFPAAttnBwdDQSm90SplitD.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_Kt.data_ptr()`，环形缓冲级数 `self.Kt_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_8warp`，该阶段预期事务字节 `self.tma_copy_bytes['Kt']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L576)

<a id="python-f5e0391c49f003"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dSEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1080)

<a id="python-f71f12f256acb2"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1401)

<a id="python-11cefc22a81aa6"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L494)

<a id="python-61c93ef3a77cb6"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L429)

<a id="python-b28c6acaf38e64"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PFull)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1477)

<a id="python-b73c3f1e18bc7b"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dSEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1526)

<a id="python-0ba3ec9516f4b4"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1886)

<a id="python-e9b7f5ccb4731d"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dSFull)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1891)

<a id="python-5dec6aa4b588ac"></a> `FFPAAttnBwdDQSm90SplitDD384._setup_attributes`。组合外/内布局及偏移形成新的坐标映射。本处传入 `sA_tail_base_layout.inner`，`sA_tail_base_layout.offset`，`cute.make_layout(sA_tail_base_layout.outer.shape, stride=(sA_tail_base_layout.outer.stride[0], sA_tail_base_layout.outer.stride[1], (0, self.tile_m * self.d_chunk)))`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L179)

<a id="python-e7d0e83d0b2299"></a> `FFPAAttnBwdDQSm90SplitDD384._setup_attributes`。组合外/内布局及偏移形成新的坐标映射。本处传入 `sB_tail_base_layout.inner`，`sB_tail_base_layout.offset`，`cute.make_layout(sB_tail_base_layout.outer.shape, stride=(sB_tail_base_layout.outer.stride[0], sB_tail_base_layout.outer.stride[1], (0, self.tile_n * self.d_chunk)))`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L207)

<a id="python-fe6c7d4a28b1df"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_A.data_ptr()`，环形缓冲级数 `self.A_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_8warp`，该阶段预期事务字节 `self.tma_copy_bytes['A_tail']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L654)

<a id="python-21abcf11bbba21"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_B.data_ptr()`，环形缓冲级数 `self.B_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_8warp`，该阶段预期事务字节 `self.tma_copy_bytes['B_tail']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L662)

<a id="python-ebda630a5eab6a"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.mbar_ptr_Kt.data_ptr()`，环形缓冲级数 `self.Kt_stage`，生产参与组 `pipeline_producer_group`，消费参与组 `pipeline_consumer_8warp`，该阶段预期事务字节 `self.tma_copy_bytes['Kt_half']`，是否推迟初始化同步 `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L672)

<a id="python-5de52ac7490f21"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.dSEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1260)

<a id="python-348416ee4c99c0"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `int(NamedBarrierBwd.PEmpty)`，number_of_threads `self.num_mma_threads`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1613)

<a id="python-d245ff5794d0cf"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L234)

<a id="python-90cda0ca01b596"></a> `FFPAAttnFwdSm90SplitD.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L420)

<a id="python-0b5da482cb848d"></a> `FFPAAttnFwdSm90SplitD.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L418)

<a id="python-fdfb362013ea96"></a> `FFPAAttnFwdSm90SplitD.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L419)

<a id="python-521ca6d50413c2"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1390)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
