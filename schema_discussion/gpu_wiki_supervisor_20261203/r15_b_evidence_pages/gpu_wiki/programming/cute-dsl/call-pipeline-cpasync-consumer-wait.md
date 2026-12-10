# pipeline_cpasync.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1f6cbc9d16e4f1"></a> `FlashAttentionMLAForwardSm100.relay_inner`：`consumer_state`。 [flash_fwd_mla_sm100.py 第 1355 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1355)

<a id="args-84aee5d4062301"></a> `FlashAttentionSparseMLABackwardSm100.relay_inner`：`consumer_state`。 [flash_bwd_mla_sm100.py 第 1152 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1152)

[返回pipeline_cpasync.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
