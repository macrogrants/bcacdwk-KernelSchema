# PORTABLE gemm · 操作数、布局与 tile 的绑定（21）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-ba691b8b1c571fc5"></a> `TestbedRank2KUniversal`。A 元素采用 `typename RankK::ElementA`；累加元素采用 `typename RankK::ElementAccumulator`；C 元素采用 `typename RankK::ElementC`；计算元素采用 `typename RankK::RankKkernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，66 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L66-L69)

<a id="binding-f8d3342237124421"></a> `TestbedRank2KUniversal`。A 元素采用 `typename RankK::ElementA`；累加元素采用 `typename RankK::ElementAccumulator`；C 元素采用 `typename RankK::ElementC`；计算元素采用 `typename RankK::RankKkernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，66 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank_k_universal.h#L66-L69)

<a id="binding-56f1635342a5e597"></a> `TestbedRank2KUniversal`。A 元素采用 `typename RankK::ElementA`；累加元素采用 `typename RankK::ElementAccumulator`；C 元素采用 `typename RankK::ElementC`；计算元素采用 `typename RankK::RankKkernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，66 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank_k_universal.h#L66-L69)

<a id="binding-dd58ee6c1eaa1374"></a> `TestbedSanity`。单条指令形状采用 `typename MmaInstruction::Shape`；CTA tile采用 `typename MmaThreadBlock::Shape`；warp tile采用 `typename MmaWarp::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_sanity.h，118 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L118-L157)

<a id="binding-a05a73f8a75f3d09"></a> `TestbedSanity`。单条指令形状采用 `typename MmaInstruction::Shape`；CTA tile采用 `typename MmaThreadBlock::Shape`；warp tile采用 `typename MmaWarp::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_sanity.h，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L118-L157)

<a id="binding-6c7c77a4f169472e"></a> `::TestAllSparseGemm`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_sparse.h，450 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L450)

<a id="binding-938ce0e4e3260667"></a> `::TestAllSparseGemm`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_sparse.h，450 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L450)

<a id="binding-95be9379a66c4145"></a> `::TestAllSparseGemm`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_sparse.h，450 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L450)

<a id="binding-3b7b1bd89966a9c9"></a> `SparseTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_sparse.h，67 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L67-L71)

<a id="binding-23e097611a866e9a"></a> `SparseTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_sparse.h，67 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L67-L71)

<a id="binding-bab4109661217280"></a> `SparseTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_sparse.h，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L67-L71)

<a id="binding-38e562fe06fd2abf"></a> `::TestAllGemmSplitK`。计算元素采用 `typename Testbed::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_splitk.h，182 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_splitk.h#L182)

<a id="binding-381e98153cf215ea"></a> `::TestAllGemmSplitK`。计算元素采用 `typename Testbed::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_splitk.h，182 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_splitk.h#L182)

<a id="binding-f3a5f9ed99ddfe44"></a> `::TestAllGemmSplitK`。计算元素采用 `typename Testbed::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_splitk.h，182 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_splitk.h#L182)

<a id="binding-0f853dd8c5a1f8b0"></a> `TestbedSplitK`。计算元素采用 `typename Base::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_splitk.h，55 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_splitk.h#L55)

<a id="binding-d935781d018b8f3e"></a> `TestbedSplitK`。计算元素采用 `typename Base::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_splitk.h，55 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_splitk.h#L55)

<a id="binding-281061382727bba2"></a> `TestbedSplitK`。计算元素采用 `typename Base::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_splitk.h，55 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_splitk.h#L55)

<a id="binding-5ab861a874fa6e09"></a> `::TestAllSymmUniversal`。计算元素采用 `typename Symm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，534 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L534)

<a id="binding-9dd1a06206f5146b"></a> `::TestAllSymmUniversal`。计算元素采用 `typename Symm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，534 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L534)

<a id="binding-30b7fd2eb66420b8"></a> `::TestAllSymmUniversal`。计算元素采用 `typename Symm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，534 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L534)

<a id="binding-dfc7e6e16c028198"></a> `::TestsymmUniversal`。计算元素采用 `typename Symm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，471 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L471)

<a id="binding-0345089a3b79f334"></a> `::TestsymmUniversal`。计算元素采用 `typename Symm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，471 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L471)

