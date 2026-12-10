# PORTABLE gemm · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_atom · `Copy_Atom`

<a id="gate-d236499f0a731c88"></a> `size<0>(ValLayoutDst{})` 必须等于 `size(ThrID{})`。 [cute-gemm@37f3a01e 第 73 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L73)

<a id="gate-eeb02e596b150af2"></a> `size<0>(ValLayoutDst{})` 必须等于 `size(ThrID{})`。 [cutlass@f3fde583 第 70 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L70)

<a id="gate-d0fab966a0153016"></a> `size<0>(ValLayoutDst{})` 必须等于 `size(ThrID{})`。 [cutlass@df18f5e4 第 70 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L70)

<a id="gate-36aebb2182afc85d"></a> `size<0>(ValLayoutRef{})` 必须等于 `size(ThrID{})`。 [cute-gemm@37f3a01e 第 74 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L74)

<a id="gate-ff0b4500e05b4f15"></a> `size<0>(ValLayoutRef{})` 必须等于 `size(ThrID{})`。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L71)

<a id="gate-b80162fe65386fc6"></a> `size<0>(ValLayoutRef{})` 必须等于 `size(ThrID{})`。 [cutlass@df18f5e4 第 71 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L71)

<a id="gate-bc29000cf5dae3b1"></a> `size<0>(ValLayoutSrc{})` 必须等于 `size(ThrID{})`。 [cute-gemm@37f3a01e 第 72 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L72)

<a id="gate-54cba6a4a0abee7c"></a> `size<0>(ValLayoutSrc{})` 必须等于 `size(ThrID{})`。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L69)

<a id="gate-12d7501256b58a33"></a> `size<0>(ValLayoutSrc{})` 必须等于 `size(ThrID{})`。 [cutlass@df18f5e4 第 69 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L69)

## copy_atom · `TiledCopy`

<a id="gate-e1ca69fbbd37dfce"></a> `TiledNumVal{} % AtomNumVal{}` 必须等于 `Int<0>{}`。 [cute-gemm@37f3a01e 第 159 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L159)

<a id="gate-a3359675516d60e6"></a> `TiledNumVal{} % AtomNumVal{}` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L206)

<a id="gate-432c689a3cb9ff8f"></a> `TiledNumVal{} % AtomNumVal{}` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L156)

## copy_atom · `TiledCopy::TiledNumThr`

<a id="gate-c5ec62cb1d0197b5"></a> `TiledNumThr{} % AtomNumThr{}` 必须等于 `Int<0>{}`。 [cute-gemm@37f3a01e 第 158 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L158)

<a id="gate-50ba82635e2da8b8"></a> `TiledNumThr{} % AtomNumThr{}` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L205)

<a id="gate-061c2f057b07db5b"></a> `TiledNumThr{} % AtomNumThr{}` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 155 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L155)

## copy_traits · `::copy_unpack`

<a id="gate-86d3866d85ebb60b"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cute-gemm@37f3a01e 第 139 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits.hpp#L139)

<a id="gate-3f0fef57e72c6cde"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits.hpp#L130)

<a id="gate-e34b8b0606d37389"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits.hpp#L137)

<a id="gate-edcd20a43208bfb1"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits.hpp#L128)

## copy_traits · `Copy_Traits`

<a id="gate-9df7261ce16f5cc3"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 62 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits.hpp#L62)

<a id="gate-4b448a571d5636a9"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits.hpp#L62)

## cuda_types · `::get`

