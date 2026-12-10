# Python 调用 · 可实例化的 dtype 与 tile（2）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-e2a0cc43f92b93"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]], [[LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 128], [LayoutType.RowMajor, 0]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7745)

<a id="python-f84b3364467354"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]], [[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8189)

<a id="python-9c9f7f83b3480c"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]], [[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9327)

<a id="python-0643b1ea3f5c3a"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]], [[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9279)

<a id="python-f24457a28770c5"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]], [[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9304)

<a id="python-dd5c70fb0ac72e"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]], [[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9279)

<a id="python-1207800ebee534"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]], [[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9304)

<a id="python-a7c958d48195bd"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 16]], [[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.ColumnMajor, 16]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10248)

<a id="python-576a2b88462370"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 16]], [[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.ColumnMajor, 16]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11886)

<a id="python-93c57f93d8dbd0"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 16]], [[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.ColumnMajor, 16]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11592)

<a id="python-c743e12c763bfa"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 16]], [[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.ColumnMajor, 16]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11853)

<a id="python-5bcabe82d6d27b"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 16]], [[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.ColumnMajor, 16]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11592)

<a id="python-e6061950e2b139"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 16]], [[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.ColumnMajor, 16]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11863)

<a id="python-06ac5d8d337615"></a> `GenerateSM50_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1304)

<a id="python-47ddde4ad7da60"></a> `GenerateSM50_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1304)

<a id="python-19324564a183fb"></a> `GenerateSM50_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1304)

<a id="python-d0f863d00bc66e"></a> `GenerateSM50_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1304)

<a id="python-530927038c6124"></a> `GenerateSM50_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1311)

<a id="python-8d7b62c6a5266d"></a> `GenerateSM50_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1304)

<a id="python-757b22d8f0ca22"></a> `GenerateSM50_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1304)

<a id="python-842f31ace9586a"></a> `GenerateSM60_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1359)

<a id="python-5e0e4f013b6230"></a> `GenerateSM60_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1359)

<a id="python-d9d376cc5268e1"></a> `GenerateSM60_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1359)

<a id="python-c9345f0b188d7e"></a> `GenerateSM60_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1359)

<a id="python-b91f7da5226573"></a> `GenerateSM60_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1366)

<a id="python-246267ad2bf5cb"></a> `GenerateSM60_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1359)

<a id="python-fb8697c1ec09ea"></a> `GenerateSM60_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1359)

<a id="python-b205aafea96470"></a> `GenerateSM60_Simt_DepthwiseConv2d`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1396)

<a id="python-90c72a6fd52a7e"></a> `GenerateSM60_Simt_DepthwiseConv2d`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1396)

<a id="python-c05e0dbda85fb2"></a> `GenerateSM60_Simt_DepthwiseConv2d`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1396)

<a id="python-05fb966c96b950"></a> `GenerateSM60_Simt_DepthwiseConv2d`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1396)

<a id="python-4b480ed8f99bad"></a> `GenerateSM60_Simt_DepthwiseConv2d`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1403)

<a id="python-e6f79b596293a9"></a> `GenerateSM60_Simt_DepthwiseConv2d`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1396)

<a id="python-5569ba96652b5e"></a> `GenerateSM60_Simt_DepthwiseConv2d`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f16` / `DataType.f16`，累加 `DataType.f16`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1396)

<a id="python-8c5f8d6353042f"></a> `GenerateSM61_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 4]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1484)

<a id="python-c4b35ce2ba8f58"></a> `GenerateSM61_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 4]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1484)

<a id="python-7b299f5e642f2e"></a> `GenerateSM61_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 4]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1484)

<a id="python-8a3350756548c3"></a> `GenerateSM61_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 4]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1484)

<a id="python-fdcc87f577c5ca"></a> `GenerateSM61_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 4]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1491)

<a id="python-1bb0f09e31b670"></a> `GenerateSM61_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 4]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1484)

<a id="python-64d7ba89f3a3c6"></a> `GenerateSM61_Simt`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 4]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1484)

<a id="python-b6b9a0936279c1"></a> `GenerateSM75_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2341)

<a id="python-5779538187a4b2"></a> `GenerateSM75_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2341)

<a id="python-ef68ee4a2a0145"></a> `GenerateSM75_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2341)

<a id="python-57b84466c6d06e"></a> `GenerateSM75_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2341)

<a id="python-12ab830ad2d649"></a> `GenerateSM75_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2348)

<a id="python-dde74818f489a2"></a> `GenerateSM75_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2341)

<a id="python-85a03bdccb0b71"></a> `GenerateSM75_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2341)

