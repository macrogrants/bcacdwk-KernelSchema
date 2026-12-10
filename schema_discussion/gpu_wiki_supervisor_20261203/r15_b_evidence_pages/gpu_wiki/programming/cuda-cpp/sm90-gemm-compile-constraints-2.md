# SM90 gemm · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90 · `::constexpr`

<a id="gate-a95c4114aab78811"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2333 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2333)

<a id="gate-7cc68f02bf469523"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2418 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2418)

<a id="gate-ad5ea39834ebf53d"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2503 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2503)

<a id="gate-3b8d06049852a607"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2929 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2929)

<a id="gate-b60fcdf250eff02d"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3084 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3084)

<a id="gate-6d11f43bf420361e"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3239)

<a id="gate-c5edb6e54952b4ec"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4491 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4491)

<a id="gate-ed72a7cff9757b77"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4576 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4576)

<a id="gate-aa6350acff3c2c46"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4661 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4661)

<a id="gate-552b1899e42929af"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4746 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4746)

<a id="gate-71a9c8cdc109cb60"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5173 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5173)

<a id="gate-c09c44545f4df986"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5328 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5328)

<a id="gate-23b8346d3a385eb5"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5483)

<a id="gate-3c80cb9f0618d89f"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6735 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6735)

<a id="gate-02eef6ba05d9e210"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6820 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6820)

<a id="gate-a3a6e096c4121042"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6905 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6905)

<a id="gate-29e463b3354a38a8"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6990 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6990)

<a id="gate-72e6302dd34ce51b"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7417 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7417)

<a id="gate-694942d8626030d5"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7572 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7572)

<a id="gate-89ecb14674a53115"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7727 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7727)

<a id="gate-a6156dd017981ed7"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8979 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L8979)

<a id="gate-5cdef0b8df78e222"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9064 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9064)

<a id="gate-4f017a5423d1ba1a"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9149)

<a id="gate-582b36a256646e4a"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9234 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9234)

<a id="gate-b9b3b66c1cf8f02c"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 687 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L687)

<a id="gate-07f15dcc175dd864"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 842 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L842)

<a id="gate-99cdbccc8540326f"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 997 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L997)

<a id="gate-38ffc9c50d9a6ec6"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2249)

<a id="gate-3b9475459c715b12"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2334 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2334)

<a id="gate-68ce603105fe3dd1"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2419 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2419)

<a id="gate-9ea67d261ae95b8f"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2504 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2504)

<a id="gate-0b8a3113b0d9dae9"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2930 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2930)

<a id="gate-9b0beb388f914f4a"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3085 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3085)

<a id="gate-2bdacd868395a079"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3240)

<a id="gate-cdc605759d355d81"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4492 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4492)

<a id="gate-2d5ecadc46350680"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4577 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4577)

<a id="gate-666a82505dd82cdd"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4662 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4662)

<a id="gate-3cbb788e550805df"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4747 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4747)

<a id="gate-35b3e7221cfdefc7"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5174)

<a id="gate-103de1c7eda37fdf"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5329 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5329)

<a id="gate-e24fd203df62c9ef"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5484 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5484)

<a id="gate-22caa94035066f69"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6736 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6736)

<a id="gate-d19b969839e92e7e"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6821 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6821)

<a id="gate-4567395eac337f55"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6906 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6906)

<a id="gate-06f6d5726797d650"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6991 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6991)

<a id="gate-59bc62526baf23ed"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7418 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7418)

<a id="gate-11d42d2c0451db38"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7573 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7573)

<a id="gate-e2ed48f640afacad"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7728 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7728)

<a id="gate-c54d4689ebed9d3b"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8980 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L8980)

<a id="gate-e098d87134ccea22"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9065 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9065)

<a id="gate-ab1d0ba7ed43e344"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9150)

<a id="gate-af27accb3602d64c"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9235 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9235)

<a id="gate-19b5e6c7bf73d638"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 835 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L835)

<a id="gate-699ca42dff8ac30c"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 990 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L990)

<a id="gate-eb283793eefca307"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 1145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L1145)

<a id="gate-f5fcec52697b9c45"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 2327 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2327)

