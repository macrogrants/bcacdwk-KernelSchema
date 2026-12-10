# PORTABLE primitives · 复合类型与条件选择（16）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-f3a072bea96f2ce"></a> `Detail`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [原特化第 l00363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00363)

<a id="pred-b8dc1968bb501fd"></a> `Detail`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [原特化第 l00520 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00520)

<a id="pred-f998e8c0d48f335"></a> `Detail`。旧版生成头的源码视图 生效时，`ThreadAccessShape::kContiguous` 可被 `4` 整除。 [原特化第 l00653 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00653)

<a id="pred-7fb9e329b94fbe9"></a> `Detail`。旧版生成头的源码视图 生效时，`kAccessWidth * kElementsPerAccess` 最大为 `Shape::kColumn`。 [原特化第 l00202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/output__tile__thread__map_8h_source.html#l00202)

<a id="pred-ca98b40289fbffe"></a> `Detail`。旧版生成头的源码视图 生效时，`kIterationsColumn` 必须大于 `0`。 [原特化第 l00203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/output__tile__thread__map_8h_source.html#l00203)

<a id="pred-5dca5e4397c40fa"></a> `Detail`。旧版生成头的源码视图 生效时，`kIterationsRow` 必须大于 `0`。 [原特化第 l00204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/output__tile__thread__map_8h_source.html#l00204)

<a id="pred-5235629c2cb4689"></a> `Detail`。旧版生成头的源码视图 生效时，`sizeof_bits<Element_>::value * ThreadMap::kElementsPerAccess` 必须等于 `kAccessSizeInBits`。 [原特化第 l00084 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00084)

<a id="pred-f487713aed9570f"></a> `Detail`。旧版生成头的源码视图 生效时，`sizeof_bits<Element_>::value * ThreadMap::kElementsPerAccess` 必须等于 `kAccessSizeInBits`。 [原特化第 l00484 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00484)

<a id="pred-b2a86e4669e7cc8"></a> `Detail`。旧版生成头的源码视图 生效时，`sizeof_bits<Element_>::value * ThreadMap::kElementsPerAccess` 必须等于 `kAccessSizeInBits`。 [原特化第 l00091 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00091)

<a id="pred-66ddee94c9c9289"></a> `Detail`。旧版生成头的源码视图 生效时，`sizeof_bits<Element_>::value * ThreadMap::kElementsPerAccess` 必须等于 `kAccessSizeInBits`。 [原特化第 l00460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00460)

<a id="pred-8de8c4594b87f59"></a> `Detail`。旧版生成头的源码视图 生效时，同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [原特化第 l00089 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__volta__tensor__op_8h_source.html#l00089)

<a id="pred-3e2031e07e8d5de"></a> `Detail`。旧版生成头的源码视图 生效时，同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [原特化第 l00170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__volta__tensor__op_8h_source.html#l00170)

<a id="pred-7bb01670fb3c5d5"></a> `Detail`。旧版生成头的源码视图 生效时，同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [原特化第 l00069 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__simt_8h_source.html#l00069)

<a id="pred-192866196259c64"></a> `Detail`。旧版生成头的源码视图 生效时，同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [原特化第 l00070 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__tensor__op_8h_source.html#l00070)

<a id="pred-ff950198d6e2c64"></a> `Detail`。旧版生成头的源码视图 生效时，同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [原特化第 l00121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__tensor__op_8h_source.html#l00121)


<a id="pred-24dfdb0691541cc"></a> `DstVec`。此断言仅把非空字符串作为布尔条件，字符串地址转为真；其中的诊断文字本身没有阻止实例化。 [原特化第 34 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L34)

<a id="pred-60ce6c0134cf61b"></a> `ForwardCoordIterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 533 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/stride.hpp#L533)

<a id="pred-056fe12ae83449b"></a> `ForwardCoordIterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L533)

<a id="pred-26c2583ddaafcbf"></a> `GemvBatchedStridedEpilogueScaling`。旧版生成头的源码视图 生效时，`FragmentCD::kElements` 必须等于 `FragmentAccumulator::kElements`。 [原特化第 l00066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemv__batched__strided_8h_source.html#l00066)

<a id="pred-ad0a9d90a82314b"></a> `MakeTensor::operator()`。条件分支 (has_dereference<Arg0>::value)，前项的 else 分支 生效时，参数包中的元素按折叠运算逐项检查 `(is_static<Arg0>::value && ... && is_static<Args>::value)`。 [原特化第 370 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_impl.hpp#L370)

<a id="pred-f605c5a04786e99"></a> `MakeTensor::operator()`。条件分支 (has_dereference<Arg0>::value)，前项的 else 分支 生效时，参数包中的元素按折叠运算逐项检查 `(is_static<Arg0>::value && ... && is_static<Args>::value)`。 [原特化第 370 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L370)

<a id="pred-ca40fc8d474906f"></a> `Matrix`。旧版生成头的源码视图 生效时，`Layout::kRank` 必须等于 `2`。 [原特化第 l00051 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/thread_2matrix_8h_source.html#l00051)

<a id="pred-864d21b3b000421"></a> `MixedCommArgs::MixedCommArgs`。条件分支 (is_opt_waits_mode(mode))，前项的 else 分支，条件分支 (is_opt_bytes1_mode(mode))，前项的 else 分支 生效时，调用判定 `is_opt_bytes2_mode` 的结果须为真；判定实参 `mode`。 [原特化第 357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L357)

<a id="pred-332a38b7952aa9d"></a> `PitchLinear2DThreadTileStripminedThreadMap`。旧版生成头的源码视图 生效时，`kElementsPerAccess` 可被 `4` 整除。 [原特化第 l00648 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00648)

<a id="pred-2af41afafd9f14b"></a> `PitchLinearTilePolicyStripminedThreadContiguous`。旧版生成头的源码视图 生效时，`(Shape::kContiguous % (Threads * ElementsPerAccess))` 必须等于 `0`。 [原特化第 l00142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00142)

<a id="pred-cca2354ee573410"></a> `PitchLinearTilePolicyStripminedThreadStrided`。旧版生成头的源码视图 生效时，`Shape::kStrided` 可被 `Threads` 整除。 [原特化第 l00170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00170)

<a id="pred-bf54d1d16002f52"></a> `PredicateVector`。旧版生成头的源码视图 生效时，`kPredicateStart + kPredicatesPerByte` 最大为 `8`。 [原特化第 l00119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicate__vector_8h_source.html#l00119)

<a id="pred-5f1c02b34b5782c"></a> `PredicateVector`。旧版生成头的源码视图 生效时，`kPredicatesPerByte` 最大为 `8`。 [原特化第 l00117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicate__vector_8h_source.html#l00117)

<a id="pred-5085ab74b9b237d"></a> `PredicatedTileAccessIterator`。旧版生成头的源码视图 生效时，`ThreadMap::kElementsPerAccess` 可被 `AccessType::kElements` 整除。 [原特化第 l00101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00101)

<a id="pred-7a5141cb7938bd0"></a> `PredicatedTileAccessIterator`。旧版生成头的源码视图 生效时，`kPredicateWordCount` 最大为 `4`。 [原特化第 l00116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00116)

<a id="pred-dc96f8bbd5fceb3"></a> `PredicatedTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00077 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00077)

<a id="pred-e6b42de3a8a207a"></a> `PredicatedTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00513 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00513)

<a id="pred-91f7d4912a8c3ab"></a> `PredicatedTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00689 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00689)

<a id="pred-c06b9790e34108f"></a> `PredicatedTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00868)

<a id="pred-74aebca0d2cf975"></a> `PredicatedTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l01047 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l01047)

<a id="pred-ef7e45422dcbaff"></a> `PredicatedTileAccessIterator2dThreadTile`。旧版生成头的源码视图 生效时，`kPredicateWordCount` 最大为 `4`。 [原特化第 l00108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator__2dthreadtile_8h_source.html#l00108)

<a id="pred-ce314f278c7e99a"></a> `PredicatedTileAccessIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00077 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator__2dthreadtile_8h_source.html#l00077)

<a id="pred-33228710d1bb312"></a> `PredicatedTileAccessIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00496 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator__2dthreadtile_8h_source.html#l00496)

<a id="pred-d45534232888e88"></a> `PredicatedTileAccessIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00670 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator__2dthreadtile_8h_source.html#l00670)

<a id="pred-645d7d83873bb25"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transform_2threadblock_2predicated__tile__iterator_8h_source.html#l00149)

<a id="pred-a25a11cd5e5b375"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00376 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transform_2threadblock_2predicated__tile__iterator_8h_source.html#l00376)

<a id="pred-8226a7cf9e8d614"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00569 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transform_2threadblock_2predicated__tile__iterator_8h_source.html#l00569)

<a id="pred-4c8437a77499812"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00760 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transform_2threadblock_2predicated__tile__iterator_8h_source.html#l00760)

<a id="pred-717645572f131f1"></a> `PredicatedTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00941 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transform_2threadblock_2predicated__tile__iterator_8h_source.html#l00941)

<a id="pred-1c7ed1a79dd50d0"></a> `PredicatedTileIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__iterator__2dthreadtile_8h_source.html#l00147)

<a id="pred-96c8f7923028197"></a> `PredicatedTileIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__iterator__2dthreadtile_8h_source.html#l00393)

<a id="pred-d5bbbb3ee9fc3fb"></a> `PredicatedTileIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00587 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__iterator__2dthreadtile_8h_source.html#l00587)

<a id="pred-e177696a0600abf"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00064 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00064)

<a id="pred-895716c1d13c40e"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00239)

<a id="pred-4bb88ab6c19f277"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00336 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00336)

<a id="pred-5c36909181b7085"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00432 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00432)

<a id="pred-53908a44326775b"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00624 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00624)

<a id="pred-1aca24c1b55f2e9"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__tensor__op_8h_source.html#l00720)

<a id="pred-9d8564b52badf3e"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00064 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__pitch__linear_8h_source.html#l00064)

<a id="pred-4a39dc6e637ee07"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__pitch__linear_8h_source.html#l00210)

<a id="pred-ca4b62b7b3931d4"></a> `RegularTileAccessIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00307 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__pitch__linear_8h_source.html#l00307)

<a id="pred-5ea0f43893c1cac"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00058 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00058)

<a id="pred-a1515855fcc0f24"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00214)

<a id="pred-cb3dada2bb075c9"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00335)

<a id="pred-6eb2b1887be1c6f"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00456 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00456)

<a id="pred-08e131401080349"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00605 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00605)

<a id="pred-3a4c1630464144c"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [原特化第 l00713 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__tensor__op_8h_source.html#l00713)

<a id="pred-780428c32fff4a0"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kAdvanceRank` 必须等于 `0`）；（`kAdvanceRank` 必须等于 `1`）。 [原特化第 l00078 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear_8h_source.html#l00078)

<a id="pred-64e613296efb5b5"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kAdvanceRank` 必须等于 `0`）；（`kAdvanceRank` 必须等于 `1`）。 [原特化第 l00274 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear_8h_source.html#l00274)

<a id="pred-b79b3211ce3668c"></a> `RegularTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kAdvanceRank` 必须等于 `0`）；（`kAdvanceRank` 必须等于 `1`）。 [原特化第 l00395 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear_8h_source.html#l00395)

<a id="pred-9e5d6aa847cd5dd"></a> `RegularTileIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`kAdvanceRank` 必须等于 `0`）；（`kAdvanceRank` 必须等于 `1`）。 [原特化第 l00088 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear__2dthreadtile_8h_source.html#l00088)

<a id="pred-dbd595e1e1b02d8"></a> `RegularTileIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`kAdvanceRank` 必须等于 `0`）；（`kAdvanceRank` 必须等于 `1`）。 [原特化第 l00288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear__2dthreadtile_8h_source.html#l00288)

<a id="pred-96031441ab6bc0a"></a> `RegularTileIterator2dThreadTile`。旧版生成头的源码视图 生效时，以下任选一项：（`kAdvanceRank` 必须等于 `0`）；（`kAdvanceRank` 必须等于 `1`）。 [原特化第 l00412 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear__2dthreadtile_8h_source.html#l00412)

<a id="pred-1fabb15851aee45"></a> `SimtPolicy`。旧版生成头的源码视图 生效时，`WarpShape::kM` 可被 `MmaSimtPolicy::WarpShape::kRow` 整除。 [原特化第 l00066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/simt__policy_8h_source.html#l00066)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
