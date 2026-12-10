# HOPPER gemm · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-d56c1425fc11fa"></a> **`SM90_CuTe_Hopper, CooperativeGemmSTSM`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/cooperative_gemm.cu#L121)

<a id="test-5fd154ce021e54"></a> **`SM90_CuTe_Hopper, CooperativeGemmSTSM`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/cooperative_gemm.cu#L121)

<a id="test-b0069f2c202aa9"></a> **`SM90_CuTe_Hopper, CooperativeGemmTilingF16`**。测试体实际使用的元素/中间表示为 `uint32_t`, `half_t`；固定的参数 `max_vec_bits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/cooperative_gemm.cu#L81)

<a id="test-817bc115a26874"></a> **`SM90_CuTe_Hopper, CooperativeGemmTilingF16`**。测试体实际使用的元素/中间表示为 `uint32_t`, `half_t`；固定的参数 `max_vec_bits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/cooperative_gemm.cu#L81)

<a id="test-cd07034a55f000"></a> **`SM90_CuTe_Hopper, CooperativeGemmTilingF16`**。测试体实际使用的元素/中间表示为 `uint32_t`, `half_t`；固定的参数 `max_vec_bits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/cooperative_gemm.cu#L81)

<a id="test-7f031ce08a510d"></a> **`SM90_CuTe_Hopper, CooperativeGemmTilingF8`**。测试体实际使用的元素/中间表示为 `uint32_t`, `uint8_t`；固定的参数 `MaxVecBits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/cooperative_gemm.cu#L45)

<a id="test-1563ed5b2b0d63"></a> **`SM90_CuTe_Hopper, CooperativeGemmTilingF8`**。测试体实际使用的元素/中间表示为 `uint32_t`, `uint8_t`；固定的参数 `MaxVecBits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/cooperative_gemm.cu#L45)

<a id="test-bbf067bff35c5b"></a> **`SM90_CuTe_Hopper, CooperativeGemmTilingF8`**。测试体实际使用的元素/中间表示为 `uint32_t`, `uint8_t`；固定的参数 `MaxVecBits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/cooperative_gemm.cu#L45)

<a id="test-92a60ab828278a"></a> **`SM90_CuTe_Hopper, Stsm`**。测试体实际使用的元素/中间表示为 `uint16_t`, `uint32_t`, `uint64_t`；固定的参数 `count`=`1024`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L117)

<a id="test-572a39ec8707a5"></a> **`SM90_CuTe_Hopper, Tma_Load_1D`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L58)

<a id="test-1829d50fcad9f1"></a> **`SM90_CuTe_Hopper, Tma_Load_1D`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store.cu#L60)

<a id="test-0bd1b5aced9e51"></a> **`SM90_CuTe_Hopper, Tma_Load_32x32_Col`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L108)

<a id="test-f37b6ec9c73573"></a> **`SM90_CuTe_Hopper, Tma_Load_32x32_Col_MCast`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_mcast_load.cu#L59)

<a id="test-fa78c17ae2540b"></a> **`SM90_CuTe_Hopper, Tma_Load_32x32_Row`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L136)

<a id="test-54f63ab8c433eb"></a> **`SM90_CuTe_Hopper, Tma_Load_Coalesce`**。测试体实际使用的元素/中间表示为 `int8_t`, `uint16_t`；以 `test_tma_load` 驱动比较；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L343)

<a id="test-098190c88dcdd8"></a> **`SM90_CuTe_Hopper, Tma_Load_InternalType`**。测试体实际使用的元素/中间表示为 `int8_t`, `uint8_t`, `half_t`, `float`, `double`, `uint64_t`, `uint32_t`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L398)

<a id="test-0e667c01633938"></a> **`SM90_CuTe_Hopper, Tma_Load_Swizzle_Atoms`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_load_swizzle_atom_mn`, `test_tma_load_swizzle_atom_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L196)

<a id="test-8bac729a233a32"></a> **`SM90_CuTe_Hopper, Tma_Load_Swizzle_Tiles`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`；以 `test_tma_load_swizzle_tile_mn`, `test_tma_load_swizzle_tile_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L257)

<a id="test-da2a2bda7e6d65"></a> **`SM90_CuTe_Hopper, Tma_Load_Tensor`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L279)

<a id="test-c3f42e27debf65"></a> **`SM90_CuTe_Hopper, Tma_Load_Tensor_Multimode`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_load` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L313)

<a id="test-df6222879c9ce9"></a> **`SM90_CuTe_Hopper, Tma_Store_32x32_Col`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store.cu#L80)

<a id="test-b3fce8593f744c"></a> **`SM90_CuTe_Hopper, Tma_Store_32x32_Row`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store.cu#L108)

<a id="test-a23726d31df03e"></a> **`SM90_CuTe_Hopper, Tma_Store_Swizzle_Atoms`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`, `float`, `double`；以 `test_tma_store_swizzle_atom_mn`, `test_tma_store_swizzle_atom_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store.cu#L154)

<a id="test-b9b78118fe0e0b"></a> **`SM90_CuTe_Hopper, Tma_Store_Swizzle_Tiles`**。测试体实际使用的元素/中间表示为 `int8_t`, `half_t`；以 `test_tma_store_swizzle_tile_mn`, `test_tma_store_swizzle_tile_k` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store.cu#L215)

<a id="test-a6f1bdc93fda87"></a> **`SM90_CuTe_Hopper, Tma_Store_Tensor`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store.cu#L237)

<a id="test-077cb57d43f8cc"></a> **`SM90_CuTe_Hopper, Tma_Store_Tensor_Multimode`**。测试体实际使用的元素/中间表示为 `half_t`；以 `test_tma_store` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store.cu#L271)

[返回HOPPER gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-7ecfcf8d4)
