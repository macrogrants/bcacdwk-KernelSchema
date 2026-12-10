# Python 调用 · 流水、张量和测试实参（15）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-784b7063096d91"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L494)

<a id="python-02a3730169769c"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L511)

<a id="python-325e3a1e7fc8c5"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L542)

<a id="python-23d061c6952cc0"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L555)

<a id="python-b19b8519179fe2"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L577)

<a id="python-fb7955cc7a1169"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L408)

<a id="python-0a854f64647bd8"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L358)

<a id="python-4fbd0ef403a8fd"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L420)

<a id="python-16ea00d5a13cb2"></a> `kernel`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `ab_mbar_full`，`num_tma_copy_bytes`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L350)

<a id="python-4b7969b6376c94"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L152)

<a id="python-250382476ec476"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, num_tma_producer)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L212)

<a id="python-84f32197667b12"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, num_tma_producer)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L230)

<a id="python-19bb7a520da4ec"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, num_tma_producer)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L196)

<a id="python-5cf166bc88b1d2"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, num_tma_producer)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L170)

<a id="python-b71cdbf19689aa"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, num_tma_producer)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L208)

<a id="python-9562c5c6685522"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, num_tma_producer)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L242)

<a id="python-0d1d3f64e41d14"></a> `kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 环形缓冲级数 `ab_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, num_tma_producer)`，该阶段预期事务字节 `num_tma_copy_bytes`，屏障存储 `storage.ab_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L217)

<a id="python-3229fa8a029e28"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, (2 if use_2cta_instrs else 1) * (threads_per_cta // 32))`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L245)

<a id="python-5bd801a48ba3dd"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, (2 if use_2cta_instrs else 1) * len(epilogue_warp_id))`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L226)

<a id="python-154c80d5e5a578"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, (2 if use_2cta_instrs else 1) * len(epilogue_warp_id))`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L257)

<a id="python-6e23b2cf84e539"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, (2 if use_2cta_instrs else 1) * len(epilogue_warp_id))`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L235)

<a id="python-930bc7217ba9f8"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, threads_per_cta)`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L159)

<a id="python-67d15e12946116"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, threads_per_cta)`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L181)

<a id="python-85616ee23c9e1f"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, threads_per_cta)`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L224)

<a id="python-62a1659ba9f692"></a> `kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 环形缓冲级数 `acc_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, threads_per_cta)`，屏障存储 `storage.acc_mbar_ptr.data_ptr()`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L208)

<a id="python-5eb3ad07300bf2"></a> `load_h_chunk_async`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L153)

<a id="python-8cb8c19f29e83f"></a> `load_h_chunk_async`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L174)

<a id="python-2158ec72920941"></a> `load_qkvg_async`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cute.nvgpu.cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L227)

<a id="python-780d103d9c10a2"></a> `make_cotiled_copy`。为给定 layout 构造左逆，在对应定义域内恢复坐标。本处传入 `data_layout`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L875)

<a id="python-0d6758545f94d0"></a> `make_cotiled_copy`。为给定 layout 构造左逆，在对应定义域内恢复坐标。本处传入 `tile2data`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L925)

<a id="python-bbc8a3461c9286"></a> `make_cotiled_copy`。在每个指定层级分别求维度乘积。本处传入 `data_layout.shape`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L902)

<a id="python-0bfa4739e8762e"></a> `make_fake_tensor`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `divisibility`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/compile_utils.py#L14)

<a id="python-e500429bd58fe2"></a> `make_fused_smem_layout_epi`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `epi_tile`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L432)

<a id="python-f191522bb5485c"></a> `make_fused_smem_layout_epi`。在每个指定层级分别求维度乘积。本处传入 `cute.shape(epi_tile, loc=loc, ip=ip)`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L431)

<a id="python-d700016a1c5ae8"></a> `make_fused_smem_layout_epi`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `0`，`4`，`3`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L436)

<a id="python-587c31d6824ce2"></a> `make_paged_tiled_tma_atom`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `gmem.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L263)

<a id="python-0e1126e8bf4089"></a> `make_smem_layout`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `tile`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L25)

<a id="python-caf688a98f4542"></a> `make_smem_layout`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `tile`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L130)

<a id="python-749b4a12604562"></a> `make_smem_layout`。在每个指定层级分别求维度乘积。本处传入 `cute.shape(tile, loc=loc, ip=ip)`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L25)

<a id="python-086c5aa600c1c9"></a> `make_smem_layout`。在每个指定层级分别求维度乘积。本处传入 `cute.shape(tile, loc=loc, ip=ip)`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L130)

<a id="python-e06b466eaa7dba"></a> `make_smem_layout_atom_tma_gather_a`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler_mnk`，`(1, None, 1)`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L78)

<a id="python-7a7e1a746aca2c"></a> `make_smem_layout_cpasync_a`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler_mnk`，`(1, None, 1)`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L37)

<a id="python-b60a825d02047e"></a> `make_smem_layout_mnmajor`。组合外/内布局及偏移形成新的坐标映射。本处传入 `atom.inner`，`0`，`cute.make_layout(((atom_rows, k_inst), rest_rows, cols // k_inst, stages), stride=((1, atom_rows), atom_rows * cols if rest_rows > 1 else 0, k_inst * atom_rows, rows * cols))`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L79)

