# SM90 · 内核配置如何取值（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6dcacf05d99ba"></a> `Arguments`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L192)

<a id="rule-1ac30d1422074"></a> `Arguments`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L192)

<a id="rule-a0dbfff9d2d55"></a> `Arguments`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L193)

<a id="rule-bf503d82cdb4d"></a> `AsyncTranspositionOperandB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L299)

<a id="rule-45b0cbf38bd28"></a> `AsyncTranspositionOperandB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L299)

<a id="rule-9ad4063fd98fa"></a> `AsyncTranspositionOperandB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L299)

<a id="rule-afb6290ce7285"></a> `AsyncTranspositionOperandB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L299)

<a id="rule-35e6d38b1eb9c"></a> `AsyncTranspositionOperandB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L300)

<a id="rule-5cd07ce8fe275"></a> `AsyncTranspositionOperandB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L300)

<a id="rule-ce9c3327824e3"></a> `AsyncTranspositionOperandB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L300)

<a id="rule-52b97826d8398"></a> `AsyncTranspositionOperandB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L300)

<a id="rule-7b7b1051b4da5"></a> `AsyncTranspositionOperandB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L293)

<a id="rule-4a65ca04085f0"></a> `AsyncTranspositionOperandB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L293)

<a id="rule-1cacf37412ad4"></a> `AsyncTranspositionOperandB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L293)

<a id="rule-9728c2daa3fe0"></a> `AsyncTranspositionOperandB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L293)

<a id="rule-6227d114029e3"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L295)

<a id="rule-2b2e7efcefe3d"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L295)

<a id="rule-4c3f45075c763"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L295)

<a id="rule-95b55750557cb"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L295)

<a id="rule-67332120ef6fb"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L294)

<a id="rule-8a6950270802b"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L294)

<a id="rule-f02f5812cf31d"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L294)

<a id="rule-8282b19f7e61e"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L294)

<a id="rule-3ed9b2b4b5663"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L291)

<a id="rule-0f652bc68038c"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L291)

<a id="rule-2ec8c7679cb46"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L291)

<a id="rule-13557239414f6"></a> `AsyncTranspositionOperandB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L291)

<a id="rule-90e9792044a4a"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L279)

<a id="rule-8827d327cc67a"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L279)

<a id="rule-ae434234cfba0"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L279)

<a id="rule-f2a21daa54cbe"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L279)

<a id="rule-fd821a64262d4"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L289)

<a id="rule-89135216646be"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L289)

<a id="rule-268c18a867a6d"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L289)

<a id="rule-61268459a52b8"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L289)

<a id="rule-d0dfd4280706a"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L284)

<a id="rule-a62661b56d5dc"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L284)

<a id="rule-e12f13c16d951"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L284)

<a id="rule-1dec9030dc82e"></a> `AsyncTranspositionOperandB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L284)

<a id="rule-e93b67f447ea4"></a> `AsyncTranspositionOperandB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L280)

<a id="rule-acbcfc68b4ee9"></a> `AsyncTranspositionOperandB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L280)

<a id="rule-a2521463fc1c0"></a> `AsyncTranspositionOperandB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L280)

<a id="rule-f82594857090f"></a> `AsyncTranspositionOperandB`。参与组或分组 `StepsPerWarpGroup` 取 `Steps / NumMathWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L280)

<a id="rule-08fc3671a5a82"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L304)

<a id="rule-ddfc55a6cb4b3"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L304)

<a id="rule-e0370e440d340"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L304)

<a id="rule-3e021ef96204d"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileNum` 取 `size<0>(SmemLayoutB{}) / WarpgroupTileSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L304)

<a id="rule-43b2764f66126"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L283)

<a id="rule-d6d7b4f4842ad"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L283)

<a id="rule-bc681410dd186"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L283)

<a id="rule-1afb64ae66c68"></a> `AsyncTranspositionOperandB`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L283)

<a id="rule-9cd39fb36d1a9"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L288)

<a id="rule-01677a5ad1c06"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L288)