<a id="gate-677eda40342b4189"></a> `I` 必须小于 `3`。 [cute-gemm@37f3a01e 第 59 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/cuda_types.hpp#L59)

<a id="gate-105e0d61d017f109"></a> `I` 必须小于 `3`。 [cute-gemm@37f3a01e 第 78 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/cuda_types.hpp#L78)

<a id="gate-b91b5ddc4e22086e"></a> `I` 必须小于 `3`。 [cute-gemm@37f3a01e 第 97 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/cuda_types.hpp#L97)

<a id="gate-486d512840b2cbfd"></a> `I` 必须小于 `3`。 [cute-gemm@37f3a01e 第 131 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/cuda_types.hpp#L131)

<a id="gate-e8fcdba4fa0789de"></a> `I` 必须小于 `3`。 [cute-gemm@37f3a01e 第 147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/cuda_types.hpp#L147)

<a id="gate-d844e5ea3e0fd14f"></a> `I` 必须小于 `3`。 [cute-gemm@37f3a01e 第 163 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/cuda_types.hpp#L163)

<a id="gate-5dc21f479ea9968f"></a> `I` 必须小于 `3`。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/cuda_types.hpp#L55)

<a id="gate-f5635956799347c2"></a> `I` 必须小于 `3`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/cuda_types.hpp#L74)

<a id="gate-fcb34d58533ce7aa"></a> `I` 必须小于 `3`。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/cuda_types.hpp#L93)

<a id="gate-67f42db06fe2d21a"></a> `I` 必须小于 `3`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/cuda_types.hpp#L127)

<a id="gate-5a83ba9772c75d7e"></a> `I` 必须小于 `3`。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/cuda_types.hpp#L143)

<a id="gate-a37fe24f5b6555a2"></a> `I` 必须小于 `3`。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/cuda_types.hpp#L159)

## custom_mma_multistage · `CustomMmaMultistage::Detail`

<a id="gate-01be6e591adeaff2"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L137)

<a id="gate-d7e25535b2ba0932"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L137)

## custom_mma_pipelined · `CustomMmaPipelined`

<a id="gate-76b16bfc55f7de99"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L141)

<a id="gate-c29d268c5b8ce488"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_pipelined.h#L141)

## debug · `::print_type`

<a id="gate-d3ec220faba7414e"></a> `sizeof...(T)` 必须小于 `0`。 [cute-gemm@37f3a01e 第 104 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/util/debug.hpp#L104)

<a id="gate-0beacc381ec2a73b"></a> `sizeof...(T)` 必须小于 `0`。 [cute-gemm@37f3a01e 第 110 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/util/debug.hpp#L110)

<a id="gate-e30f194dc2fc2235"></a> `sizeof...(T)` 必须小于 `0`。 [cutlass@f3fde583 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/debug.hpp#L104)

<a id="gate-93f33250fce980db"></a> `sizeof...(T)` 必须小于 `0`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/debug.hpp#L110)

## default_b2b_mma · `DefaultB2bMma`

<a id="gate-c49527cd42c81153"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@f3fde583 第 394 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L394)

<a id="gate-2a984f1c5202870c"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@df18f5e4 第 394 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L394)

<a id="gate-94da398f73401cef"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L397)

<a id="gate-e66c98699e085edf"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@df18f5e4 第 397 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L397)

## default_b2b_mma_smem_accumulator · `DefaultB2bMma`

<a id="gate-d83ab9810484b0a2"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@f3fde583 第 381 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L381)

<a id="gate-7bee2b10f6e0b882"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@f3fde583 第 384 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L384)

## default_dq_mma_multistage · `DefaultScaleIteratorsMultistage`

<a id="gate-0ac71c258f5495a0"></a> `(MmaShape::kN % Alignment)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 55 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L55)

## default_dq_mma_multistage · `DqMma`

<a id="gate-cec1d37a1474cb0a"></a> `MmaCore::Shape::kN` 可被 `ColumnsInterleaved` 整除。 [flashinfer@0cb2bc9b 第 263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L263)

<a id="gate-e6c07b5f588573df"></a> `OriginalWarpArrangement::kStrided` 可被 `ColumnsInterleaved` 整除。 [flashinfer@0cb2bc9b 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L268)

<a id="gate-26aabc4ea2f589b1"></a> `RowsPerTile` 必须等于 `MmaCore::Shape::kK`。 [flashinfer@0cb2bc9b 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L264)

<a id="gate-da9085be280b0322"></a> 以下任选一项：（`ElementA`、`half_t` 必须满足“类型相同”）；（`ElementA`、`bfloat16_t` 必须满足“类型相同”）；（`ElementA`、`float_e4m3_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L115)

