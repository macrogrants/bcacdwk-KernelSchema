# Python 调用 · 可实例化的 dtype 与 tile（3）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-5e7ef22fed2527"></a> `GenerateSM80_Simt_f64`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f64` / `DataType.f64`，累加 `DataType.f64`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4822)

<a id="python-1053672c69a807"></a> `GenerateSM80_Simt_f64`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f64` / `DataType.f64`，累加 `DataType.f64`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4815)

<a id="python-8028109a9f71b8"></a> `GenerateSM80_Simt_f64`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[1, 1, 1]`；A/B `DataType.f64` / `DataType.f64`，累加 `DataType.f64`，操作类 `OpcodeClass.Simt`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4815)

<a id="python-40c16114e8a5a4"></a> `GenerateSM80_SparseTensorOp_16816_fast_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 16]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3702)

<a id="python-5e2436db2abfec"></a> `GenerateSM80_SparseTensorOp_16816_fast_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 16]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3702)

<a id="python-6c458b4f71ca44"></a> `GenerateSM80_SparseTensorOp_16816_fast_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 16]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3702)

<a id="python-bb72daf91ac982"></a> `GenerateSM80_SparseTensorOp_16816_fast_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 16]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3702)

<a id="python-a27051897603ca"></a> `GenerateSM80_SparseTensorOp_16816_fast_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 16]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3709)

<a id="python-907c08ff954037"></a> `GenerateSM80_SparseTensorOp_16816_fast_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 16]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3702)

<a id="python-09db0e48d2a2c9"></a> `GenerateSM80_SparseTensorOp_16816_fast_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 16]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3702)

<a id="python-bfde85394c0249"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s4` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2944)

<a id="python-8f2b4d2affbbc0"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s4` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2944)

<a id="python-b1adfdf89d49cb"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s4` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2944)

<a id="python-075ac35e84c63b"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s4` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2944)

<a id="python-bac8d2d44ad00e"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s4` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2951)

<a id="python-232085d6028e97"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s4` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2944)

<a id="python-6418e66a31ceab"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s4` / `DataType.s8`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2944)

<a id="python-881279f93de4e0"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s8` / `DataType.s4`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3026)

<a id="python-cf76bcb9b954d2"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s8` / `DataType.s4`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3026)

<a id="python-c87abe6ab6735c"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s8` / `DataType.s4`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3026)

<a id="python-a86e1626e7650c"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s8` / `DataType.s4`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3026)

<a id="python-576ef88076b4ee"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s8` / `DataType.s4`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3033)

<a id="python-b87a5b97f9d690"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s8` / `DataType.s4`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3026)

<a id="python-b8982bda4c957e"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 32]`；A/B `DataType.s8` / `DataType.s4`，累加 `DataType.s32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_mixed_input_upcast`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3026)

<a id="python-01ade096ce8dde"></a> `GenerateSM80_TensorOp_1688`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3460)

<a id="python-a3b9493111f505"></a> `GenerateSM80_TensorOp_1688`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3460)

<a id="python-d1f33e229ddd08"></a> `GenerateSM80_TensorOp_1688`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3460)

<a id="python-cb5e2a97d0dd58"></a> `GenerateSM80_TensorOp_1688`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3460)

<a id="python-179e0f00cce09b"></a> `GenerateSM80_TensorOp_1688`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3467)

<a id="python-c5b67f0408f4c3"></a> `GenerateSM80_TensorOp_1688`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3460)

<a id="python-38b6e6d7c20af1"></a> `GenerateSM80_TensorOp_1688`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.tf32` / `DataType.tf32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3460)

<a id="python-f69ccab70d413c"></a> `GenerateSM80_TensorOp_1688_fast_fp32_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_fast_f32`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3603)

<a id="python-e064449f865feb"></a> `GenerateSM80_TensorOp_1688_fast_fp32_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_fast_f32`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3603)

<a id="python-c5f2eb98a6e109"></a> `GenerateSM80_TensorOp_1688_fast_fp32_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_fast_f32`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3603)

<a id="python-d40ba41233cace"></a> `GenerateSM80_TensorOp_1688_fast_fp32_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_fast_f32`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3603)

<a id="python-d6fc5d87473993"></a> `GenerateSM80_TensorOp_1688_fast_fp32_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_fast_f32`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3610)

<a id="python-54a0def6be913a"></a> `GenerateSM80_TensorOp_1688_fast_fp32_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_fast_f32`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3603)

<a id="python-67e7152528af08"></a> `GenerateSM80_TensorOp_1688_fast_fp32_math`。生成器将 `math_instructions` 的候选配置设为：指令形状 `[16, 8, 8]`；A/B `DataType.f32` / `DataType.f32`，累加 `DataType.f32`，操作类 `OpcodeClass.TensorOp`，数学操作 `MathOperation.multiply_add_fast_f32`。它是可生成的配置集合；不证明每项已编译或实跑。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3603)

<a id="python-88431ec0ef13fc"></a> `GenerateSM90_TensorOp_fp8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5915)