<a id="python-c56793006290e8"></a> `make_smem_layout_mnmajor`。组合外/内布局及偏移形成新的坐标映射。本处传入 `atom.inner`，`0`，`cute.make_layout`（`(((mn_contiguous, atom_rows // mn_contiguous), k_inst), rest_rows, cols // k_inst, stages)`, `stride`=`(((1, mn_contiguous * cols), mn_contiguous), atom_rows * cols if rest_rows > 1 else 0, k_inst * mn_contiguous, rows * cols)`）。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L92)

<a id="python-a64a82216b9ca4"></a> `make_smem_layout_tma_gather_a`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler_mnk`，`(1, None, 1)`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L134)

<a id="python-a8003911eb2b47"></a> `online_softmax_reduce`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L224)

<a id="python-8afad35a224c56"></a> `online_softmax_reduce`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`num_warps * cluster_n * reduction_buffer.element_type.width // 8`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L247)

<a id="python-7942a2f8080528"></a> `permute_Cregs_b32_for_ldsm`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L130)

<a id="python-a5544f3371523f"></a> `permute_Cregs_b32_for_stsm`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L87)

<a id="python-a34f02a2608d12"></a> `permute_gated_Cregs_b16`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L46)

<a id="python-60cd258ef7143d"></a> `run_gdn_decode_kernel_big_batch_nontranspose`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L626)

<a id="python-fe974f8d7e4059"></a> `run_gdn_decode_kernel_big_batch_pretranspose`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L824)

<a id="python-ef7c6ece28c160"></a> `run_gdn_decode_kernel_small_batch_nontranspose`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L546)

<a id="python-21504c8b1e9841"></a> `run_gdn_decode_kernel_small_batch_pretranspose`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L717)

<a id="python-5c088f1a14097f"></a> `run_la_decode_kernel_big_batch_pretranspose`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L431)

<a id="python-229fbeefd3a76c"></a> `run_la_decode_kernel_small_batch_pretranspose`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L515)

<a id="python-3e5f79c6e9a34d"></a> `score_mod_alibi`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L96)

<a id="python-af32c072e3f55b"></a> `score_mod_alibi`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L96)

<a id="python-ac11855c5404ff"></a> `score_mod_block_diagonal`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L128)

<a id="python-511c601b873354"></a> `score_mod_block_diagonal`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L128)

<a id="python-a674ba4bfdc559"></a> `score_mod_causal`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L26)

<a id="python-0bc7c1539fa863"></a> `score_mod_causal`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L26)

<a id="python-051918b74f69a8"></a> `score_mod_causal_v2`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L135)

<a id="python-f4b26bdcd8cd66"></a> `score_mod_causal_v2`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L135)

<a id="python-9f32c5b9d3378f"></a> `score_mod_causal_vectorized`。对每个谓词元素从两组候选数据中选择。本处传入 `mask_ssa`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L37)

<a id="python-9fda71bf17e582"></a> `score_mod_causal_vectorized`。对每个谓词元素从两组候选数据中选择。本处传入 `mask_ssa`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L37)

<a id="python-dab1727faa335d"></a> `score_mod_global_logical_rel_plus_kv_bias`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(rel_pos)`，`rel_pos.shape`，`rel_pos.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L300)

<a id="python-b7fccb7b2359a4"></a> `score_mod_global_logical_rel_plus_kv_bias`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(rel_pos)`，`rel_pos.shape`，`rel_pos.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L300)

<a id="python-592e363e500055"></a> `score_mod_global_rel_plus_kv_bias`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(rel_pos)`，`rel_pos.shape`，`rel_pos.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L248)

<a id="python-944c2a59bb0002"></a> `score_mod_global_rel_plus_kv_bias`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(rel_pos)`，`rel_pos.shape`，`rel_pos.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L248)

<a id="python-c009e3d82acf05"></a> `score_mod_rel_bias`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L43)

<a id="python-82af86dfb36686"></a> `score_mod_rel_bias`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L43)

<a id="python-089e807773c5f3"></a> `score_mod_rel_bias_x2`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L62)

<a id="python-3da732e8499a66"></a> `score_mod_rel_bias_x2`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L62)

<a id="python-7c5f52e6aff70a"></a> `score_mod_sliding_window`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L120)

<a id="python-dd9f6a8edfd991"></a> `score_mod_sliding_window`。对每个谓词元素从两组候选数据中选择。本处传入 `mask`，`tSrS_ssa`，`cute.full_like(tSrS_ssa, float('-inf'))`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L120)

<a id="python-2a4a8b2d720741"></a> `score_mod_sliding_window`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L118)

<a id="python-e62d692336f1d9"></a> `score_mod_sliding_window`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(diff)`，`diff.shape`，`diff.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L118)

<a id="python-f05dc48bf7e6a0"></a> `score_mod_stress_complex_arithmetic`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(rel_pos)`，`rel_pos.shape`，`rel_pos.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L325)

<a id="python-55a8660449411e"></a> `score_mod_stress_complex_arithmetic`。构造使用 SSA 值表示的寄存器 tensor。本处传入 `mlir_math.absi(rel_pos)`，`rel_pos.shape`，`rel_pos.dtype`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L325)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
