# SM100 collective · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_fmha_gen_mainloop_warpspecialized · `Sm100FmhaGenMainloopWarpspecialized::correction_rescale`

<a id="gate-387e99a67318b0d3"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@e8ecfad7 第 928 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L928)

<a id="gate-6721b9be40df81f3"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [flashinfer@0cb2bc9b 第 866 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L866)

<a id="gate-1e97185e5d8a901d"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@f3fde583 第 916 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L916)

<a id="gate-10f959f980a8f2a6"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@73c59c05 第 916 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L916)

<a id="gate-71f10f9ad579e07f"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@71275920 第 916 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L916)

<a id="gate-290bee7bad522e90"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@df18f5e4 第 916 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L916)

## sm100_fmha_gen_mainloop_warpspecialized · `Sm100FmhaGenMainloopWarpspecialized::softmax_step`

<a id="gate-67d766974cf60430"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 676 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L676)

<a id="gate-77b0289774bb6976"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L628)

<a id="gate-fbe12fa594142b68"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@f3fde583 第 664 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L664)

<a id="gate-b4916df79c55bf13"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@73c59c05 第 664 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L664)

<a id="gate-f4b641276b3d8667"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@71275920 第 664 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L664)

<a id="gate-ec831a444799e629"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@df18f5e4 第 664 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L664)

<a id="gate-12a5d79571e63d81"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@e8ecfad7 第 675 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L675)

<a id="gate-228bff15166b26d3"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [flashinfer@0cb2bc9b 第 627 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L627)

<a id="gate-b776544b6dfa9fb6"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@f3fde583 第 663 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L663)

<a id="gate-cb6654fdfe484554"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@73c59c05 第 663 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L663)

<a id="gate-5bec01ea0fdffe43"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@71275920 第 663 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L663)

<a id="gate-46104a00f0cc1980"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@df18f5e4 第 663 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L663)

## sm100_fmha_load_cpasync_warpspecialized · `Sm100FmhaLoadCpAsyncWarpspecialized::transpose`

<a id="gate-44ac138582dd569d"></a> `t 的秩` 必须等于 `_2{}`。 [cutlass@e8ecfad7 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L104)

<a id="gate-9f1edc942cbc19c3"></a> `t 的秩` 必须等于 `_2{}`。 [flashinfer@0cb2bc9b 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L83)

<a id="gate-67f284044c8608f4"></a> `t 的秩` 必须等于 `_2{}`。 [cutlass@f3fde583 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L104)

<a id="gate-59311a4e43822f15"></a> `t 的秩` 必须等于 `_2{}`。 [cutlass@df18f5e4 第 104 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L104)

## sm100_fmha_mla_fwd_mainloop_tma_warpspecialized · `Sm100MlaFwdMainloopTmaWarpspecialized`

<a id="gate-49194d9cf3b76542"></a> 同时满足：（`StageCountK` 必须等于 `1`）；（`StageCountV` 必须等于 `1`）。 [FlashMLA@9241ae3e 第 81 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L81)

<a id="gate-7d9a75956e1c4df6"></a> 同时满足：（`StageCountK` 必须等于 `1`）；（`StageCountV` 必须等于 `1`）。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L81)

<a id="gate-ff4c9db1cd2400fb"></a> 同时满足：（`StageCountK` 必须等于 `1`）；（`StageCountV` 必须等于 `1`）。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L81)

<a id="gate-827fb7b5612532f1"></a> 同时满足：（`StageCountK` 必须等于 `1`）；（`StageCountV` 必须等于 `1`）。 [cutlass@71275920 第 81 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L81)

<a id="gate-a1bb76776c886cf1"></a> `ThreadShape`、`Shape<_2, _1, _1>` 必须满足“类型相同”。 [FlashMLA@9241ae3e 第 82 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L82)

