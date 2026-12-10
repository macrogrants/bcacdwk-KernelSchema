# SM90 epilogue · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_epilogue_array_tma_warpspecialized · `CollectiveEpilogue`

<a id="gate-dbfa6b7234a2fece"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L144)

## sm90_epilogue_tma_warpspecialized · `::store`

<a id="gate-4cdfdd545fc02a3d"></a> `AccEngine` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 499 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L499)

<a id="gate-7dcd46bbd3f5b907"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 553 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L553)

<a id="gate-c09da24372f74686"></a> `AccEngine` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 553 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L553)

<a id="gate-8cf43d8bae8571a3"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 553 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L553)

<a id="gate-da2a965fc986d3dd"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@71275920 第 553 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L553)

<a id="gate-6c1bc4530889b55b"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 552 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L552)

<a id="gate-b39d48419ea0322c"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 502 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L502)

<a id="gate-788475017e2d2d26"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L556)

<a id="gate-833205f278940605"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 556 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L556)

<a id="gate-72231a5a231c93ac"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 556 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L556)

<a id="gate-7680721d56b6d007"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 556 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L556)

<a id="gate-63c4f4a5bf14810c"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 555 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L555)

<a id="gate-d5ac59654d06aa65"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 731 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L731)

<a id="gate-37df7ee42dc4c2cb"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [hpc-ops@383b07ad 第 731 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L731)

<a id="gate-5c0ba704cbf66a77"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@f3fde583 第 731 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L731)

<a id="gate-367029f91ab30484"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@71275920 第 731 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L731)

<a id="gate-0d763d903dbabd63"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@df18f5e4 第 723 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L723)

<a id="gate-c6109cfad7a99545"></a> `rank(AccLayout{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 500 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L500)

<a id="gate-b5c04f722a5d9a26"></a> `rank(AccLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 554 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L554)

<a id="gate-6f753feacc294278"></a> `rank(AccLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 554 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L554)

<a id="gate-16089d03b963343d"></a> `rank(AccLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 554 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L554)

<a id="gate-012b05218264cd78"></a> `rank(AccLayout{})` 必须等于 `3`。 [cutlass@71275920 第 554 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L554)

<a id="gate-696e0bb89fac82ea"></a> `rank(AccLayout{})` 必须等于 `3`。 [cutlass@df18f5e4 第 553 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L553)

<a id="gate-04ed63afe99eb18a"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 501 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L501)

<a id="gate-7cc19c5341f4042d"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 555 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L555)

<a id="gate-ef655622ffbb4178"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 555 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L555)

<a id="gate-2f3e82359fa8e103"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 555 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L555)

<a id="gate-2ace3c304b4fcb4c"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 555 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L555)

<a id="gate-24e8f921e527ea80"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 554 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L554)

<a id="gate-70a19417d4e71981"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 504 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L504)

<a id="gate-8688187d2b0cd7e6"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 558 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L558)

<a id="gate-a72ac98feffd330d"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 558 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L558)

<a id="gate-1626b0b6e0a1e68a"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 558 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L558)

<a id="gate-34b5c17b5c64002f"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 558 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L558)

<a id="gate-fc7fc024ad071464"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 557 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L557)

<a id="gate-83a6a76d53a7f638"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 503 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L503)

<a id="gate-641a4afd8d1dc03f"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 557 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L557)

<a id="gate-0b4fa877c6cdf858"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 557 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L557)

<a id="gate-f93b03982cc886e0"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 557 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L557)

<a id="gate-0715eeaaf404fc99"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cutlass@71275920 第 557 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L557)

<a id="gate-1b832b0f5bc27a0f"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cutlass@df18f5e4 第 556 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L556)

## sm90_epilogue_tma_warpspecialized · `CollectiveEpilogue`

<a id="gate-ee3dffede8b7943b"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cute-gemm@37f3a01e 第 115 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L115)

<a id="gate-2c828d740feb8932"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L126)

<a id="gate-9ce581cf46af5b63"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [hpc-ops@383b07ad 第 126 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L126)

<a id="gate-b29a241eb8746693"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L126)

<a id="gate-9fc7de1cea75c63d"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L126)

<a id="gate-05c90d3e1e013355"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@df18f5e4 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L125)

<a id="gate-48a759f0dba5eaad"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 116 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L116)

<a id="gate-734c13c0fc3ac37a"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L127)

<a id="gate-a94a4a355356bbb8"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 127 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L127)

<a id="gate-c7d87324f8c39557"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L127)

<a id="gate-336d161c0c653f55"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L127)

<a id="gate-0cef4b43cc955b2e"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cutlass@df18f5e4 第 126 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L126)

<a id="gate-93b7727a4788be8e"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 117 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L117)

<a id="gate-3f38a876970c534e"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L128)

<a id="gate-7d73802b37bc34cb"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 128 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L128)

<a id="gate-671a96019960ac78"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L128)

<a id="gate-f1d9172bc1b4d38e"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@71275920 第 128 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L128)

<a id="gate-d2df337fedfc2c54"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@df18f5e4 第 127 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L127)

<a id="gate-32fd3f1a4fd8acbd"></a> `rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 120 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L120)

<a id="gate-636b24740d2631ac"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L131)

<a id="gate-2f733aed9e388342"></a> `rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 131 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L131)

