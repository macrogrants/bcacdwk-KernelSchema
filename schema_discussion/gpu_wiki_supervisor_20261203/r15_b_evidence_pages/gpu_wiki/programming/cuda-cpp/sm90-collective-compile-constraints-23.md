# SM90 collective · 编译时的形状与类型条件（23）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_wgmma_transpose · `AsyncTranspositionOperandB`

<a id="gate-8b1b622f07cfca77"></a> `NumMathWarpGroup` 最大为 `2`。 [cutlass@df18f5e4 第 281 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L281)

<a id="gate-c78ba0c50085f972"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cute-gemm@37f3a01e 第 292 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L292)

<a id="gate-f14caeca055e5de4"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cutlass@e8ecfad7 第 292 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L292)

<a id="gate-4529509dd7575e4b"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cutlass@f3fde583 第 292 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L292)

<a id="gate-b88611a57de88c21"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cutlass@df18f5e4 第 292 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L292)

<a id="gate-c439969dfec4e020"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cute-gemm@37f3a01e 第 302 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L302)

<a id="gate-b3b0ef65a15d0807"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cutlass@e8ecfad7 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L302)

<a id="gate-c1a44db19b9acf8a"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L302)

<a id="gate-597d05ed76d3840d"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cutlass@df18f5e4 第 302 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L302)

<a id="gate-4b61f41fe525bc65"></a> `size<2>(typename TiledMma::AtomShape_MNK{})` 最大为 `WarpThreadShapeK`。 [cute-gemm@37f3a01e 第 306 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L306)

<a id="gate-e8b63629417275f0"></a> `size<2>(typename TiledMma::AtomShape_MNK{})` 最大为 `WarpThreadShapeK`。 [cutlass@e8ecfad7 第 306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L306)

<a id="gate-e8978c23d3cb243d"></a> `size<2>(typename TiledMma::AtomShape_MNK{})` 最大为 `WarpThreadShapeK`。 [cutlass@f3fde583 第 306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L306)

<a id="gate-8d3fcbdeb08e13ec"></a> `size<2>(typename TiledMma::AtomShape_MNK{})` 最大为 `WarpThreadShapeK`。 [cutlass@df18f5e4 第 306 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L306)

## sm90_wgmma_transpose · `AsyncTranspositionOperandB::operator()`

<a id="gate-5b5544e3edb693c9"></a> `TilesPerWarp` 必须等于 `2`。 [cute-gemm@37f3a01e 第 416 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L416)

<a id="gate-ecad8c99a5f2170e"></a> `TilesPerWarp` 必须等于 `2`。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L416)

<a id="gate-0e94a1b111be8795"></a> `TilesPerWarp` 必须等于 `2`。 [cutlass@f3fde583 第 416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L416)

<a id="gate-90d2d17ce9d8f59d"></a> `TilesPerWarp` 必须等于 `2`。 [cutlass@df18f5e4 第 416 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L416)

<a id="gate-8314cab1e0bdebf0"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cute-gemm@37f3a01e 第 376 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L376)

<a id="gate-4beed724456ede2a"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cutlass@e8ecfad7 第 376 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L376)

<a id="gate-0f088101590e5a48"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cutlass@f3fde583 第 376 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L376)

<a id="gate-9e74ce9d092fd834"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cutlass@df18f5e4 第 376 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L376)

## sm90_wgmma_transpose · `AsyncTranspositionOperandB_1BElementB`

<a id="gate-7d2f29b473cdfaef"></a> `NumMathWarpGroup` 最大为 `2`。 [cute-gemm@37f3a01e 第 502 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L502)

<a id="gate-668dc7192c4757fd"></a> `NumMathWarpGroup` 最大为 `2`。 [cutlass@e8ecfad7 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L502)

<a id="gate-0c479f317974efb8"></a> `NumMathWarpGroup` 最大为 `2`。 [cutlass@f3fde583 第 502 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L502)

<a id="gate-17aa95646c04a413"></a> `NumMathWarpGroup` 最大为 `2`。 [cutlass@df18f5e4 第 502 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L502)

<a id="gate-318a316e9183908c"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cute-gemm@37f3a01e 第 513 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L513)

<a id="gate-d44c583346c160bc"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cutlass@e8ecfad7 第 513 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L513)

<a id="gate-b8a18bc87a2057fc"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cutlass@f3fde583 第 513 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L513)

<a id="gate-2118db25a5cafd9c"></a> 同时满足：（`WarpTileSize` 最小为 `WarpThreadShapeN`）；（`WarpTileSize` 最小为 `WarpThreadShapeK`）。 [cutlass@df18f5e4 第 513 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L513)

<a id="gate-95c493f9d75ef3f0"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cute-gemm@37f3a01e 第 523 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L523)

<a id="gate-0bdb004b2ce805b9"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cutlass@e8ecfad7 第 523 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L523)