<a id="python-f44fd890c61324"></a> `GenerateSM90_TensorOp_fp8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5932)

<a id="python-82f622bf8ed059"></a> `GenerateSM90_TensorOp_fp8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5932)

<a id="python-b18caa0fc9fd0e"></a> `GenerateSM90_TensorOp_fp8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5932)

<a id="python-7076c1620b90a7"></a> `GenerateSM90_TensorOp_fp8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5841)

<a id="python-25731ca7b667f5"></a> `GenerateSM90_TensorOp_fp8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5932)

<a id="python-9759749c5f3fb8"></a> `GenerateSM90_TensorOp_fp8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5932)

<a id="python-fe71a3a6a61cad"></a> `GenerateSM90_TensorOp_int8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5660)

<a id="python-f869a8a3d8945e"></a> `GenerateSM90_TensorOp_int8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5660)

<a id="python-c47a877c29a171"></a> `GenerateSM90_TensorOp_int8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5660)

<a id="python-09d613d046455a"></a> `GenerateSM90_TensorOp_int8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5660)

<a id="python-8b5d27100ffc82"></a> `GenerateSM90_TensorOp_int8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5667)

<a id="python-339f4ae8cebefd"></a> `GenerateSM90_TensorOp_int8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5660)

<a id="python-8e9546977959e2"></a> `GenerateSM90_TensorOp_int8_WGMMA_alignx_gemm`。该版生成器/测试为 `layouts` 提供的候选输入是 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 1]], [[LayoutType.RowMajor, 4], [LayoutType.ColumnMajor, 4], [LayoutType.ColumnMajor, 1]]]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5660)

<a id="python-6b4dd669755b2f"></a> `_jit`。该版生成器/测试为 `extra_cuda_cflags` 提供的候选输入是 `['-std=c++17']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/emit/pytorch.py#L691)

<a id="python-ef2eab07a0767d"></a> `_jit`。该版生成器/测试为 `extra_cuda_cflags` 提供的候选输入是 `['-std=c++17']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/emit/pytorch.py#L691)

<a id="python-5703d4bf74d9cc"></a> `_jit`。该版生成器/测试为 `extra_cuda_cflags` 提供的候选输入是 `['-std=c++17']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/emit/pytorch.py#L691)

<a id="python-b2197926dae854"></a> `build_fi_trace_fn`。该版生成器/测试为 `_DTYPE_MAP` 提供的候选输入是 `{torch.float32: 'float32', torch.float16: 'float16', torch.bfloat16: 'bfloat16', torch.int32: 'int32', torch.int64: 'int64', torch.int8: 'int8', torch.uint8: 'uint8'}`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fi_trace.py#L116)

<a id="python-a6adfdbc1e4f0b"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type_base` 提供的候选输入是 列表（`'x32gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2'`；`'x64gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2'`；`'x32gemm.*ue8m0xf4_ue8m0xf6_f32_f16_e5m2'`；`'x64gemm.*ue8m0xf4_ue8m0xf4_f32_f16_ue8m0xe2m1'`；`'x32gemm.*ue8m0xf6_ue8m0xf6_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L353)

<a id="python-f38202d0eb66d3"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type_mergeable` 提供的候选输入是 列表（`'x32gemm.*ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'x64gemm.*ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'x32gemm.*ue8m0xe2m1_ue8m0xe2m3_f32_f16_e5m2'`；`'x64gemm.*ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1'`；`'x32gemm.*ue8m0xe2m3_ue8m0xe2m3_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L362)

<a id="python-f9e67c809fde8c"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue4m3xf4_ue4m3xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf6_f32_f16_e5m2', 'gemm.*ue8m0xf6_ue8m0xf6_f32_f16_ue8m0xe3m2']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L343)

<a id="python-25db42add95ece"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue4m3xf4_ue4m3xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf6_f32_f16_e5m2', 'gemm.*ue8m0xf6_ue8m0xf6_f32_f16_ue8m0xe3m2']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L343)

<a id="python-591aeb0d291a00"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue4m3xf4_ue4m3xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf6_f32_f16_e5m2', 'gemm.*ue8m0xf6_ue8m0xf6_f32_f16_ue8m0xe3m2']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L342)

<a id="python-ba8b92d1823c8f"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue4m3xf4_ue4m3xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf6_f32_f16_e5m2', 'gemm.*ue8m0xf6_ue8m0xf6_f32_f16_ue8m0xe3m2']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L342)

<a id="python-ef0cce66dc73b0"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 `['gemm.*ue8m0xf4_ue8m0xf4_f32_f16_e5m2', 'gemm.*ue4m3xf4_ue4m3xf4_f32_f16_e5m2', 'gemm.*ue8m0xf4_ue8m0xf6_f32_f16_e5m2', 'gemm.*ue8m0xf6_ue8m0xf6_f32_f16_ue8m0xe3m2']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L342)

