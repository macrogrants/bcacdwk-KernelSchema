# PORTABLE gemm · 测试驱动与形状（5）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-455ec8d949e81a"></a> **`SM70_CuTe_Volta, CooperativeGemm5_Half_MMA_Predicated`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L199)

<a id="test-5cc44bade8297e"></a> **`SM70_CuTe_Volta, CooperativeGemm6_Half_MAA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L233)

<a id="test-a6c94d9cdca80c"></a> **`SM70_CuTe_Volta, CooperativeGemm6_Half_MAA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L233)

<a id="test-55b9a4e8e1715f"></a> **`SM70_CuTe_Volta, CooperativeGemm7_TransformCustomOp_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L340)

<a id="test-265bf7fb75044d"></a> **`SM70_CuTe_Volta, CooperativeGemm7_TransformCustomOp_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L340)

<a id="test-ce558377ebdaae"></a> **`SM70_CuTe_Volta, CooperativeGemm7_TransformNegate_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L279)

<a id="test-1a428f1b9576c8"></a> **`SM70_CuTe_Volta, CooperativeGemm7_TransformNegate_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L279)

<a id="test-a707e04eae5f0e"></a> **`SM70_CuTe_Volta, CooperativeGemm7_TransformNegate_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L301)

<a id="test-9c26b8aa4476f8"></a> **`SM70_CuTe_Volta, CooperativeGemm7_TransformNegate_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L301)

<a id="test-9ed57afbf3e3e1"></a> **`SM70_CuTe_Volta, SimpleVec`**。测试体实际使用的元素/中间表示为 `float`；以 `test_copy_vectorization` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/vectorization_auto.cu#L114)

<a id="test-96146686fdad33"></a> **`SM75_CuTe_Turing, CooperativeGemm1_MixedPrecisionFP16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/cooperative_gemm.cu#L40)

<a id="test-6de00f7ddc6a12"></a> **`SM75_CuTe_Turing, CooperativeGemm1_MixedPrecisionFP16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/turing/cooperative_gemm.cu#L40)

<a id="test-9816f52dd07136"></a> **`SM75_CuTe_Turing, Movm`**。测试体实际使用的元素/中间表示为 `uint16_t`, `uint32_t`；固定的参数 `count`=`1024`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/turing/movm.cu#L101)

<a id="test-8d55815415b2e2"></a> **`SM80_CuTe_Ampere, CooperativeCopy48x48Swizzle`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`48`, `n`=`48`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L621)

<a id="test-d3365220311264"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault1D`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L262)

<a id="test-58d7e212250010"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault1DFallback`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L275)

<a id="test-4f143a007cba85"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2D`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L289)

<a id="test-b3e3afb8f9da85"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DCustomStride`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L354)

<a id="test-41d7ff8764e6a0"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DDynamicStrides`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L306)

<a id="test-4595abd7915615"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DFallback`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L339)

<a id="test-79ddd0a0b6fec4"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DMixedStrides`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L323)

<a id="test-0b6608b6cb5088"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2Dto3D`**。测试体实际使用的元素/中间表示为 `double`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L385)

<a id="test-dc626bc11d58c9"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault3D`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L369)

<a id="test-ee79698e8167d6"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultCoalesceToCompose`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`96`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L505)

<a id="test-a15f21597afb92"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultCustom1`**。测试体实际使用的元素/中间表示为 `double`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L401)

<a id="test-85cd3a8c254afb"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultCustom2`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L420)

<a id="test-345cfcdcc95193"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultRowMajorSmall`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`24`, `n`=`8`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L572)

<a id="test-a187aa86c96dc7"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSlowPath`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`67`, `n`=`67`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L589)

<a id="test-5475367e513307"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle1`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L439)

<a id="test-a362fec74723f1"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle2`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L452)

<a id="test-bed0130bf90c27"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle3`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L469)

<a id="test-81e3f0bacb357e"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle4`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L486)

<a id="test-1fafe6da398a83"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle5`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`64`, `n`=`128`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L520)

<a id="test-bf797ac5944618"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzleNaiveVectorizable`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`192`, `n`=`64`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L547)

<a id="test-671117edf5387a"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzleSlowPathVectorize`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`68`, `n`=`68`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L606)

<a id="test-a9c608eab411f3"></a> **`SM80_CuTe_Ampere, CooperativeGemm10_F16F64F16_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`, `half_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L324)

<a id="test-da5860a22c7530"></a> **`SM80_CuTe_Ampere, CooperativeGemm10_F16F64F16_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`, `half_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L324)

<a id="test-8f02e382946141"></a> **`SM80_CuTe_Ampere, CooperativeGemm10_F16F64F16_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`, `half_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L324)

<a id="test-00764c3dec6ab0"></a> **`SM80_CuTe_Ampere, CooperativeGemm10_F16F64F16_FMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`, `half_t`；固定的参数 `MaxVecBits`=`128`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L324)

