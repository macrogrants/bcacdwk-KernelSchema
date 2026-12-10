# SM100 · 内核配置如何取值（84）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3776285da77cb"></a> `tmem_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L906)

<a id="rule-c57fc4701e38d"></a> `tmem_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L902)

<a id="rule-686c06811f73d"></a> `tmem_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L902)

<a id="rule-40ecd87c3b19e"></a> `tmem_frg_ws::make`。MMA 组织 `M_MMA` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L869)

<a id="rule-7856ed60b9ee7"></a> `tmem_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L903)

<a id="rule-8c46ddda2ddf9"></a> `tmem_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L907)

<a id="rule-73bdd63fff713"></a> `tmem_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L903)

<a id="rule-7faa77eed00cd"></a> `tmem_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L903)

<a id="rule-3604e428b1988"></a> `tmem_frg_ws::make`。MMA 组织 `N_MMA` 取 `decltype(size<0,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L870)

<a id="rule-5eaff1a9a8749"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L925)

<a id="rule-67a8b7f7ed735"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L929)

<a id="rule-72c0a0ecb4862"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L925)

<a id="rule-d2039bbf77904"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L925)

<a id="rule-7c63be7c2e47e"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L892)

<a id="rule-d2ba13f141fca"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)，前项的 else 分支，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L938)

<a id="rule-b21ca73773096"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)，前项的 else 分支，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L942)

<a id="rule-74b8a3757a7e8"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)，前项的 else 分支，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L938)

<a id="rule-3c2c2e7e14a22"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)，前项的 else 分支，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L938)

<a id="rule-ff06663b8ecba"></a> `tmem_frg_ws::make`。分支 `条件分支 (M_MMA == 32)，前项的 else 分支，条件分支 (M_MMA == 64)`。步幅 `tile_stride` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L905)

<a id="rule-6f523de69a90e"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_MN` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L832)

<a id="rule-9a84fe23e4dc7"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_MN` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L836)

<a id="rule-42d14442a8470"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_MN` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L832)

<a id="rule-c9c93ba9751fb"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_MN` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L832)

<a id="rule-081f74e25a91e"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_MN` 取 `decltype(size<0,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L799)

<a id="rule-fb4487d0c7452"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_NSF` 取 `decltype(size<0,1,1>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L834)

<a id="rule-20763b10e73bd"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_NSF` 取 `decltype(size<0,1,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L838)

<a id="rule-d9a7e2bd8edd9"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_NSF` 取 `decltype(size<0,1,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L834)

<a id="rule-7fce1535df7e3"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_NSF` 取 `decltype(size<0,1,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L834)

<a id="rule-463a890448293"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_NSF` 取 `decltype(size<0,1,1>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L801)

<a id="rule-f1a6617c1315e"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_VS` 取 `decltype(size<0,1,0>(tmem_shape))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L833)

<a id="rule-fbfc022e0bc92"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_VS` 取 `decltype(size<0,1,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L837)

<a id="rule-51d609350e519"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_VS` 取 `decltype(size<0,1,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L833)

<a id="rule-d9ab7bc044144"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_VS` 取 `decltype(size<0,1,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L833)

<a id="rule-032bb5e9120c3"></a> `tmem_sf_frg::make`。MMA 组织 `MMA_VS` 取 `decltype(size<0,1,0>(tmem_shape))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L800)

<a id="rule-fc30c849c2644"></a> `tmem_sf_frg::make`。MMA 组织 `R_MMA_K` 取 `decltype(rank(get<0,1>(tmem_shape)))::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L835)

<a id="rule-9100c10026e6c"></a> `tmem_sf_frg::make`。MMA 组织 `R_MMA_K` 取 `decltype(rank(get<0,1>(tmem_shape)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L839)

<a id="rule-d259ef6f42ee8"></a> `tmem_sf_frg::make`。MMA 组织 `R_MMA_K` 取 `decltype(rank(get<0,1>(tmem_shape)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L835)

<a id="rule-8e7eb2e9f0831"></a> `tmem_sf_frg::make`。MMA 组织 `R_MMA_K` 取 `decltype(rank(get<0,1>(tmem_shape)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L835)

<a id="rule-5d89ae8ec5f65"></a> `tmem_sf_frg::make`。MMA 组织 `R_MMA_K` 取 `decltype(rank(get<0,1>(tmem_shape)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L802)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
