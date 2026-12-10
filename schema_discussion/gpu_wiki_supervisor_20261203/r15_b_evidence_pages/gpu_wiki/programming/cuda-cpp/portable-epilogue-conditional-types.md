# PORTABLE epilogue · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-3cd01ed3b3c81af"></a> `linear_combination_clamp`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 301 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L301)

<a id="pred-b679e9129b7796c"></a> `linear_combination_clamp`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_clamp.h#L301)

<a id="pred-6d1b2e900f07f00"></a> `linear_combination_clamp`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 301 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_clamp.h#L301)

<a id="pred-8bbdf5f0ef8fe4f"></a> `linear_combination_clamp`。此特化执行编译期谓词 `platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 301 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L301)

<a id="pred-a9458a2aa36bd34"></a> `DefaultEpilogueVoltaTensorOp`。旧版生成头的源码视图 生效时，`kSharedMemAlignment` 必须等于 `8`。 [原特化第 l00117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__epilogue__volta__tensor__op_8h_source.html#l00117)

<a id="pred-ebce4d1289c6e51"></a> `DirectEpilogueTensorOp`。旧版生成头的源码视图 生效时，`PartitionsK` 必须等于 `1`。 [原特化第 l00068 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/direct__epilogue__tensor__op_8h_source.html#l00068)

<a id="pred-524fd70a84bebc9"></a> `Epilogue`。旧版生成头的源码视图 生效时，`OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [原特化第 l00147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_8h_source.html#l00147)

<a id="pred-bfeec5a32891c3d"></a> `Epilogue`。旧版生成头的源码视图 生效时，`OutputTileIterator::kElementsPerAccess` 必须为真。 [原特化第 l00145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_8h_source.html#l00145)

<a id="pred-537a65bf6597d00"></a> `Epilogue`。旧版生成头的源码视图 生效时，`SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [原特化第 l00142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_8h_source.html#l00142)

<a id="pred-bf815520bd5b945"></a> `EpilogueWorkspace`。旧版生成头的源码视图 生效时，`FragmentC::kElements` 可被 `kElementsPerAccess` 整除。 [原特化第 l00086 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue__workspace_8h_source.html#l00086)

<a id="pred-7d9a5b4da565430"></a> `FastLinearCombinationClamp`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 500 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L500)

<a id="pred-768f74697828505"></a> `FastLinearCombinationClamp`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 500 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_clamp.h#L500)

<a id="pred-77b7119eb74c49f"></a> `FastLinearCombinationClamp`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 500 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_clamp.h#L500)

<a id="pred-8f6b828b16724d0"></a> `FastLinearCombinationClamp`。此特化执行编译期谓词 `platform::numeric_limits<ElementOutput>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 511 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L511)

<a id="pred-480ca64f16a268b"></a> `InterleavedEpilogue`。旧版生成头的源码视图 生效时，`OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [原特化第 l00130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/interleaved__epilogue_8h_source.html#l00130)

<a id="pred-c279998337468ab"></a> `InterleavedEpilogue`。旧版生成头的源码视图 生效时，`OutputTileIterator::kElementsPerAccess` 必须为真。 [原特化第 l00127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/interleaved__epilogue_8h_source.html#l00127)

<a id="pred-c5fcc095556357f"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，`ThreadMap::Iterations::kCluster` 必须大于 `0`。 [原特化第 l00086 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_2threadblock_2predicated__tile__iterator_8h_source.html#l00086)

<a id="pred-102ba6aaa471c4e"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，`ThreadMap::Iterations::kColumn` 必须大于 `0`。 [原特化第 l00087 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_2threadblock_2predicated__tile__iterator_8h_source.html#l00087)

<a id="pred-e3d48e51abf901e"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，`ThreadMap::Iterations::kGroup` 必须大于 `0`。 [原特化第 l00085 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_2threadblock_2predicated__tile__iterator_8h_source.html#l00085)

<a id="pred-ee36be24735521d"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，`ThreadMap::Iterations::kRow` 必须大于 `0`。 [原特化第 l00084 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_2threadblock_2predicated__tile__iterator_8h_source.html#l00084)

[返回PORTABLE epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
