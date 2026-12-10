# warpgroup_wait · 调用时的参数与作用域

等待此前提交的异步 MMA 组降至模板所给的在飞上限。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5d4f49a621afb9"></a> 调用未传显式数据参数。 模板参数 `0`。 [wgmma_sm90.cu 第 273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L273)

<a id="args-ee0068bc2c7a3d"></a> 调用未传显式数据参数。 模板参数 `wg_wait`。 [helpers.h 第 90 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/helpers.h#L90)

<a id="args-4d989fa1dd1b3c"></a> 调用未传显式数据参数。 模板参数 `4`。 [splitkv_mla.cuh 第 821 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L821)

<a id="args-fadeddd4b3aa01"></a> 调用未传显式数据参数。 模板参数 `1`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 724 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L724)

<a id="args-34eff632e3f4a1"></a> 调用未传显式数据参数。 [mma_sm90_gmma.hpp 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L62)

<a id="args-c81306e9825767"></a> 调用未传显式数据参数。 模板参数 `2`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 629 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L629)

<a id="args-d2ed10ca693891"></a> 调用未传显式数据参数。 模板参数 `K_PIPE_MMAS`。 [sm90_mma_tma_gmma_ss.hpp 第 494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L494)

<a id="args-ca06f1de37aa41"></a> 调用未传显式数据参数。 模板参数 `K_WAIT_MAX`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 905 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L905)

<a id="args-a436bb3feb1a12"></a> 调用未传显式数据参数。 模板参数 `N`。 [hopper.cuh 第 263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L263)

[返回warpgroup_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
