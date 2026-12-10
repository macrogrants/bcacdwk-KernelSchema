# pipeline_kv.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6f5c930cf11ce4"></a> `FlashAttentionForwardSm100.mma`：`mma_kv_consumer_state`。 [flash_fwd_sm100.py 第 1770 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1770)

<a id="args-568e7fdedf7a46"></a> `FlashAttentionForwardSm100.mma`：`mma_kv_release_state`。 [flash_fwd_sm100.py 第 1822 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1822)

<a id="args-af91b2a140c06f"></a> `FlashAttentionForwardSm100Simple.mma`：`mma_kv_consumer_state`。 [flash_fwd_sm100_trace.py 第 1369 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1369)

<a id="args-5229a2f51b10de"></a> `FlashAttentionForwardSm100Simple.mma`：`mma_kv_release_state`。 [flash_fwd_sm100_trace.py 第 1439 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1439)

[返回pipeline_kv.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
