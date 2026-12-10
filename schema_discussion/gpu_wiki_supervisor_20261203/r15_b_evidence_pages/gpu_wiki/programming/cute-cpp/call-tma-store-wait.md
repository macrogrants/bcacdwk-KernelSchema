# tma_store_wait · 调用时的参数与作用域

等待 TMA store 的相应已提交组，在安全时复用源缓冲。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-625d9048263cb7"></a> 调用未传显式数据参数。 模板参数 `0`。 [bulk_store.cu 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_store.cu#L101)

<a id="args-ab848710e07bf1"></a> 调用未传显式数据参数。 [copy_sm90_tma.hpp 第 1248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_tma.hpp#L1248)

<a id="args-5533af1c8a44af"></a> 调用未传显式数据参数。 模板参数 `1`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 551 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L551)

<a id="args-02f88c1d1bfb3e"></a> 调用未传显式数据参数。 模板参数 `UnacquiredStages`。 [sm90_pipeline.hpp 第 699 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L699)

<a id="args-76b5c72b4c0be9"></a> 调用未传显式数据参数。 模板参数 `N`。 [tma.cuh 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/tma.cuh#L94)

[返回tma_store_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
