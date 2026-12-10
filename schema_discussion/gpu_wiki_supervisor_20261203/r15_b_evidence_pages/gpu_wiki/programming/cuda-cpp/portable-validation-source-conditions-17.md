# PORTABLE · 输入与测试条件（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e1b24a8e303ae"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<2>(pt)` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L659)

<a id="rule-16edbcbe3f78d"></a> `CuTe_core / PackedTupleGet`。测试要求 `cute::get<2>(pt)` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L671)

<a id="rule-0562348c16927"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<2>(pt)` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L627)

<a id="rule-873cc37d86441"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<2>(pt)` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L641)

<a id="rule-25d041a1d9dda"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<2>(pt)` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L659)

<a id="rule-51a2a5ae2e128"></a> `CuTe_core / PackedTuple2Get`。测试要求 `cute::get<2>(pt)` 等于 `Nonempty{3.25f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L671)

<a id="rule-50df67ee4cc23"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L157)

<a id="rule-d9a891afd12ed"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L230)

<a id="rule-8d9446f0a647a"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x64`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L304)

<a id="rule-1346a810892e0"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x64`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L378)

<a id="rule-d3b71deaf23ad"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x8`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L452)

<a id="rule-9116afd4d99fd"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x32_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L534)

<a id="rule-59216a080c184"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x29_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L618)

<a id="rule-b0395340158b0"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_120x4_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L702)

<a id="rule-415f0fb34b0b5"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_48x29_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L786)

<a id="rule-02cad817b3cc7"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L157)

<a id="rule-5aaf8dbadb3dd"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L230)

<a id="rule-5c335edafab69"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x64`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L304)

<a id="rule-502526c711321"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x64`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L378)

<a id="rule-6ec8e50ce7964"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x8`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L452)

<a id="rule-7dc9c30d15013"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x32_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L534)

<a id="rule-9369afa81a2f4"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x29_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L618)

<a id="rule-ab46359db0ded"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_120x4_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L702)

<a id="rule-83c031ace1fd7"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_48x29_transpose4x4`。测试要求 `expected` 等于 `got`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L786)

<a id="rule-9fb6aef6d3785"></a> `PredicateVector / Basic`。测试要求 `input.host_data(word)` 等于 `output.host_data(word)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L120)

<a id="rule-4f1972eb2308a"></a> `PredicateVector / Basic`。测试要求 `input.host_data(word)` 等于 `output.host_data(word)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L120)

<a id="rule-d79dc87c0ce28"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L246)

<a id="rule-2c68dea5bd138"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L246)

<a id="rule-d02d6bfa3079b"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L132)

<a id="rule-21e6232e255c4"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L138)

<a id="rule-70ef9f30690bf"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L144)

<a id="rule-e201200cc1953"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L150)

<a id="rule-c85a799514904"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L156)

<a id="rule-03fc3c140050d"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L162)

<a id="rule-86f836a05859b"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L168)

<a id="rule-4c342ba354997"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L180)

<a id="rule-a267b7cecf78f"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L186)

<a id="rule-57dd7bb03da15"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L204)

<a id="rule-b9285a73e9171"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L132)

<a id="rule-af69fa426acad"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L138)

<a id="rule-5ba27bcf86a48"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L144)

<a id="rule-3357c54323b63"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L150)

<a id="rule-9fccfb56e9607"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L156)

<a id="rule-2a172f4460655"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L162)

<a id="rule-e2cec3bd63e00"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L168)

<a id="rule-965480496418d"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L180)

<a id="rule-2cdb449676ffc"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L186)

<a id="rule-7b78fb46a1acf"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L204)

<a id="rule-875f9fba89785"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L174)

<a id="rule-1418798e89294"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L192)

<a id="rule-d5f5d832db6f7"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L210)

<a id="rule-5f0186d8781ae"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L228)

<a id="rule-a3565278e2223"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L174)

<a id="rule-5030144c860fc"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L192)

<a id="rule-9a000dc246c17"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L210)

<a id="rule-62b08534618d5"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L228)

<a id="rule-0fb2192a34cde"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L198)

<a id="rule-7218606052019"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L216)

<a id="rule-5909ddf7e590b"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L234)

<a id="rule-0a943471c4ac3"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L198)

<a id="rule-a9a8a1c6be82f"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L216)

<a id="rule-4318744b1c355"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L234)

<a id="rule-22818d02fdd48"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L222)

<a id="rule-834cee6019d95"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L240)

<a id="rule-e10c0b033f740"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L222)

<a id="rule-087c30deb5788"></a> `PredicateVector / Count`。测试要求 `int(PredicateVector::kWordCount)` 等于 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L240)

<a id="rule-1fe34c3528533"></a> `FUnction / maximum_half_device`。测试要求 `out.host_data()[0]` 等于 `2.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L565)

