# pipeline_kv.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-544350c9f534ab"></a> `FlashAttentionForwardSm100.load_KV`：`producer_state`，`None=extra_kwargs`。 [flash_fwd_sm100.py 第 3174 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3174)

<a id="args-d46b10c6c7a796"></a> `FlashAttentionForwardSm100Simple.load_KV`：`producer_state`，`extra_tx_count=extra_tx_count`。 [flash_fwd_sm100_trace.py 第 2446 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2446)

[返回pipeline_kv.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
