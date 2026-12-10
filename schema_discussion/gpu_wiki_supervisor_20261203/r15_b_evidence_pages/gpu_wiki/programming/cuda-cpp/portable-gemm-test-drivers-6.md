# PORTABLE gemm · 测试驱动与形状（6）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-56bd18dcc0d2d1"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_Transform`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L397)

<a id="test-8932b1d80ff8f9"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_Transform`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L397)

<a id="test-288bd01183c05a"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecision`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L415)

<a id="test-e11228ae58e0ce"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecision`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L415)

<a id="test-0d5438a6437a2c"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecision`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L415)

<a id="test-b62f9b5de11055"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecision`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L415)

<a id="test-7a0f03a8a2eb4b"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecisionReg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L437)

<a id="test-799b8cb7a3962e"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecisionReg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L437)

<a id="test-503b4c16e8bf98"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecisionReg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L437)

<a id="test-2d6a94a9aae0ed"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_TransformPrecisionReg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L437)

<a id="test-8436d1a9cf3ca5"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L294)

<a id="test-4044580fa3fe0b"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L294)

<a id="test-0299d82457b5ab"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L294)

<a id="test-e6c130c0b74582"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L294)

<a id="test-a056c959bccf4a"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA_Dynamic`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L264)

<a id="test-93dbbc78d8f36b"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA_Dynamic`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L264)

<a id="test-d83b2dfcb4d4e8"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA_Dynamic`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L264)

<a id="test-50f8c448164825"></a> **`SM80_CuTe_Ampere, CooperativeGemm9_C64C64C64_MMA_Dynamic`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L264)

<a id="test-0f972a00d0b6f0"></a> **`SM80_CuTe_Ampere, CooperativeGemmComposedStride`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L357)

<a id="test-c434350f4cbf4a"></a> **`SM80_CuTe_Ampere, CooperativeGemmComposedStride`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L357)

<a id="test-e0936c759166c5"></a> **`SM80_CuTe_Ampere, CooperativeGemmComposedStride`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L357)

<a id="test-843a0993099697"></a> **`SM80_CuTe_Ampere, CooperativeGemmComposedStride`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`16`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L357)

<a id="test-464fbc09cbe192"></a> **`SM80_CuTe_Ampere, CooperativeGemmLDSMx2`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L503)

<a id="test-4e4ba64e093e82"></a> **`SM80_CuTe_Ampere, CooperativeGemmLDSMx2`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L503)

<a id="test-21f1dcd2d566d1"></a> **`SM80_CuTe_Ampere, CooperativeGemmLDSMx2`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L503)

<a id="test-959cb88fd70023"></a> **`SM80_CuTe_Ampere, CpSync`**。测试体实际使用的元素/中间表示为 `double`；固定的参数 `count`=`32`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cp_sync.cu#L77)

<a id="test-051cd53f5a963d"></a> **`SM80_CuTe_Ampere, Ldsm`**。测试体实际使用的元素/中间表示为 `uint16_t`, `uint32_t`, `uint64_t`；固定的参数 `count`=`1024`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L124)

<a id="test-56b36d6df06de8"></a> **`SM80_CuTe_tiled_cp_async, no_swizzle_k_single_tile`**。测试体实际使用的元素/中间表示为 `double`；以 `test_cp_async_no_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/tiled_cp_async.cu#L74)

<a id="test-c6aca8d05b4f5b"></a> **`SM80_CuTe_tiled_cp_async, no_swizzle_mn_single_tile`**。测试体实际使用的元素/中间表示为 `double`；以 `test_cp_async_no_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/tiled_cp_async.cu#L51)

<a id="test-4200b3f0ec4936"></a> **`SM80_CuTe_tiled_cp_async, swizzle_k_single_tile`**。测试体实际使用的元素/中间表示为 `double`, `tfloat32_t`；以 `test_cp_async_with_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/tiled_cp_async.cu#L112)

<a id="test-144f9404db684f"></a> **`SM80_CuTe_tiled_cp_async, swizzle_mn_single_tile`**。测试体实际使用的元素/中间表示为 `double`；以 `test_cp_async_with_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/tiled_cp_async.cu#L87)

