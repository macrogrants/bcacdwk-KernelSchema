# PORTABLE · 内核配置如何取值（51）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-25d438d89718e"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L1305)

<a id="rule-b768f381d12a2"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1414)

<a id="rule-356b5097ae086"></a> `EmitGemmGroupedInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1414)

<a id="rule-092fcd8e68308"></a> `EmitGemmGroupedInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1408)

<a id="rule-481065f336797"></a> `EmitGemmGroupedInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L1317)

<a id="rule-abcc51b905821"></a> `EmitGemmGroupedInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1426)

<a id="rule-4abd0c52d59c7"></a> `EmitGemmGroupedInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1426)

<a id="rule-4c164e0aec0af"></a> `EmitGemmUniversal3xInstance.emit`。向量宽度或组织 `epilogue_vector_length` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L961)

<a id="rule-05fd9eee602bf"></a> `EmitGemmUniversal3xInstance.emit`。向量宽度或组织 `epilogue_vector_length` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L911)

<a id="rule-218acd1136b69"></a> `EmitGemmUniversal3xInstance.emit`。向量宽度或组织 `epilogue_vector_length` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L972)

<a id="rule-57871dcfd7061"></a> `EmitGemmUniversal3xInstance.emit`。向量宽度或组织 `epilogue_vector_length` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L972)

<a id="rule-e9d40de39395b"></a> `EmitGemmUniversal3xInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C, instance_layout_D)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout, operation.D.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L957)

<a id="rule-b2bc901f3d935"></a> `EmitGemmUniversal3xInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C, instance_layout_D)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout, operation.D.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L907)

<a id="rule-b9c64d50627cc"></a> `EmitGemmUniversal3xInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C, instance_layout_D)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout, operation.D.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L968)

<a id="rule-3efeaf1a31701"></a> `EmitGemmUniversal3xInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C, instance_layout_D)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout, operation.D.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L968)

<a id="rule-eb1ca8bcf2d2a"></a> `EmitGemmUniversal3xInstance.emit`。分支 `is_sm100_kernel`。MMA 组织 `cta_m_per_mma_instruction` 取 `2 if '2sm' in operation.procedural_name() else 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L888)

<a id="rule-66df97b1deee8"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1042)

<a id="rule-f8e4f1457c572"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L963)

<a id="rule-6467b94a1f97d"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1060)

<a id="rule-969231c165694"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1060)

<a id="rule-36d07d0d595ed"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1043)

<a id="rule-5dccf110a9e7e"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L964)

<a id="rule-e6c7a6edb33cc"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1061)

<a id="rule-f7e4e11ade256"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1061)

<a id="rule-a8241a1f6de2b"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1045)

<a id="rule-d0d5e278f4b5e"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L966)

<a id="rule-67da058bae618"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1063)

<a id="rule-584d2b217c2ec"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1063)

<a id="rule-3ec5280318b06"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L1046)

<a id="rule-0d6853aa9c46e"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L967)

<a id="rule-7cafa1ebc1643"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L1064)

<a id="rule-49556455a209f"></a> `EmitGemmUniversal3xInstance.emit`。分支 `operation.mixed_input_mode != None；非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L1064)

<a id="rule-d69c352bb06fb"></a> `EmitGemmUniversal3xInstance.problem_shape`。几何形状 `grouped_gemm_shape_type` 取 `'cutlass::gemm::GroupProblemShape<' + grouped_gemm_shape_type + '>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L927)

<a id="rule-5a1743b38f306"></a> `EmitGemmUniversal3xInstance.problem_shape`。几何形状 `grouped_gemm_shape_type` 取 `'cutlass::gemm::GroupProblemShape<' + grouped_gemm_shape_type + '>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L860)

<a id="rule-5675d96113705"></a> `EmitGemmUniversal3xInstance.problem_shape`。几何形状 `grouped_gemm_shape_type` 取 `'cutlass::gemm::GroupProblemShape<' + grouped_gemm_shape_type + '>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L931)

<a id="rule-b6e12eb5b2a2b"></a> `EmitGemmUniversal3xInstance.problem_shape`。几何形状 `grouped_gemm_shape_type` 取 `'cutlass::gemm::GroupProblemShape<' + grouped_gemm_shape_type + '>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L931)

<a id="rule-845289b02ae86"></a> `EmitGemmUniversal3xInstance.problem_shape`。几何形状 `moe_gemm_shape_type` 取 `'cutlass::gemm::MoEProblemShape<' + moe_gemm_shape_type + '>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L933)

