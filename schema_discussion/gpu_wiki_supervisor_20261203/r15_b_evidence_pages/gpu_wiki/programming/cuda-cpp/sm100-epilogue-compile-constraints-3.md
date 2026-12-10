# SM100 epilogue · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_epilogue_array_tma_warpspecialized · `::store`

<a id="gate-d29df03527f64e45"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@147f5673 第 805 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L805)

<a id="gate-ef32b21cfe75361d"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@71275920 第 805 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L805)

<a id="gate-71374ec3a1b6a26e"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@df18f5e4 第 773 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L773)

<a id="gate-69eb7088e2b300af"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@e8ecfad7 第 1071 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1071)

<a id="gate-1dc13c20903fef36"></a> `rank(AccLayout{})` 必须等于 `5`。 [hpc-ops@383b07ad 第 1071 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1071)

<a id="gate-111b9b809d244321"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@f3fde583 第 1045 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1045)

<a id="gate-54b50a43cad39c29"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@147f5673 第 1071 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1071)

<a id="gate-219df517a48492cb"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@71275920 第 1071 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1071)

<a id="gate-5ed58a63b9866b04"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@df18f5e4 第 1026 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1026)

<a id="gate-79c8a8c3feed2a0e"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L662)

<a id="gate-c8aa3e2deb533af6"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 1073 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1073)

<a id="gate-3275067b87f4b055"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 662 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L662)

<a id="gate-63bb36f7fd82d294"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 1073 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1073)

<a id="gate-6d2121d0e2d9fdec"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 641 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L641)

<a id="gate-be13f021824c3875"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 1047 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1047)

<a id="gate-43d0945bfacbb7d5"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 662 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L662)

<a id="gate-8394b8d1b8c646c1"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 1073 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1073)

<a id="gate-0e58fdb37957c342"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 662 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L662)

<a id="gate-1e5ae0ba05cba086"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 1073 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1073)

<a id="gate-7d77321a22a8f6ac"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 627 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L627)

<a id="gate-625458ea00a1c569"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 1028 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1028)

<a id="gate-7139092e31392697"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L661)

<a id="gate-8046b2fa1ad40320"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 1072 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1072)

<a id="gate-3fb14261aca93fe5"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 661 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L661)

<a id="gate-06530c6a20e9b571"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 1072 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1072)

<a id="gate-289fccc23851a0c7"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 640 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L640)

<a id="gate-4d45f843819105e4"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 1046 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1046)

<a id="gate-d9991c2fdb1272df"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 661 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L661)

<a id="gate-fe637337a8993dc3"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 1072 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1072)

<a id="gate-7ab9b0fcb1efb762"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 661 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L661)

<a id="gate-2e27eabe0b6cc485"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 1072 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1072)

<a id="gate-5b0a7a36f7a61b84"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 626 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L626)

<a id="gate-219ed68ebb9e30a5"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 1027 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1027)

<a id="gate-7ed651458cc5e25f"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 659 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L659)

<a id="gate-6cf5dfae3d047f41"></a> `accumulators 的秩` 必须等于 `3`。 [hpc-ops@383b07ad 第 659 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L659)

<a id="gate-62348c48dda6e471"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 638 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L638)

<a id="gate-d088188df3d24025"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@147f5673 第 659 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L659)

<a id="gate-6675d72ee8f3ba7e"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@71275920 第 659 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L659)

<a id="gate-766fb73fd24fab1c"></a> `accumulators 的秩` 必须等于 `3`。 [cutlass@df18f5e4 第 624 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L624)

<a id="gate-e9a7110879e40270"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@e8ecfad7 第 660 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L660)

<a id="gate-89428f5fb7d39646"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [hpc-ops@383b07ad 第 660 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L660)

<a id="gate-1b959d006f47cd14"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@f3fde583 第 639 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L639)

<a id="gate-7bfcc4f537994b84"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@147f5673 第 660 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L660)

<a id="gate-38e7e1c6dee4e82f"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@71275920 第 660 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L660)

<a id="gate-93b1c70400a47270"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@df18f5e4 第 625 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L625)

## sm100_epilogue_array_tma_warpspecialized · `CollectiveEpilogue`

<a id="gate-e065f6bfa745cf7d"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L129)

<a id="gate-48481bf5d9f00dbe"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L129)

<a id="gate-aeba8dc74219f0dc"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L128)

<a id="gate-c8ad6da6e9e69aee"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@147f5673 第 129 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L129)

<a id="gate-fca1af1328af9f1a"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@71275920 第 129 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L129)

<a id="gate-83520f38de12ac3f"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L128)

<a id="gate-48f1ccb8c617ef55"></a> `StagesC` 最小为 `1`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L147)

<a id="gate-b073358774562f82"></a> `StagesC` 最小为 `1`。 [hpc-ops@383b07ad 第 147 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L147)

<a id="gate-fd0357a9fe6d1833"></a> `StagesC` 最小为 `1`。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="gate-7025a8dfe4e2e08a"></a> `StagesC` 最小为 `1`。 [cutlass@147f5673 第 147 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L147)

