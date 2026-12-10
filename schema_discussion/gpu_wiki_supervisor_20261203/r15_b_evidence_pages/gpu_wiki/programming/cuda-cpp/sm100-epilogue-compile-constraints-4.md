# SM100 epilogue · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_epilogue_nosmem · `::operator()`

<a id="gate-3ecb44d89a9742da"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L387)

<a id="gate-920fd89c9292826d"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 605 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L605)

<a id="gate-5135521b93e65b56"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 242 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L242)

<a id="gate-d6badd4c74b7c27a"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 387 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L387)

<a id="gate-4e33a398507966ee"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 605 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L605)

<a id="gate-87f64d6af4788f6f"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 238 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L238)

<a id="gate-2638b95b314055d6"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 383 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L383)

<a id="gate-94644ae8d758ec76"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 597 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L597)

<a id="gate-497c3eded078e6e4"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 238 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L238)

<a id="gate-456e9ef95c993cdd"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 383 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L383)

<a id="gate-f2b165e3b961ac15"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 597 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L597)

<a id="gate-dfa3098c6ca093b0"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 220 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L220)

<a id="gate-9d0686e332296928"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 366 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L366)

<a id="gate-a9f84a0625d51704"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 576 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L576)

<a id="gate-626d89baf365b403"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L243)

<a id="gate-03d672cec1cec76a"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L389)

<a id="gate-d92750cc79a80d62"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 243 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L243)

<a id="gate-11e455ed16d4aa7e"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 389 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L389)

<a id="gate-1405de8491ea0552"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L239)

<a id="gate-72f3882206dde344"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 385 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L385)

<a id="gate-8a87ad5a50523ead"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 239 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L239)

<a id="gate-ffd9ef35ce45bddf"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 385 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L385)

<a id="gate-06c34f19970b347f"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 221 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L221)

<a id="gate-654b943d94a877d8"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 368 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L368)

## sm100_epilogue_planar_complex_tma_warpspecialized · `::store`

<a id="gate-ae1813955195f82f"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 529 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L529)

<a id="gate-f54d9f418dcbc94f"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 699 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L699)

<a id="gate-8607446770fa2710"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@e8ecfad7 第 679 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L679)

<a id="gate-caa456f12ba42004"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L533)

<a id="gate-4285feb8c9144031"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L532)

<a id="gate-ab97c931384ec00b"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@e8ecfad7 第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L531)

## sm100_epilogue_planar_complex_tma_warpspecialized · `CollectiveEpilogue`

<a id="gate-7f738cb9a2113d31"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@e8ecfad7 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L124)

<a id="gate-e2f4528972f5665a"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L125)

## sm100_epilogue_tma_warpspecialized · `::store`

<a id="gate-344ff1c1a3af1c86"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 992 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L992)

<a id="gate-666f2eb5803cb57f"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 992 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L992)

<a id="gate-039938dbc37f5c30"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 984 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L984)

<a id="gate-f3a46024ead55a38"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L594)

<a id="gate-ae5d4e36f57c3de7"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 594 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L594)

<a id="gate-2f1406bfb0eef2e7"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 589 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L589)

<a id="gate-53c4fecc7080338d"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 758 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L758)

<a id="gate-e098f962ea30deae"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 1117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1117)

<a id="gate-dc8447eb2e70cd10"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@f3fde583 第 758 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L758)

<a id="gate-ed4a7409817e3c65"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@f3fde583 第 1117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1117)

<a id="gate-da568d5c95dea55a"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@df18f5e4 第 757 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L757)

<a id="gate-53ae1fd80bda39ed"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@df18f5e4 第 1109 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1109)

<a id="gate-8fef22100473af03"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@e8ecfad7 第 737 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L737)

<a id="gate-10bb826d3c223672"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@f3fde583 第 737 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L737)

<a id="gate-452d7fb62ddf413f"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@df18f5e4 第 736 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L736)

<a id="gate-71eed1a42b522911"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@e8ecfad7 第 993 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L993)

<a id="gate-9f647afe376b73c1"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@f3fde583 第 993 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L993)

<a id="gate-ba75869df8b57262"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@df18f5e4 第 985 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L985)

<a id="gate-83e52fcb02f0bb71"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 598 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L598)

<a id="gate-eb1a414d879cf576"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 995 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L995)

<a id="gate-fb884eb9d254b149"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 598 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L598)

<a id="gate-8edd51943d59dd42"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 995 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L995)

<a id="gate-05a5fbfd316c4f8b"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 593 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L593)

<a id="gate-392017138e64926f"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 987 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L987)

<a id="gate-c73c9dc5bd679374"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 597 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L597)

<a id="gate-101eac4dcd9d8b3c"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 994 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L994)

<a id="gate-36dbf9f41fee74a7"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 597 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L597)

<a id="gate-dcf1601e533beb9c"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 994 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L994)

<a id="gate-87a71d4b65cf6f09"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 592 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L592)

<a id="gate-7090ffebbf8125f0"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 986 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L986)

<a id="gate-04ed786291915e05"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 595 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L595)

<a id="gate-e82418fdaf07074e"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 595 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L595)

<a id="gate-01dc41b23ba7c30c"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@df18f5e4 第 590 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L590)

<a id="gate-74ce17513f7e6fb9"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@e8ecfad7 第 596 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L596)

<a id="gate-30e7b0054ff012b7"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@f3fde583 第 596 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L596)

<a id="gate-8ea1a01f9af4bdb4"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@df18f5e4 第 591 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L591)

