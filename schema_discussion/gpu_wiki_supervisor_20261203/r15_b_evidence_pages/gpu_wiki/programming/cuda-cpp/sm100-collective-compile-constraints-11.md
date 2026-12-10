# SM100 collective · 编译时的形状与类型条件（11）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_mma_array_warpspecialized · `CollectiveMma`

<a id="gate-c2b3782caabf4035"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@71275920 第 175 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L175)

<a id="gate-8a4364b17f1f7199"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 171 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L171)

## sm100_mma_array_warpspecialized_blockwise_scaling · `::accum`

<a id="gate-6bc6c9e76cd8b2a8"></a> `cosize(tTR_rSFA_layout)` 必须等于 `size(tTR_rSFA_compact)`。 [cutlass@e8ecfad7 第 1140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1140)

<a id="gate-fa7fcd664a90e7d9"></a> `cosize(tTR_rSFA_layout)` 必须等于 `size(tTR_rSFA_compact)`。 [hpc-ops@383b07ad 第 1137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1137)

<a id="gate-79db25ccf3fb16d2"></a> `cosize(tTR_rSFA_layout)` 必须等于 `size(tTR_rSFA_compact)`。 [cutlass@f3fde583 第 1137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1137)

<a id="gate-ebad48622259415e"></a> `cosize(tTR_rSFB_layout)` 必须等于 `size(tTR_rSFB_compact)`。 [cutlass@e8ecfad7 第 1141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1141)

<a id="gate-c2f380fedaa7f1ed"></a> `cosize(tTR_rSFB_layout)` 必须等于 `size(tTR_rSFB_compact)`。 [hpc-ops@383b07ad 第 1138 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1138)

<a id="gate-11640434ad407c0b"></a> `cosize(tTR_rSFB_layout)` 必须等于 `size(tTR_rSFB_compact)`。 [cutlass@f3fde583 第 1138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1138)

<a id="gate-bf74967a0207f29f"></a> `rank(decltype(tTR_sSFA_epi){})` 必须等于 `7`。 [cutlass@e8ecfad7 第 1114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1114)

<a id="gate-ef9fd54e94656369"></a> `rank(decltype(tTR_sSFA_epi){})` 必须等于 `7`。 [hpc-ops@383b07ad 第 1111 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1111)

<a id="gate-e43f0c41d75ef471"></a> `rank(decltype(tTR_sSFA_epi){})` 必须等于 `7`。 [cutlass@f3fde583 第 1111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1111)

<a id="gate-3fe91ac2805c2fbe"></a> `size<0>(EpilogueTile{})` 最大为 `size<0>(CtaShape_MNK{})`。 [cutlass@e8ecfad7 第 1066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1066)

<a id="gate-90849f36c555318e"></a> `size<0>(EpilogueTile{})` 最大为 `size<0>(CtaShape_MNK{})`。 [hpc-ops@383b07ad 第 1063 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1063)

<a id="gate-caa58467691da66b"></a> `size<0>(EpilogueTile{})` 最大为 `size<0>(CtaShape_MNK{})`。 [cutlass@f3fde583 第 1063 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1063)

<a id="gate-f4cc65f69fdc77ec"></a> `sSFA 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@e8ecfad7 第 1085 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1085)

<a id="gate-12fc1a463e6d1583"></a> `sSFA 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [hpc-ops@383b07ad 第 1082 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1082)

<a id="gate-65e7315a75a921be"></a> `sSFA 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@f3fde583 第 1082 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1082)

<a id="gate-52b17327b444d5f5"></a> `sSFB 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@e8ecfad7 第 1096 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1096)

<a id="gate-d00c880619898a19"></a> `sSFB 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [hpc-ops@383b07ad 第 1093 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1093)

<a id="gate-35853fdcae801fbd"></a> `sSFB 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@f3fde583 第 1093 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1093)

<a id="gate-7c35348c19c7ef7f"></a> `size<1>(EpilogueTile{})` 最大为 `size<1>(CtaShape_MNK{})`。 [cutlass@e8ecfad7 第 1067 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1067)

<a id="gate-a20d43a0ee25b125"></a> `size<1>(EpilogueTile{})` 最大为 `size<1>(CtaShape_MNK{})`。 [hpc-ops@383b07ad 第 1064 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1064)

<a id="gate-7d6c4de331f775ce"></a> `size<1>(EpilogueTile{})` 最大为 `size<1>(CtaShape_MNK{})`。 [cutlass@f3fde583 第 1064 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1064)

<a id="gate-e733d2d50492a56b"></a> `sSFA 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@e8ecfad7 第 1086 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1086)

<a id="gate-b5a95052a1e437b4"></a> `sSFA 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [hpc-ops@383b07ad 第 1083 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1083)

<a id="gate-81e416847a5dbe9d"></a> `sSFA 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@f3fde583 第 1083 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1083)

<a id="gate-8323fe32e74c0357"></a> `sSFB 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@e8ecfad7 第 1097 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1097)

