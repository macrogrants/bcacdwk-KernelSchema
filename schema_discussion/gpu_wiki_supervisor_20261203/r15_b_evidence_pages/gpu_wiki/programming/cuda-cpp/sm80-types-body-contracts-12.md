# SM80 · 类型如何绑定到实现（12）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-d9c47ba95d84c1"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 32, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim32_fp16_causal_sm80.cu#L9)

<a id="body-8f34e95bd9e717"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim64_fp16_sm80.cu#L9)

<a id="body-8b6c7dd7fa7083"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim64_fp16_causal_sm80.cu#L9)

<a id="body-81e3e5ee0cd70c"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim96_fp16_sm80.cu#L9)

<a id="body-21ce1428b17c24"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim96_fp16_causal_sm80.cu#L9)

<a id="body-ed9c8f89dc7154"></a> `MmaTensorOpMultiplicandTileIteratorCanonical`。`WarpShapeDivisible` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `InstructionCount::kRow * InstructionShape::kRow`, `InstructionCount::kColumn * InstructionShape::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1688)

<a id="body-10b23a86df5dab"></a> `MmaTensorOpMultiplicandTileIteratorCanonical`。`WarpShapeDivisible` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `InstructionCount::kRow * InstructionShape::kRow`, `InstructionCount::kColumn * InstructionShape::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1687)

<a id="body-9ac36ccb003c66"></a> `MmaTensorOpMultiplicandTileIteratorCanonical`。`WarpShapeDivisible` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `InstructionCount::kRow * InstructionShape::kRow`, `InstructionCount::kColumn * InstructionShape::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1687)

<a id="body-b26be268cb743c"></a> `Options`。`B2bGemmKernel` 通过 `DefaultB2bGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`, `kAlignment`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `kAlignment`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `ElementAccumulator`, `cutlass::arch::OpClassTensorOp`, `cutlass::arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `EpilogueOutputOp0`, `EpilogueOutputOp1`, `GroupedThreadblockSwizzle`, `kStages`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L226)

<a id="body-006c5067229fc5"></a> `Options`。`B2bGemmKernel` 通过 `DefaultB2bGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`, `kAlignment`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `kAlignment`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `ElementAccumulator`, `cutlass::arch::OpClassTensorOp`, `cutlass::arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `EpilogueOutputOp0`, `EpilogueOutputOp1`, `GroupedThreadblockSwizzle`, `kStages`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L226)

<a id="body-ac37a656761af2"></a> `Options`。`B2bGemmKernel` 通过 `DefaultB2bGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`, `kAlignment`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `kAlignment`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `ElementAccumulator`, `cutlass::arch::OpClassTensorOp`, `cutlass::arch::Sm80`, `ThreadblockShape0`, `ThreadblockShape1`, `WarpShape0`, `WarpShape1`, `InstructionShape`, `EpilogueOutputOp0`, `EpilogueOutputOp1`, `GroupedThreadblockSwizzle`, `kStages`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L226)

<a id="body-b50b266e3e5731"></a> `Options`。`EpilogueOutputOp0` 通过 `LinearCombinationRelu` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementOutput`, `InstructionShape::kM * InstructionShape::kN / 32`, `ElementAccumulator`, `ElementCompute`, `cutlass::epilogue::thread::ScaleType::OnlyAlphaScaling`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L201)

<a id="body-49f7a9d53361c0"></a> `Options`。`EpilogueOutputOp0` 通过 `LinearCombinationRelu` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementOutput`, `InstructionShape::kM * InstructionShape::kN / 32`, `ElementAccumulator`, `ElementCompute`, `cutlass::epilogue::thread::ScaleType::OnlyAlphaScaling`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L201)

<a id="body-9dd35330480d14"></a> `Options`。`EpilogueOutputOp0` 通过 `LinearCombinationRelu` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementOutput`, `InstructionShape::kM * InstructionShape::kN / 32`, `ElementAccumulator`, `ElementCompute`, `cutlass::epilogue::thread::ScaleType::OnlyAlphaScaling`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L201)

<a id="body-e5ca827acab1d5"></a> `Options`。`EpilogueOutputOp1` 通过 `LinearCombinationRelu` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementOutput`, `128 / cutlass::sizeof_bits<ElementOutput>::value`, `ElementAccumulator`, `ElementCompute`, `cutlass::epilogue::thread::ScaleType::NoBetaScaling`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L210)

<a id="body-030d98cb3b9eaa"></a> `Options`。`EpilogueOutputOp1` 通过 `LinearCombinationRelu` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementOutput`, `128 / cutlass::sizeof_bits<ElementOutput>::value`, `ElementAccumulator`, `ElementCompute`, `cutlass::epilogue::thread::ScaleType::NoBetaScaling`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L210)

<a id="body-f28fd9152fc271"></a> `Options`。`EpilogueOutputOp1` 通过 `LinearCombinationRelu` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementOutput`, `128 / cutlass::sizeof_bits<ElementOutput>::value`, `ElementAccumulator`, `ElementCompute`, `cutlass::epilogue::thread::ScaleType::NoBetaScaling`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L210)

<a id="body-e2f5992dc92c36"></a> `Options`。`GroupedThreadblockSwizzle` 通过 `B2bGemmGroupedThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `ThreadblockShape0`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L219)

<a id="body-73029553c795d9"></a> `Options`。`GroupedThreadblockSwizzle` 通过 `B2bGemmGroupedThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `ThreadblockShape0`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L219)

<a id="body-91d3b86bace025"></a> `Options`。`GroupedThreadblockSwizzle` 通过 `B2bGemmGroupedThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `ThreadblockShape0`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L219)

<a id="body-4cddbcd64f3766"></a> `TestbedUtils`。`ThreadblockSwizzle` 在编译时由 `cutlass::gemm::threadblock` 的 `GemmBatchedIdentityThreadblockSwizzle` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L261)

<a id="body-a9b47f55a3773a"></a> `TestbedUtils`。`ThreadblockSwizzle` 在编译时由 `cutlass::gemm::threadblock` 的 `GemmBatchedIdentityThreadblockSwizzle` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L261)

[返回SM80 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