<a id="python-f5e4cbf122dc5e"></a> `GenerateSM75_TensorOp_88128`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[8, 8, 128]`；A/B `DataType.b1` / `DataType.b1`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.xor_popc`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2246)

<a id="python-df7a29b60e19e6"></a> `GenerateSM75_TensorOp_88128`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[8, 8, 128]`；A/B `DataType.b1` / `DataType.b1`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.xor_popc`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2246)

<a id="python-64abec2225226a"></a> `GenerateSM75_TensorOp_88128`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[8, 8, 128]`；A/B `DataType.b1` / `DataType.b1`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.xor_popc`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2246)

<a id="python-ba20a31e3688c4"></a> `GenerateSM75_TensorOp_88128`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[8, 8, 128]`；A/B `DataType.b1` / `DataType.b1`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.xor_popc`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2246)

<a id="python-41fe3635d7fc44"></a> `GenerateSM75_TensorOp_88128`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[8, 8, 128]`；A/B `DataType.b1` / `DataType.b1`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.xor_popc`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2253)

<a id="python-c58a544c569ff4"></a> `GenerateSM75_TensorOp_88128`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[8, 8, 128]`；A/B `DataType.b1` / `DataType.b1`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.xor_popc`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2246)

<a id="python-9c56bf22696722"></a> `GenerateSM75_TensorOp_88128`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[8, 8, 128]`；A/B `DataType.b1` / `DataType.b1`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.xor_popc`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2246)

<a id="python-7f96ce2b7407d7"></a> `GenerateSM75_WmmaTensorOp_161616`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 16, 16]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.WmmaTensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2294)

<a id="python-09eee4eb3b156b"></a> `GenerateSM75_WmmaTensorOp_161616`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 16, 16]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.WmmaTensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2294)

<a id="python-c1b41844ff7008"></a> `GenerateSM75_WmmaTensorOp_161616`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 16, 16]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.WmmaTensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2294)

<a id="python-c2bbd2941c5fe9"></a> `GenerateSM75_WmmaTensorOp_161616`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 16, 16]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.WmmaTensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2294)

<a id="python-5606242257f617"></a> `GenerateSM75_WmmaTensorOp_161616`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 16, 16]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.WmmaTensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2301)

<a id="python-30a0aae77540a8"></a> `GenerateSM75_WmmaTensorOp_161616`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 16, 16]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.WmmaTensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2294)

<a id="python-5fcdb4e8b0c677"></a> `GenerateSM75_WmmaTensorOp_161616`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 16, 16]`；A/B `DataType.s8` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.WmmaTensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2294)

<a id="python-091592743f18b5"></a> `GenerateSM80_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4853)

<a id="python-eaa4db8b5ad1ed"></a> `GenerateSM80_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4853)

<a id="python-70fcd67a33c5d1"></a> `GenerateSM80_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4853)

<a id="python-73ab52db53a3a3"></a> `GenerateSM80_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4853)

<a id="python-f5973884d0d164"></a> `GenerateSM80_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4860)

<a id="python-0e04ca799cbe8f"></a> `GenerateSM80_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4853)

<a id="python-88a4b0e3e2c62b"></a> `GenerateSM80_Simt_complex`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add_complex`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4853)

<a id="python-b1b04762e232f4"></a> `GenerateSM80_Simt_f32`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4763)

<a id="python-3dc470e0ae83b3"></a> `GenerateSM80_Simt_f32`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4763)

<a id="python-294a219211cb05"></a> `GenerateSM80_Simt_f32`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4763)

<a id="python-9613e70ce0a874"></a> `GenerateSM80_Simt_f32`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4763)

<a id="python-84fb2f346f656f"></a> `GenerateSM80_Simt_f32`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4770)

<a id="python-d870ba9346d665"></a> `GenerateSM80_Simt_f32`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4763)

<a id="python-7ab01b684564f8"></a> `GenerateSM80_Simt_f32`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4763)

<a id="python-7c00e47dcf8419"></a> `GenerateSM80_Simt_f64`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f64` / `DataType.f64`，累加 `DataType.f64`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4815)

<a id="python-95c40e549328a2"></a> `GenerateSM80_Simt_f64`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f64` / `DataType.f64`，累加 `DataType.f64`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4815)

<a id="python-11bb02297bfc8c"></a> `GenerateSM80_Simt_f64`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f64` / `DataType.f64`，累加 `DataType.f64`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4815)

<a id="python-8db2b7e7ca5d28"></a> `GenerateSM80_Simt_f64`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f64` / `DataType.f64`，累加 `DataType.f64`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4815)

[返回Python 调用 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
