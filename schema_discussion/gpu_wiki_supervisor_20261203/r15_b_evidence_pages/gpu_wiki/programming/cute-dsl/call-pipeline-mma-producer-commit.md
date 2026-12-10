# pipeline_mma.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9789b3a5bd4717"></a> `FlashAttentionMLAForwardSm100.relay_inner`：`producer_state`。 [flash_fwd_mla_sm100.py 第 1357 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1357)

<a id="args-b3b03c6809b9c8"></a> `FlashAttentionSparseMLABackwardSm100.relay_inner`：`producer_state`。 [flash_bwd_mla_sm100.py 第 1154 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1154)

[返回pipeline_mma.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