## sm100_epilogue_tma_warpspecialized · `CollectiveEpilogue`

<a id="gate-3fdf9332c37c6641"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L129)

<a id="gate-a924be1f0dfe98d4"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L129)

<a id="gate-8bdcb0b6943656de"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L129)

<a id="gate-b0d098f876db580d"></a> `StagesC` 最小为 `1`。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L139)

<a id="gate-a5dfe91afcda0555"></a> `StagesC` 最小为 `1`。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L139)

<a id="gate-ae93b96384b10644"></a> `StagesC` 最小为 `1`。 [cutlass@df18f5e4 第 139 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L139)

<a id="gate-9cd28cefd0a99c1a"></a> `StagesD` 最小为 `1`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L140)

<a id="gate-7726b49a086ac854"></a> `StagesD` 最小为 `1`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L140)

<a id="gate-a113a01648c3eaea"></a> `StagesD` 最小为 `1`。 [cutlass@df18f5e4 第 140 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L140)

<a id="gate-1a596d2eb2a09b1e"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L130)

<a id="gate-2b9aa712784ed996"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L130)

<a id="gate-ce6459106ff7f0e2"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@df18f5e4 第 130 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L130)

## sm100_visitor_compute_tma_warpspecialized · `Sm100BatchNormApply`

<a id="gate-f74b54ffb9fc0f29"></a> `Alignment * sizeof_bits_v<ElementScalar>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L95)

<a id="gate-49b97a141b53fdde"></a> `Alignment * sizeof_bits_v<ElementScalar>` 可被 `128` 整除。 [cutlass@f3fde583 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L95)

<a id="gate-6fd893e3ce2dbace"></a> `StrideMNL`、`Stride<_0,_1,_0>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L96)

<a id="gate-2982004011e96678"></a> `StrideMNL`、`Stride<_0,_1,_0>` 必须满足“类型相同”。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L96)

## sm100_visitor_store_tma_warpspecialized · `Sm100BlockScaleFactorColStore`

<a id="gate-5a5ce40f1d77a91b"></a> `size<0>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@e8ecfad7 第 349 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L349)

<a id="gate-bdbe7bb9d2f35eae"></a> `size<0>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@f3fde583 第 349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L349)

<a id="gate-3ebe6ffa69674a90"></a> 以下任选一项：（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `8`）。 [cutlass@e8ecfad7 第 350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L350)

<a id="gate-27fb217f652ed9da"></a> 以下任选一项：（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）；（`size<0>(EpilogueTile{}) / SFVecSize` 必须等于 `8`）。 [cutlass@f3fde583 第 350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L350)

## sm100_visitor_store_tma_warpspecialized · `Sm100BlockScaleFactorColStore::ConsumerStoreCallbacks`

<a id="gate-2981a7061b64cf46"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 467 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L467)

<a id="gate-1a69d7441af085df"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@f3fde583 第 467 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L467)

## sm100_visitor_store_tma_warpspecialized · `Sm100BlockScaleFactorColStore::ConsumerStoreCallbacks::find_amax`

<a id="gate-5a367d5e40f515c2"></a> 当 `条件分支 (SFVecSize == 32)，前项的 else 分支，条件分支 (SFVecSize == 16)，前项的 else 分支，条件分支 (SFVecSize == 64)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 513 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L513)

<a id="gate-47a0ff194f9a401d"></a> 当 `条件分支 (SFVecSize == 32)，前项的 else 分支，条件分支 (SFVecSize == 16)，前项的 else 分支，条件分支 (SFVecSize == 64)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 513 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L513)

## sm100_visitor_store_tma_warpspecialized · `Sm100BlockScaleFactorRowStore`

<a id="gate-10fa8e28344d3b62"></a> `size<1>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L111)

<a id="gate-04a94a2eb73fc580"></a> `size<1>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L111)

<a id="gate-453b3b26c42d3628"></a> `size<1>(EpilogueTile{})` 可被 `SFVecSize` 整除。 [cutlass@df18f5e4 第 110 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L110)

<a id="gate-ebe133270920725c"></a> 以下任选一项：（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `8`）。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L112)

<a id="gate-da6183558bfea2d6"></a> 以下任选一项：（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `8`）。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L112)

<a id="gate-334daae0a5044f33"></a> 以下任选一项：（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `1`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `2`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `4`）；（`size<1>(EpilogueTile{}) / SFVecSize` 必须等于 `8`）。 [cutlass@df18f5e4 第 111 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L111)

## sm100_visitor_store_tma_warpspecialized · `Sm100BlockScaleFactorRowStore::ConsumerStoreCallbacks`

<a id="gate-cc19371823b597ce"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L214)

<a id="gate-9f73beb69c81f555"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L214)

<a id="gate-f5dad0daabb6fb90"></a> `ElementType`、`ElementCompute` 必须满足“类型相同”。 [cutlass@df18f5e4 第 213 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L213)

## sm100_visitor_store_tma_warpspecialized · `Sm100BlockScaleFactorRowStore::ConsumerStoreCallbacks::visit`

<a id="gate-d749ef567e5435e7"></a> `FragmentSize` 可被 `SFVecSize` 整除。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L232)

<a id="gate-8a2e3bc45e34ce90"></a> `FragmentSize` 可被 `SFVecSize` 整除。 [cutlass@f3fde583 第 232 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L232)

<a id="gate-2c003ba4d8b1512e"></a> `FragmentSize` 可被 `SFVecSize` 整除。 [cutlass@df18f5e4 第 231 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L231)

[返回SM100 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
