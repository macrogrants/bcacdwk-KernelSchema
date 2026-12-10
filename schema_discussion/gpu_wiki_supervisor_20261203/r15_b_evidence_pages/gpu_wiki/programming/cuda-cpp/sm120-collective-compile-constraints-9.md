# SM120 collective · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm120_sparse_mma_tma · `CollectiveMma`

<a id="gate-ad667dee23d7b0f9"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L155)

<a id="gate-6cb905e2e09739f8"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 155 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L155)

<a id="gate-1e442a4fdfca136a"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L242)

<a id="gate-e6249acc421454a1"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@f3fde583 第 242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L242)

<a id="gate-91262a4ded714766"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@147f5673 第 242 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L242)

<a id="gate-773654d409163cbb"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L159)

<a id="gate-f88247d8bc683630"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L159)

<a id="gate-9d4a85f81ca05be6"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 159 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L159)

<a id="gate-00d0713a3eefa027"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L156)

<a id="gate-af622c111c9b78bf"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L156)

<a id="gate-58cfdd01de3959b4"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 156 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L156)

<a id="gate-7dd95afb59c7732a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L160)

<a id="gate-b7314bfe7e12f160"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L160)

<a id="gate-a234b18b663f189d"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 160 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L160)

<a id="gate-4f6437ae181e7e4b"></a> `DispatchPolicy::StagesA` 最小为 `2`。 [cutlass@e8ecfad7 第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L167)

<a id="gate-2287f2133bae88d6"></a> `DispatchPolicy::StagesA` 最小为 `2`。 [cutlass@f3fde583 第 167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L167)

<a id="gate-a00ecdaf1fb9a9fa"></a> `DispatchPolicy::StagesA` 最小为 `2`。 [cutlass@147f5673 第 167 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L167)

<a id="gate-e420f05b172c128b"></a> `DispatchPolicy::StagesB` 最小为 `2`。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L168)

<a id="gate-f0e9d30b460a69ee"></a> `DispatchPolicy::StagesB` 最小为 `2`。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L168)

<a id="gate-63a44f4a431d297f"></a> `DispatchPolicy::StagesB` 最小为 `2`。 [cutlass@147f5673 第 168 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L168)

<a id="gate-1dfec2a0511852b0"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L186)

<a id="gate-0432e9ced910202e"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@f3fde583 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L186)

<a id="gate-cadc1637b40cdebf"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@147f5673 第 186 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L186)

<a id="gate-401d85ef71ed9bbb"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L188)

<a id="gate-78255134974da0c3"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L188)

<a id="gate-92e93984ce1cc337"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@147f5673 第 188 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L188)

<a id="gate-47f191bece66113f"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L162)

<a id="gate-4a03cb0c188498f3"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L162)

<a id="gate-d92c08ed852ec112"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@147f5673 第 162 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L162)

<a id="gate-f535b14db686cdef"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L164)

<a id="gate-37d580aea5f54249"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@f3fde583 第 164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L164)

<a id="gate-aada2b749b55b49d"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@147f5673 第 164 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L164)

<a id="gate-98de39e89bf975b3"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L154)

<a id="gate-e6f70e4a8da201ea"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L154)

<a id="gate-aef3d9f9699b54b8"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@147f5673 第 154 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L154)

<a id="gate-9b3273451d27f44e"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L158)

<a id="gate-7bc67a94bc1352d2"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L158)

<a id="gate-d66f129a76888978"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@147f5673 第 158 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L158)

<a id="gate-fe68e64a4907a1a2"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L241)

<a id="gate-5a6394ac6d12cc74"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@f3fde583 第 241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L241)

<a id="gate-ea9dc52bf4c7c66b"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@147f5673 第 241 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L241)

<a id="gate-90d0b11b9f108bf6"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L180)

<a id="gate-2fcbbabe90050eb7"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L180)

<a id="gate-18f644fa12cc72d7"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@147f5673 第 180 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L180)

<a id="gate-01af2ffb421ac642"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L181)

<a id="gate-02d80302cd16f038"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 181 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L181)

<a id="gate-3c79ca2e5df94c28"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@147f5673 第 181 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L181)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
