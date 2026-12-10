# PORTABLE copy · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-ef25ee934aca42"></a> **`SM80_CuTe_Ampere, CooperativeCopy48x48Swizzle`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`48`, `n`=`48`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L621)

<a id="test-c323292df4184b"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault1D`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L262)

<a id="test-c949e30a9eed40"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault1DFallback`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L275)

<a id="test-efbc0a184f964c"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2D`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L289)

<a id="test-622ba3dc385ee3"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DCustomStride`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L354)

<a id="test-55faf82ac116ac"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DDynamicStrides`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L306)

<a id="test-4651747289ba62"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DFallback`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L339)

<a id="test-728f877774873f"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2DMixedStrides`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L323)

<a id="test-d02ba15045e7b5"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault2Dto3D`**。测试体实际使用的元素/中间表示为 `double`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L385)

<a id="test-e76bfcb5ce8f20"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefault3D`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L369)

<a id="test-fd01754dc921d1"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultCoalesceToCompose`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`96`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L505)

<a id="test-38b7468e4a11d5"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultCustom1`**。测试体实际使用的元素/中间表示为 `double`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L401)

<a id="test-00d567bf63033d"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultCustom2`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L420)

<a id="test-ab4a70cc9deefa"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultRowMajorSmall`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`24`, `n`=`8`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L572)

<a id="test-a6008ae822d566"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSlowPath`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`67`, `n`=`67`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L589)

<a id="test-dcce04c865f980"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle1`**。测试体实际使用的元素/中间表示为 `float`, `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L439)

<a id="test-68ea15f2dd687f"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle2`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L452)

<a id="test-c3ee94428fbf62"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle3`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L469)

<a id="test-0a941266b90512"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle4`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L486)

<a id="test-3b9db716259b60"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle5`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`64`, `n`=`128`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L520)

<a id="test-e408307850508b"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzleNaiveVectorizable`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`192`, `n`=`64`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L547)

<a id="test-723d17baa5df17"></a> **`SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzleSlowPathVectorize`**。测试体实际使用的元素/中间表示为 `uint32_t`；固定的参数 `m`=`68`, `n`=`68`；以 `test_cooperative_copy_default` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L606)

[返回PORTABLE copy 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