<a id="test-0f872aef925474"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L42)

<a id="test-3eec0e05d05915"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L42)

<a id="test-053c7db47b10c0"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L42)

<a id="test-2e7fbc144bdb87"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L42)

<a id="test-0e0d9751745f7d"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L459)

<a id="test-b8fd397f4c472a"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L459)

<a id="test-52a300ce3bb27a"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L459)

<a id="test-37010bf0b7137c"></a> **`SM80_CuTe_Ampere, CooperativeGemm1_Half_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L459)

<a id="test-0f9ea25ac34d9d"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L56)

<a id="test-5ff9bb76041666"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L56)

<a id="test-f48917f3e79a1c"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L56)

<a id="test-3cf8899f8fa679"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L56)

<a id="test-d46ae24ea7f758"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Predicated_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L489)

<a id="test-8590da661694eb"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Predicated_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L489)

<a id="test-08075bd31b18a7"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Predicated_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L489)

<a id="test-f9e2672e1b3f44"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Predicated_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L489)

<a id="test-3d18a3e21f4eca"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L475)

<a id="test-7a7fa7bce0db70"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L475)

<a id="test-b009f22877152a"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L475)

<a id="test-56cfbd6817ab73"></a> **`SM80_CuTe_Ampere, CooperativeGemm2_Double_MMA_Reg`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout_rmem_c` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L475)

<a id="test-8ab4a8cb333188"></a> **`SM80_CuTe_Ampere, CooperativeGemm3_Half_MMA_CustomSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L70)

<a id="test-e6e5141bbed804"></a> **`SM80_CuTe_Ampere, CooperativeGemm3_Half_MMA_CustomSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L70)

<a id="test-ff4a43482824f9"></a> **`SM80_CuTe_Ampere, CooperativeGemm3_Half_MMA_CustomSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L70)

<a id="test-dad21fd18bb28b"></a> **`SM80_CuTe_Ampere, CooperativeGemm3_Half_MMA_CustomSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L70)

<a id="test-f31464aa527e3e"></a> **`SM80_CuTe_Ampere, CooperativeGemm4_Half_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L98)

<a id="test-546001835dc990"></a> **`SM80_CuTe_Ampere, CooperativeGemm4_Half_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L98)

<a id="test-a079b046f902c9"></a> **`SM80_CuTe_Ampere, CooperativeGemm4_Half_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L98)

<a id="test-378b694bb4188f"></a> **`SM80_CuTe_Ampere, CooperativeGemm4_Half_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L98)

<a id="test-b67f75cf260e2e"></a> **`SM80_CuTe_Ampere, CooperativeGemm5_Double_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L161)

<a id="test-78b5ef1aa7f841"></a> **`SM80_CuTe_Ampere, CooperativeGemm5_Double_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L161)

<a id="test-68a4cfd0d5e595"></a> **`SM80_CuTe_Ampere, CooperativeGemm5_Double_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L161)

<a id="test-55875e21852082"></a> **`SM80_CuTe_Ampere, CooperativeGemm5_Double_MMA_SwizzledSmemLayouts`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L161)

<a id="test-e8b317c271f64a"></a> **`SM80_CuTe_Ampere, CooperativeGemm6_MixedPrecisionFP16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L213)

<a id="test-b2c2376b41f790"></a> **`SM80_CuTe_Ampere, CooperativeGemm6_MixedPrecisionFP16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L213)

<a id="test-4dc5cd19d9c60c"></a> **`SM80_CuTe_Ampere, CooperativeGemm6_MixedPrecisionFP16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L213)

<a id="test-18a4ad200ed3af"></a> **`SM80_CuTe_Ampere, CooperativeGemm6_MixedPrecisionFP16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L213)

<a id="test-8319504f98fb52"></a> **`SM80_CuTe_Ampere, CooperativeGemm7_MixedPrecisionBF16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L230)

<a id="test-f7c3cce5fd3e07"></a> **`SM80_CuTe_Ampere, CooperativeGemm7_MixedPrecisionBF16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L230)

<a id="test-8c6d5a9c9902df"></a> **`SM80_CuTe_Ampere, CooperativeGemm7_MixedPrecisionBF16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L230)

<a id="test-01908c8b720bc3"></a> **`SM80_CuTe_Ampere, CooperativeGemm7_MixedPrecisionBF16FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L230)

<a id="test-4b8727dabb06c7"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L247)

<a id="test-fbdf4a1f441ee5"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L247)

<a id="test-622ce77e7dcd1d"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L247)

<a id="test-455bb122694d3b"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L247)

<a id="test-d4af9a1cb21b77"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_Transform`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L397)

<a id="test-e177d2441f5a39"></a> **`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_Transform`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L397)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