<a id="rule-5b2d74111c482"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L288)

<a id="rule-3568368f2280d"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeK` 取 `NumThreadsPerWarp / WarpThreadShapeN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L288)

<a id="rule-06ca89c2fb829"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L287)

<a id="rule-652472caf2c97"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L287)

<a id="rule-3e1afb3a8c653"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L287)

<a id="rule-bdbf8d2c8778a"></a> `AsyncTranspositionOperandB`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L287)

<a id="rule-9330ac30b79f6"></a> `AsyncTranspositionOperandB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L365)

<a id="rule-c36c9a44a48fb"></a> `AsyncTranspositionOperandB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L365)

<a id="rule-b9adea1b87193"></a> `AsyncTranspositionOperandB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L365)

<a id="rule-14cf0f96beedc"></a> `AsyncTranspositionOperandB::operator()`。几何形状 `WarpTileShape` 取 `make_shape(Int<WarpTileSize>(), Int<WarpTileSize>())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L365)

<a id="rule-6ce6c6d88bdd1"></a> `AsyncTranspositionOperandB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L337)

<a id="rule-968736650c850"></a> `AsyncTranspositionOperandB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L337)

<a id="rule-0afb5674a6541"></a> `AsyncTranspositionOperandB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L337)

<a id="rule-d8e52c518cb8e"></a> `AsyncTranspositionOperandB::operator()`。线程布局 `WarpThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<WarpThreadShapeK>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L337)

<a id="rule-ffe30d3f7e781"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L520)

<a id="rule-7f73fb9d3e1d8"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L520)

<a id="rule-94fdc35e0267f"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L520)

<a id="rule-ec57620271582"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `MaskPerWarp` 取 `07777`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L520)

<a id="rule-cb3563dca5501"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L521)

<a id="rule-30af606e57faa"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L521)

<a id="rule-f9ae5304ffd6d"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L521)

<a id="rule-b8a248c4519a4"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `NumBitsPerWarp` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L521)

<a id="rule-4a8e9dfcf468d"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L514)

<a id="rule-19632ffcbf9b9"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L514)

<a id="rule-5a2e5cf0a3e6c"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L514)

<a id="rule-23bc0ce7317ad"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `TilesPerWarp` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L514)

<a id="rule-0e7633f813b28"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L516)

<a id="rule-74da2946ff14d"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L516)

<a id="rule-5345174592d50"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L516)

<a id="rule-a04c6e70c9aa7"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileKCoordLUT` 取 `05410541064206420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L516)

<a id="rule-0a5d1a4b66538"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L515)

<a id="rule-12da7b89ec5f4"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L515)

<a id="rule-d94bf807e5f47"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L515)

<a id="rule-756bb47956532"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileNCoordLUT` 取 `06723763275316420`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L515)

<a id="rule-2a1ee9476d2fb"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L512)

<a id="rule-a1ed525a1fcb7"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L512)

<a id="rule-e2c4a20db5d87"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L512)

<a id="rule-f457c382b6f13"></a> `AsyncTranspositionOperandB_1BElementB`。warp 配置 `WarpTileSize` 取 `WarpgroupTileSize / NumWarpTilePerWarpgroupTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L512)

<a id="rule-8aa99d38aa100"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L500)

<a id="rule-c2d097f5d9af9"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L500)

<a id="rule-7397e61b100f7"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L500)

<a id="rule-4b3f5f330794c"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L500)

<a id="rule-6e28f81727018"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L510)

<a id="rule-7a5405902b37f"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L510)

<a id="rule-9f404b2c8074c"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L510)

<a id="rule-13e744781a76a"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpTilePerWarpgroupTile` 取 `NumWarpsPerWarpGroup * (Steps == 8 ? 2 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L510)

<a id="rule-26ef4a4bb832e"></a> `AsyncTranspositionOperandB_1BElementB`。参与组或分组 `NumWarpsPerWarpGroup` 取 `NumThreadsPerWarpGroup / NumThreadsPerWarp`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L505)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
