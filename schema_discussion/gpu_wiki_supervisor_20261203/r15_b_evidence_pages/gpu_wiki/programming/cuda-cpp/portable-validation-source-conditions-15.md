# PORTABLE · 输入与测试条件（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d3750845c0954"></a> `SM50_Device_Gemv_f64n_f64_f64_simt_f64 / ColumnMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L583)

<a id="rule-3a8b6056c32ce"></a> `SM50_Device_Gemv_f16n_f16_f16_simt_f32 / RowMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L431)

<a id="rule-992c916ea635e"></a> `SM50_Device_Gemv_f32n_f32_f32_simt_f32 / RowMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L462)

<a id="rule-4500da97b9837"></a> `SM50_Device_Gemv_f64n_f64_f64_simt_f64 / RowMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L493)

<a id="rule-ed7f76188a207"></a> `SM50_Device_Gemv_f16n_f16_f16_simt_f32 / ColumnMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L523)

<a id="rule-286a672e8c43a"></a> `SM50_Device_Gemv_f32n_f32_f32_simt_f32 / ColumnMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L553)

<a id="rule-23b018f82b6be"></a> `SM50_Device_Gemv_f64n_f64_f64_simt_f64 / ColumnMajorA`。测试驱动 `test::gemm::TestAllGemv<Gemv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L583)

<a id="rule-5a875168a0e66"></a> `GenericLayout / ColumnMajor`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L89)

<a id="rule-e0625efe035fc"></a> `GenericLayout / RowMajor`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L99)

<a id="rule-4ea69e7cefc09"></a> `GenericLayout / RowMajorTensorOpMultiplicandCrosswise`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L119)

<a id="rule-b9d11bfcbbaf7"></a> `GenericLayout / ColumnMajorTensorOpMultiplicandCongruous`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L137)

<a id="rule-bc73a135b2055"></a> `GenericLayout / ColumnMajor`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L89)

<a id="rule-a9dc2df594a77"></a> `GenericLayout / RowMajor`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L99)

<a id="rule-3967bc8c5686b"></a> `GenericLayout / RowMajorTensorOpMultiplicandCrosswise`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L119)

<a id="rule-87aa31f465678"></a> `GenericLayout / ColumnMajorTensorOpMultiplicandCongruous`。测试要求 `testbed.run()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L137)

<a id="rule-ca3e6e46de2f7"></a> `Reduction_ReduceSplitK / f32_f32_f32_1_1x32`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L276)

<a id="rule-bd7af4b29103b"></a> `Reduction_ReduceSplitK / f32_f32_f32_2_4x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L312)

<a id="rule-63d37aff0b33e"></a> `Reduction_ReduceSplitK / f32_f32_f16_2_4x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L348)

<a id="rule-4b52c37d92aab"></a> `Reduction_ReduceSplitK / f32_f32_f16_8_4x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L384)

<a id="rule-667c8927343b3"></a> `Reduction_ReduceSplitK / f32_f32_f32_1_1x32`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L276)

<a id="rule-c1fc42f84fcdb"></a> `Reduction_ReduceSplitK / f32_f32_f32_2_4x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L312)

<a id="rule-8f031514fc0b3"></a> `Reduction_ReduceSplitK / f32_f32_f16_2_4x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L348)

<a id="rule-7c77555bf9371"></a> `Reduction_ReduceSplitK / f32_f32_f16_8_4x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L384)

<a id="rule-7f6d6f278d912"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<0>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L645)

<a id="rule-43d5307a74d13"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<0>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L645)

<a id="rule-57b888abc1603"></a> `CuTe_core / PackedTuple2Get`。测试要求 `(cute::get<0>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L645)

<a id="rule-7bb725095278a"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<0>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L675)

<a id="rule-387202b772cab"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<0>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L675)

<a id="rule-077f1b2f303c7"></a> `CuTe_core / PackedTuple2Get`。测试要求 `(cute::get<0>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L675)

<a id="rule-5cc43ef488548"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<1>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `2.5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L646)

<a id="rule-448587e1f0b49"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<1>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `2.5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L646)

<a id="rule-d7275efc7d85e"></a> `CuTe_core / PackedTuple2Get`。测试要求 `(cute::get<1>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `2.5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L646)

<a id="rule-88a7aa5a26e35"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<1>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L676)

<a id="rule-5d11e4a45e958"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<1>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L676)

<a id="rule-a81701c7197a5"></a> `CuTe_core / PackedTuple2Get`。测试要求 `(cute::get<1>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L676)

<a id="rule-b0b8c86bc37ed"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<2>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L647)

