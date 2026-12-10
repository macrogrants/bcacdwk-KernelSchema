# PORTABLE · 内核配置如何取值（44）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-aadd115408480"></a> `CreateGemmOperator`。对齐要求 `alignment_c` 取 `min(8, alignment_a) if isinstance(alignment, int) else alignment[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L166)

<a id="rule-71d8760d6d78d"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L155)

<a id="rule-a6bd0f0bd4bec"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L155)

<a id="rule-ad3e9420ea841"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L155)

<a id="rule-9018eb20f97fe"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L155)

<a id="rule-f47745646d77a"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L150)

<a id="rule-911e63ba444c1"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L155)

<a id="rule-414a1ec4e289e"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L155)

<a id="rule-72e64375d06c8"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L156)

<a id="rule-8dac2e02b8b21"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L156)

<a id="rule-9d6d8a4fab2c1"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L156)

<a id="rule-f1243eff7a45f"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L156)

<a id="rule-66c7b985d3bb1"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L151)

<a id="rule-4f36907737e08"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L156)

<a id="rule-aeda1efafcac4"></a> `CreateGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L156)

<a id="rule-fd5c00d777ad3"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L370)

<a id="rule-6c7ae38984f42"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L370)

<a id="rule-10dcae3208828"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L370)

<a id="rule-f09a5ecb61b2e"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L370)

<a id="rule-105e43e4ace03"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L355)

<a id="rule-7c5b9a66e5926"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L370)

<a id="rule-c2fca37d14623"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L370)

<a id="rule-0cc1dfc6f3c96"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L371)

<a id="rule-929df31e7c845"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L371)

<a id="rule-c9dc3be370816"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L371)

<a id="rule-3a26015cd3ca2"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L371)

<a id="rule-eb7a1af26d51c"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L356)

<a id="rule-7bb51e510cfbe"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L371)

<a id="rule-1e141de1db27a"></a> `CreateGemmPlanarComplexOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L371)

<a id="rule-aeae4e9e9a5ae"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。缩放项 `gemm_op_extra_args['ScaleFactorD']` 取 `{'tensor': TensorDescription(data_type['sfd_type']['type'], data_type['sfd_type']['layout']), 'vector_size': data_type['sfd_type']['vector_size']}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L224)

<a id="rule-916c36d08bd21"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。缩放项 `gemm_op_extra_args['ScaleFactorD']` 取 `{'tensor': TensorDescription(data_type['sfd_type']['type'], data_type['sfd_type']['layout']), 'vector_size': data_type['sfd_type']['vector_size']}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L224)

<a id="rule-3d8a9fc89c5f2"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。缩放项 `gemm_op_extra_args['ScaleFactorD']` 取 `{'tensor': TensorDescription(data_type['sfd_type']['type'], data_type['sfd_type']['layout']), 'vector_size': data_type['sfd_type']['vector_size']}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L224)

<a id="rule-6595a062145ea"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。缩放项 `gemm_op_extra_args['ScaleFactorD']` 取 `{'tensor': TensorDescription(data_type['sfd_type']['type'], data_type['sfd_type']['layout']), 'vector_size': data_type['sfd_type']['vector_size']}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L224)

<a id="rule-5888947b45824"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。缩放项 `gemm_op_extra_args['ScaleFactorD']` 取 `{'tensor': TensorDescription(data_type['sfd_type']['type'], data_type['sfd_type']['layout']), 'vector_size': data_type['sfd_type']['vector_size']}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L218)

<a id="rule-e68978978adb8"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。缩放项 `gemm_op_extra_args['ScaleFactorD']` 取 `{'tensor': TensorDescription(data_type['sfd_type']['type'], data_type['sfd_type']['layout']), 'vector_size': data_type['sfd_type']['vector_size']}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L224)