<a id="gate-9bfcad9b749f50f1"></a> `ThreadShape`、`Shape<_2, _1, _1>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L82)

<a id="gate-e70d6776198595b3"></a> `ThreadShape`、`Shape<_2, _1, _1>` 必须满足“类型相同”。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L82)

<a id="gate-67be2a3cf2ac5cfc"></a> `ThreadShape`、`Shape<_2, _1, _1>` 必须满足“类型相同”。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L82)

## sm100_fmha_mla_fwd_mainloop_tma_warpspecialized · `Sm100MlaFwdMainloopTmaWarpspecialized::correction_epilogue`

<a id="gate-cfd72901814f3d18"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [FlashMLA@9241ae3e 第 819 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L819)

<a id="gate-b6881e54c8041663"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@e8ecfad7 第 819 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L819)

<a id="gate-db74dd5dc02c1df7"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@f3fde583 第 819 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L819)

<a id="gate-ce0c975fedb8dd77"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@71275920 第 819 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L819)

## sm100_fmha_mla_fwd_mainloop_tma_warpspecialized · `Sm100MlaFwdMainloopTmaWarpspecialized::correction_rescale`

<a id="gate-c8137a79c2a3e8f8"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [FlashMLA@9241ae3e 第 910 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L910)

<a id="gate-00056759e5c00e71"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@e8ecfad7 第 912 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L912)

<a id="gate-68b255a86bd7d28a"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@f3fde583 第 910 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L910)

<a id="gate-e016825fa63013de"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@71275920 第 912 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L912)

## sm100_fmha_mla_fwd_mainloop_tma_warpspecialized · `Sm100MlaFwdMainloopTmaWarpspecialized::softmax_step`

<a id="gate-bb13d32f48f03b88"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [FlashMLA@9241ae3e 第 681 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L681)

<a id="gate-0e1c7ec835617d58"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L681)

<a id="gate-7c8405ac68fd9dbb"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@f3fde583 第 681 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L681)

<a id="gate-5c3c1ebc12378aed"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@71275920 第 681 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L681)

<a id="gate-bd5a7b32dea6596a"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [FlashMLA@9241ae3e 第 680 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L680)

<a id="gate-a905d53f918cde09"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@e8ecfad7 第 680 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L680)

<a id="gate-34a912a1ab01c892"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@f3fde583 第 680 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L680)

<a id="gate-14eac2f2066f8d1e"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@71275920 第 680 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L680)

## sm100_implicit_gemm_umma_warpspecialized · `::mma`

<a id="gate-5e8743f344c04764"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 848 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L848)

<a id="gate-8f4a23468f303df4"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 845 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L845)

<a id="gate-75e8cc8c6ed6191b"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 845 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L845)

<a id="gate-cd1453e92b623878"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 830 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L830)

<a id="gate-e77235e92e0f2ffc"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 849 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L849)

<a id="gate-63ed513874e08428"></a> `rank(FrgLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 846 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L846)

<a id="gate-d5cdc72eab672e88"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 846 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L846)

<a id="gate-fc1c455530bb3937"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@df18f5e4 第 831 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L831)

## sm100_implicit_gemm_umma_warpspecialized · `::mma_init`

<a id="gate-58bd523e536ad840"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 902 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L902)

<a id="gate-7bc57d4fcc546bfe"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 899 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L899)

<a id="gate-5caf713aafe638a3"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 899 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L899)

<a id="gate-58ae1e5e32fe2b53"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 884 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L884)

<a id="gate-daa2d4acb7f40f74"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 903 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L903)

<a id="gate-6598d2f371f2f654"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 900 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L900)

<a id="gate-20b75a9e8c45bf7a"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 900 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L900)

<a id="gate-cef63a5590f472cb"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 885 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L885)

## sm100_implicit_gemm_umma_warpspecialized · `::to_underlying_arguments`