<a id="rule-173fa188c444e"></a> `EmitGemmUniversal3xInstance.problem_shape`。几何形状 `moe_gemm_shape_type` 取 `'cutlass::gemm::MoEProblemShape<' + moe_gemm_shape_type + '>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L933)

<a id="rule-3f4ed7f2f703d"></a> `EmitGemmUniversal3xInstance.transform_layout_A_if_blockwise`。坐标布局 `layout_sfa` 取 `layout_sfa if not is_grouped(operation.gemm_kind) else layout_sfa + '* '`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L914)

<a id="rule-98c67eea8e543"></a> `EmitGemmUniversal3xInstance.transform_layout_A_if_blockwise`。坐标布局 `layout_sfa` 取 `layout_sfa if not is_grouped(operation.gemm_kind) else layout_sfa + '* '`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L918)

<a id="rule-ed8a675770e3a"></a> `EmitGemmUniversal3xInstance.transform_layout_A_if_blockwise`。坐标布局 `layout_sfa` 取 `layout_sfa if not is_grouped(operation.gemm_kind) else layout_sfa + '* '`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L918)

<a id="rule-da5cc23f078cb"></a> `EmitGemmUniversal3xInstance.transform_layout_B_if_blockwise`。坐标布局 `layout_sfb` 取 `layout_sfb if not is_grouped(operation.gemm_kind) else layout_sfb + '* '`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L920)

<a id="rule-bc778bcaee7ae"></a> `EmitGemmUniversal3xInstance.transform_layout_B_if_blockwise`。坐标布局 `layout_sfb` 取 `layout_sfb if not is_grouped(operation.gemm_kind) else layout_sfb + '* '`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L924)

<a id="rule-33ba6a58e0459"></a> `EmitGemmUniversal3xInstance.transform_layout_B_if_blockwise`。坐标布局 `layout_sfb` 取 `layout_sfb if not is_grouped(operation.gemm_kind) else layout_sfb + '* '`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L924)

<a id="rule-54cae21ee2cda"></a> `EmitGemmUniversalInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1973)

<a id="rule-804941eb0f9c0"></a> `EmitGemmUniversalInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1980)

<a id="rule-708c22a7ba0aa"></a> `EmitGemmUniversalInstance.emit`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1980)

<a id="rule-0c3ff5a91c9d4"></a> `EmitGemmUniversalInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L732)

<a id="rule-e53c91887e877"></a> `EmitGemmUniversalInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L679)

<a id="rule-c5407cba20478"></a> `EmitGemmUniversalInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L736)

<a id="rule-fa182189e3085"></a> `EmitGemmUniversalInstance.emit`。坐标布局 `transpose_layouts` 取 `{LayoutType.ColumnMajor: LayoutType.RowMajor, LayoutType.RowMajor: LayoutType.ColumnMajor}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L736)

<a id="rule-40591a2ad5b1d"></a> `EmitGemmUniversalInstance.emit`。分支 `hasattr(operation.epilogue_functor, 'visitor')；非（hasattr(operation.epilogue_functor, 'epilogue_stages')）`。流水级数 `epilogue_stages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L2027)

<a id="rule-476c61e6e13ae"></a> `EmitGemmUniversalInstance.emit`。分支 `hasattr(operation.epilogue_functor, 'visitor')；非（hasattr(operation.epilogue_functor, 'epilogue_stages')）`。流水级数 `epilogue_stages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L2034)

<a id="rule-ee19128e3823e"></a> `EmitGemmUniversalInstance.emit`。分支 `hasattr(operation.epilogue_functor, 'visitor')；非（hasattr(operation.epilogue_functor, 'epilogue_stages')）`。流水级数 `epilogue_stages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L2034)

<a id="rule-bb3b309e9ae07"></a> `EmitGemmUniversalInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L756)

<a id="rule-5908e4979c91a"></a> `EmitGemmUniversalInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L703)

