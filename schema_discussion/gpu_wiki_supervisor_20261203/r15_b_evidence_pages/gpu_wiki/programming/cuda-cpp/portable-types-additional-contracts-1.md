# PORTABLE · 被选中的实际类型（1）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-0d9542cae7ead67"></a> `ArchConfig` 依次持有以下类型，用于模板组合：`std::string`, `bool`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/nvrtc/nvrtcc_build.h#L25)

<a id="contract-023f97f5829f121"></a> `__tma_elem_strides_array_t` 的每个数组包含 `5` 个 `::cuda::std::uint32_t`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__tma/make_tma_descriptor.h#L360)

<a id="contract-f2bbb6a783a2688"></a> `__tma_strides_array_t` 的每个数组包含 `4` 个 `::cuda::std::uint64_t`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__tma/make_tma_descriptor.h#L358)

<a id="contract-5974fd69383118b"></a> `sample_types` 依次持有以下类型，用于模板组合：`TUNE_SampleT`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/range.cu#L116)

<a id="contract-60a35ad6f95347c"></a> `sample_types` 依次持有以下类型，用于模板组合：`TUNE_SampleT`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/even.cu#L129)

<a id="contract-0d42a6c50d4c4a0"></a> `sample_types` 依次持有以下类型，用于模板组合：`TUNE_SampleT`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/even.cu#L119)

<a id="contract-a025fc6700fa641"></a> `sample_types` 依次持有以下类型，用于模板组合：`TUNE_SampleT`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L127)

<a id="contract-ebc0a343f4057c5"></a> `sample_types` 依次持有以下类型，用于模板组合：`int8_t`, `int16_t`, `int32_t`, `int64_t`, `float`, `double`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/range.cu#L118)

<a id="contract-b763496bb0b233b"></a> `sample_types` 依次持有以下类型，用于模板组合：`int8_t`, `int16_t`, `int32_t`, `int64_t`, `float`, `double`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/even.cu#L131)

<a id="contract-a74d63bead1f049"></a> `sample_types` 依次持有以下类型，用于模板组合：`int8_t`, `int16_t`, `int32_t`, `int64_t`, `float`, `double`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/even.cu#L121)

<a id="contract-a7bc1017ba16640"></a> `sample_types` 依次持有以下类型，用于模板组合：`int8_t`, `int16_t`, `int32_t`, `int64_t`, `float`, `double`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L129)

<a id="contract-947fa792d8c991a"></a> `scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L42)

<a id="contract-270fe931b00503e"></a> `scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L42)

<a id="contract-59a2d4d48f334e6"></a> `strides` 的每个数组包含 `E::rank()` 个 `E::index_type`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/layout_stride/comparison.pass.cpp#L34)

<a id="contract-804cd559eba52ab"></a> 模板 `DeviceGemmBasic` 选择 `GemmUniversalWithBroadcast`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOp`, `cutlass::gemm::threadblock::GemmIdentityThreadblockSwizzle<>`, `NumStages`, `AlignmentA`, `AlignmentB`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L158)

<a id="contract-5eef61a03cfd2bc"></a> 模板 `DeviceGemmBasic` 选择 `GemmUniversalWithBroadcast`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOp`, `cutlass::gemm::threadblock::GemmIdentityThreadblockSwizzle<>`, `NumStages`, `AlignmentA`, `AlignmentB`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L158)

<a id="contract-033639537a283fe"></a> 模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L147)

<a id="contract-2066c2246803246"></a> 模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L147)

<a id="contract-f6a5cef51ba6189"></a> 模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L147)

<a id="contract-df649b8b44ab367"></a> 模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L147)

<a id="contract-2329aafe974bddc"></a> 模板 `DeviceGemmStreamK` 选择 `GemmUniversalAdapter`；实例参数依此版声明顺序为 `EVTKernelStreamK`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L260)

<a id="contract-68453e32859c922"></a> 模板 `DeviceGemmStreamK` 选择 `GemmUniversalAdapter`；实例参数依此版声明顺序为 `EVTKernelStreamK`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L260)

<a id="contract-9f6ed900d604e5b"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L47)

<a id="contract-6eef2fb40acacb8"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L79)

<a id="contract-884cb0906d5cff3"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L111)

<a id="contract-a41ff6ceaf486be"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L155)

<a id="contract-eca7e32708a0c51"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L47)

<a id="contract-654f31a3018d1af"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L79)

<a id="contract-0c9439a5b9ef08f"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L111)

<a id="contract-910436dbccd0d2b"></a> 模板 `Matrix4x4` 选择 `Matrix4x4`；实例参数依此版声明顺序为 `float`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L155)

<a id="contract-c07a25130258bd3"></a> 模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L161)

<a id="contract-950bb08973fbcfc"></a> 模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L161)

<a id="contract-d04593603063aa0"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L102)

<a id="contract-339028c5714a6fb"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L97)

<a id="contract-591a329642524f5"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L87)

<a id="contract-260b7f484b80258"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L87)

<a id="contract-97ebe34a1629721"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L82)

<a id="contract-6572e2ad7c5a6a8"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L95)

<a id="contract-877c2de40dbd373"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L105)

<a id="contract-980b0989af9a0a1"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L87)

<a id="contract-2842191a3655e32"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L260)

<a id="contract-6992d8ff0c4077c"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L174)

<a id="contract-121c214a262deaf"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L90)

<a id="contract-4f72f4d077d5896"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L95)

<a id="contract-19edc6fd17888a0"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L82)

<a id="contract-4859ccc65ce3674"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L164)

<a id="contract-1aa4e0da638abdc"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L86)

<a id="contract-1624e937339d1ac"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L90)

<a id="contract-c379e6d82287bfc"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L260)

