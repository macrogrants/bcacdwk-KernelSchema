# SM80 gemm · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_sm80 · `SM80_CP_ASYNC_CACHEALWAYS`

<a id="gate-04d66a35cd8d1bca"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 53 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L53)

<a id="gate-1a85ec7405b861e7"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cutlass@f3fde583 第 53 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L53)

<a id="gate-bad03544ff28c58a"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cute-gemm@37f3a01e 第 52 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L52)

<a id="gate-3300eb7c23c9347f"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@f3fde583 第 52 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L52)

## copy_sm80 · `SM80_CP_ASYNC_CACHEALWAYS_ZFILL`

<a id="gate-5e87d5305976a091"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 107 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L107)

<a id="gate-21f700faf3a9e789"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L107)

<a id="gate-8884cb258b2627dd"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cute-gemm@37f3a01e 第 106 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L106)

<a id="gate-29f9c77ecfe3b84a"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L106)

## copy_sm80 · `SM80_CP_ASYNC_CACHEGLOBAL`

<a id="gate-b7dda7dc156bd0e2"></a> `TS 的字节数` 必须等于 `16`。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L80)

<a id="gate-5198fea9dde5b2ba"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 80 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L80)

<a id="gate-1fc8578f8e6faa1a"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cute-gemm@37f3a01e 第 79 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L79)

<a id="gate-c5f92b1f6b28aa5b"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L79)

## copy_sm80 · `SM80_CP_ASYNC_CACHEGLOBAL_ZFILL`

<a id="gate-10c490617e1af2a8"></a> `TS 的字节数` 必须等于 `16`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L137)

<a id="gate-04f4a2555b449eb2"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L137)

<a id="gate-6c4566cb513ae47c"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cute-gemm@37f3a01e 第 136 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm80.hpp#L136)

<a id="gate-14dce1a653b1c507"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L136)

## copy_traits_sm80 · `Copy_Traits<SM80_CP_ASYNC_CACHEALWAYS_ZFILL<S,D>>::copy_unpack`

<a id="gate-f8c12bcd384cabf3"></a> `TS` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L111)

<a id="gate-b215d73ebd07ec85"></a> `TS` 必须满足全局存储条件。 [cutlass@f3fde583 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L104)

<a id="gate-b4f9eec5d0eb8cba"></a> `TD` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 112 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L112)

<a id="gate-21da266df165d8a8"></a> `TD` 必须满足共享内存条件。 [cutlass@f3fde583 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L105)

<a id="gate-4994b7dde5c1689f"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 119 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L119)

<a id="gate-67b0d1f28f629092"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L112)

<a id="gate-b347a6e6caa02816"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 117 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L117)

<a id="gate-f5946979c1f55d5f"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L110)

## copy_traits_sm80 · `Copy_Traits<SM80_CP_ASYNC_CACHEGLOBAL_ZFILL<S,D>>::copy_unpack`

<a id="gate-c8bd004c7178ac6b"></a> `TS` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 152 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L152)

<a id="gate-f4d9a234ef21e910"></a> `TS` 必须满足全局存储条件。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L152)

<a id="gate-faeca691b0fd5cee"></a> `TD` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 153 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L153)

<a id="gate-e7fabded34cf660c"></a> `TD` 必须满足共享内存条件。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L153)

<a id="gate-283f573ce065d6a0"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 160 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L160)

<a id="gate-530d8eca76bd4c32"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L160)

<a id="gate-17e7de0df1991685"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 158 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm80.hpp#L158)

<a id="gate-61f5416cde16a7fd"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm80.hpp#L158)

## default_mma_core_sm80 · `DefaultMmaCore`

<a id="gate-9f742afa7b34ef3b"></a> `(Shape::kK / 32)` 可被 `LaneM` 整除。 [cute-gemm@37f3a01e 第 2497 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2497)

<a id="gate-eeec8ee81b4c336c"></a> `(Shape::kK / 32)` 可被 `LaneM` 整除。 [cutlass@e8ecfad7 第 2533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2533)

<a id="gate-dd4a8bbba1ff4cc2"></a> `(Shape::kK / 32)` 可被 `LaneM` 整除。 [cutlass@f3fde583 第 2532 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2532)

<a id="gate-f99b6d331c209660"></a> `(Shape::kK / 32)` 可被 `LaneM` 整除。 [cutlass@147f5673 第 2532 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2532)

<a id="gate-349956d0785b40e7"></a> `(Shape::kK / 32)` 可被 `LaneM` 整除。 [cutlass@df18f5e4 第 2532 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2532)

<a id="gate-273a534b5f25a3b4"></a> 同时满足：（`(Shape::kK / 32)` 可被 `LaneM` 整除）；（`(Shape::kK / 32)` 可被 `LaneN` 整除）。 [cute-gemm@37f3a01e 第 2340 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2340)

<a id="gate-8b4962997378bda9"></a> 同时满足：（`(Shape::kK / 32)` 可被 `LaneM` 整除）；（`(Shape::kK / 32)` 可被 `LaneN` 整除）。 [cutlass@e8ecfad7 第 2376 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2376)

<a id="gate-8ab477c83a8cc382"></a> 同时满足：（`(Shape::kK / 32)` 可被 `LaneM` 整除）；（`(Shape::kK / 32)` 可被 `LaneN` 整除）。 [cutlass@f3fde583 第 2375 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2375)

<a id="gate-efe096b8cedf1689"></a> 同时满足：（`(Shape::kK / 32)` 可被 `LaneM` 整除）；（`(Shape::kK / 32)` 可被 `LaneN` 整除）。 [cutlass@147f5673 第 2375 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2375)

