# PORTABLE · 输入与测试条件（28）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f00c0eae313bd"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a * column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L151)

<a id="rule-5652c8a144346"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a * row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L150)

<a id="rule-4cbc91f9fc64f"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a * row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L150)

<a id="rule-cbe832b774652"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a - column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L76)

<a id="rule-40f3b2f4282cb"></a> 测试要求 `matrix_coord_c.column()` 等于 `column_a - column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L76)

<a id="rule-7b73410b6576b"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a - row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L75)

<a id="rule-338afb2a6f679"></a> 测试要求 `matrix_coord_c.row()` 等于 `row_a - row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L75)

<a id="rule-25eaca98b299c"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a - column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L136)

<a id="rule-4d8681e1797be"></a> 测试要求 `matrix_coord_a.column()` 等于 `column_a - column_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L136)

<a id="rule-035c19be5e0ba"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a - row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L135)

<a id="rule-03f185d34fa1f"></a> 测试要求 `matrix_coord_a.row()` 等于 `row_a - row_b`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L135)

<a id="rule-d89b88a8feb09"></a> 测试要求 `capacity` 等于 `referece_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L78)

<a id="rule-e9a9163149771"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L78)

<a id="rule-34b6d0fee5b2e"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L78)

<a id="rule-ebf28f826dbbd"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L64)

<a id="rule-c5dcd6c51dde0"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L64)

<a id="rule-7532e242bc7bd"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L64)

<a id="rule-1478cba139749"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L72)

<a id="rule-c01a4001b3fe7"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L72)

<a id="rule-6995e83b32eb4"></a> 测试要求 `stride` 等于 `tensor_stride`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L72)

<a id="rule-8e22333384802"></a> 测试要求 `std::get<index>(unpacked)` 等于 `cute::get<index>(sl)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L355)

<a id="rule-4f48f6147f382"></a> 测试要求 `std::get<index>(unpacked)` 等于 `cute::get<index>(sl)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L355)

<a id="rule-c86d6413de48e"></a> 测试要求 `std::get<index>(unpacked)` 等于 `cute::get<index>(sl)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L355)

<a id="rule-e425b84a3680a"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L65)

<a id="rule-94e24d40dab07"></a> 测试要求 `capacity` 等于 `reference_capacity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L65)

<a id="rule-a76cb1e6897d8"></a> 测试要求 `packed.stride()[0]` 等于 `column_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L70)

<a id="rule-15f6dd2de646d"></a> 测试要求 `packed.stride()[0]` 等于 `column_size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L70)

<a id="rule-3a957f5921056"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L55)

<a id="rule-464e9420ba691"></a> 测试要求 `ptr_offset` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L55)

<a id="rule-0673378b0746a"></a> 测试要求 `row_major.stride()[0]` 等于 `ldm`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L60)

<a id="rule-b5734c7268c79"></a> 测试要求 `row_major.stride()[0]` 等于 `ldm`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L60)

<a id="rule-e9d6daa3187b2"></a> 测试要求 `cute::get<0>(cute::get<0>(pt3))` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L507)

<a id="rule-90457216bf42c"></a> 测试要求 `cute::get<0>(cute::get<0>(pt3))` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L507)

<a id="rule-f8b80a753346e"></a> 测试要求 `cute::get<0>(cute::get<0>(pt3))` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L507)

<a id="rule-2be7140d18ccc"></a> 测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L460)

<a id="rule-70b6297c33b38"></a> 测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L460)

<a id="rule-11e4c6bbfcd69"></a> 测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L460)

<a id="rule-afb44b41861ce"></a> 测试要求 `cute::get<1>(cute::get<0>(pt3))` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L508)

<a id="rule-90a80ec77635b"></a> 测试要求 `cute::get<1>(cute::get<0>(pt3))` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L508)

<a id="rule-4958af703be86"></a> 测试要求 `cute::get<1>(cute::get<0>(pt3))` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L508)

<a id="rule-9765264a3d9a4"></a> 测试要求 `cute::get<1>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L461)

<a id="rule-8bd53f80f0862"></a> 测试要求 `cute::get<1>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L461)

<a id="rule-a98b4fb6009fb"></a> 测试要求 `cute::get<1>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L461)

<a id="rule-77f27976c0810"></a> 测试要求 `cute::get<2>(pt)` 等于 `1.5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L462)

<a id="rule-c62a7eabd5961"></a> 测试要求 `cute::get<2>(pt)` 等于 `1.5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L462)

<a id="rule-4a353ca2e612f"></a> 测试要求 `cute::get<2>(pt)` 等于 `1.5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L462)

<a id="rule-9dbf1c0e996eb"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async_testbed.hpp#L134)

<a id="rule-aff8685bc7483"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/tiled_cp_async_testbed.hpp#L134)

