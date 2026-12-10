# HOPPER gemm · 验证的输入与具体预期

这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。

<a id="check-bec2784c039f2a8"></a> **`SM90_CuTe_BLKCP, ColMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_load.cu#L151)

<a id="check-2fc7a1511790026"></a> **`SM90_CuTe_BLKCP, ColMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_store.cu#L133)

<a id="check-7498b67395d94d6"></a> **`SM90_CuTe_BLKCP, NonCompact`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`, `_16,_2`, `_4,_8`, `_1,_64`, `_16,_128`, `_64,_1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_load.cu#L171)

<a id="check-064a048bfaba252"></a> **`SM90_CuTe_BLKCP, NonCompact`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`, `_16,_2`, `_4,_8`, `_1,_64`, `_16,_128`, `_64,_1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_store.cu#L151)

<a id="check-cf1ee26de5b9540"></a> **`SM90_CuTe_BLKCP, RowMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_load.cu#L161)

<a id="check-f41fe4e4a18192c"></a> **`SM90_CuTe_BLKCP, RowMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_store.cu#L142)

[返回HOPPER gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