<a id="gate-0dd237fe45ee0ceb"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 2412 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2412)

<a id="gate-98fb78f433b74278"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 2497 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2497)

<a id="gate-7db2a3a160b84e89"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 2582 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2582)

<a id="gate-155e8f862d26246d"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 3078 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3078)

<a id="gate-5b58e04823dd7d88"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 3233 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3233)

<a id="gate-d2459995e36135ce"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 3388 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3388)

<a id="gate-9002f06e7a9d90bd"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 4570 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4570)

<a id="gate-a9c3171c1da065df"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 4655 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4655)

<a id="gate-c9a5ff37446eb774"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 4740 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4740)

<a id="gate-989fbf51d915b730"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 4825 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4825)

<a id="gate-3c8e55c31eb6ae91"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 5322 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5322)

<a id="gate-6d1b4b6d38da17b9"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 5477 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5477)

<a id="gate-04137907f62a456c"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 5632 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5632)

<a id="gate-b8057d4d82646b0f"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 6814 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6814)

<a id="gate-ebe67ff6dfb45d61"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 6899 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6899)

<a id="gate-8539a683634cd9db"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 6984 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6984)

<a id="gate-d60ae349dffcae3a"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 7069 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7069)

<a id="gate-5eca2f4d922f6fb7"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 7566 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7566)

<a id="gate-da2fe91e959ae200"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 7721 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7721)

<a id="gate-d016e18b26bf7052"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 7876 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7876)

<a id="gate-4aa42571a5228387"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 9058 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9058)

<a id="gate-9a812198334928ac"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 9143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9143)

<a id="gate-603d48109de81b85"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 9228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9228)

<a id="gate-57498e371309d7fd"></a> `Tile_N` 可被 `8` 整除。 [cutlass@f3fde583 第 9313 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9313)

<a id="gate-b4b2f3dcec7b41ca"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 688 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L688)

<a id="gate-6c767594b1ff1d02"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 843 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L843)

<a id="gate-8e398a7775532717"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 998 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L998)

<a id="gate-904c53f72b27c25b"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 2250 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2250)

<a id="gate-0e6882d3d6444450"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 2335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2335)

<a id="gate-c089c4efed328395"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 2420 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2420)

<a id="gate-d248c0c436c6dd78"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 2505 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2505)

<a id="gate-a24860bcd6754973"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 5175 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5175)

<a id="gate-2b168eb25f879605"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 5330 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5330)

<a id="gate-f6945419239fdbd6"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 5485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5485)

<a id="gate-d57fb1ee3c361859"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 6737 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6737)

<a id="gate-f0fa09296c9c1c53"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 6822 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6822)

<a id="gate-ec489fea8a4b7910"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 6907 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6907)

<a id="gate-3ad3916046a4776a"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@f3fde583 第 6992 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6992)

<a id="gate-13e92b310bce269f"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 2931 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2931)

<a id="gate-8231397650b52cf0"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 3086 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3086)

<a id="gate-be0df0db83ef9e43"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 3241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3241)

<a id="gate-b4eea531618817e0"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 4493 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4493)

<a id="gate-0b5f4964708b9a51"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 4578 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4578)

<a id="gate-c9b679765ecdd89c"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 4663 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4663)

<a id="gate-22eaf3387ae72115"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 4748 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4748)

<a id="gate-3255527fde6c7e13"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 7419 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7419)

<a id="gate-4166b5b96355f64b"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 7574 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7574)

<a id="gate-e8ec59b2a511eed0"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 7729 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7729)

<a id="gate-27ee4589919a6590"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 8981 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L8981)

<a id="gate-91af25c1357c4817"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 9066 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9066)

<a id="gate-47d630fb381fcded"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 9151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9151)

<a id="gate-b52e215263a662c9"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 9236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9236)

## mma_sm90 · `::rs_op_selector`

<a id="gate-5d28fe1d14d0fac3"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 816 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90.hpp#L816)

<a id="gate-7913624bbc1636a7"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementC, float>)，条件分支 (is_same_v<ElementA, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 964 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90.hpp#L964)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
