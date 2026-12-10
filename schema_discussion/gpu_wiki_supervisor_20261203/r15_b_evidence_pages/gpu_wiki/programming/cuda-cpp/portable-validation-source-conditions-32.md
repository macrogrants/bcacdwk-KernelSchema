# PORTABLE · 输入与测试条件（32）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cbb851963ab24"></a> `GemmArguments2xStreamK.__init__`。抛出 `Exception` 的分支条件为 `gemm_mode` 不属于 `[GemmUniversalMode.Gemm, GemmUniversalMode.Batched]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L398)

<a id="rule-70f2cf536999b"></a> `GemmArguments2xStreamK.__init__`。抛出 `Exception` 的分支条件为 `gemm_mode` 不属于 `[GemmUniversalMode.Gemm, GemmUniversalMode.Batched]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L401)

<a id="rule-96e9d19479521"></a> `GemmArguments2xStreamK.__init__`。抛出 `Exception` 的分支条件为 `gemm_mode` 不属于 `[GemmUniversalMode.Gemm, GemmUniversalMode.Batched]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L401)

<a id="rule-c32f7d40f5360"></a> `GemmArguments3x.__init__`。抛出 `Exception` 的分支条件为 `gemm_mode` 不属于 `[GemmUniversalMode.Gemm, GemmUniversalMode.Batched]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L510)

<a id="rule-7bd55e593aebf"></a> `GemmArguments3x.__init__`。抛出 `Exception` 的分支条件为 `gemm_mode` 不属于 `[GemmUniversalMode.Gemm, GemmUniversalMode.Batched]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L513)

<a id="rule-c024979785640"></a> `GemmArguments3x.__init__`。抛出 `Exception` 的分支条件为 `gemm_mode` 不属于 `[GemmUniversalMode.Gemm, GemmUniversalMode.Batched]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L513)

<a id="rule-0b54feb53cd4a"></a> `GemmGroupedArguments.__init__`。断言要求 `len(A)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L699)

<a id="rule-b86442031c15a"></a> `GemmGroupedArguments.__init__`。断言要求 `len(A)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L704)

<a id="rule-05e95a432b1b7"></a> `GemmGroupedArguments.__init__`。断言要求 `len(A)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L704)

<a id="rule-63cf2df4f29d2"></a> `GemmGroupedArguments.__init__`。断言要求 `len(B)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L700)

<a id="rule-f4b04698b630b"></a> `GemmGroupedArguments.__init__`。断言要求 `len(B)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L705)

<a id="rule-b9803264495a0"></a> `GemmGroupedArguments.__init__`。断言要求 `len(B)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L705)

<a id="rule-b9ca08d7e5f21"></a> `GemmGroupedArguments.__init__`。断言要求 `len(C)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L701)

<a id="rule-f40bb02587f83"></a> `GemmGroupedArguments.__init__`。断言要求 `len(C)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L706)

<a id="rule-2460cbb5b827f"></a> `GemmGroupedArguments.__init__`。断言要求 `len(C)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L706)

<a id="rule-fd6d8c5ca0168"></a> `GemmGroupedArguments.__init__`。断言要求 `len(D)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L702)

<a id="rule-0542083457653"></a> `GemmGroupedArguments.__init__`。断言要求 `len(D)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L707)

<a id="rule-6dadc81f8f9ba"></a> `GemmGroupedArguments.__init__`。断言要求 `len(D)` 等于 `self.problem_count`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L707)

<a id="rule-ffe5eda8d4c55"></a> `GemmGroupedArguments.sync`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L855)

<a id="rule-4c9307fe54047"></a> `GemmGroupedArguments.sync`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L860)

<a id="rule-54add26ffef84"></a> `GemmGroupedArguments.sync`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L860)

<a id="rule-36b745c70f468"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `epilogue_schedule` 等于 `EpilogueScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L107)

<a id="rule-2b35c82914d5b"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `epilogue_schedule` 等于 `EpilogueScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L99)