<a id="gate-83bddeef0247ed0d"></a> `StagesC` 最小为 `1`。 [cutlass@71275920 第 147 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L147)

<a id="gate-5807cdeb610e6539"></a> `StagesC` 最小为 `1`。 [cutlass@df18f5e4 第 138 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L138)

<a id="gate-73912ff1fa974e8e"></a> `StagesD` 最小为 `1`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L148)

<a id="gate-d26949408d794409"></a> `StagesD` 最小为 `1`。 [hpc-ops@383b07ad 第 148 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L148)

<a id="gate-6df84eb437b50400"></a> `StagesD` 最小为 `1`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="gate-84d176d7d5563174"></a> `StagesD` 最小为 `1`。 [cutlass@147f5673 第 148 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L148)

<a id="gate-213e61f5e797c869"></a> `StagesD` 最小为 `1`。 [cutlass@71275920 第 148 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L148)

<a id="gate-1dd62432b60747ad"></a> `StagesD` 最小为 `1`。 [cutlass@df18f5e4 第 139 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="gate-319aff450af34d2d"></a> `GmemElementD` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-ac68a0db66d85120"></a> `GmemElementD` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-6c52fbf09dceaf9b"></a> `GmemElementD` 必须排除void 类型条件。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L137)

<a id="gate-a32877f3348dfdf2"></a> `GmemElementD` 必须排除void 类型条件。 [cutlass@147f5673 第 141 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-62fc640118b2477e"></a> `GmemElementD` 必须排除void 类型条件。 [cutlass@71275920 第 141 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-592d85c2c82ed9cd"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L130)

<a id="gate-ed7c301ddd4055fe"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L130)

<a id="gate-e22a339fa9cf1ad9"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L129)

<a id="gate-71a1c2e0f038c34b"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@147f5673 第 130 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L130)

<a id="gate-643433a289989540"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L130)

<a id="gate-dc772e08b754117e"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L129)

## sm100_epilogue_nosmem · `::operator()`

<a id="gate-353107bab22a412c"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@e8ecfad7 第 607 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L607)

<a id="gate-8ca6e9dd1a1ba164"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [hpc-ops@383b07ad 第 607 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L607)

<a id="gate-b5dac0b5d1eace57"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@f3fde583 第 599 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L599)

<a id="gate-b0ca0d3320b8827c"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@147f5673 第 599 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L599)

<a id="gate-46255a3fbaae4ebb"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@df18f5e4 第 578 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L578)

<a id="gate-2e7d53e08e9a4a4a"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 386 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L386)

<a id="gate-2be0772df12b78de"></a> `AccEngine` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 386 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L386)

<a id="gate-9704580853a0a84d"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 382 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L382)

<a id="gate-7ae0057b79272b7a"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@147f5673 第 382 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L382)

<a id="gate-735aab902dca0eda"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 365 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L365)

<a id="gate-a092471e67c9cabb"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L241)

<a id="gate-ad4b73c721c9afac"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 604 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L604)

<a id="gate-1f96cb837d4e8a6f"></a> `AccEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 241 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L241)

<a id="gate-240998dda3c7936e"></a> `AccEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 604 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L604)

<a id="gate-834db4ae7e6f3d25"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 237 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L237)

<a id="gate-83ac3a4ee1edddb6"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 596 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L596)

<a id="gate-5e771860749530d0"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 237 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L237)

<a id="gate-3367b066fa68b825"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 596 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L596)

<a id="gate-646211d1a33d2cae"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L219)

<a id="gate-8df3a005043b3d05"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 575 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L575)

<a id="gate-f56af966cb366ba8"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@e8ecfad7 第 698 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L698)

<a id="gate-0d691d211809f946"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [hpc-ops@383b07ad 第 698 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L698)

<a id="gate-aaab70169a1a3c98"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@f3fde583 第 690 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L690)

<a id="gate-ab204aca3dc13663"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@147f5673 第 690 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L690)

<a id="gate-73dbb763d450e4be"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@df18f5e4 第 669 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L669)

<a id="gate-da4aa07e6a1cb99b"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@e8ecfad7 第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L388)

<a id="gate-b799f088d63be63a"></a> `rank(AccLayout{})` 必须等于 `5`。 [hpc-ops@383b07ad 第 388 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L388)

<a id="gate-e270d36b6396e58f"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@f3fde583 第 384 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L384)

<a id="gate-84c85e2b49eb0b86"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@147f5673 第 384 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L384)

<a id="gate-54a4e3d176a4b41e"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@df18f5e4 第 367 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L367)

<a id="gate-f34c9cc3d7f0ae07"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L606)

<a id="gate-2690ae37667d1533"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 606 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L606)

<a id="gate-4d71d6a5914111cb"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 598 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L598)

<a id="gate-2b41a122e691455a"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 598 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L598)

<a id="gate-b1893262dc55921e"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 577 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L577)

<a id="gate-e96c899d65f4893c"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L242)

[返回SM100 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
