# Python 调用 · 流水、张量和测试实参（10）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-f0db59625f76a4"></a> `MLAStaticTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `problem_shape_s`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L74)

<a id="python-9172eefa67337c"></a> `MLAStaticTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `split_kv`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/mla_persistent.py#L58)

<a id="python-c6b04a80d87c74"></a> `MLAStaticTileSchedulerParams.__init__`。为复用的除数预计算快速 divmod 所需参数。本处传入 `split_kv`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L78)

<a id="python-4496a65f700e3e"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `2`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L360)

<a id="python-0a8fc5595b988b"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `2`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L364)

<a id="python-394b799e0140b3"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `2`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L368)

<a id="python-19c8b56251a951"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L393)

<a id="python-682dd2262beb8b"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `dtype`，acc_dtype `self.acc_dtype`，shape_mnk `mma_atom_shape`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L344)

<a id="python-2ef8c8af032f5c"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L482)

<a id="python-8c687fe8e269a9"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L486)

<a id="python-6dbc6aa3bfdfa9"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L490)

<a id="python-7754d726441d6c"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `dtype`，acc_dtype `self.acc_dtype`，shape_mnk `mma_atom_shape`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L460)

<a id="python-ddb338795900b4"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `1`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L225)

<a id="python-efc6441a456c52"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `1`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L226)

<a id="python-fccb1bc398d0fc"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `False`，num_matrices `1`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L227)

<a id="python-2ea2ee7c962a77"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_atom_shape`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L261)

<a id="python-360ecb00fc1499"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `mma_atom_shape`，`(1, None, 1)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L260)

<a id="python-dc92a63f58349a"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 ab_dtype `dtype`，acc_dtype `self.acc_dtype`，shape_mnk `mma_atom_shape`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L215)

<a id="python-042dae47abf766"></a> `MoEDynamicKernel._setup_attributes`。构造具名矩阵运算的基础 atom。本处传入 `mma_op`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L352)

<a id="python-7f0c5ea7319243"></a> `MoEDynamicKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.a_layout.is_m_major_a()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1688)

<a id="python-80a0516a3b8ddd"></a> `MoEDynamicKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.b_layout.is_n_major_b()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1692)

<a id="python-f70d3641055f25"></a> `MoEDynamicKernel.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 `_is_m_major`，`2`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1848)

<a id="python-ed57094a9d5453"></a> `MoEDynamicKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `phase2_tma_copy_bytes`，屏障存储 `storage.phase2_pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L893)

<a id="python-5dd04d1cd4e778"></a> `MoEDynamicKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `tma_copy_bytes`，屏障存储 `storage.pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L873)

<a id="python-b9d0a1bec63618"></a> `MoEDynamicKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `tma_copy_bytes`，屏障存储 `storage.up_pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L882)

<a id="python-11c5f4b0ac9bc4"></a> `MoEDynamicKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `thr_copy_r2s.partition_S(sC)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1861)

<a id="python-bb258ded93a392"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sA[None, None, 0]`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2157)

<a id="python-31c7c8419378a0"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sA`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L911)

<a id="python-65c2801a617124"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sB_up`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L913)

<a id="python-b944e21147ae96"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sB`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L912)

<a id="python-89d4500673a7e8"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFA`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L917)

<a id="python-6d17df82c7f8d2"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFB_up`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L919)

<a id="python-72f2675de4c5f3"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFB`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L918)

<a id="python-e7c918821d9326"></a> `MoEDynamicKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `scatter_output`，`cutlass.Uint32`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L941)

<a id="python-8a93533faee260"></a> `MoEMicroKernel._setup_attributes`。构造具名矩阵运算的基础 atom。本处传入 `mma_op`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L537)

<a id="python-19d46a4803b92a"></a> `MoEMicroKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.a_layout.is_m_major_a()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1338)

<a id="python-54a0d98ef9dbf9"></a> `MoEMicroKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.b_layout.is_n_major_b()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1342)