<a id="rule-d464658caae91"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `epilogue_schedule` 等于 `EpilogueScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L110)

<a id="rule-dc25e49c0f7b9"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `epilogue_schedule` 等于 `EpilogueScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L110)

<a id="rule-1c47ab148f541"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `kernel_schedule` 等于 `KernelScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L106)

<a id="rule-d1aca2e0e907d"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `kernel_schedule` 等于 `KernelScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L98)

<a id="rule-9b5c0dc1648e9"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `kernel_schedule` 等于 `KernelScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L109)

<a id="rule-1bbd9556e8bc1"></a> `GemmOperation.__init__`。分支 `not self.is_3x`。断言要求 `kernel_schedule` 等于 `KernelScheduleType.ScheduleAuto`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L109)

<a id="rule-f54fa27e5387b"></a> `GemmOperationBase.run`。抛出 `Exception` 的分支条件为 `self.emission_type` 等于 `EmissionType.Device`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1559)

<a id="rule-61575fdca983d"></a> `GemmOperationBase.run`。抛出 `Exception` 的分支条件为 `self.emission_type` 等于 `EmissionType.Device`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1566)

<a id="rule-b3241c5cb3b27"></a> `GemmOperationBase.run`。抛出 `Exception` 的分支条件为 `self.emission_type` 等于 `EmissionType.Device`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1566)

<a id="rule-622a7f6029123"></a> `GemmOperationBase.run`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1569)

<a id="rule-1a8a45c00306f"></a> `GemmOperationBase.run`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1576)

<a id="rule-c55e64f0d049e"></a> `GemmOperationBase.run`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1576)

<a id="rule-efed37e8252ad"></a> `GemmOperationGrouped.__init__`。断言要求 `'precompute_mode'` 属于 `kwargs.keys()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1775)

<a id="rule-7ea82170423e2"></a> `GemmOperationGrouped.__init__`。断言要求 `'precompute_mode'` 属于 `kwargs.keys()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1782)

<a id="rule-37f2a9db551b4"></a> `GemmOperationGrouped.__init__`。断言要求 `'precompute_mode'` 属于 `kwargs.keys()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1782)

<a id="rule-1098cea3f5575"></a> `GemmOperationUniversal.__init__`。抛出 `Exception` 的分支条件为 （`api` 等于 `ApiVersion.v3x`） 且 （`swizzling_functor` 等于 `SwizzlingFunctor.StreamK`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1745)

<a id="rule-959abbf928c1a"></a> `GemmOperationUniversal.__init__`。抛出 `Exception` 的分支条件为 （`api` 等于 `ApiVersion.v3x`） 且 （`swizzling_functor` 等于 `SwizzlingFunctor.StreamK`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1752)

<a id="rule-bf1e2795a4be5"></a> `GemmOperationUniversal.__init__`。抛出 `Exception` 的分支条件为 （`api` 等于 `ApiVersion.v3x`） 且 （`swizzling_functor` 等于 `SwizzlingFunctor.StreamK`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1752)

<a id="rule-22d09b0aec816"></a> `GemmRTUniversalStreamK.occupancy`。抛出 `RuntimeError` 的分支条件为 （`self._occupancy` 对象是 `None`） 且 （`err` 不等于 `cuda.CUresult.CUDA_SUCCESS`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1092)

<a id="rule-e1e5f82070121"></a> `GemmRTUniversalStreamK.occupancy`。抛出 `RuntimeError` 的分支条件为 （`self._occupancy` 对象是 `None`） 且 （`err` 不等于 `cuda.CUresult.CUDA_SUCCESS`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1097)

<a id="rule-1f62708249859"></a> `GemmRTUniversalStreamK.occupancy`。抛出 `RuntimeError` 的分支条件为 （`self._occupancy` 对象是 `None`） 且 （`err` 不等于 `cuda.CUresult.CUDA_SUCCESS`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1097)

