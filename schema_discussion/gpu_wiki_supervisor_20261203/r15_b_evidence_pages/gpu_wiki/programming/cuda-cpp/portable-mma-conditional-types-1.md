# PORTABLE mma · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-094d8b3b6ea5dca"></a> `DefaultMma`。旧版生成头的源码视图 生效时，`kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [原特化第 l00246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma_8h_source.html#l00246)

<a id="pred-167769cb83dae68"></a> `DefaultMma`。旧版生成头的源码视图 生效时，`kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [原特化第 l00249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma_8h_source.html#l00249)

<a id="pred-7cd20a9aadc52f9"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__wmma_8h_source.html#l00109)

<a id="pred-e059b2fe15b5b39"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__wmma_8h_source.html#l00266)

<a id="pred-b348cf27dfb6b83"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00436 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__wmma_8h_source.html#l00436)

<a id="pred-ac2518098d79b12"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00599 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__wmma_8h_source.html#l00599)

<a id="pred-fd69dee8a3a6f3b"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00128)

<a id="pred-3ff042235f7a1ba"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00284)

<a id="pred-c6d5ad556161ca2"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00450)

<a id="pred-6075ebf0ffe469b"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00612 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00612)

<a id="pred-432cbb9c7b4aaba"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00771 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00771)

<a id="pred-e5ffc922b7b0e20"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00925 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00925)

<a id="pred-e3d8d2dadc8f797"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l01088 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l01088)

<a id="pred-46f36b1b37ac693"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l01247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l01247)

<a id="pred-df40b7f8327b9b8"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l00194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00194)

<a id="pred-ad02d13c8c9df3e"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l00356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00356)

<a id="pred-afe90510811b907"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l00519 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00519)

<a id="pred-70cb219b07991b5"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l00681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00681)

<a id="pred-af6de62ebc7c25e"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l00836 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00836)

<a id="pred-6382031c52fe16e"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l00996 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00996)

<a id="pred-b5b56faac323991"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l01155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l01155)

<a id="pred-da477c6f65feb23"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [原特化第 l01315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l01315)

<a id="pred-a212956d9b1b853"></a> `Detail`。旧版生成头的源码视图 生效时，同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [原特化第 l00072 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__wmma__tensor__op_8h_source.html#l00072)

<a id="pred-f9ba18137a1b31b"></a> `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_A`。条件分支 (has_dereference<FrgTypeA>::value) 生效时，（（`ValTypeA`、`typename remove_cvref_t<ATensor>::value_type` 必须满足“类型相同”）或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `8`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `8`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `6`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `4`））））或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `4`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `4`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `3`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `2`）））。 [原特化第 156 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L156)

<a id="pred-e60c28a83fdfe86"></a> `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_A`。条件分支 (has_dereference<FrgTypeA>::value) 生效时，（（`ValTypeA`、`typename remove_cvref_t<ATensor>::value_type` 必须满足“类型相同”）或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `8`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `8`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `6`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `4`））））或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `4`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `4`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `3`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `2`）））。 [原特化第 156 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_atom.hpp#L156)

<a id="pred-5bcde3835261ae0"></a> `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_A`。条件分支 (has_dereference<FrgTypeA>::value) 生效时，（（`ValTypeA`、`typename remove_cvref_t<ATensor>::value_type` 必须满足“类型相同”）或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `8`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `8`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `6`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `4`））））或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `4`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `4`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `3`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `2`）））。 [原特化第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L156)

<a id="pred-8e5d6383d423e5d"></a> `MmaComplexTensorOp`。旧版生成头的源码视图 生效时，`FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * Policy::Operator::FragmentC::kElements`。 [原特化第 l00216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__complex__tensor__op_8h_source.html#l00216)

<a id="pred-0876266f7ff844e"></a> `MmaComplexTensorOp`。旧版生成头的源码视图 生效时，`MmaOperandA::kElements` 必须等于 `1`。 [原特化第 l00252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__complex__tensor__op_8h_source.html#l00252)

<a id="pred-dd4b9197712401e"></a> `MmaComplexTensorOp`。旧版生成头的源码视图 生效时，`MmaOperandB::kElements` 必须等于 `1`。 [原特化第 l00256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__complex__tensor__op_8h_source.html#l00256)

<a id="pred-0e2344ad9671707"></a> `MmaComplexTensorOp`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `Policy::Operator::Shape::kM` 整除）；（`Shape::kN` 可被 `Policy::Operator::Shape::kN` 整除）。 [原特化第 l00191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__complex__tensor__op_8h_source.html#l00191)

<a id="pred-ce4ad55ea98b11a"></a> `MmaPipelined`。旧版生成头的源码视图 生效时，`Base::kStages` 必须等于 `2`。 [原特化第 l00122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__pipelined_8h_source.html#l00122)

<a id="pred-91216ae2bb343b7"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l00331 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00331)

<a id="pred-76b48eee24de307"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l00534 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00534)

<a id="pred-33bc553e34632fd"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l00746 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00746)

<a id="pred-a6af97622b2a2ba"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l01198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l01198)

<a id="pred-c1afec447fdd2a8"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00128)

<a id="pred-b1c99fba0b2ece2"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00533)

<a id="pred-a9bd72e5162b882"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00745 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00745)

<a id="pred-309927dc25cd38c"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00972 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00972)

<a id="pred-f4ca5be2f46fed1"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l00332 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00332)

<a id="pred-1120a4ffe787149"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l00536 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00536)

<a id="pred-793f0468525374c"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l00748 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00748)

<a id="pred-c9ab0b4c3415fd8"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [原特化第 l01199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l01199)

<a id="pred-6f2fb69acc32707"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [原特化第 l00326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00326)

<a id="pred-6d280697736e281"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [原特化第 l01193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l01193)

<a id="pred-156491f71a41de2"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 必须大于 `0`。 [原特化第 l00127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00127)

<a id="pred-5682cf2e1dac05f"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 必须大于 `0`。 [原特化第 l00330 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00330)

<a id="pred-aee96a30b226fc9"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 必须大于 `0`。 [原特化第 l00532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00532)

<a id="pred-49f461366df2828"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 必须大于 `0`。 [原特化第 l00744 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00744)

<a id="pred-d571d458ee4f8d5"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 必须大于 `0`。 [原特化第 l00971 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00971)

<a id="pred-e2a6f4f0c8a9480"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kColumn` 必须大于 `0`。 [原特化第 l01197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l01197)

