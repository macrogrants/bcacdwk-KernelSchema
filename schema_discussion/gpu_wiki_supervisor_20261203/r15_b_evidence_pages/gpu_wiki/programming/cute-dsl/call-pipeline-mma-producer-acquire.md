# pipeline_mma.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e968b9c4e41b3a"></a> `FlashAttentionMLAForwardSm100.cpasync_gather_load_KV`：`producer_state`。 [flash_fwd_mla_sm100.py 第 1722 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1722)

<a id="args-440185d8b8bd9c"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`producer_state`。 [flash_fwd_mla_sm100.py 第 1754 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1754)

<a id="args-c520b92a83c4be"></a> `FlashAttentionSparseMLABackwardSm100.cpasync_gather_load_KV`：`producer_state`。 [flash_bwd_mla_sm100.py 第 1271 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1271)

[返回pipeline_mma.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
