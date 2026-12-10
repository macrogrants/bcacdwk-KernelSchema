# PORTABLE · 内核配置如何取值（54）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-479cf3e7af73a"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_D` 取 `self.batched_stride_D * DataTypeSize[self.element_C] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L260)

<a id="rule-e6b555f140d44"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_D` 取 `self.batched_stride_D * DataTypeSize[self.element_C] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L263)

<a id="rule-50edabd5ea182"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_D` 取 `self.batched_stride_D * DataTypeSize[self.element_C] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L263)

<a id="rule-922519b2dbd08"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_A` 取 `self.problem_size.m * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L238)

<a id="rule-52e6e301f13cd"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_A` 取 `self.problem_size.m * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L241)

<a id="rule-3cf1969ed070b"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_A` 取 `self.problem_size.m * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L241)

<a id="rule-8dc0ddcb8057a"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_B` 取 `self.problem_size.n * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L239)

<a id="rule-f361dd395efaa"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_B` 取 `self.problem_size.n * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L242)

<a id="rule-673ebc2dc40f4"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_B` 取 `self.problem_size.n * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L242)

<a id="rule-78dac7396bacd"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_C` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L240)

<a id="rule-4feb7e25400c5"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_C` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L243)

<a id="rule-5ccf24b2929d0"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_C` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L243)

<a id="rule-c6df6f021490f"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_D` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L241)

<a id="rule-9f816e2bb525a"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_D` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L244)

<a id="rule-3dd03ff6c3b4d"></a> `GemmArguments2x.__init__`。分支 `非（'batch_strides' in kwargs）`。步幅 `self.batched_stride_D` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L244)

<a id="rule-15f5d717d9d29"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_A` 取 `self.problem_size.m * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L403)

<a id="rule-0d7dc3d093620"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_A` 取 `self.problem_size.m * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L406)

<a id="rule-9ac11904c1f82"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_A` 取 `self.problem_size.m * self.problem_size.k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L406)

<a id="rule-cef671c95a61d"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_B` 取 `self.problem_size.k * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L404)

<a id="rule-e34667b3c8ec9"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_B` 取 `self.problem_size.k * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L407)

<a id="rule-573ba1645697a"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_B` 取 `self.problem_size.k * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L407)

<a id="rule-8536f518587d6"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_C` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L405)

<a id="rule-ee61c99a32d9f"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_C` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L408)

<a id="rule-5d245790b0aef"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_C` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L408)

<a id="rule-359d202fff327"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_D` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L406)

<a id="rule-87c2fe9309d9c"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_D` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L409)

<a id="rule-14d9e02de5073"></a> `GemmArguments2xStreamK.get_arguments`。步幅 `batch_stride_D` 取 `self.problem_size.m * self.problem_size.n`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L409)