<a id="test-1a1dc38b46f5f7"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e4m3f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L614)

<a id="test-a8ff9500a06b53"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e4m3f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L614)

<a id="test-2c3a7d62f5ab6c"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e4m3f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L614)

<a id="test-af4e605f8ec9b8"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e4m3f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L540)

<a id="test-352f02d77c3867"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e4m3f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L542)

<a id="test-fc145979518030"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e4m3f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L542)

<a id="test-c6c1b2c2a09b72"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e5m2f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L632)

<a id="test-a51d43c7d7914f"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e5m2f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L632)

<a id="test-ee6932e1a2f742"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e5m2f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L632)

<a id="test-f5e678821d8bcc"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e5m2f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L558)

<a id="test-86f0572aac779f"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e5m2f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L560)

<a id="test-272db89bd21489"></a> **`SM89_CuTe_Ada, CooperativeGemm_e4m3e5m2f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L560)

<a id="test-6878ffc9311727"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e4m3f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L650)

<a id="test-0875b8e42017cd"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e4m3f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L650)

<a id="test-3a1120bbcb859b"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e4m3f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L650)

<a id="test-a344679f2aaa59"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e4m3f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L576)

<a id="test-97955c61de8bee"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e4m3f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L578)

<a id="test-0e8c638cf0bc9b"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e4m3f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L578)

<a id="test-22cb8d14e0abac"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e5m2f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L668)

<a id="test-3602aadbb81433"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e5m2f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L668)

<a id="test-2ecbb64ea12422"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e5m2f16_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L668)

<a id="test-2a7d821990c453"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e5m2f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L594)

<a id="test-92e6f247be1231"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e5m2f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L596)

<a id="test-4a0165791f89db"></a> **`SM89_CuTe_Ada, CooperativeGemm_e5m2e5m2f32_MMA`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L596)

<a id="test-85ec354749fd1c"></a> **`SM90_ClusterLaunch, Kernel_0`**。固定的参数 `smem_size_in_bytes`=`0`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L216)

<a id="test-3cecc465d66ddb"></a> **`SM90_ClusterLaunch, Kernel_1`**。固定的参数 `smem_size_in_bytes`=`0`, `expected_p0`=`42`, `p0`=`expected_p0`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L246)

<a id="test-692eefdbfc384b"></a> **`SM90_ClusterLaunch, Kernel_2`**。固定的参数 `smem_size_in_bytes`=`0`, `expected_p0`=`42`, `expected_p2`=`43`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L280)

<a id="test-6a9495f866cf7b"></a> **`SM90_ClusterLaunch, Kernel_3`**。固定的参数 `smem_size_in_bytes`=`0`, `expected_p0`=`42`, `expected_p1_x`=`1`, `expected_p1_y`=`2`, `expected_p1_z`=`3`, `expected_p1_w`=`4`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L320)

<a id="test-3d38684db76ca7"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_2`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L191)

<a id="test-74489bae95dc6c"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_3`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L200)

<a id="test-3ce6f4cf62e678"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_4`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L209)

