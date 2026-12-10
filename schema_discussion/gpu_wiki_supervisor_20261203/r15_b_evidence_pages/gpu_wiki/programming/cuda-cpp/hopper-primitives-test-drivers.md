# HOPPER primitives · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-092c40a4ac8cbf"></a> **`SM90_CuTe_Hopper, Stsm`**。测试体实际使用的元素/中间表示为 `uint16_t`, `uint32_t`, `uint64_t`；固定的参数 `count`=`1024`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L117)

<a id="test-fdf55af9c6c395"></a> **`SM90_CuTe_Hopper, Tma_Load_1D`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L58)

<a id="test-299ad012a922bd"></a> **`SM90_CuTe_Hopper, Tma_Load_1D`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L60)

<a id="test-162e9402c8fbfa"></a> **`SM90_CuTe_Hopper, Tma_Load_32x32_Col`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L108)

<a id="test-78406593c05f21"></a> **`SM90_CuTe_Hopper, Tma_Load_32x32_Col_MCast`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_mcast_load.cu#L59)

<a id="test-38cefe0c80fc71"></a> **`SM90_CuTe_Hopper, Tma_Load_32x32_Row`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L136)

<a id="test-c109ca993cf580"></a> **`SM90_CuTe_Hopper, Tma_Load_Coalesce`**。测试体实际使用的元素/中间表示为 `int8_t`, `uint16_t`；以 `test_tma_load` 驱动比较；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L343)

<a id="test-fad40200fc2d16"></a> **`SM90_CuTe_Hopper, Tma_Load_InternalType`**。测试体实际使用的元素/中间表示为 `int8_t`, `uint8_t`, `half_t`, `float`, `double`, `uint64_t`, `uint32_t`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L398)

<a id="test-5463e2fd5b2f3b"></a> **`SM90_CuTe_Hopper, Tma_Load_Swizzle_Atoms`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load_swizzle_atom_mn`, `test_tma_load_swizzle_atom_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L196)

<a id="test-57292c23d883ab"></a> **`SM90_CuTe_Hopper, Tma_Load_Swizzle_Tiles`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`；以 `test_tma_load_swizzle_tile_mn`, `test_tma_load_swizzle_tile_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L257)

<a id="test-a8ea54506abc43"></a> **`SM90_CuTe_Hopper, Tma_Load_Tensor`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L279)

<a id="test-9fa6aae5eb9cbb"></a> **`SM90_CuTe_Hopper, Tma_Load_Tensor_Multimode`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L313)

<a id="test-9e4bcbfc59a51f"></a> **`SM90_CuTe_Hopper, Tma_Store_32x32_Col`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L80)

<a id="test-e76b8c5356116c"></a> **`SM90_CuTe_Hopper, Tma_Store_32x32_Row`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L108)

<a id="test-e7044edca07c39"></a> **`SM90_CuTe_Hopper, Tma_Store_Swizzle_Atoms`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store_swizzle_atom_mn`, `test_tma_store_swizzle_atom_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L154)

<a id="test-5fd0b9d959ca93"></a> **`SM90_CuTe_Hopper, Tma_Store_Swizzle_Tiles`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`；以 `test_tma_store_swizzle_tile_mn`, `test_tma_store_swizzle_tile_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L215)

<a id="test-ec76379ed03606"></a> **`SM90_CuTe_Hopper, Tma_Store_Tensor`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L237)

<a id="test-8577d44fa2c0f5"></a> **`SM90_CuTe_Hopper, Tma_Store_Tensor_Multimode`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L271)

[返回HOPPER primitives 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-7ecfcf8d4)
