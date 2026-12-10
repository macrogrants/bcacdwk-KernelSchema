# SM90 · 库调用的实际操作数

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-dfdb03a556fb67"></a> `main`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/arrive_tx_static_asserts_pre_sm90.fail.cpp#L24)

<a id="site-1c26c16148ef01"></a> `CutlassSegmentGEMMSM90`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/group_gemm_sm90.cu#L72)

<a id="site-f80d39167f3353"></a> `BatchPrefillWithKVCacheSM90Plan`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_sm90.cu#L72)

<a id="site-db98a29e468ced"></a> `BatchPrefillWithRaggedKVCacheSM90Run`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_sm90.cu#L160)

<a id="site-cbac570101ce73"></a> `BatchPrefillWithPagedKVCacheSM90Run`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_sm90.cu#L270)

<a id="site-26532b91226583"></a> `single_prefill_with_kv_cache_sm90`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/single_prefill_sm90.cu#L90)

<a id="site-a6e1ccf09581bd"></a> `BatchMLAPagedAttentionSM90Plan`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_mla_sm90_plan.cu#L52)

<a id="site-96ca6a008d1d02"></a> `BatchMLAPagedAttentionSM90Run`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_mla_sm90_run.cu#L128)

[返回SM90 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-690f7c8ca)