<a id="gate-810456ad1b188035"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 131 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L131)

<a id="gate-8b65866f0660abd9"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 131 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L131)

<a id="gate-e5095944a7cf9627"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 130 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L130)

<a id="gate-d57b50f5714e40ad"></a> `rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 121 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L121)

<a id="gate-b8b44fdbb8d856cc"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L132)

<a id="gate-5169e2fc6ad482a5"></a> `rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 132 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L132)

<a id="gate-155e360a3c7bd2f2"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L132)

<a id="gate-ee0f9de56d0d6611"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 132 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L132)

<a id="gate-c56bed9f4cd93ff2"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 131 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L131)

<a id="gate-bf4766dfa8399393"></a> `NonVoidElementD` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L138)

<a id="gate-0800b50c1b6e696c"></a> `NonVoidElementD` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 138 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L138)

<a id="gate-c9a418c0cd56ff00"></a> `NonVoidElementD` 必须排除void 类型条件。 [cutlass@f3fde583 第 138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L138)

<a id="gate-931096f7e0858295"></a> `NonVoidElementD` 必须排除void 类型条件。 [cutlass@71275920 第 138 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L138)

<a id="gate-1cb261db82d90b30"></a> `NonVoidElementD` 必须排除void 类型条件。 [cutlass@df18f5e4 第 137 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L137)

<a id="gate-fcfaa1b156898399"></a> `SmemElementD` 必须排除void 类型条件。 [cute-gemm@37f3a01e 第 127 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L127)

<a id="gate-5816d155ece5a227"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 118 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L118)

<a id="gate-a7d1bdf4f0cca837"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L129)

<a id="gate-3faa296857a2e6dc"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L129)

<a id="gate-1eb89b63b8f2df47"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L129)

<a id="gate-b7e20d4ec5b25b4d"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@71275920 第 129 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L129)

<a id="gate-30ec0a7ed9e0ab64"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L128)

<a id="gate-9cc688361e360849"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 119 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L119)

<a id="gate-b7e691f344634f21"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L130)

<a id="gate-6430c4df96e0882e"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L130)

<a id="gate-cdefedc496412d7e"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L130)

<a id="gate-539c3a4a4ec6c4e6"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L130)

<a id="gate-5ed2a2e2c9f0a482"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L129)

## sm90_visitor_compute_tma_warpspecialized · `ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`

<a id="gate-a23a1c291c1c50ba"></a> `FragmentSize` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 486 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L486)

<a id="gate-94c5c161a7381110"></a> `FragmentSize` 可被 `8` 整除。 [cutlass@e8ecfad7 第 529 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L529)

<a id="gate-3d49475d5525b423"></a> `FragmentSize` 可被 `8` 整除。 [cutlass@f3fde583 第 529 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L529)

<a id="gate-53d1c28d4ad7e1ce"></a> `FragmentSize` 可被 `8` 整除。 [cutlass@df18f5e4 第 529 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L529)

## sm90_visitor_compute_tma_warpspecialized · `Sm90AuxLoad< Stages, EpilogueTile, cutlass::uint1b_t, StrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >`

<a id="gate-651eb5e562a3820e"></a> `Alignment` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 583 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L583)

<a id="gate-2640b4c2bd62d9d3"></a> `Alignment` 可被 `128` 整除。 [cutlass@e8ecfad7 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L628)

<a id="gate-4fba78b17caf25d8"></a> `Alignment` 可被 `128` 整除。 [cutlass@f3fde583 第 628 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L628)

<a id="gate-a93b968ad514f814"></a> `Alignment` 可被 `128` 整除。 [cutlass@df18f5e4 第 628 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L628)

## sm90_visitor_load_tma_warpspecialized · `Sm90AuxArrayLoad`

<a id="gate-9111dd563e79a640"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 618 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L618)

## sm90_visitor_load_tma_warpspecialized · `Sm90AuxLoad`

<a id="gate-db73c2a20aa2df36"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L147)

<a id="gate-79c43966af6cf725"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L214)

<a id="gate-09ec6f3e1bcc4f75"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [hpc-ops@383b07ad 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L214)

<a id="gate-7cbd480b5a8f2ca1"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L214)

<a id="gate-a77ee1f27daf53f2"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cutlass@df18f5e4 第 214 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L214)

## sm90_visitor_load_tma_warpspecialized · `Sm90ColBroadcast`

<a id="gate-e1455e6fdd6e2192"></a> 以下任选一项：（`StrideMNL`、`Stride<_1,_0, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_1,_0,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 699 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L699)

<a id="gate-01b775a22b8f9720"></a> `Alignment * sizeof_bits_v<Element>` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 698 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L698)

<a id="gate-2f8e2b80253df1b1"></a> `Stages` 必须等于 `0`。 [cute-gemm@37f3a01e 第 697 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L697)

<a id="gate-be3b395bec573c95"></a> `Stages` 必须等于 `0`。 [cutlass@e8ecfad7 第 1635 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1635)

<a id="gate-5c88c553b07a22d0"></a> `Stages` 必须等于 `0`。 [hpc-ops@383b07ad 第 1245 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1245)

<a id="gate-8b67510472898167"></a> `Stages` 必须等于 `0`。 [cutlass@f3fde583 第 1245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1245)

[返回SM90 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