<a id="binding-7fadcc0bba97da1a"></a> `::TestsymmUniversal`。计算元素采用 `typename Symm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，471 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L471)

<a id="binding-779a26e9d62f1ffc"></a> `TestbedSymmUniversal`。A 元素采用 `typename Symm::ElementA`；累加元素采用 `typename Symm::ElementAccumulator`；B 元素采用 `typename Symm::ElementB`；C 元素采用 `typename Symm::ElementC`；计算元素采用 `typename Symm::SymmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L67-L71)

<a id="binding-f50624201d0525bb"></a> `TestbedSymmUniversal`。A 元素采用 `typename Symm::ElementA`；累加元素采用 `typename Symm::ElementAccumulator`；B 元素采用 `typename Symm::ElementB`；C 元素采用 `typename Symm::ElementC`；计算元素采用 `typename Symm::SymmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_symm_universal.h#L67-L71)

<a id="binding-dc406ea7e709b433"></a> `TestbedSymmUniversal`。A 元素采用 `typename Symm::ElementA`；累加元素采用 `typename Symm::ElementAccumulator`；B 元素采用 `typename Symm::ElementB`；C 元素采用 `typename Symm::ElementC`；计算元素采用 `typename Symm::SymmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_symm_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_symm_universal.h#L67-L71)

<a id="binding-3297826105505f70"></a> `::TestAllTrmmUniversal`。计算元素采用 `typename Trmm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，551 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L551)

<a id="binding-fcfde3032bdf64e9"></a> `::TestAllTrmmUniversal`。计算元素采用 `typename Trmm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，551 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_trmm_universal.h#L551)

<a id="binding-04e76e1cb3f55103"></a> `::TestAllTrmmUniversal`。计算元素采用 `typename Trmm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，551 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_trmm_universal.h#L551)

<a id="binding-678b0e6b88c55b23"></a> `::TestTrmmUniversal`。计算元素采用 `typename Trmm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，495 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L495)

<a id="binding-5fe4cc80ee480c60"></a> `::TestTrmmUniversal`。计算元素采用 `typename Trmm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，495 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_trmm_universal.h#L495)

<a id="binding-56799d7131228011"></a> `::TestTrmmUniversal`。计算元素采用 `typename Trmm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，495 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_trmm_universal.h#L495)

<a id="binding-84acfa4db5d19869"></a> `TestbedTrmmUniversal`。A 元素采用 `typename Trmm::ElementA`；累加元素采用 `typename Trmm::ElementAccumulator`；B 元素采用 `typename Trmm::ElementB`；C 元素采用 `typename Trmm::ElementC`；计算元素采用 `typename Trmm::TrmmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，69 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L69-L73)

<a id="binding-1ec41246ee58ab34"></a> `TestbedTrmmUniversal`。A 元素采用 `typename Trmm::ElementA`；累加元素采用 `typename Trmm::ElementAccumulator`；B 元素采用 `typename Trmm::ElementB`；C 元素采用 `typename Trmm::ElementC`；计算元素采用 `typename Trmm::TrmmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，69 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_trmm_universal.h#L69-L73)

<a id="binding-e84e26fc0c913b3b"></a> `TestbedTrmmUniversal`。A 元素采用 `typename Trmm::ElementA`；累加元素采用 `typename Trmm::ElementAccumulator`；B 元素采用 `typename Trmm::ElementB`；C 元素采用 `typename Trmm::ElementC`；计算元素采用 `typename Trmm::TrmmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_trmm_universal.h，69 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_trmm_universal.h#L69-L73)

<a id="binding-c3e16ae75cbd1e88"></a> `::TestAllGemmUniversal`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，480 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L480)

<a id="binding-cb4020048ae9920f"></a> `::TestAllGemmUniversal`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，480 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L480)

<a id="binding-7b8503c2dbf8cf5c"></a> `::TestAllGemmUniversal`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，480 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L480)

<a id="binding-89e823542b881cd1"></a> `::TestGemmUniversal`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，405 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L405)

<a id="binding-52dc228cf7129149"></a> `::TestGemmUniversal`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，405 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L405)

<a id="binding-1c5a4267ef63d1c7"></a> `::TestGemmUniversal`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，405 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L405)

<a id="binding-df1377bcc43b74b8"></a> `TestbedUniversal`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_universal.h#L64-L68)

<a id="binding-60fac98c247f4c62"></a> `TestbedUniversal`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，64 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_universal.h#L64-L68)

<a id="binding-fbbeaeed172721ab"></a> `TestbedUniversal`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_universal.h，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L64-L68)

<a id="binding-2b9acf0d8404d604"></a> `::TestAllGemmWithAbsmax`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_with_absmax.h，576 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L576)

<a id="binding-3402e470c3f92d50"></a> `::TestAllGemmWithAbsmax`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_with_absmax.h，576 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L576)

<a id="binding-3d62f4890bb541f3"></a> `TestbedWithAmax`。累加元素采用 `typename Gemm::ElementAccumulator`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_with_absmax.h，77 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L77-L78)

<a id="binding-63c4e1e1793a2ee8"></a> `TestbedWithAmax`。累加元素采用 `typename Gemm::ElementAccumulator`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_with_absmax.h，77 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L77-L78)

<a id="binding-21214dce2db9a878"></a> `::batched_gemv_kernel_test`。A 元素采用 `ElementAB_`；累加元素采用 `ElementCD_`；B 元素采用 `ElementAB_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemv.h，74 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L74-L78)