<a id="pred-19ab0f23a1d198f"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00129)

<a id="pred-78d80d5d72807a8"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00535 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00535)

<a id="pred-6f905a04ae9eabb"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00747 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00747)

<a id="pred-336a61306dd5cd0"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [原特化第 l00973 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00973)

<a id="pred-882be446945c9c4"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [原特化第 l00123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00123)

<a id="pred-0e3d8a4f1c2b39d"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [原特化第 l00967 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00967)

<a id="pred-39598cb8b3354c1"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 必须大于 `0`。 [原特化第 l00126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00126)

<a id="pred-3adeb28197115fd"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 必须大于 `0`。 [原特化第 l00329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00329)

<a id="pred-b21588c2edc9fde"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 必须大于 `0`。 [原特化第 l00531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00531)

<a id="pred-9e0df284f9ada72"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 必须大于 `0`。 [原特化第 l00743 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00743)

<a id="pred-b7387d2066c8103"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 必须大于 `0`。 [原特化第 l00970 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00970)

<a id="pred-44c0b717c961514"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`Shape::kRow` 必须大于 `0`。 [原特化第 l01196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l01196)

<a id="pred-6fcbcbfa7d55fc4"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [原特化第 l00340 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00340)

<a id="pred-8c4b9eab80e6cac"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除。 [原特化第 l00137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00137)

<a id="pred-52e1796f74dca18"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [原特化第 l00527 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00527)

<a id="pred-d97c99616a24747"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [原特化第 l00739 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00739)

<a id="pred-0dfd72abcd60bbe"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，同时满足：（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）；（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kK` 整除）。 [原特化第 l01207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l01207)

<a id="pred-5a2553cdfb4f1bb"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kK` 整除）。 [原特化第 l00981 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00981)

<a id="pred-f5e99d8f8de2601"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [原特化第 l00544 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00544)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