<a id="contract-f52b58e3a874bce"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L165)

<a id="contract-92cba0d9dd32e22"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L87)

<a id="contract-37b693a2573fc07"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L260)

<a id="contract-679bb00fa4493f7"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L86)

<a id="contract-fa8b06400c8db7b"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L97)

<a id="contract-378431d4629de06"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L165)

<a id="contract-e224b7c40291744"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L164)

<a id="contract-2d212f1eb8df959"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L174)

<a id="contract-5087f8310c3a168"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L87)

<a id="contract-eee20247d96d346"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L105)

<a id="contract-cb08f55efc48a47"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L174)

<a id="contract-4445b9a917878d3"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L164)

<a id="contract-1416f6259659d5f"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L87)

<a id="contract-9d77c2910d0a95f"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L95)

<a id="contract-b84ab219012ab27"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L95)

<a id="contract-3af38cfbbe677c7"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L165)

<a id="contract-4db5dc08a18f4fd"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L105)

<a id="contract-e2109d9e35af29c"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L105)

<a id="contract-4f5801091cfce5b"></a> 模板 `SwizzleThreadBlock` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L102)

<a id="contract-0a858d142a867ee"></a> 模板 `UniformRescaleMask` 选择 `UniformRescaleMaskT`；实例参数依此版声明顺序为 `warpTile.y`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L164)

<a id="contract-4b10128574518ab"></a> 模板 `WarpAcc` 选择 `WarpAccT`；实例参数依此版声明顺序为 `tileM`, `8`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_components.cuh#L107)

<a id="contract-e9683363f571087"></a> 模板 `__extents_type` 选择 `dims`；实例参数依此版声明顺序为 `_Rank`, `::cuda::std::int64_t`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L141)

<a id="contract-1275dbd48c79b39"></a> 模板 `__extents_type` 选择 `dims`；实例参数依此版声明顺序为 `_Rank`, `::cuda::std::int64_t`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L229)

<a id="contract-e781814730cda56"></a> 模板 `__extents_type` 选择 `dims`；实例参数依此版声明顺序为 `_Rank`, `::cuda::std::int64_t`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L243)

<a id="contract-f9747a507d3a261"></a> 模板 `__extents_type` 选择 `dims`；实例参数依此版声明顺序为 `_Rank`, `::cuda::std::int64_t`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/dlpack_to_mdspan.h#L257)

<a id="contract-46b50ac75665fb5"></a> 模板 `block_radix_rank` 选择 `block_radix_rank_t`；实例参数依此版声明顺序为 `RankAlgorithm`, `BlockThreads`, `RadixBits`, `Descending`, `ScanAlgorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_block_radix_rank.cu#L35)

<a id="contract-f3c79f2b46df273"></a> 模板 `device_word_t` 选择 `UnitWord`；实例参数依此版声明顺序为 `T`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L192)

<a id="contract-15ffc33d465bc28"></a> 模板 `scan_tile_state_t` 选择 `ScanTileState`；实例参数依此版声明顺序为 `MessageT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L20)

<a id="contract-e375a3264668ea4"></a> 模板 `scan_tile_state_t` 选择 `ScanTileState`；实例参数依此版声明顺序为 `MessageT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L76)

<a id="contract-530b49a5c609590"></a> 模板 `scan_tile_state_t` 选择 `ScanTileState`；实例参数依此版声明顺序为 `MessageT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L23)

<a id="contract-31532813cdfa0e3"></a> 模板 `scan_tile_state_t` 选择 `ScanTileState`；实例参数依此版声明顺序为 `message_t`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L102)

<a id="contract-fc097b5052e7fae"></a> 模板 `strided_slice` 选择 `strided_slice`；实例参数依此版声明顺序为 `OffsetType`, `ExtentType`, `StrideType`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/submdspan/no_unique_address.pass.cpp#L20)

<a id="contract-95f2b9c948164e5"></a> 模板 `tile_prefix_op` 选择 `TilePrefixCallbackOp`；实例参数依此版声明顺序为 `MessageT`, `scan_op_t`, `scan_tile_state_t`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L21)

<a id="contract-e17c3580a87540d"></a> 模板 `tile_prefix_op` 选择 `TilePrefixCallbackOp`；实例参数依此版声明顺序为 `MessageT`, `scan_op_t`, `scan_tile_state_t`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L24)

<a id="contract-2a5517b8917e8e4"></a> 模板 `warp_exchange_t` 选择 `WarpExchange`；实例参数依此版声明顺序为 `int`, `items_per_thread`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L111)

<a id="contract-77a7d309e1761a5"></a> 模板 `warp_load_t` 选择 `WarpLoad`；实例参数依此版声明顺序为 `T`, `ITEMS_PER_THREAD`, `LoadAlgorithm`, `LOGICAL_WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L22)

<a id="contract-108e3b38e34a734"></a> 模板 `warp_load_t` 选择 `WarpLoad`；实例参数依此版声明顺序为 `int`, `items_per_thread`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L108)

<a id="contract-ede2f24e774abf5"></a> 模板 `warp_merge_sort_t` 选择 `WarpMergeSort`；实例参数依此版声明顺序为 `int`, `items_per_thread`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L117)

<a id="contract-c5977901d4674d0"></a> 模板 `warp_reduce_t` 选择 `WarpReduce`；实例参数依此版声明顺序为 `Output`, `LogicalWarpThreads`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L42)

<a id="contract-35d12e8e3dd8696"></a> 模板 `warp_reduce_t` 选择 `WarpReduce`；实例参数依此版声明顺序为 `T`, `LOGICAL_WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L19)

<a id="contract-921e6e247794435"></a> 模板 `warp_reduce_t` 选择 `WarpReduce`；实例参数依此版声明顺序为 `int`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L114)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