<a id="rule-2956567e1fded"></a> `ArchOptions.opclass_supports_combination`。返回 `True` 的分支条件为 `((operations := self.operations_by_opclass[op_class].get((datatype_comb, layout_comb)))) and (非（math_operation is not None）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L477)

<a id="rule-aa3475c67213c"></a> `ArgumentBase.tensor_to_ptr`。分支 `is_numpy_tensor(tensor)；is_output`。断言要求 `name`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/arguments.py#L85)

<a id="rule-055fefa1d8f71"></a> `ArgumentBase.tensor_to_ptr`。分支 `is_numpy_tensor(tensor)；is_output`。断言要求 `name`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/arguments.py#L88)

<a id="rule-94f1e90574536"></a> `ArgumentBase.tensor_to_ptr`。分支 `is_numpy_tensor(tensor)；is_output`。断言要求 `name`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/arguments.py#L88)

<a id="rule-c3dbebd1472cd"></a> `ArtifactManager.add_module`。分支 `compiled_kernel is None and (not bypass_cache)；hit`。断言要求 `compiled_kernel` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/compiler.py#L387)

<a id="rule-a55b269363849"></a> `ArtifactManager.add_module`。分支 `compiled_kernel is None and (not bypass_cache)；hit`。断言要求 `compiled_kernel` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/compiler.py#L390)

<a id="rule-d2e350c006dd8"></a> `ArtifactManager.add_module`。分支 `compiled_kernel is None and (not bypass_cache)；hit`。断言要求 `compiled_kernel` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/compiler.py#L390)

<a id="rule-86cab09f2c59c"></a> `ArtifactManager.add_module`。分支 `compiled_kernel is not None`。断言要求 `compiled_host_fns` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/compiler.py#L391)

<a id="rule-6cef4edda7d21"></a> `ArtifactManager.add_module`。分支 `compiled_kernel is not None`。断言要求 `compiled_host_fns` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/compiler.py#L394)

<a id="rule-92da7fe9604ef"></a> `ArtifactManager.add_module`。分支 `compiled_kernel is not None`。断言要求 `compiled_host_fns` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/compiler.py#L394)

<a id="rule-a71b54ef3468e"></a> `ArtifactManager.load_operation`。返回 `False` 的分支条件为 `len(record)` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/compiler.py#L190)

<a id="rule-493a1a13e6e87"></a> `ArtifactManager.load_operation`。返回 `False` 的分支条件为 `len(record)` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/compiler.py#L193)

<a id="rule-e5bedee47fd17"></a> `ArtifactManager.load_operation`。返回 `False` 的分支条件为 `len(record)` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/compiler.py#L193)

<a id="rule-52a7332cf937e"></a> `AutoTuner._create_tensor_like`。分支 `非（isinstance(d, StaticDim)）`。断言要求 `isinstance(d, DynamicDim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1675)

<a id="rule-50dfbeb3b9aa7"></a> `AutoTuner._generate_optimization_profiles`。断言要求 `len(opt_shapes)` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1562)

<a id="rule-637ba6a2edcfa"></a> `AutoTuner._generate_optimization_profiles`。断言要求 `len(spec.input_idx)` 等于 `len(spec.dim_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1544)

<a id="rule-186b3a4cbc9e2"></a> `AutoTuner._generate_optimization_profiles`。断言要求 `len(spec.tensor_initializers)` 等于 `len(spec.input_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1547)

<a id="rule-100f5c883ccd5"></a> `AutoTuner._generate_optimization_profiles`。断言要求 （`inspect.isfunction(spec.gen_tuning_buckets)`） 或 （`isinstance(spec.gen_tuning_buckets, (list, tuple))`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1539)

<a id="rule-d23a3574b9a8f"></a> `AutoTuner.choose_one`。断言要求 `all([isinstance(r, TunableRunner) for r in runners])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1223)

<a id="rule-3d55cd4b52603"></a> `AutoTuner.choose_one`。断言要求 `len(runners)` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1222)

<a id="rule-42031fab88532"></a> `AutoTuner.load_configs`。返回 `False` 的分支条件为 （`saved_meta` 对象不同于 `None`） 且 （`mismatches`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1891)

<a id="rule-336b7589b7f48"></a> `BatchDecodeWithPagedKVCacheWrapper.plan`。分支 `非（self._backend == 'cute-dsl'）；self._backend == 'trtllm-gen'`。断言要求 `logits_soft_cap` 等于 `0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1138)

<a id="rule-842e79a39ca13"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `self._backend not in ('trtllm-gen',)`。断言要求 `window_left` 等于 `self._window_left`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1519)

<a id="rule-8ff998d5d03a7"></a> `BatchDecodeWithPagedKVCacheWrapper.run`。分支 `非（self.use_tensor_cores）`。断言要求 `plan_info` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L1703)

