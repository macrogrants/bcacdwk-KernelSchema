# HOPPER primitives · 验证的输入与具体预期

这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。

<a id="check-3a70e0181579d32"></a> **`SM90_CuTe_BLKCP, ColMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_store.cu#L133)

<a id="check-41b2288ef2c4442"></a> **`SM90_CuTe_BLKCP, ColMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_load.cu#L151)

<a id="check-b48a07a127e84d6"></a> **`SM90_CuTe_BLKCP, NonCompact`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`, `_16,_2`, `_4,_8`, `_1,_64`, `_16,_128`, `_64,_1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_store.cu#L151)

<a id="check-8531ff1bd99376b"></a> **`SM90_CuTe_BLKCP, NonCompact`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`, `_16,_2`, `_4,_8`, `_1,_64`, `_16,_128`, `_64,_1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_load.cu#L171)

<a id="check-21428e4f9fafcf1"></a> **`SM90_CuTe_BLKCP, RowMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_store.cu#L142)

<a id="check-02d5b0c6288a11f"></a> **`SM90_CuTe_BLKCP, RowMajor`**。以 `int8_t`, `half_t`, `tfloat32_t` 在 shared/global 布局间执行并验证；源例的维度或步幅为 `_32,_32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_load.cu#L161)

[返回HOPPER primitives 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