<a id="rule-cf70e3ff9e49b"></a> `EmitGemmUniversalInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L760)

<a id="rule-7cc7aae111ccf"></a> `EmitGemmUniversalInstance.emit`。分支 `isinstance(operation.epilogue_functor, enum.Enum)`。向量宽度或组织 `epilogue_vector_length` 取 `min(operation.C.alignment * DataTypeSize[operation.C.element], 128) // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L760)

<a id="rule-a0dff9635f9f7"></a> `EmitGemmUniversalInstance.emit`。分支 `非（operation.A.layout in transpose_layouts.keys() and operation.B.layout in transpose_layouts.keys() and (operation.C.layout in transpose_layouts.keys())）`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/gemm_operation.py#L747)

<a id="rule-2be8128e3942e"></a> `EmitGemmUniversalInstance.emit`。分支 `非（operation.A.layout in transpose_layouts.keys() and operation.B.layout in transpose_layouts.keys() and (operation.C.layout in transpose_layouts.keys())）`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/gemm_operation.py#L694)

<a id="rule-479ff50e724d8"></a> `EmitGemmUniversalInstance.emit`。分支 `非（operation.A.layout in transpose_layouts.keys() and operation.B.layout in transpose_layouts.keys() and (operation.C.layout in transpose_layouts.keys())）`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/gemm_operation.py#L751)

<a id="rule-c93cde426d2c7"></a> `EmitGemmUniversalInstance.emit`。分支 `非（operation.A.layout in transpose_layouts.keys() and operation.B.layout in transpose_layouts.keys() and (operation.C.layout in transpose_layouts.keys())）`。坐标布局 `(instance_layout_A, instance_layout_B, instance_layout_C)` 取 `(operation.A.layout, operation.B.layout, operation.C.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/gemm_operation.py#L751)

<a id="rule-d93f1e4bc22e4"></a> `EmitGemmUniversalInstance3x.emit`。分支 `非（operation.tile_description.stages is None or operation.tile_description.stages == 0）`。计数 `stage_count_type` 取 `'_' + str(operation.tile_description.stages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L1307)

<a id="rule-238715b3a65a6"></a> `EmitGemmUniversalInstance3x.emit`。分支 `非（operation.tile_description.stages is None or operation.tile_description.stages == 0）`。计数 `stage_count_type` 取 `'_' + str(operation.tile_description.stages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L1312)

<a id="rule-1601bdb7f3bd0"></a> `EmitGemmUniversalInstance3x.emit`。分支 `非（operation.tile_description.stages is None or operation.tile_description.stages == 0）`。计数 `stage_count_type` 取 `'_' + str(operation.tile_description.stages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L1312)

<a id="rule-ed5c7f7d1019c"></a> `EmitReductionInstance.emit`。向量宽度或组织 `epilogue_vector_length` 取 `vector_length_bits // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L435)

<a id="rule-437e05d465dd9"></a> `EmitReductionInstance.emit`。向量宽度或组织 `epilogue_vector_length` 取 `vector_length_bits // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L438)

<a id="rule-84e3fe4faf2f4"></a> `EmitReductionInstance.emit`。向量宽度或组织 `epilogue_vector_length` 取 `vector_length_bits // DataTypeSize[operation.C.element]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L438)

<a id="rule-28257bbd3db92"></a> `Epilogue`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L172)

<a id="rule-0a8f301414b86"></a> `Epilogue`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L169)

<a id="rule-19516b3ee9d2c"></a> `Epilogue`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L168)

<a id="rule-f67b330b4d679"></a> `Epilogue`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L167)

<a id="rule-6e29bb8ee6c5f"></a> `Epilogue`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L167)

<a id="rule-1df540842db2a"></a> `Epilogue`。缩放项 `BiasScaleMode` 取 `cutlass::epilogue::thread::ScaleType::NoBetaScaling`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue_helpers.h#L63)

<a id="rule-dd99c7205fe7e"></a> `Epilogue`。缩放项 `DefaultScaleMode` 取 `cutlass::epilogue::thread::ScaleType::Default`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue_helpers.h#L91)

<a id="rule-9bfc3ec86ab73"></a> `EpilogueAlignment`。线程布局 `elements_per_thread` 取 `product(tile.threadblock_shape[:-1]) // product(tile.warp_count) // 32 // epilogue_steps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L134)