<a id="rule-7cfb32d90923a"></a> `BatchMLAPagedAttentionWrapper.plan`。抛出 `ValueError` 的分支条件为 `kv_data_type` 不属于 `_SUPPORTED_MLA_KV_DTYPES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1605)

<a id="rule-c1a2c0c54d951"></a> `BatchMLAPagedAttentionWrapper.plan`。抛出 `ValueError` 的分支条件为 （`kv_data_type` 等于 `torch.float8_e4m3fn`） 且 （`major` 不等于 `9`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1619)

<a id="rule-10fb6e3acfead"></a> `BatchMLAPagedAttentionWrapper.plan`。抛出 `ValueError` 的分支条件为 （`kv_data_type` 等于 `torch.float8_e4m3fn`） 且 （`q_data_type` 不等于 `torch.bfloat16`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1626)

<a id="rule-94a1d533874ae"></a> `BatchMLAPagedAttentionWrapper.plan`。抛出 `ValueError` 的分支条件为 （`kv_data_type` 等于 `torch.float8_e4m3fn`） 且 （`self._backend` 不等于 `'fa3'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1611)

<a id="rule-c55815d42ce85"></a> `BatchMLAPagedAttentionWrapper.plan`。抛出 `ValueError` 的分支条件为 （`kv_data_type` 等于 `torch.float8_e4m3fn`） 且 （（`head_dim_ckv` 不等于 `512`） 或 （`head_dim_kpe` 不等于 `64`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1632)

<a id="rule-06ead4b4597db"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（kv_is_fp8）) and (ckv_scale is not None or kpe_scale is not None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1893)

<a id="rule-d0e373c02a7a5"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 `ckv_cache.dtype` 不等于 `self._kv_data_type`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1864)

<a id="rule-c2cd2f7c8a2f0"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 `kpe_cache.dtype` 不等于 `self._kv_data_type`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1869)

<a id="rule-fe63b53e2990b"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 `o_scale` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1846)

<a id="rule-65f5d1e446fce"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 `q_nope.dtype` 不等于 `self._q_data_type`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1854)

<a id="rule-48492b3728bf9"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 `q_pe.dtype` 不等于 `self._q_data_type`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1859)

<a id="rule-ba5d0a4c8a517"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`kv_is_fp8`） 且 （（`ckv_scale` 对象是 `None`） 或 （`kpe_scale` 对象是 `None`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1878)

<a id="rule-d4a4b423aa64d"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`kv_is_fp8`） 且 （（以下条件不成立（`math.isfinite(ckv_scale_f)`）） 或 （`ckv_scale_f` 不超过 `0.0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1884)

<a id="rule-7abbf2362228c"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`kv_is_fp8`） 且 （（以下条件不成立（`math.isfinite(kpe_scale_f)`）） 或 （`kpe_scale_f` 不超过 `0.0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1888)

<a id="rule-eea05b3e13bdc"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`profiler_buffer` 对象是 `None`） 且 （`self._use_profiler`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1901)

<a id="rule-6527124b84733"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cutlass'`） 且 （`o_scale` 对象不同于 `None`） 且 （`out.dtype` 不属于 `(torch.float8_e4m3fn, torch.float8_e5m2)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1819)

<a id="rule-440bf5188873d"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cutlass'`） 且 （`o_scale` 对象不同于 `None`） 且 （`out` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1812)

<a id="rule-7c15d2fee6924"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cutlass'`） 且 （`o_scale` 对象不同于 `None`） 且 （（以下条件不成立（`math.isfinite(output_scale)`）） 或 （`output_scale` 不超过 `0.0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1808)

<a id="rule-f32efd8202f13"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cutlass'`） 且 （`profiler_buffer` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1795)

<a id="rule-43960abf543e2"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cutlass'`） 且 （`return_lse`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1793)

<a id="rule-69e32f8a7fc8b"></a> `BatchMLAPagedAttentionWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cutlass'`） 且 （（`ckv_scale` 对象不同于 `None`） 或 （`kpe_scale` 对象不同于 `None`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1799)

<a id="rule-059332c12f888"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。抛出 `NotImplementedError` 的分支条件为 `backend` 等于 `'cute-dsl'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1650)

<a id="rule-6533da0fe59f5"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （`len(paged_kv_indptr_buf)` 不等于 `self._fixed_batch_size + 1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1711)

<a id="rule-22734dae6ae98"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （`len(paged_kv_last_page_len_buf)` 不等于 `self._fixed_batch_size`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1715)

<a id="rule-ecae3fd720e93"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （以下条件不成立（`torch.is_tensor(paged_kv_indices_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1702)

<a id="rule-3628224bf2e7f"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （以下条件不成立（`torch.is_tensor(paged_kv_indptr_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1698)

<a id="rule-ab1110cce1ec0"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （以下条件不成立（`torch.is_tensor(paged_kv_last_page_len_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1706)

<a id="rule-254fbc525e17f"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （以下条件不成立（`torch.is_tensor(qo_indptr_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1694)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