<a id="rule-e2b926e4049ac"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。缩放项 `gemm_op_extra_args['ScaleFactorD']` 取 `{'tensor': TensorDescription(data_type['sfd_type']['type'], data_type['sfd_type']['layout']), 'vector_size': data_type['sfd_type']['vector_size']}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L224)

<a id="rule-77abc02e4ca98"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L243)

<a id="rule-343840be112cd"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L243)

<a id="rule-8bef4ae177393"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L243)

<a id="rule-534d4c94ed44d"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L243)

<a id="rule-ea6ecce022c51"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L228)

<a id="rule-d64070eb38d99"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L243)

<a id="rule-a9f571e087737"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(A_dtype, B_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L243)

<a id="rule-10d9b05839390"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L244)

<a id="rule-090880b405dce"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L244)

<a id="rule-2437c491b88e3"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L244)

<a id="rule-12007dc3b3bca"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L244)

<a id="rule-be952660fa105"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L229)

<a id="rule-f09b77815f2ca"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L244)

<a id="rule-0f400d443b790"></a> `CreateGemmUniversal3xOperator`。分支 `is_A_dtype_narrow`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(A_dtype_bits, B_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L244)

<a id="rule-1c21c9088396a"></a> `CreateGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L205)

<a id="rule-0ad86460102f7"></a> `CreateGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L205)

<a id="rule-2b8cff6169fb8"></a> `CreateGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L205)

<a id="rule-16e558fa83266"></a> `CreateGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L205)

<a id="rule-4eb9204556ffc"></a> `CreateGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L198)

<a id="rule-152b1cf8899d8"></a> `CreateGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L205)

<a id="rule-67e838fc4cdb5"></a> `CreateGemmUniversal3xOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L205)

<a id="rule-7538fb712bd60"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L246)

<a id="rule-e5ff8b2fdda4e"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L246)

<a id="rule-6213afaabd1f0"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L246)

<a id="rule-0d7ca36d1f516"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L246)

<a id="rule-3b528c3826614"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L231)

<a id="rule-a66ddcc8e3712"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L246)

<a id="rule-3cce345e5acb1"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype, wide_dtype)` 取 `(B_dtype, A_dtype)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L246)

<a id="rule-83c9b9f02c5d4"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L247)

<a id="rule-dd554ddf6f5d4"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L247)

<a id="rule-31db6b5d84446"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L247)

<a id="rule-e88c18b71ae15"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L247)

<a id="rule-42c89ea8787a7"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L232)

<a id="rule-abee311728c9c"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L247)

<a id="rule-d33035489efa4"></a> `CreateGemmUniversal3xOperator`。分支 `非（is_A_dtype_narrow）`。数据类型 `(narrow_dtype_bits, wide_dtype_bits)` 取 `(B_dtype_bits, A_dtype_bits)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L247)

<a id="rule-ae70ca60655bc"></a> `CreateRankKOperator`。对齐要求 `alignment_c` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L452)

<a id="rule-3d696331f975a"></a> `CreateRankKOperator`。对齐要求 `alignment_c` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L452)

<a id="rule-f2e15ca14b75a"></a> `CreateRankKOperator`。对齐要求 `alignment_c` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L452)

<a id="rule-a8802d3d1aa82"></a> `CreateRankKOperator`。对齐要求 `alignment_c` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L452)

<a id="rule-67bd5cc03e114"></a> `CreateRankKOperator`。对齐要求 `alignment_c` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L437)

<a id="rule-9ee9b8e47b24c"></a> `CreateRankKOperator`。对齐要求 `alignment_c` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L452)

<a id="rule-44a4740c9f897"></a> `CreateRankKOperator`。对齐要求 `alignment_c` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L452)

<a id="rule-88b1f7680d3f6"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L437)

<a id="rule-998afcd840852"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L437)

<a id="rule-c13fdd07b3a6c"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L437)

<a id="rule-34b6c65cf4b05"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L437)

<a id="rule-d116c33614e3f"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L422)

<a id="rule-caa5c62b4a15b"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L437)

<a id="rule-5f4d7f5e4eb53"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L437)

<a id="rule-b803487f499ce"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L438)

<a id="rule-e3d5f0c42efdd"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L438)

<a id="rule-fe142aa9cb4a9"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L438)

<a id="rule-6c5b3654a2f92"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L438)

<a id="rule-8738224b48ada"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L423)

<a id="rule-ed4f5252b536b"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L438)

<a id="rule-81fb311712075"></a> `CreateRankKOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L438)

<a id="rule-effd1e6f1800b"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L335)

<a id="rule-78fb65ec0c2af"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L335)

<a id="rule-914ab1b31c6f4"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L335)

<a id="rule-387cbda7febea"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L335)

<a id="rule-a8bb804024d24"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L320)

<a id="rule-98bc0e31ac6a8"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L335)

<a id="rule-c912a236d193d"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L335)

<a id="rule-9dd1debebc67a"></a> `CreateSparseGemmOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L336)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