<a id="binding-54ee15e322a2fa55"></a> `::batched_gemv_kernel_test`。A 元素采用 `ElementAB_`；累加元素采用 `ElementCD_`；B 元素采用 `ElementAB_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemv.h，74 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L74-L78)

<a id="binding-9e82171c4f29ac0a"></a> `::batched_gemv_threadblock_test`。A 元素采用 `ElementAB_`；B 元素采用 `ElementAB_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [batched_gemv.cu，117 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L117-L119)

<a id="binding-8bac1d4c8a44ea6b"></a> `::batched_gemv_threadblock_test`。A 元素采用 `ElementAB_`；B 元素采用 `ElementAB_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [batched_gemv.cu，117 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L117-L119)

<a id="binding-7602da747948c15a"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_crc_fp16_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，345 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L345)

<a id="binding-9b513604b89c3808"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_crc_fp16_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，345 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L345)

<a id="binding-3a737839ca3f78cb"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_crc_fp32_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，297 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L297)

<a id="binding-289e569f1069ca26"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_crc_fp32_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，297 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L297)

<a id="binding-167dcefb50755363"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_crc_i8_i32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，377 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L377)

<a id="binding-f78d4670453ab403"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_crc_i8_i32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，377 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L377)

<a id="binding-9ffc5a633286062d"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcc_fp16_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，607 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L607)

<a id="binding-ca66bc5b00fdfcce"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcc_fp16_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，607 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L607)

<a id="binding-b1bd896d0c1a8408"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcc_fp32_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，559 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L559)

<a id="binding-2a9c15d70a7b9134"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcc_fp32_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，559 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L559)

<a id="binding-d0879e6b56a6dbcc"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcc_i8_i32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，639 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L639)

<a id="binding-35c0c421bd8554b4"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcc_i8_i32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，639 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L639)

<a id="binding-0f38d10e2ab6da84"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcr_fp16_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，476 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L476)

<a id="binding-b58d09e202764504"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcr_fp16_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，476 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L476)

<a id="binding-58e4fca5b5f8c505"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcr_fp32_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，428 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L428)

<a id="binding-bafe9c91550716b6"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcr_fp32_fp32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，428 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L428)

<a id="binding-c62cc40cc2f00d1c"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcr_i8_i32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，508 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L508)

<a id="binding-687dd3cb841f30af"></a> `SM50_batched_gemv_threadblock / 16x1x17x64_rcr_i8_i32_1N_4K`。形状采用 `gemm::GemmShape<1, 32, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，508 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L508)

<a id="binding-a32804016e0e7cdb"></a> `SM50_batched_gemv_threadblock / 4x1x64x64_crc_fp16_fp32_2N_2K`。形状采用 `gemm::GemmShape<1, 64, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，313 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L313)

<a id="binding-82af6e0698aa463d"></a> `SM50_batched_gemv_threadblock / 4x1x64x64_crc_fp16_fp32_2N_2K`。形状采用 `gemm::GemmShape<1, 64, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，313 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L313)

<a id="binding-a57b813d4ed6ab80"></a> `SM50_batched_gemv_threadblock / 4x1x64x64_crc_fp16_fp32_2N_8K`。形状采用 `gemm::GemmShape<1, 64, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，329 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L329)

<a id="binding-c47478343134bcaf"></a> `SM50_batched_gemv_threadblock / 4x1x64x64_crc_fp16_fp32_2N_8K`。形状采用 `gemm::GemmShape<1, 64, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，329 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L329)

<a id="binding-743576cf376e5fbd"></a> `SM50_batched_gemv_threadblock / 4x1x64x64_crc_fp32_fp32_2N_2K`。形状采用 `gemm::GemmShape<1, 64, THREAD_K>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [batched_gemv.cu，267 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L267)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