<a id="rule-3a1ac0650e237"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<2>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L647)

<a id="rule-1736248d92517"></a> `CuTe_core / PackedTuple2Get`。测试要求 `(cute::get<2>(tuple_type{1, 2.5, Nonempty{3.25f}}))` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L647)

<a id="rule-410215bdac72b"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<2>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L677)

<a id="rule-9b07e28c189d2"></a> `CuTe_core / PackedTupleGet`。测试要求 `(cute::get<2>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L677)

<a id="rule-b63b49b2eb8a2"></a> `CuTe_core / PackedTuple2Get`。测试要求 `(cute::get<2>(tuple_type{1, Empty<0>{}, Nonempty{3.25f}}))` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L677)

<a id="rule-7091942d51721"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L572)

<a id="rule-dc557039bb3b0"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L582)

<a id="rule-6bc4acaf789d0"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L625)

<a id="rule-0306e3d335b43"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L639)

<a id="rule-a2efbc845580e"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L657)

<a id="rule-832ab4d83bb6b"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L669)

<a id="rule-4c362f56b3d93"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L572)

<a id="rule-906e9b93fcdd1"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L582)

<a id="rule-4d4c9b53c6f2b"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L625)

<a id="rule-f98bd18209485"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L639)

<a id="rule-bdd72bcfb38ef"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L657)

<a id="rule-99063c94450d6"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L669)

<a id="rule-96ce109e7023e"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L572)

<a id="rule-03bc0956d67b3"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L582)

<a id="rule-9ddb2c1cfc52f"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L625)

<a id="rule-074982b946574"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L639)

<a id="rule-693d7481fce7e"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L657)

<a id="rule-bdcfe131f65f1"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L669)

<a id="rule-b696ac8e77604"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L574)

<a id="rule-8d664e111a6b3"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L574)

<a id="rule-8a50374de2994"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L574)

<a id="rule-1966adc40fdf8"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L535)

<a id="rule-5fecb5607c5f8"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L542)

<a id="rule-e6c4a4442a6f2"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L630)

<a id="rule-f14d4cafe3689"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L662)

<a id="rule-6e9fc853364f5"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L535)

<a id="rule-a799e03f756fc"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L542)

<a id="rule-d93b01f4229e3"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L630)

<a id="rule-bac45d519e342"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L662)

<a id="rule-ec34078e0e4c8"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L535)

<a id="rule-dd88c4983fd94"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L542)

<a id="rule-26322ba69251e"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L630)

<a id="rule-2c96852e56869"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `42`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L662)

<a id="rule-a21c24f2ba40a"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `43`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L537)

<a id="rule-38cf63f619492"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `43`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L537)

<a id="rule-cea0c7c853f5c"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `43`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L537)

<a id="rule-7324373a96845"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L599)

<a id="rule-877510f2e9e05"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L607)

<a id="rule-04d898f9a75f6"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L599)

<a id="rule-69e71acf808d4"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L607)

<a id="rule-75a4e9fec8469"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L599)

<a id="rule-1869038258b0c"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L607)

<a id="rule-ced17f2ea515b"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L554)

<a id="rule-8e2b79b738668"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L559)

<a id="rule-ebd1d10d8ce8f"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L554)

<a id="rule-f1992c3ae2cd5"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<0>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L559)

<a id="rule-d3bd0333e21c1"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L554)

<a id="rule-852a058dfed33"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<0>(pt)` 等于 `pt_test::Empty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L559)

<a id="rule-e36ecb9598524"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `1.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L785)

<a id="rule-020184f5a93d2"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `1.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L791)

<a id="rule-ca5eed8938ae7"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `1.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L785)

<a id="rule-fa1a63216c042"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `1.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L791)

<a id="rule-664db88ba56d8"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `1.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L749)

<a id="rule-3b6260bd5828f"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `1.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L755)

<a id="rule-77a0c2eae1cd5"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `ConvertibleFromEmpty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L774)

<a id="rule-0c1e6e99c8cb6"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `ConvertibleFromEmpty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L779)

<a id="rule-5e55d87668a35"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `ConvertibleFromEmpty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L811)

<a id="rule-90db87e26b0ad"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `ConvertibleFromEmpty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L817)

<a id="rule-10afda4bdd625"></a> `CuTe_core / PackedTupleConvertingConstruction`。测试要求 `cute::get<0>(t)` 等于 `ConvertibleFromEmpty<0>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L774)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
