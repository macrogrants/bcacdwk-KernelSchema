# PORTABLE · 专用类型的来源

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-6f2e148d8f9f8f"></a> `AccumulatorsInRowMajor = false`。累加器表示 `AccumulatorsInRowMajor` 在此特化采用 `false`。 [find_default_mma.h 第 90 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L90)

<a id="read-43fd6b76c00422"></a> `AccumulatorsInRowMajor = false`。累加器表示 `AccumulatorsInRowMajor` 在此特化采用 `false`。 [find_default_mma.h 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L90)

<a id="read-fcf6f5dea0d9e7"></a> `AccumulatorsInRowMajor = false`。累加器表示 `AccumulatorsInRowMajor` 在此特化采用 `false`。 [find_default_mma.h 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L90)

<a id="read-2885635d57556e"></a> `DummySFDVectorSize = cute::Int<0>`。`DummySFDVectorSize` 的编译期表示在该实例绑定为 `Int<0>`。 [gemm_testbed_3x_tensor_broadcast.hpp 第 264 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L264)

<a id="read-c6aaf2e8b19fad"></a> `DummySFDVectorSize = cute::Int<0>`。`DummySFDVectorSize` 的编译期表示在该实例绑定为 `Int<0>`。 [gemm_testbed_3x_tensor_broadcast.hpp 第 264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L264)

<a id="read-efd9e61e1c6662"></a> `OpClass = cutlass::arch::OpClassSimt`。运算类 `OpClass` 在此特化采用 `arch::OpClassSimt`。 [gemm_kernel_utils.h 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L157)

<a id="read-eab9316efd8569"></a> `OpClass = cutlass::arch::OpClassSimt`。运算类 `OpClass` 在此特化采用 `arch::OpClassSimt`。 [gemm_kernel_utils.h 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L157)

<a id="read-4f250e8855dabd"></a> `OpClass = cutlass::arch::OpClassTensorOp`。运算类 `OpClass` 在此特化采用 `arch::OpClassTensorOp`。 [gemm_kernel_utils.h 第 171 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L171)

<a id="read-e8d66be883a986"></a> `OpClass = cutlass::arch::OpClassTensorOp`。运算类 `OpClass` 在此特化采用 `arch::OpClassTensorOp`。 [gemm_kernel_utils.h 第 171 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L171)

<a id="read-a66bdb6cccb300"></a> `WEIGHT_LAYOUT = cutlass::layout::ColumnMajor`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `ColumnMajor` 决定，当前声明没有再固定布局或元素数。 [group_gemm.cuh 第 30 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm.cuh#L30)

<a id="read-276f98351c0999"></a> `WEIGHT_LAYOUT = cutlass::layout::RowMajor`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `RowMajor` 决定，当前声明没有再固定布局或元素数。 [group_gemm.cuh 第 33 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm.cuh#L33)

<a id="read-d82e0c0affa9dd"></a> `has_absorbing_element_v = false`。元素表示 `has_absorbing_element_v` 在此特化采用 `false`。 [operator_properties.h 第 648 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/operator_properties.h#L648)

<a id="read-7c275441f48389"></a> `has_identity_element_v = false`。元素表示 `has_identity_element_v` 在此特化采用 `false`。 [operator_properties.h 第 535 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/operator_properties.h#L535)

<a id="read-b0ed8118c9e490"></a> `kMaxDForSmallDKernel = 128`。最终 kernel 类型 `kMaxDForSmallDKernel` 在此特化采用 `128`。 [launch_templates.cuh 第 7 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L7)

<a id="read-9a196b55704f9a"></a> `kMaxKernelSelectionPasses = 4`。最终 kernel 类型 `kMaxKernelSelectionPasses` 在此特化采用 `4`。 [fmhaKernels.cuh 第 246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L246)

<a id="read-e3f1d33c820768"></a> `kStage = 2`。流水级 `kStage` 在此特化采用 `2`。 [group_gemm_fp8_scatter.cu 第 335 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L335)

<a id="read-413bef6ad12b99"></a> `kStage = 4`。流水级 `kStage` 在此特化采用 `4`。 [stem_oam_gemm_dim128.cu 第 30 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L30)

<a id="read-4cc740006fa603"></a> `kStage = 8`。流水级 `kStage` 在此特化采用 `8`。 [group_gemm_pertensor_fp8.cu 第 242 行等 10 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L242)

<a id="read-08f7530fcdd597"></a> `kStage = 8`。流水级 `kStage` 在此特化采用 `8`。 [count_and_gather.cu 第 567 行等 9 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L567)

<a id="read-d121c8cb5d99d0"></a> `kStage = 8`。流水级 `kStage` 在此特化采用 `8`。 [group_gemm_blockwise_fp8.cu 第 386 行等 9 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L386)

<a id="read-6e4eb5d2da1c4e"></a> `kStage = 8`。流水级 `kStage` 在此特化采用 `8`。 [count_and_gather_for_blockwise.cu 第 673 行等 9 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L673)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