<a id="rule-c46358098f2fb"></a> `FUnction / maximum_half_device`。测试要求 `out.host_data()[0]` 等于 `2.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L565)

<a id="rule-34f72d05db027"></a> `Functional / maximum_half_host_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L526)

<a id="rule-4ea7be001deee"></a> `Functional / maximum_half_host_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L528)

<a id="rule-a1632c8679894"></a> `Functional / maximum_half_host_dont_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L539)

<a id="rule-2f4dab2181c4a"></a> `Functional / maximum_half_host_dont_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L541)

<a id="rule-6b398e45ee5c9"></a> `Functional / maximum_half_host_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L526)

<a id="rule-49b4445389549"></a> `Functional / maximum_half_host_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L528)

<a id="rule-5e12c606f0fcc"></a> `Functional / maximum_half_host_dont_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L539)

<a id="rule-670aa059c8672"></a> `Functional / maximum_half_host_dont_propagate_NaN`。测试要求 `result` 等于 `y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L541)

<a id="rule-dc1cac8bd1c10"></a> `complex / real_and_imag_with_custom_types`。测试要求 `x_i` 等于 `FakeReal::make_FakeReal(0)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L347)

<a id="rule-30b4ecdf7c6e4"></a> `complex / real_and_imag_with_custom_types`。测试要求 `x_i` 等于 `FakeReal::make_FakeReal(0)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L346)

<a id="rule-082ea7e8cb8e2"></a> `complex / real_and_imag_with_custom_types`。测试要求 `x_i` 等于 `FakeReal::make_FakeReal(0)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L347)

<a id="rule-f5f780ce67f45"></a> `complex / real_and_imag_with_custom_types`。测试要求 `x_r` 等于 `FakeReal::make_FakeReal(42)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L344)

<a id="rule-f04d7145e781d"></a> `complex / real_and_imag_with_custom_types`。测试要求 `x_r` 等于 `FakeReal::make_FakeReal(42)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L343)

<a id="rule-546405e4d237d"></a> `complex / real_and_imag_with_custom_types`。测试要求 `x_r` 等于 `FakeReal::make_FakeReal(42)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L344)

<a id="rule-5566398304c2c"></a> `complex / real_and_imag_with_custom_types`。测试要求 `z_i` 等于 `FakeReal::make_FakeReal(4)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L357)

<a id="rule-ae6e772216631"></a> `complex / real_and_imag_with_custom_types`。测试要求 `z_i` 等于 `FakeReal::make_FakeReal(4)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L356)

<a id="rule-de7c2d4e5f012"></a> `complex / real_and_imag_with_custom_types`。测试要求 `z_i` 等于 `FakeReal::make_FakeReal(4)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L357)

<a id="rule-4f29e1349fc4e"></a> `complex / real_and_imag_with_custom_types`。测试要求 `z_r` 等于 `FakeReal::make_FakeReal(3)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L354)

<a id="rule-ba42a86e48b97"></a> `complex / real_and_imag_with_custom_types`。测试要求 `z_r` 等于 `FakeReal::make_FakeReal(3)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L353)

<a id="rule-01aede264bd4b"></a> `complex / real_and_imag_with_custom_types`。测试要求 `z_r` 等于 `FakeReal::make_FakeReal(3)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L354)

<a id="rule-ab499d4f3abf7"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage2`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L208)

<a id="rule-bf58506827518"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage5`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L217)

<a id="rule-f6d2007d6b792"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage10`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L226)

<a id="rule-d03a3e83f51cf"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage2`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L235)

<a id="rule-5ec5f500e8c46"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage5`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L244)

<a id="rule-7ebd1e8a9c253"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage10`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L253)

<a id="rule-9bf9957548337"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage2`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L262)

<a id="rule-4e4295f067c46"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage7`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L271)

<a id="rule-e76906f752269"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage10`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L280)

<a id="rule-97037eae4ee89"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage2`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L289)

<a id="rule-8d4a8b1336187"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage7`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L298)

<a id="rule-7b259bc0da2c1"></a> `SM90_Verify_PipelineAsync / Cluster4x1_Stage2`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L307)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