<a id="gate-46971f93c22e0cb4"></a> `sSFB 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [hpc-ops@383b07ad 第 1094 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1094)

<a id="gate-61f73d6ecaebd79b"></a> `sSFB 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@f3fde583 第 1094 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1094)

## sm100_mma_array_warpspecialized_blockwise_scaling · `::load_sf_update`

<a id="gate-e5f7c864bde6dc4d"></a> `rank(decltype(gSFA_mkl){})` 必须等于 `5`。 [cutlass@e8ecfad7 第 705 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L705)

<a id="gate-ec634ebc2d573440"></a> `rank(decltype(gSFA_mkl){})` 必须等于 `5`。 [hpc-ops@383b07ad 第 702 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L702)

<a id="gate-3bca27e56f87a1ac"></a> `rank(decltype(gSFA_mkl){})` 必须等于 `5`。 [cutlass@f3fde583 第 702 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L702)

<a id="gate-fe6d7b0d2d9dff8b"></a> `rank(decltype(gSFB_nkl){})` 必须等于 `5`。 [cutlass@e8ecfad7 第 706 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L706)

<a id="gate-299c63ef3cd0ef0e"></a> `rank(decltype(gSFB_nkl){})` 必须等于 `5`。 [hpc-ops@383b07ad 第 703 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L703)

<a id="gate-9c1ef1082c149906"></a> `rank(decltype(gSFB_nkl){})` 必须等于 `5`。 [cutlass@f3fde583 第 703 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L703)

<a id="gate-98672d6196481a64"></a> `rank(decltype(tSFAgSFA_mkl){})` 必须等于 `6`。 [cutlass@e8ecfad7 第 729 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L729)

<a id="gate-a01d0c1129b45d2d"></a> `rank(decltype(tSFAgSFA_mkl){})` 必须等于 `6`。 [hpc-ops@383b07ad 第 726 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L726)

<a id="gate-e94a48fbb84d05cb"></a> `rank(decltype(tSFAgSFA_mkl){})` 必须等于 `6`。 [cutlass@f3fde583 第 726 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L726)

<a id="gate-03fa27e213871dac"></a> `rank(decltype(tSFBgSFB_nkl){})` 必须等于 `6`。 [cutlass@e8ecfad7 第 730 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L730)

<a id="gate-6bcc30cd29c1b7b4"></a> `rank(decltype(tSFBgSFB_nkl){})` 必须等于 `6`。 [hpc-ops@383b07ad 第 727 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L727)

<a id="gate-1088f523cfc644a7"></a> `rank(decltype(tSFBgSFB_nkl){})` 必须等于 `6`。 [cutlass@f3fde583 第 727 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L727)

## sm100_mma_array_warpspecialized_blockwise_scaling · `::mma`

<a id="gate-9444f7c2101f7d0f"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 981 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L981)

<a id="gate-2d722c59dd57fd81"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 978 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L978)

<a id="gate-e4d9e3f7d2364d95"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 978 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L978)

<a id="gate-6ed46c1d39d3ef84"></a> `remove_cvref_t<decltype(acc)>` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1019 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1019)

<a id="gate-59c231b1e000ced3"></a> `remove_cvref_t<decltype(acc)>` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1016 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1016)

<a id="gate-58603a15049210aa"></a> `remove_cvref_t<decltype(acc)>` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1016 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1016)

<a id="gate-0cef8920696402e9"></a> `rank(FrgLayout{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 982 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L982)

<a id="gate-3f5a275f307d2e58"></a> `rank(FrgLayout{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 979 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L979)

<a id="gate-1aafb4f19d98f49d"></a> `rank(FrgLayout{})` 必须等于 `4`。 [cutlass@f3fde583 第 979 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L979)

<a id="gate-af17ede0f21e5962"></a> `rank(remove_cvref_t<decltype(acc)>{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1020 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1020)

<a id="gate-2acec73bb35066e4"></a> `rank(remove_cvref_t<decltype(acc)>{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 1017 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1017)

<a id="gate-c6a3b59aad49c2e7"></a> `rank(remove_cvref_t<decltype(acc)>{})` 必须等于 `3`。 [cutlass@f3fde583 第 1017 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L1017)

## sm100_mma_array_warpspecialized_blockwise_scaling · `::mma_init`

<a id="gate-01848dcac0d67b4f"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 784 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L784)

<a id="gate-16801ec751e223e9"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 781 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L781)

<a id="gate-e46b44bf0828f332"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 781 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L781)

<a id="gate-3ef1bd963736ef57"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 785 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L785)

<a id="gate-a94433e1b63ea7cc"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 782 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L782)

<a id="gate-4355e69520c95473"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 782 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L782)

<a id="gate-bf335671d5151e37"></a> `tCrA_ 的秩` 必须等于 `_4{}`。 [cutlass@e8ecfad7 第 766 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L766)

