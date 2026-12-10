# SM80 gemm · 测试驱动与形状（4）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-c761d4caca232c"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x128x128_32x64x128`**。模板实例中的 M/N/K 形状为 64×128×128, 32×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L152)

<a id="test-ba34f1c7c9beec"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x128x64_32x64x64`**。模板实例中的 M/N/K 形状为 64×128×64, 32×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L332)

<a id="test-e3e57bf0d26397"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x128x64_32x64x64`**。模板实例中的 M/N/K 形状为 64×128×64, 32×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L332)

<a id="test-c242dd7d75aea8"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x256x128_64x64x128`**。模板实例中的 M/N/K 形状为 64×256×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L132)

<a id="test-d592eb89617c34"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x256x128_64x64x128`**。模板实例中的 M/N/K 形状为 64×256×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L132)

<a id="test-725532752668a6"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x256x64_64x64x64`**。模板实例中的 M/N/K 形状为 64×256×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L312)

<a id="test-3d4815f7c975f2"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x256x64_64x64x64`**。模板实例中的 M/N/K 形状为 64×256×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L312)

<a id="test-415af8b4abb4ba"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x64x128_32x32x128`**。模板实例中的 M/N/K 形状为 64×64×128, 32×32×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L192)

<a id="test-92ea812ba31697"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x64x128_32x32x128`**。模板实例中的 M/N/K 形状为 64×64×128, 32×32×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L192)

<a id="test-c9eba66d98fc3c"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x64x64_32x32x64`**。模板实例中的 M/N/K 形状为 64×64×64, 32×32×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L372)

<a id="test-dbc965feff1f0c"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32, 64x64x64_32x32x64`**。模板实例中的 M/N/K 形状为 64×64×64, 32×32×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L372)

<a id="test-580b1e4e8e6ec9"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32_align8, 256x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L252)

<a id="test-d0732967407864"></a> **`SM80_Device_Gemm_s8t_s8n_s8n_tensor_op_s32_align8, 256x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_tensor_op_s32_sm80.cu#L252)

<a id="test-66cfc24f454272"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x128x128_64x64x128`**。模板实例中的 M/N/K 形状为 128×128×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L92)

<a id="test-2002ffa8a8131c"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x128x128_64x64x128`**。模板实例中的 M/N/K 形状为 128×128×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L92)

<a id="test-74b1ccb80162df"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 128×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L272)

<a id="test-b57f5c5538bf8f"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 128×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L272)

<a id="test-a0860d206dd6b2"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x256x128_64x64x128`**。模板实例中的 M/N/K 形状为 128×256×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L52)

<a id="test-c04eb44d890bbc"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x256x128_64x64x128`**。模板实例中的 M/N/K 形状为 128×256×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L52)

<a id="test-47e375361f577e"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x256x64_64x64x64`**。模板实例中的 M/N/K 形状为 128×256×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L212)

<a id="test-7b918845767ffc"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x256x64_64x64x64`**。模板实例中的 M/N/K 形状为 128×256×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L212)

<a id="test-5893cbf455b34c"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x64x128_64x32x128`**。模板实例中的 M/N/K 形状为 128×64×128, 64×32×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L172)

<a id="test-4b1589316e0c8e"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x64x128_64x32x128`**。模板实例中的 M/N/K 形状为 128×64×128, 64×32×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L172)

<a id="test-295e7410d7906f"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x64x64_64x32x64`**。模板实例中的 M/N/K 形状为 128×64×64, 64×32×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L352)

<a id="test-c794c7fa520c05"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x64x64_64x32x64`**。模板实例中的 M/N/K 形状为 128×64×64, 64×32×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L352)

<a id="test-74780eb0762ccf"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x128x128_64x64x128`**。模板实例中的 M/N/K 形状为 256×128×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L72)

<a id="test-c841e6c503f7c1"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x128x128_64x64x128`**。模板实例中的 M/N/K 形状为 256×128×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L72)

<a id="test-9b0aae750def7b"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L232)

<a id="test-8103562bef17fd"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L232)

<a id="test-dba69c4e0a0851"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x64x128_64x64x128`**。模板实例中的 M/N/K 形状为 256×64×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L112)

<a id="test-8201caef60d31c"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x64x128_64x64x128`**。模板实例中的 M/N/K 形状为 256×64×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L112)

<a id="test-341bf644554e01"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x64x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×64×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L292)

<a id="test-082293e7519ddb"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x64x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×64×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L292)

<a id="test-8a091809db2f2b"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x128x128_32x64x128`**。模板实例中的 M/N/K 形状为 64×128×128, 32×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L152)

<a id="test-c9789e1a26c88a"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x128x128_32x64x128`**。模板实例中的 M/N/K 形状为 64×128×128, 32×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L152)

<a id="test-1a384ee61cb4b9"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x128x64_32x64x64`**。模板实例中的 M/N/K 形状为 64×128×64, 32×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L332)

<a id="test-e60f5c03c39d65"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x128x64_32x64x64`**。模板实例中的 M/N/K 形状为 64×128×64, 32×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L332)

<a id="test-66d03aecb8b691"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x256x128_64x64x128`**。模板实例中的 M/N/K 形状为 64×256×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L132)

<a id="test-3acf20e509aa8d"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x256x128_64x64x128`**。模板实例中的 M/N/K 形状为 64×256×128, 64×64×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L132)

<a id="test-283d8c175684e2"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x256x64_64x64x64`**。模板实例中的 M/N/K 形状为 64×256×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L312)

<a id="test-e804788317c4ae"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x256x64_64x64x64`**。模板实例中的 M/N/K 形状为 64×256×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L312)

<a id="test-d88ce6161328a8"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x64x128_32x32x128`**。模板实例中的 M/N/K 形状为 64×64×128, 32×32×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L192)

<a id="test-14a422eb31fed6"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x64x128_32x32x128`**。模板实例中的 M/N/K 形状为 64×64×128, 32×32×128, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L192)

<a id="test-f80bcbc94175d4"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x64x64_32x32x64`**。模板实例中的 M/N/K 形状为 64×64×64, 32×32×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L372)

<a id="test-5e3ed300074f95"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x64x64_32x32x64`**。模板实例中的 M/N/K 形状为 64×64×64, 32×32×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L372)

<a id="test-b4eeaf9e97d008"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32_align8, 256x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L252)

<a id="test-97a69ba6b1de95"></a> **`SM80_Device_Gemm_s8t_s8n_s8t_tensor_op_s32_align8, 256x128x64_64x64x64`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 16×8×32（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm80.cu#L252)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
