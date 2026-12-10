# SM80 · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3abd6015a648d"></a> `TestEVTMixed.test_mixed_dag_stream_k`。tile 配置 `tile_description` 取 `{'threadblock_shape': [128, 128, 32], 'warp_count': [2, 2, 1], 'stages': 3}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/evt/evt_mixed_sm80_90.py#L238)

<a id="rule-634c53b8d6766"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_A` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L273)

<a id="rule-760333f885489"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_A` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L273)

<a id="rule-78bf2dee64d7d"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_B` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L274)

<a id="rule-6937c999ae7cd"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_B` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L274)

<a id="rule-288699960c45f"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_C1` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L275)

<a id="rule-61ae4c0994563"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_C1` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L275)

<a id="rule-6741ac7a40d50"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_C2` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L276)

<a id="rule-6e12b875e803f"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_C2` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L276)

<a id="rule-77b3a69115f75"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_D` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L277)

<a id="rule-4b2123bb950bf"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_D` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L277)

<a id="rule-551ad3f304277"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_Tensor` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L279)

<a id="rule-72a80dd25c82e"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_Tensor` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L279)

<a id="rule-1d76d4a8329fa"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_Vector` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L278)

<a id="rule-cb66f1e83f33f"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。步幅 `batch_stride_Vector` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L278)

<a id="rule-ef7a5341d8f6f"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L262)

<a id="rule-0920c00c9daa7"></a> `TestbedUtils`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L262)

[返回SM80 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-4df04178c)