<a id="gate-c5769c407263d695"></a> 以下任选一项：（`ElementA`、`half_t` 必须满足“类型相同”）；（`ElementA`、`bfloat16_t` 必须满足“类型相同”）；（`ElementA`、`float_e4m3_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L223)

<a id="gate-b1784fabfddadd23"></a> 以下任选一项：（`ElementB`、`uint8_t` 必须满足“类型相同”）；（`ElementB`、`uint4b_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L125)

<a id="gate-ddbf2d30d19334d9"></a> 以下任选一项：（`ElementB`、`uint8_t` 必须满足“类型相同”）；（`ElementB`、`uint4b_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L233)

<a id="gate-090ab60de9e10a60"></a> `Operator`、`arch::OpMultiplyAddDequantizeInterleavedBToA` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L122)

<a id="gate-f32f72691d51f997"></a> `Operator`、`arch::OpMultiplyAddDequantizeInterleavedBToA` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L230)

## default_dq_mma_pipelined · `DefaultScaleIteratorsPipelined`

<a id="gate-d01f3b93d65025c2"></a> `(MmaShape::kN % Alignment)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L59)

## default_dq_mma_pipelined · `DqMma`

<a id="gate-c39815628b0ca1e8"></a> `MmaCore::Shape::kN` 可被 `ColumnsInterleaved` 整除。 [flashinfer@0cb2bc9b 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L240)

<a id="gate-92bce9361f5a6f10"></a> `OriginalWarpArrangement::kStrided` 可被 `ColumnsInterleaved` 整除。 [flashinfer@0cb2bc9b 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L245)

<a id="gate-1483b8e9b7fe7eab"></a> `(MmaCore::Shape::kN % kAlignmentScale)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L262)

<a id="gate-cdbce1150c6456f1"></a> `OperatorInfo::QuantOp` 必须等于 `WeightOnlyQuantOp::PER_COLUMN_SCALE_ONLY`。 [flashinfer@0cb2bc9b 第 130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L130)

<a id="gate-2f8ee157433daa8c"></a> `RowsPerTile` 必须等于 `MmaCore::Shape::kK`。 [flashinfer@0cb2bc9b 第 241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L241)

<a id="gate-819c1536d104e61b"></a> 以下任选一项：（`ElementA`、`half_t` 必须满足“类型相同”）；（`ElementA`、`bfloat16_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L120)

<a id="gate-2ede5015c72d704b"></a> 以下任选一项：（`ElementA`、`half_t` 必须满足“类型相同”）；（`ElementA`、`bfloat16_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L211)

<a id="gate-4936efeb2fa39194"></a> 以下任选一项：（`ElementB`、`uint8_t` 必须满足“类型相同”）；（`ElementB`、`uint4b_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L124)