<a id="gate-49bc28ba9fc45037"></a> 同时满足：（`(Shape::kK / 32)` 可被 `LaneM` 整除）；（`(Shape::kK / 32)` 可被 `LaneN` 整除）。 [cutlass@df18f5e4 第 2375 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2375)

<a id="gate-969a3c7169cf4900"></a> `(Shape::kK / 32)` 可被 `LaneN` 整除。 [cute-gemm@37f3a01e 第 2028 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2028)

<a id="gate-c442989e14999f45"></a> `(Shape::kK / 32)` 可被 `LaneN` 整除。 [cutlass@e8ecfad7 第 2064 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2064)

<a id="gate-a2b24832c10b79b4"></a> `(Shape::kK / 32)` 可被 `LaneN` 整除。 [cutlass@f3fde583 第 2063 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2063)

<a id="gate-6efc2740162fcf2b"></a> `(Shape::kK / 32)` 可被 `LaneN` 整除。 [cutlass@147f5673 第 2063 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2063)

<a id="gate-01bd72276a6e1a34"></a> `(Shape::kK / 32)` 可被 `LaneN` 整除。 [cutlass@df18f5e4 第 2063 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2063)

<a id="gate-34bbc8198369e46e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 125 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L125)

<a id="gate-2f0d04421cef14a0"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 244 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L244)

<a id="gate-49e7d8a1917093d7"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 362 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L362)

<a id="gate-1e195ba056ba1584"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 476 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L476)

<a id="gate-4049e42de2efcd58"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 987 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L987)

<a id="gate-43f26fa619b5b65b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1137)

<a id="gate-37f04a13ea5724a0"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1272 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1272)

<a id="gate-3b543d58475b1f96"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1395 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1395)

<a id="gate-b44c341d28659429"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1535 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1535)

<a id="gate-6d2a86434f84251b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1666 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1666)

<a id="gate-71a1263881a594fe"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1811 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1811)

<a id="gate-48e80786aa76f800"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1954 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1954)

<a id="gate-0ba9d613514c2502"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 2112 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2112)

<a id="gate-8da4dc53feedf4bd"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 2263 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2263)

<a id="gate-7cd48fab477949b6"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 2424 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2424)

<a id="gate-64558e214e03985f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L126)

<a id="gate-aa1ac2699a78deeb"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L245)

<a id="gate-79ca6780510180dd"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L363)

<a id="gate-87f177543883c357"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 477 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L477)

<a id="gate-af7b181482393967"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 988 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L988)

<a id="gate-095cf39a7be4ead8"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1138)

<a id="gate-17320113c6f6aad6"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1273)

<a id="gate-6ba1e86a16b57c09"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1414 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1414)

<a id="gate-9d6e31d12a32b3c8"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1554 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1554)

<a id="gate-0feb8425c9917088"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1693 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1693)

<a id="gate-8994436788bacda7"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1847 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1847)

<a id="gate-f4f3552084183504"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1990 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1990)

<a id="gate-dd69c33bf60f0a0b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 2148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2148)

<a id="gate-643a47b72a63859a"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 2299 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2299)

<a id="gate-e1709d8be37e079a"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 2460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2460)

<a id="gate-37965068ef7683fe"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L125)

<a id="gate-23a3588567dcd958"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 244 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L244)

<a id="gate-e5cd7328200bffec"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L362)

<a id="gate-ebd2d5233432f66e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 476 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L476)

<a id="gate-6c607aea47d8f9d2"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 987 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L987)

<a id="gate-a38ff26d0ef1fe4e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1137)

<a id="gate-37a17dad702b468b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1272 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1272)

<a id="gate-b501129ed73b1d6e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1413 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1413)

<a id="gate-8869f724a19e68c4"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1553 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1553)

<a id="gate-3ce7956069687b84"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1692 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1692)

<a id="gate-89a91caa39cbe20b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1846 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1846)

<a id="gate-8f9117e3239c2a40"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1989 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1989)

<a id="gate-bce031ecd4761fde"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 2147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2147)

<a id="gate-eef4de2b4845e934"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 2298 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2298)

<a id="gate-fb07595543d436f7"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 2459 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2459)

<a id="gate-f109d06cce07e46b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 125 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L125)

<a id="gate-e3b2599d5afc860e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 244 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L244)

<a id="gate-41a9fa27a0422315"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 362 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L362)

<a id="gate-287c9972fcb6deff"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 476 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L476)

<a id="gate-0fd67cbb57d70415"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 987 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L987)

<a id="gate-d3c67d4c738ad482"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 1137 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1137)

<a id="gate-bb8c6d1bea40602e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 1272 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1272)

<a id="gate-f24e5c6735279618"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 1413 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1413)

<a id="gate-cd2eeec7240c41df"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 1553 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1553)

<a id="gate-187fec9a279d4010"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 1692 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1692)

<a id="gate-643cadc02c380fc1"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 1846 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1846)

<a id="gate-32762746d060a3a8"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 1989 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1989)

<a id="gate-8fe8f9e070672378"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 2147 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2147)

<a id="gate-ecb3d84db0ce53ee"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 2298 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2298)

<a id="gate-4c84ce48e442d334"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@147f5673 第 2459 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2459)

<a id="gate-962fefd86d87ca9f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L125)

<a id="gate-43f0c2410590ecfd"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 244 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L244)

<a id="gate-00d153f5cd18f1ef"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 362 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L362)

[返回SM80 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