<a id="python-5a7ca9565f9fb0"></a> `MoEMicroKernel.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 `_is_m_major`，`2`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1530)

<a id="python-973dc0e90227b3"></a> `MoEMicroKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `phase2_tma_copy_bytes`，屏障存储 `storage.phase2_pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L953)

<a id="python-cc22504429909d"></a> `MoEMicroKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `tma_copy_bytes`，屏障存储 `storage.pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L933)

<a id="python-2ceff1fbcf9a94"></a> `MoEMicroKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `tma_copy_bytes`，屏障存储 `storage.up_pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L942)

<a id="python-e7d34203c70519"></a> `MoEMicroKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `thr_copy_r2s.partition_S(sC)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1543)

<a id="python-8fba1a8a708640"></a> `MoEMicroKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sA[None, None, 0]`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1829)

<a id="python-41641995dc5a81"></a> `MoEMicroKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sA`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L971)

<a id="python-cbb084fa8cdda8"></a> `MoEMicroKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sB_up`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L973)

<a id="python-e5c9777b2607c6"></a> `MoEMicroKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sB`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L972)

<a id="python-f52ac885da7dbd"></a> `MoEMicroKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFA`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L977)

<a id="python-0bbb422c151eb7"></a> `MoEMicroKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFB_up`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L979)

<a id="python-a57e06b12606c7"></a> `MoEMicroKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFB`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L978)

<a id="python-10e407c0445f84"></a> `MoEStaticKernel._setup_attributes`。构造具名矩阵运算的基础 atom。本处传入 `mma_op`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L507)

<a id="python-d04d8bbc5a4ff9"></a> `MoEStaticKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.a_layout.is_m_major_a()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1287)

<a id="python-310d3ecd6dd93d"></a> `MoEStaticKernel.kernel`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 `self.b_layout.is_n_major_b()`，`4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1291)

<a id="python-5f7bbf045c009c"></a> `MoEStaticKernel.kernel`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 `_is_m_major`，`2`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1457)

<a id="python-c16bbb1c5fafab"></a> `MoEStaticKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `phase2_tma_copy_bytes`，屏障存储 `storage.phase2_pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L923)

<a id="python-5f7db57913a56b"></a> `MoEStaticKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `tma_copy_bytes`，屏障存储 `storage.pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L903)

<a id="python-95638e2519b16b"></a> `MoEStaticKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.ab_stage`，生产参与组 `prod_group`，消费参与组 `cons_group`，该阶段预期事务字节 `tma_copy_bytes`，屏障存储 `storage.up_pipeline_array.data_ptr()`，参与 CTA 排布 `cta_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L912)

<a id="python-1664f2b2b47573"></a> `MoEStaticKernel.kernel`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `thr_copy_r2s.partition_S(sC)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1470)

<a id="python-23058cf35e9b8d"></a> `MoEStaticKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sA[None, None, 0]`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1751)

<a id="python-5c0101da684f3d"></a> `MoEStaticKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sA`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L941)

<a id="python-8e93a67bf83da0"></a> `MoEStaticKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sB_up`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L943)

<a id="python-940c805970801b"></a> `MoEStaticKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sB`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L942)

<a id="python-23cf0bcc4536cc"></a> `MoEStaticKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFA`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L947)

<a id="python-df0115ea5f8bf5"></a> `MoEStaticKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFB_up`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L949)

<a id="python-1198f549c8d34e"></a> `MoEStaticKernel.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `sSFB`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L948)

<a id="python-83ed06792098ba"></a> `NVFP4QuantizeTMAKernel.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1005)

<a id="python-fc91a2f9fc29cb"></a> `NVFP4QuantizeTMAKernel.__call__`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `3`，`4`，`3`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L994)

<a id="python-8de97b4e5b3e24"></a> `NVFP4QuantizeTMAKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `load_mbar_ptr`，环形缓冲级数 `self.num_stages`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, 1)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, self.num_consumer_warps)`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cute.tiled_divide(cute.make_layout((*self.cluster_shape_mn, 1)), (1,))`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1112)

<a id="python-bb39589f9b1be1"></a> `NamedBarrier.arrive_w_index`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `self.barrier_id + index`，number_of_threads `self.num_threads`，loc `loc`，ip `ip`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pipeline.py#L185)

<a id="python-e6b117f193c3dc"></a> `NamedBarrier.arrive_w_index`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `self.barrier_id + index`，number_of_threads `self.num_threads`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pipeline.py#L172)

<a id="python-4dc1155f02b7d9"></a> `NamedBarrier.arrive_w_index`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `self.barrier_id + index`，number_of_threads `self.num_threads`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L142)

<a id="python-228ce93beccc46"></a> `PagedKVManager.create`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L78)

<a id="python-11a919a5dbf42c"></a> `PagedKVManager.create`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本处传入 cache_mode `cpasync.LoadCacheMode.GLOBAL`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L78)

<a id="python-d3580002b6325c"></a> `PersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L504)

<a id="python-04f476b020f3bb"></a> `PersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L559)

<a id="python-6009deb96ac85b"></a> `PersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L557)

<a id="python-9f0b3a84cac4e1"></a> `PersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L580)

<a id="python-19557209d9dc6c"></a> `PersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L480)

<a id="python-6bdae98eafa15c"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_a`，`tAgA_slice[None, future_k_tile]`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L903)

<a id="python-16ed836b294457"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_a`，`tAgA_slice[None, future_k_tile]`。 [原调用](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L901)

<a id="python-7f1e520b997dea"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_a`，`tAgA_slice[None, pf_k_tile]`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L863)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