<a id="python-b746b8b2f73f16"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 列表（`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m3_f32_f16_e5m2'`；`'ue8m0xmx8s26_ue8m0xmx8s26_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1'`；`'ue8m0xe2m3_ue8m0xe2m3_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L460)

<a id="python-5bfddcd7525b67"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 列表（`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m3_f32_f16_e5m2'`；`'ue8m0xmx8s26_ue8m0xmx8s26_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1'`；`'ue8m0xe2m3_ue8m0xe2m3_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L426)

<a id="python-c3485b12bd4c98"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 列表（`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m3_f32_f16_e5m2'`；`'ue8m0xmx8s26_ue8m0xmx8s26_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1'`；`'ue8m0xe2m3_ue8m0xe2m3_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L460)

<a id="python-9a25e4dc850981"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 列表（`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m3_f32_f16_e5m2'`；`'ue8m0xmx8s26_ue8m0xmx8s26_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1'`；`'ue8m0xe2m3_ue8m0xe2m3_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L423)

<a id="python-d8ea5fcc8e8e62"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 列表（`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m3_f32_f16_e5m2'`；`'ue8m0xmx8s26_ue8m0xmx8s26_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1'`；`'ue8m0xe2m3_ue8m0xe2m3_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L423)

<a id="python-9da2e4046344ef"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `block_scaled_data_type` 提供的候选输入是 列表（`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m3_f32_f16_e5m2'`；`'ue8m0xmx8s26_ue8m0xmx8s26_f32_f16_e5m2'`；`'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1'`；`'ue8m0xe2m3_ue8m0xe2m3_f32_f16_ue8m0xe3m2'`）。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L423)

<a id="python-e75d1777f241e9"></a> `emit_gemm_kernel_testlist`。该版生成器/测试为 `sm100_mma_data_type_general` 提供的候选输入是 `['x16gemm_f16_f16_f16_f16_f16', 'x16gemm_f16_f16_f16_void_f16', 'x16gemm_f16_f16_f32_f16_f16', 'x8tf32gemm_f32_f32_f32_f32_f32', 'x16bf16gemm_f32_f32_f32_f32_f32']`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L300)

<a id="python-13b6852f3872b7"></a> `gen_batch_mla_module`。该版生成器/测试为 `extra_cuda_cflags` 提供的候选输入是 `[]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L195)

<a id="python-fc055691247b92"></a> `generate_data_types_from_math_instruction`。该版生成器/测试为 `(element_a, element_b)` 提供的候选输入是 `(math_instruction.element_a, math_instruction.element_b)`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L669)

<a id="python-eed29ae8c1842f"></a> `generate_data_types_from_math_instruction`。该版生成器/测试为 `(element_a, element_b)` 提供的候选输入是 `(math_instruction.element_a, math_instruction.element_b)`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L719)

<a id="python-e3979c5b4ff634"></a> `generate_data_types_from_math_instruction`。该版生成器/测试为 `(element_a, element_b)` 提供的候选输入是 `(math_instruction.element_a, math_instruction.element_b)`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L719)

<a id="python-55f7271dcf65b1"></a> `generate_sm100_from_heuristics_configs`。该版生成器/测试为 `(element_a, element_b, element_accumulator, element_c, element_d)` 提供的候选输入是 `(config['dtype_a'], config['dtype_b'], config['dtype_acc'], config['dtype_c'], config['dtype_d'])`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L221)

<a id="python-4c8ee48d8260a5"></a> `generate_sm100_from_heuristics_configs`。该版生成器/测试为 `(element_a, element_b, element_accumulator, element_c, element_d)` 提供的候选输入是 `(config['dtype_a'], config['dtype_b'], config['dtype_acc'], config['dtype_c'], config['dtype_d'])`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L221)

<a id="python-46ae55e66a56e4"></a> `generate_sm90_from_heuristics_configs`。该版生成器/测试为 `(element_a, element_b, element_accumulator, element_c, element_d)` 提供的候选输入是 `(config['dtype_a'], config['dtype_b'], config['dtype_acc'], config['dtype_c'], config['dtype_d'])`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L295)

<a id="python-cb91076528b234"></a> `generate_sm90_from_heuristics_configs`。该版生成器/测试为 `(element_a, element_b, element_accumulator, element_c, element_d)` 提供的候选输入是 `(config['dtype_a'], config['dtype_b'], config['dtype_acc'], config['dtype_c'], config['dtype_d'])`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L295)

<a id="python-6cb5aa7460c9e7"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。该版生成器/测试为 `supported_dtypes_fp4` 提供的候选输入是 `[(DataType.f16, DataType.e2m1, DataType.ue8m0, DataType.f16, DataType.f16), (DataType.bf16, DataType.e2m1, DataType.ue8m0, DataType.bf16, DataType.bf16)]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L662)

<a id="python-6af6cafe6e1298"></a> `get_build_cuda_cflags`。该版生成器/测试为 `extra_cuda_cflags` 提供的候选输入是 `[]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/tools/utils.py#L62)

[返回Python 调用 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