<a id="gate-0aebd3de73843b02"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cutlass@f3fde583 第 523 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L523)

<a id="gate-208213b6f30cac7e"></a> `size<0>(SmemLayoutB{})` 可被 `WarpgroupTileSize` 整除。 [cutlass@df18f5e4 第 523 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L523)

<a id="gate-abcb8c01b1869f04"></a> `ElementB_ 的字节数` 必须等于 `1`。 [cute-gemm@37f3a01e 第 492 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L492)

<a id="gate-11eb96443fa3a66f"></a> `ElementB_ 的字节数` 必须等于 `1`。 [cutlass@e8ecfad7 第 492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L492)

<a id="gate-500a00a8ad14493a"></a> `ElementB_ 的字节数` 必须等于 `1`。 [cutlass@f3fde583 第 492 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L492)

<a id="gate-7b82701e20be9b38"></a> `ElementB_ 的字节数` 必须等于 `1`。 [cutlass@df18f5e4 第 492 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L492)

## sm90_wgmma_transpose · `AsyncTranspositionOperandB_1BElementB::operator()`

<a id="gate-aaf62de909b0b742"></a> `TilesPerWarp` 必须等于 `2`。 [cute-gemm@37f3a01e 第 641 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L641)

<a id="gate-587a45ad3c920186"></a> `TilesPerWarp` 必须等于 `2`。 [cutlass@e8ecfad7 第 641 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L641)

<a id="gate-418532bacf4a7bc8"></a> `TilesPerWarp` 必须等于 `2`。 [cutlass@f3fde583 第 641 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L641)

<a id="gate-9c65acd8b3555e21"></a> `TilesPerWarp` 必须等于 `2`。 [cutlass@df18f5e4 第 641 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L641)

<a id="gate-e8175922b2dad584"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cute-gemm@37f3a01e 第 607 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L607)

<a id="gate-7742385695edd6aa"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cutlass@e8ecfad7 第 607 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L607)

<a id="gate-195863880bc58393"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cutlass@f3fde583 第 607 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L607)

<a id="gate-16f10c112b9fdfe7"></a> `size(sB_tiled_copy) * NumWarpsPerWarpGroup` 必须等于 `size(TiledMma{}) / NumMathWarpGroup`。 [cutlass@df18f5e4 第 607 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L607)

## sm90_wgmma_transpose · `UniversalTranspositionOperandB::operator()`

<a id="gate-a2440508287027db"></a> `NumThreadsPerWarpGroup` 可被 `WarpThreadShapeN` 整除。 [cute-gemm@37f3a01e 第 198 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L198)

<a id="gate-ba94a8efa80d3964"></a> `NumThreadsPerWarpGroup` 可被 `WarpThreadShapeN` 整除。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L198)

<a id="gate-0047b626d27a209b"></a> `NumThreadsPerWarpGroup` 可被 `WarpThreadShapeN` 整除。 [cutlass@f3fde583 第 198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L198)

<a id="gate-868a7ddbf7ade5b8"></a> `NumThreadsPerWarpGroup` 可被 `WarpThreadShapeN` 整除。 [cutlass@df18f5e4 第 198 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L198)

<a id="gate-1e341cde0409c570"></a> `size(sB_tiled_copy)` 必须等于 `size(TiledMma{})`。 [cute-gemm@37f3a01e 第 207 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L207)

<a id="gate-1f4397f26589c451"></a> `size(sB_tiled_copy)` 必须等于 `size(TiledMma{})`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L207)

<a id="gate-d4241d47fb96a03c"></a> `size(sB_tiled_copy)` 必须等于 `size(TiledMma{})`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L207)

<a id="gate-62e4b87a931aab19"></a> `size(sB_tiled_copy)` 必须等于 `size(TiledMma{})`。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L207)

<a id="gate-28d2af59b14d5b49"></a> `B 的消费分片的 mode 1 长度` 可被 `CopySteps` 整除。 [cute-gemm@37f3a01e 第 216 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L216)

<a id="gate-e6f7b9f0bbb3f9f1"></a> `B 的消费分片的 mode 1 长度` 可被 `CopySteps` 整除。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L216)

<a id="gate-0b2d18cf6c3d1939"></a> `B 的消费分片的 mode 1 长度` 可被 `CopySteps` 整除。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L216)

<a id="gate-f4f61321dd5748d3"></a> `B 的消费分片的 mode 1 长度` 可被 `CopySteps` 整除。 [cutlass@df18f5e4 第 216 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L216)

## store_tma · `CollectiveStoreTma`

<a id="gate-5176bb4578a85010"></a> `size_v<ClusterShape>` 必须等于 `1`。 [cuLA@6cacc37f 第 83 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L83)

<a id="gate-5bd32b5b6d09e139"></a> 当 `编译分支 0，前项的 else 分支` 生效时，`SmemElementO 的字节数` 必须等于 `2`。 [cuLA@6cacc37f 第 97 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L97)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
