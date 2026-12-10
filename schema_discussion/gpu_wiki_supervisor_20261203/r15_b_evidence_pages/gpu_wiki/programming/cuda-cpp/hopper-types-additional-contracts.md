# HOPPER · 被选中的实际类型

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-980d694ad79abab"></a> 模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L145)

<a id="contract-35087e656c6235e"></a> 模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L145)

<a id="contract-d63bbab892f722d"></a> `FP8AttentionKernelTraits`。关联类型 `TiledMmaPV` 取 `cute::make_tiled_mma` 构成的结果。此特化绑定 `GMMA::rs_op_selector`, `GMMA::Major::K`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L202)

<a id="contract-3c45574b4f3271b"></a> `GemmGivenSchedule`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L160)

<a id="contract-b1571edd7b1ca3d"></a> `GemmGivenSchedule`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L182)

<a id="contract-2701226158e71ae"></a> `GemmGivenSchedule`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L160)

<a id="contract-1e5a6b61fc48fc9"></a> `GemmGivenSchedule`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L182)

<a id="contract-6c743b8cdde4542"></a> `GemmGivenSchedule`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L160)

<a id="contract-1cfd6c6f9f0cc1f"></a> `GemmGivenSchedule`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L182)

<a id="contract-01e98e604c1c364"></a> `GroupScaleGemm`。模板 `GemmStreamK` 选择 `GemmUniversalAdapter`；实例参数依此版声明顺序为 `GemmKernelStreamK`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L208)

<a id="contract-9c8de63038a3edd"></a> `index_t`。`index_t` 绑定 `int64_t`。整数下标的可表示范围取决于该位宽与有无符号。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash.h#L13)

<a id="contract-1da1617fe8dc36c"></a> `index_t`。`index_t` 绑定 `int64_t`。整数下标的可表示范围取决于该位宽与有无符号。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash.h#L38)

<a id="contract-4afe899975371b7"></a> `index_t`。`index_t` 绑定 `int64_t`。整数下标的可表示范围取决于该位宽与有无符号。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash.h#L173)

[返回HOPPER 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