<a id="gate-32dea36bff10d765"></a> `tCrA_ 的秩` 必须等于 `_4{}`。 [hpc-ops@383b07ad 第 763 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L763)

<a id="gate-47bc797739a87f60"></a> `tCrA_ 的秩` 必须等于 `_4{}`。 [cutlass@f3fde583 第 763 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L763)

## sm100_mma_array_warpspecialized_blockwise_scaling · `CollectiveMma`

<a id="gate-322a0279953b6991"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L222)

<a id="gate-66dc47e7c5213602"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 219 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L219)

<a id="gate-649c43c25d2a88e9"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L219)

<a id="gate-7cb09cedcda27123"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L230)

<a id="gate-76e1a176b8a65d7c"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 227 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L227)

<a id="gate-f9e0392e09cfac3f"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 227 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L227)

<a id="gate-c8605fd533d8b247"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L224)

<a id="gate-fa4d5633dcc90387"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L221)

<a id="gate-ac3794f9958a9e6e"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L221)

<a id="gate-c0a1fe773899dd76"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L232)

<a id="gate-d354334d1a854e19"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 229 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L229)

<a id="gate-3aeed2cc1080a187"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 229 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L229)

<a id="gate-8c3d68a3e0a30559"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L143)

<a id="gate-5da375aad528d9a4"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L140)

<a id="gate-92bbd03c83b9ab98"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L140)

<a id="gate-8a053ee8861b92c0"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L250)

<a id="gate-11ee36eab1c0f3cf"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 247 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L247)

<a id="gate-c5a90caba492512c"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L247)

<a id="gate-1ec97e8e18933c66"></a> `ScaleGranularityK % size<2>(typename TiledMma::AtomShape_MNK{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L163)

<a id="gate-d81b4402de37dec7"></a> `ScaleGranularityK % size<2>(typename TiledMma::AtomShape_MNK{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L160)

<a id="gate-f587ccdf13866e34"></a> `ScaleGranularityK % size<2>(typename TiledMma::AtomShape_MNK{})` 必须等于 `0`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L160)

<a id="gate-d2a36b0f17c03647"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 251 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L251)

<a id="gate-863663dabed63c91"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 248 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L248)

<a id="gate-23ed510077b773b0"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 248 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L248)

<a id="gate-bde5244667821095"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L226)

<a id="gate-8ecb16034215cdb5"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 223 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L223)

<a id="gate-6b1e4973af960dae"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L223)

<a id="gate-d348f3fa423c1391"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L234)

<a id="gate-a6764146275e9d3e"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 231 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L231)

<a id="gate-b2f224bb5e21ab92"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L231)

<a id="gate-d0f1d3e5a1878f74"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L117)

<a id="gate-dba810c0d2af73d6"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 114 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L114)

<a id="gate-8409612014893017"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L114)

<a id="gate-30c5d112d70e333e"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L221)

<a id="gate-c9434b12662da457"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 218 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L218)

<a id="gate-7fe8325f89686372"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L218)

<a id="gate-ca39ac1aa9d77d8c"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L229)

<a id="gate-9edd2ddd5d869e5a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 226 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L226)

<a id="gate-976422115b726fd2"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 226 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L226)

<a id="gate-bb906ae957aea5e0"></a> `size<0>(CtaShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@e8ecfad7 第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L167)

<a id="gate-7331f6432b30cfcf"></a> `size<0>(CtaShape_MNK{})` 最小为 `ScaleGranularityM`。 [hpc-ops@383b07ad 第 164 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L164)

<a id="gate-f7a16986b4ee44ea"></a> `size<0>(CtaShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@f3fde583 第 164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L164)

<a id="gate-b9450ebb1becaf25"></a> 同时满足：（`size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除）；（`ScaleGranularityM` 最大为 `size<0>(TileShape{})`）。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L152)

<a id="gate-e2fe6b91c4fd5533"></a> 同时满足：（`size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除）；（`ScaleGranularityM` 最大为 `size<0>(TileShape{})`）。 [hpc-ops@383b07ad 第 149 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L149)

<a id="gate-c94db01ef07c972c"></a> 同时满足：（`size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除）；（`ScaleGranularityM` 最大为 `size<0>(TileShape{})`）。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L149)

<a id="gate-0f944fca155f5777"></a> `size<1, 0>(InternalLayoutSFA{})` 必须等于 `size<1, 0>(InternalLayoutSFB{})`。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L158)

<a id="gate-1760a363edb5fb3f"></a> `size<1, 0>(InternalLayoutSFA{})` 必须等于 `size<1, 0>(InternalLayoutSFB{})`。 [hpc-ops@383b07ad 第 155 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L155)

<a id="gate-5019d7271b07f090"></a> `size<1, 0>(InternalLayoutSFA{})` 必须等于 `size<1, 0>(InternalLayoutSFB{})`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L155)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