<a id="gate-f3a0469ab234a05b"></a> 以下任选一项：（`ElementB`、`uint8_t` 必须满足“类型相同”）；（`ElementB`、`uint4b_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L215)

## default_ell_gemm · `DefaultEllGemm`

<a id="gate-6b58f9877ac9ed84"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cute-gemm@37f3a01e 第 572 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_ell_gemm.h#L572)

<a id="gate-19db3feba6213c74"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cute-gemm@37f3a01e 第 652 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_ell_gemm.h#L652)

<a id="gate-2c471346ed2bde16"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cute-gemm@37f3a01e 第 731 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_ell_gemm.h#L731)

<a id="gate-0228e6ada965555f"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@e8ecfad7 第 572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_ell_gemm.h#L572)

<a id="gate-0a80b04eb26b0128"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@e8ecfad7 第 652 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_ell_gemm.h#L652)

<a id="gate-2f495407e682c5fb"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@e8ecfad7 第 731 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_ell_gemm.h#L731)

<a id="gate-5827132a70e0df9d"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@f3fde583 第 572 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_ell_gemm.h#L572)

<a id="gate-fe1b53b18dd627cf"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@f3fde583 第 652 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_ell_gemm.h#L652)

<a id="gate-07a23123f5f07fa1"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@f3fde583 第 731 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_ell_gemm.h#L731)

## default_ell_mma · `DefaultEllMma`

<a id="gate-6167b41dab8b1261"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cute-gemm@37f3a01e 第 315 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_ell_mma.h#L315)

<a id="gate-ac4cfdd57b2672a7"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@e8ecfad7 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_ell_mma.h#L315)

<a id="gate-49504f4b34063972"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@f3fde583 第 315 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_ell_mma.h#L315)

<a id="gate-2591ea1a2b02ddda"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@df18f5e4 第 315 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_ell_mma.h#L315)

<a id="gate-51d91299a82029b3"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cute-gemm@37f3a01e 第 318 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_ell_mma.h#L318)

<a id="gate-2212b4551724d43c"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@e8ecfad7 第 318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_ell_mma.h#L318)

<a id="gate-affe31f2ac129a57"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@f3fde583 第 318 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_ell_mma.h#L318)

<a id="gate-917ef4133cb4c400"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@df18f5e4 第 318 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_ell_mma.h#L318)

## default_fpA_intB_traits · `MixedGemmArchTraits`

<a id="gate-0cd5ac83f6c37084"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L35)

## default_gemm · `DefaultGemm`

<a id="gate-a224ef384db1f318"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 280 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L280)

<a id="gate-96b92982c3377e10"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 755 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L755)

<a id="gate-6df588085b94ac5c"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 890 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L890)

<a id="gate-3ab50b45eb38555e"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 358 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L358)

<a id="gate-4d7bbea064a92ccf"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 833 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L833)

<a id="gate-94e1b8bad138e581"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 968 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L968)

<a id="gate-dbaeb6fd4195400b"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 358 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L358)

<a id="gate-2631d43a7452d155"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 833 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L833)

<a id="gate-b919935c5e336e76"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 968 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L968)

<a id="gate-93e25f3e653e6f63"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cute-gemm@37f3a01e 第 784 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L784)

<a id="gate-f60e8bddb11252c5"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cute-gemm@37f3a01e 第 903 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L903)

<a id="gate-4bbc2926c0da7f9d"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cute-gemm@37f3a01e 第 998 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L998)

<a id="gate-47a1fa770fc812b4"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@e8ecfad7 第 862 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L862)

<a id="gate-d713cf58649df1f4"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@e8ecfad7 第 981 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L981)

<a id="gate-126787312bdee9af"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@e8ecfad7 第 1076 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L1076)

<a id="gate-5b9229958d5ee0d1"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@f3fde583 第 862 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L862)

<a id="gate-40b0973ae708bff8"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@f3fde583 第 981 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L981)

<a id="gate-84c22f7e93a4496b"></a> `kEpilogueElementsPerAccess` 必须等于 `1`。 [cutlass@f3fde583 第 1076 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L1076)

## default_gemm_configuration · `DefaultGemmConfigurationSm89F8`

<a id="gate-ffed9569326b5585"></a> 以下任选一项：（`ElementA`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`ElementA`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 826 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/default_gemm_configuration.h#L826)

<a id="gate-8eb6479620421d7c"></a> 以下任选一项：（`ElementA`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`ElementA`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 826 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/default_gemm_configuration.h#L826)

<a id="gate-09c22b90175334d8"></a> 以下任选一项：（`ElementB`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 829 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/default_gemm_configuration.h#L829)

<a id="gate-0919218b5dd3f24f"></a> 以下任选一项：（`ElementB`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 829 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/default_gemm_configuration.h#L829)

## default_gemm_configuration · `DefaultGemmConfigurationToCutlass3Types`

<a id="gate-09563d337d843033"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L61)

<a id="gate-1cc15ed7ef1d284b"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L61)

## default_gemv_core · `DefaultGemvCore`

<a id="gate-df00b3bbb58d9003"></a> 以下任选一项：（`ThreadShape::kK` 必须等于 `1`）；（`ThreadShape::kK` 必须等于 `2`）；（`ThreadShape::kK` 必须等于 `4`）；（`ThreadShape::kK` 必须等于 `8`）；（`ThreadShape::kK` 必须等于 `16`）；（`ThreadShape::kK` 必须等于 `32`）。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_gemv_core.h#L137)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