<a id="rule-866a284745898"></a> `GemmRTbase.initialize`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L916)

<a id="rule-f0e1d8bc14140"></a> `GemmRTbase.initialize`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L921)

<a id="rule-c5e49e1e48db3"></a> `GemmRTbase.initialize`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L921)

<a id="rule-531f169519c75"></a> `GemmUniversalLauncher.run`。分支 `self.verification`。断言要求 `passed`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L309)

<a id="rule-bf33d0e233f78"></a> `GemmUniversalLauncher.run`。分支 `self.verification`。断言要求 `passed`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L309)

<a id="rule-cebab2afd81e3"></a> `GemmUniversalLauncher.run`。分支 `self.verification`。断言要求 `passed`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L309)

<a id="rule-c2f887d18e9cd"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9221)

<a id="rule-14547733b0a7d"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9173)

<a id="rule-57fcaa7760471"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9198)

<a id="rule-6d5b869e938de"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9173)

<a id="rule-2079417da1d8a"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9198)

<a id="rule-c5a4b29466cd5"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9210)

<a id="rule-6ff0ddd51a8be"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9162)

<a id="rule-5e6dc7a3d3fbf"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9187)

<a id="rule-5349ab6f7de44"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9162)

<a id="rule-2263436f717e2"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9187)

<a id="rule-aa88b3305b985"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7945)

<a id="rule-114415bfc88af"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8274)

<a id="rule-efdb5dc310413"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8226)

<a id="rule-693d39950f563"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8251)

<a id="rule-97e98a37c0e70"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8226)

<a id="rule-e89f8c7110f33"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.instruction_shape[2] * 4` 等于 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8251)

<a id="rule-0462caf9c9d44"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7935)

<a id="rule-ae595fec57be1"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8060)

<a id="rule-729ffdf47f726"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8264)

<a id="rule-0d095b97ec463"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8393)

<a id="rule-24a11ed600961"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8216)

<a id="rule-e605452c0c713"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8345)

<a id="rule-59d44a28e427f"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8241)

<a id="rule-3cbaa29d57043"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8370)

<a id="rule-2f3dbe4ec88bd"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8216)

<a id="rule-36c875a4e5a29"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8345)

<a id="rule-6f42ea7517f3a"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8241)

<a id="rule-1ac5daa8972b9"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8370)

<a id="rule-710509fea631d"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7704)

<a id="rule-eeb12713247db"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7777)

<a id="rule-fb094eaa9581a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8032)

<a id="rule-51c4980647066"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8105)

<a id="rule-33677b3aac07f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7984)

<a id="rule-9fbc0244983bf"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8057)

<a id="rule-fcf83283ea3b6"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8009)

<a id="rule-b9e0b21b18d75"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8082)

<a id="rule-1086b967aefe9"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7984)

<a id="rule-fdf705572ad3e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8057)

<a id="rule-b938bfb646b7a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8009)

<a id="rule-aa009ead6ca0f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8082)

<a id="rule-79f13608c4343"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9099)

<a id="rule-88c26b3328268"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9051)

<a id="rule-24b7f81c2b16a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9076)

<a id="rule-3624c1e402749"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9051)

<a id="rule-af658d0cddf06"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。断言要求 `math_inst.opcode_class` 等于 `OpcodeClass.BlockScaledTensorOp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9076)

<a id="rule-c7d9c9685eceb"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled.is_nvf4`。返回 `False` 的分支条件为 `(非（kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11682)

<a id="rule-f6a81bd0c786b"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled.is_nvf4`。返回 `False` 的分支条件为 `(非（kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11388)

<a id="rule-ff7ae4bd7ea83"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled.is_nvf4`。返回 `False` 的分支条件为 `(非（kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11649)

<a id="rule-1fb9f8baf3b9a"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled.is_nvf4`。返回 `False` 的分支条件为 `(非（kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11388)

<a id="rule-675704ebba21d"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled.is_nvf4`。返回 `False` 的分支条件为 `(非（kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11659)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