<a id="rule-288251f5c5bf6"></a> `EpilogueAlignment`。线程布局 `elements_per_thread` 取 `product(tile.threadblock_shape[:-1]) // product(tile.warp_count) // 32 // epilogue_steps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L134)

<a id="rule-14dbf0902911a"></a> `EpilogueAlignment`。线程布局 `elements_per_thread` 取 `product(tile.threadblock_shape[:-1]) // product(tile.warp_count) // 32 // epilogue_steps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L134)

<a id="rule-65eb9ba409c35"></a> `EpilogueAlignment`。线程布局 `elements_per_thread` 取 `product(tile.threadblock_shape[:-1]) // product(tile.warp_count) // 32 // epilogue_steps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L134)

<a id="rule-6f81312d76d88"></a> `EpilogueAlignment`。线程布局 `elements_per_thread` 取 `product(tile.threadblock_shape[:-1]) // product(tile.warp_count) // 32 // epilogue_steps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L129)

<a id="rule-7f6e081886ee0"></a> `EpilogueAlignment`。线程布局 `elements_per_thread` 取 `product(tile.threadblock_shape[:-1]) // product(tile.warp_count) // 32 // epilogue_steps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L134)

<a id="rule-a2387b95b0816"></a> `EpilogueAlignment`。线程布局 `elements_per_thread` 取 `product(tile.threadblock_shape[:-1]) // product(tile.warp_count) // 32 // epilogue_steps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L134)

<a id="rule-b43e396d0d1f4"></a> `EpilogueBaseStreamK`。步幅 `kPeerFragmentStride` 取 `kOutputTileFragments * 2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L94)

<a id="rule-255af348f3d8c"></a> `EpilogueBaseStreamK`。步幅 `kPeerFragmentStride` 取 `kOutputTileFragments * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L94)

<a id="rule-b0f6ba011b2db"></a> `EpilogueBaseStreamK`。步幅 `kPeerFragmentStride` 取 `kOutputTileFragments * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L94)

<a id="rule-ba7130e3bdead"></a> `EpilogueDirectStore::operator()`。共享内存配置 `kSmemTiles` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L124)

<a id="rule-def21ef9f4373"></a> `EpilogueDirectStore::operator()`。共享内存配置 `kSmemTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L124)

<a id="rule-c98fadd920c4f"></a> `EpilogueDirectStore::operator()`。共享内存配置 `kSmemTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L124)

<a id="rule-4889847573a6b"></a> `EpilogueMoeFusedFinalize`。D 的对齐常量 `AlignmentD` 取 `CopyAtomR2G::NumValSrc`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L82)

<a id="rule-0e5a945ca978d"></a> `EpilogueMoeFusedFinalize::operator()`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideD>())`。线程数 `NumThreadsMajor` 取 `epi_tile_n / AlignmentD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L278)

<a id="rule-d00f758cbe301"></a> `EpilogueMoeFusedFinalize::operator()`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideD>())`。线程数 `NumThreadsMinor` 取 `cute::size(tiled_mma) / NumThreadsMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L279)

<a id="rule-570f9ad6d4372"></a> `EpilogueMoeFusedFinalize::operator()`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideD>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideD>())`。线程数 `NumThreadsMajor` 取 `epi_tile_m / AlignmentD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L285)

<a id="rule-6460716ba021f"></a> `EpilogueMoeFusedFinalize::operator()`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideD>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideD>())`。线程数 `NumThreadsMinor` 取 `cute::size(tiled_mma) / NumThreadsMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L286)

<a id="rule-55bda45dd2675"></a> `EpilogueTensorBroadcast`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L98)

<a id="rule-633ba3b3875a8"></a> `EpilogueTensorBroadcast`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L99)

<a id="rule-caa14070e35a4"></a> `EpilogueTensorBroadcast`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L99)

<a id="rule-ce907a3d16304"></a> `EpilogueWithAbsMax`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L326)

<a id="rule-6034c7fe25e30"></a> `EpilogueWithAbsMax`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L327)

<a id="rule-764010a09eb96"></a> `EpilogueWithAbsMax`。共享内存配置 `kSmemTiles` 取 `Base::kFragmentsPerIteration > 1 ? Base::kFragmentsPerIteration : kPartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L326)

<a id="rule-1fb59c0b5107f"></a> `EpilogueWithAbsMax::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L785)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