<a id="rule-40c9d4aed3c36"></a> `GemmEquivalence.numpy_test`。坐标布局 `layout_to_order` 取 `{cutlass.LayoutType.RowMajor: 'C', cutlass.LayoutType.ColumnMajor: 'F'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/gemm_interface.py#L139)

<a id="rule-722e3c5ed036b"></a> `GemmEquivalence.numpy_test`。坐标布局 `layout_to_order` 取 `{cutlass_cppgen.LayoutType.RowMajor: 'C', cutlass_cppgen.LayoutType.ColumnMajor: 'F'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/gemm_interface.py#L139)

<a id="rule-7c8e7c74c7a5a"></a> `GemmEquivalence.numpy_test`。坐标布局 `layout_to_order` 取 `{cutlass_cppgen.LayoutType.RowMajor: 'C', cutlass_cppgen.LayoutType.ColumnMajor: 'F'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/gemm_interface.py#L139)

<a id="rule-372d7afdf86ec"></a> `GemmErrorTests.test_invalid_tile_description`。cluster 配置 `td.cluster_shape` 取 `[2, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/gemm_interface.py#L316)

<a id="rule-a6586653ed814"></a> `GemmErrorTests.test_invalid_tile_description`。cluster 配置 `td.cluster_shape` 取 `[2, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/gemm_interface.py#L313)

<a id="rule-b9d0e291b5d42"></a> `GemmErrorTests.test_invalid_tile_description`。cluster 配置 `td.cluster_shape` 取 `[2, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/gemm_interface.py#L316)

<a id="rule-7a0489b201283"></a> `GemmErrorTests.test_invalid_tile_description`。流水级数 `td.stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/gemm_interface.py#L284)

<a id="rule-737acdc01452d"></a> `GemmErrorTests.test_invalid_tile_description`。流水级数 `td.stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/gemm_interface.py#L284)

<a id="rule-106d5c9163b9e"></a> `GemmErrorTests.test_invalid_tile_description`。流水级数 `td.stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/gemm_interface.py#L284)

<a id="rule-9cbb976ec955c"></a> `GemmErrorTests.test_invalid_tile_description`。流水级数 `td.stages` 取 `100`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/gemm_interface.py#L308)

<a id="rule-1b1bdb8ffbacb"></a> `GemmErrorTests.test_invalid_tile_description`。流水级数 `td.stages` 取 `100`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/gemm_interface.py#L305)

<a id="rule-39ac42b75d68e"></a> `GemmErrorTests.test_invalid_tile_description`。流水级数 `td.stages` 取 `100`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/gemm_interface.py#L308)

<a id="rule-03cacf2ef2baa"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `cc < 90`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/gemm_interface.py#L289)

<a id="rule-2419a10e188e5"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `cc < 90`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/gemm_interface.py#L289)

<a id="rule-569e9441ce531"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `cc < 90`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/gemm_interface.py#L289)

<a id="rule-6e3ae7aa8a2d4"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `非（cc < 90）`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/interface/gemm_interface.py#L297)

<a id="rule-1413285b24c97"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `非（cc < 90）；cc == 90`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/gemm_interface.py#L297)

<a id="rule-394fc04f39fb5"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `非（cc < 90）；cc == 90`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/gemm_interface.py#L297)

<a id="rule-d33b5bf56d50d"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `非（cc < 90）；非（cc == 90）；cc in [100, 101, 103]`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/gemm_interface.py#L304)

<a id="rule-65ce7ea91d343"></a> `GemmErrorTests.test_invalid_tile_description`。分支 `非（cc < 90）；非（cc == 90）；cc in [100, 101, 103]`。流水级数 `td.stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/gemm_interface.py#L304)

<a id="rule-4325159f90005"></a> `GemmGroupedArguments.__init__`。tile 配置 `self.total_tiles` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L728)

<a id="rule-62b556c11da97"></a> `GemmGroupedArguments.__init__`。tile 配置 `self.total_tiles` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L733)

<a id="rule-5b16259e3c3e8"></a> `GemmGroupedArguments.__init__`。tile 配置 `self.total_tiles` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L733)

<a id="rule-1e161d2f1f7f7"></a> `GemmOperation.core_name`。分支 `is_tensor_op`。几何形状 `inst_shape` 取 `'{0}{1}{2}'.format(*tuple(self.tile_description.math_instruction.instruction_shape)) if not self.is_3x else ''`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L186)

<a id="rule-0c662332088b5"></a> `GemmOperation.core_name`。分支 `is_tensor_op`。几何形状 `inst_shape` 取 `'{0}{1}{2}'.format(*tuple(self.tile_description.math_instruction.instruction_shape)) if not self.is_3x else ''`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L190)

<a id="rule-c90bd9dec33f1"></a> `GemmOperation.core_name`。分支 `is_tensor_op`。几何形状 `inst_shape` 取 `'{0}{1}{2}'.format(*tuple(self.tile_description.math_instruction.instruction_shape)) if not self.is_3x else ''`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L190)

<a id="rule-69b17aa542576"></a> `GemmOperationBase.core_name`。分支 `该源位置选中的条件分支`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1618)

<a id="rule-fb11692fde101"></a> `GemmOperationBase.core_name`。分支 `该源位置选中的条件分支`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1625)

<a id="rule-31f177ec5eff5"></a> `GemmOperationBase.core_name`。分支 `该源位置选中的条件分支`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1625)

<a id="rule-997068678b6ad"></a> `GemmOperationBase.core_name`。分支 `该源位置选中的条件分支`。几何形状 `inst_shape` 取 `'%dx%dx%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1615)

<a id="rule-90f39cbcaeced"></a> `GemmOperationBase.core_name`。分支 `该源位置选中的条件分支`。几何形状 `inst_shape` 取 `'%dx%dx%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1622)

<a id="rule-0207a0203d4ee"></a> `GemmOperationBase.core_name`。分支 `该源位置选中的条件分支`。几何形状 `inst_shape` 取 `'%dx%dx%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1622)

<a id="rule-b6a2af8cd63bf"></a> `GemmRTGrouped.get_workspace_size`。分支 `非（self.operation.precompute_mode == SchedulerMode.Device）；self.operation.precompute_mode == SchedulerMode.Host`。块配置 `entries_per_block` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1480)

<a id="rule-699503dae13e7"></a> `GemmRTGrouped.get_workspace_size`。分支 `非（self.operation.precompute_mode == SchedulerMode.Device）；self.operation.precompute_mode == SchedulerMode.Host`。块配置 `entries_per_block` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1487)

<a id="rule-b9a767433ee79"></a> `GemmRTGrouped.get_workspace_size`。分支 `非（self.operation.precompute_mode == SchedulerMode.Device）；self.operation.precompute_mode == SchedulerMode.Host`。块配置 `entries_per_block` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1487)

<a id="rule-9d1b7aab3c8a3"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideA_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L425)

<a id="rule-a25a812c4b35f"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideA_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L413)

<a id="rule-075c5673ba64a"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideA_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L428)

<a id="rule-027a6371f7203"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideA_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L413)

<a id="rule-0980659b51056"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideB_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L426)

<a id="rule-0128dfcbd6db7"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideB_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L414)

<a id="rule-adb0aaf21fcb6"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideB_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L429)

<a id="rule-a9a769e04c444"></a> `GemmUniversal3xOperation::update_arguments_`。步幅 `is_StrideB_Layout` 取 `cute::is_layout<typename CollectiveMainloop::StrideB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L414)