<a id="test-69f04ad9fde29f"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_5`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L218)

<a id="test-1476a64319e459"></a> **`TensorReduce, norm_diff_nhwc_f16`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `double`, `float`；固定的参数 `kN`=`59`, `kH`=`24`, `kW`=`57`, `kC`=`78`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L197)

<a id="test-94aac4b58e7b76"></a> **`TensorReduce, norm_diff_nhwc_f32`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `float`, `double`；固定的参数 `kN`=`59`, `kH`=`24`, `kW`=`57`, `kC`=`78`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L149)

<a id="test-f00cacb84f8287"></a> **`TensorReduce, norm_nhwc_f16`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `double`, `float`；固定的参数 `kN`=`69`, `kH`=`68`, `kW`=`67`, `kC`=`66`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L109)

<a id="test-346b19fb7335db"></a> **`TensorReduce, norm_nhwc_f32`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `float`, `double`；固定的参数 `kN`=`19`, `kH`=`18`, `kW`=`17`, `kC`=`16`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L68)

<a id="test-a1cf8f27e8f699"></a> **`TensorReduce, norm_rowmajor_f32`**。参与的存储布局包括 `RowMajor`；测试体实际使用的元素/中间表示为 `float`, `double`；固定的参数 `kM`=`129`, `kN`=`91`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L44)

<a id="test-a9717ad692a2d6"></a> **`TensorRef, basic_rank2`**。固定的参数 `M`=`8`, `N`=`16`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L38)

<a id="test-1b06e60dbf84c9"></a> **`TensorRef, rank2_column_major`**。参与的存储布局包括 `ColumnMajor`；固定的参数 `M`=`8`, `N`=`8`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L63)

<a id="test-d2394c3b34d3dd"></a> **`TensorRef, rank2_column_major_interleaved`**。参与的存储布局包括 `ColumnMajorInterleaved`；固定的参数 `M`=`16`, `N`=`16`, `kInterleave`=`4`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L158)

<a id="test-08928db36ecde8"></a> **`TensorRef, rank2_contiguous_dynamic`**。固定的参数 `M`=`8`, `N`=`16`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L110)

<a id="test-5cf3a946c2ca7b"></a> **`TensorRef, rank2_row_major`**。参与的存储布局包括 `RowMajor`；固定的参数 `M`=`8`, `N`=`16`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L87)

<a id="test-e07ebd0ac925f5"></a> **`TensorRef, rank2_row_major_interleaved`**。参与的存储布局包括 `RowMajorInterleaved`；固定的参数 `M`=`16`, `N`=`16`, `kInterleave`=`4`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L191)

<a id="test-33efb011797759"></a> **`TensorView, contiguous`**。测试体实际使用的元素/中间表示为 `int32_t`；固定的参数 `M`=`8`, `N`=`16`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L114)

<a id="test-5edf67bffb718b"></a> **`TensorView, int4`**。参与的存储布局包括 `RowMajor`；固定的参数 `M`=`4`, `N`=`8`；检查方式为 `EXPECT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L237)

<a id="test-b0bc72ddc8c896"></a> **`TensorView, rank2_column_major_interleaved`**。参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`；固定的参数 `M`=`16`, `N`=`16`, `kInterleave`=`4`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L190)

<a id="test-7b71198b65c78c"></a> **`TensorView, rank2_contiguous_dynamic`**。固定的参数 `M`=`8`, `N`=`16`；检查方式为 `ASSERT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L41)

<a id="test-86309890629bd4"></a> **`TensorView, uint4`**。参与的存储布局包括 `RowMajor`；固定的参数 `M`=`4`, `N`=`8`；检查方式为 `EXPECT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L263)

<a id="test-9753cbb3f8e7a5"></a> **`Transform_kernel_ConvFilterFormatTransformer, ckrs_to_crsk`**。测试体实际使用的元素/中间表示为 `int8_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L198)

<a id="test-5e72fcb24f1053"></a> **`Transform_kernel_ConvFilterFormatTransformer, ckrs_to_krsc`**。测试体实际使用的元素/中间表示为 `int8_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L230)

<a id="test-27a6bf7ee66108"></a> **`bfloat16_t, device_conversion`**。参与的存储布局包括 `RowMajor`；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float`；固定的参数 `N`=`256`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L72)

<a id="test-c8a9a90d3eca58"></a> **`bfloat16_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `bfloat16_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L159)

<a id="test-0a862bec529571"></a> **`bfloat16_t, host_conversion`**。测试体实际使用的元素/中间表示为 `bfloat16_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L140)

<a id="test-5c83a944266efd"></a> **`bfloat16_t, host_round`**。测试体实际使用的元素/中间表示为 `bfloat16_t`, `uint32_t`, `uint16_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L172)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