<a id="gate-8090c6ddc04e5ec2"></a> `size(typename decltype(tma_load_a)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [cutlass@e8ecfad7 第 417 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L417)

<a id="gate-c678712fda7114ba"></a> `size(typename decltype(tma_load_a)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [hpc-ops@383b07ad 第 414 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L414)

<a id="gate-ee555991b9aca4f0"></a> `size(typename decltype(tma_load_a)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [cutlass@f3fde583 第 414 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L414)

<a id="gate-d6911c14363afa6c"></a> `size(typename decltype(tma_load_a)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [cutlass@df18f5e4 第 403 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L403)

<a id="gate-bc7245b6c0dfca24"></a> `size(typename decltype(tma_load_b)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [cutlass@e8ecfad7 第 418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L418)

<a id="gate-484cdea249bb6b37"></a> `size(typename decltype(tma_load_b)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [hpc-ops@383b07ad 第 415 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L415)

<a id="gate-85de3d168aac98db"></a> `size(typename decltype(tma_load_b)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [cutlass@f3fde583 第 415 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L415)

<a id="gate-fa1037574ae5d8fa"></a> `size(typename decltype(tma_load_b)::ThrID{})` 必须等于 `size(AtomThrShapeMNK{})`。 [cutlass@df18f5e4 第 404 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L404)

## sm100_implicit_gemm_umma_warpspecialized · `CollectiveConv`

<a id="gate-7393f120eca6e0b2"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L149)

<a id="gate-a06683440752c97c"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 146 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L146)

<a id="gate-23e3b79deada9566"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L146)

<a id="gate-1996297cb64680bf"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 137 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L137)

<a id="gate-885cf9916b0966d0"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L155)

<a id="gate-235c0cb8349b773b"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 152 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L152)

<a id="gate-a9a7e127734d499c"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L152)

<a id="gate-26b709b7f7ab5bf1"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L143)

<a id="gate-1491ae083fd0f91b"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L151)

<a id="gate-f804d1da25cd45a1"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 148 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L148)

<a id="gate-a6f461bd2d0ee95e"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L148)

<a id="gate-0ec8549deee0e20b"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 139 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L139)

<a id="gate-6da55aa834b9fa15"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L157)

<a id="gate-29bf070c3e818948"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 154 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L154)

<a id="gate-f10ec149fb17552e"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L154)

<a id="gate-2986a68808f5957b"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L145)

<a id="gate-7ee4ec7af915270a"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L171)

<a id="gate-391937fd614110b6"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 168 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L168)

<a id="gate-66933a5a1fb55226"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L168)

<a id="gate-d1042495021501aa"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 159 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L159)

<a id="gate-3e53ed57d7119a98"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L172)

<a id="gate-26e50c36c333e395"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 169 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L169)

<a id="gate-91893d082e33a091"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 169 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L169)

<a id="gate-c6d928637ef7e73b"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 160 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L160)

<a id="gate-e7abb7e45876ffa1"></a> 前一形状须能按后一 tiler 整分，传入 `shape<0>(TileShape{}), tile_size<0>(TiledMma{})`。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L139)

<a id="gate-9fbf7b22d3dcf7ed"></a> 前一形状须能按后一 tiler 整分，传入 `shape<0>(TileShape{}), tile_size<0>(TiledMma{})`。 [hpc-ops@383b07ad 第 136 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L136)

<a id="gate-5faa4e0bab143b07"></a> 前一形状须能按后一 tiler 整分，传入 `shape<0>(TileShape{}), tile_size<0>(TiledMma{})`。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L136)

<a id="gate-a9ff070bfdad4017"></a> 前一形状须能按后一 tiler 整分，传入 `shape<0>(TileShape{}), tile_size<0>(TiledMma{})`。 [cutlass@df18f5e4 第 127 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L127)

<a id="gate-05c363b6bdf45b5b"></a> 前一形状须能按后一 tiler 整分，传入 `shape<1>(TileShape{}), tile_size<1>(TiledMma{})) &#124;&#124; (ConvOp == conv::Operator::kWgrad`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L140)

<a id="gate-80b2b55e923890af"></a> 前一形状须能按后一 tiler 整分，传入 `shape<1>(TileShape{}), tile_size<1>(TiledMma{})) &#124;&#124; (ConvOp == conv::Operator::kWgrad`。 [hpc-ops@383b07ad 第 137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L137)

<a id="gate-19c7629f9b66efb0"></a> 前一形状须能按后一 tiler 整分，传入 `shape<1>(TileShape{}), tile_size<1>(TiledMma{})) &#124;&#124; (ConvOp == conv::Operator::kWgrad`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L137)

<a id="gate-31eb787e0b1d47bf"></a> 前一形状须能按后一 tiler 整分，传入 `shape<1>(TileShape{}), tile_size<1>(TiledMma{})) &#124;&#124; (ConvOp == conv::Operator::kWgrad`。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L128)

<a id="gate-862c617a8d35edcb"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L148)

<a id="gate-27fee6832f860998"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 145 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L145)

<a id="gate-7e736223860e919e"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L145)

<a id="gate-1f6a5ee943c61ccc"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 136 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L136)

<a id="gate-1194446afe066556"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L154)

<a id="gate-4e0339ae751bb449"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 151 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L151)

<a id="gate-f29db1c4d601956a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L151)

<a id="gate-e8cf3ead73c1d752"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L142)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