<a id="rule-505a860e3a44e"></a> `GemmUniversal3xOperation::update_arguments_`。分支 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))`。缩放项 `has_scale` 取 `!std::is_same_v<typename CollectiveMainloop::ElementScale, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L456)

<a id="rule-0a0c145df9b73"></a> `GemmUniversal3xOperation::update_arguments_`。分支 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。缩放项 `has_scale` 取 `!std::is_same_v<typename CollectiveMainloop::ElementScale, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L453)

<a id="rule-f8fab0651d5e8"></a> `GemmUniversal3xOperation::update_arguments_`。分支 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。缩放项 `has_scale` 取 `!std::is_same_v<typename CollectiveMainloop::ElementScale, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L441)

<a id="rule-c6c9cc0e336fd"></a> `GemmUniversal3xOperation::update_arguments_`。分支 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。缩放项 `has_scale` 取 `!std::is_same_v<typename CollectiveMainloop::ElementScale, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L441)

<a id="rule-cfc378869bc4f"></a> `GemmUniversal3xOperation::update_arguments_`。分支 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。缩放项 `scale_k` 取 `(problem_k + options_g - 1) / options_g`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L457)

<a id="rule-665ae538aa57c"></a> `GemmUniversal3xOperation::update_arguments_`。分支 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。缩放项 `scale_k` 取 `(problem_k + options_g - 1) / options_g`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L445)

<a id="rule-05277c94bfad3"></a> `GemmUniversal3xOperation::update_arguments_`。分支 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。缩放项 `scale_k` 取 `(problem_k + options_g - 1) / options_g`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L445)

<a id="rule-7fa946b730154"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L180)

<a id="rule-8489c05bd2543"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L180)

<a id="rule-2d653f84ee27d"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L187)

<a id="rule-da2c51f20dc1d"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L187)

<a id="rule-571f9ba084972"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L181)

<a id="rule-6242466ed31e2"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L181)

<a id="rule-0c5861203869b"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L188)

<a id="rule-523610ce2d690"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L188)

<a id="rule-e071fb9f29c0e"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename GemmKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L179)

<a id="rule-c086e4562ee6d"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename GemmKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L179)

<a id="rule-8577d88351bb5"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename GemmKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L186)

<a id="rule-689b2aaf07c62"></a> `GemmUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename GemmKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L186)

<a id="rule-91aaeea2b9bab"></a> `GemmUniversalAdapter`。流水级数 `kStages` 取 `detail::stages_member(typename CollectiveMainloop::DispatchPolicy{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L188)

<a id="rule-b3ac55b541e13"></a> `GemmUniversalAdapter`。流水级数 `kStages` 取 `detail::stages_member(typename CollectiveMainloop::DispatchPolicy{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L188)

<a id="rule-e171a3f66a644"></a> `GemmUniversalAdapter`。流水级数 `kStages` 取 `detail::stages_member(typename CollectiveMainloop::DispatchPolicy{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L195)

<a id="rule-c9381226294e6"></a> `GemmUniversalAdapter`。流水级数 `kStages` 取 `detail::stages_member(typename CollectiveMainloop::DispatchPolicy{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L195)

<a id="rule-25bb58d1a6c00"></a> `GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L152)

<a id="rule-82ef39a760c44"></a> `GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L153)

<a id="rule-a9cbb9835bc1b"></a> `GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename GemmKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L151)

<a id="rule-fa128458d4a41"></a> `GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`。流水级数 `kStages` 取 `CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L160)

<a id="rule-5ecb6ad451d65"></a> `GemmWithKReduction`。A 的对齐常量 `kAlignmentA` 取 `AlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L175)

<a id="rule-db9b976b41f71"></a> `GemmWithKReduction`。A 的对齐常量 `kAlignmentA` 取 `AlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L175)

<a id="rule-0522208f980e1"></a> `GemmWithKReduction`。A 的对齐常量 `kAlignmentA` 取 `AlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L175)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
