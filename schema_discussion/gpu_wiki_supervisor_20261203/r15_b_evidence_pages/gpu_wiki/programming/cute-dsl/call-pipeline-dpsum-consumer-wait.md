# pipeline_dPsum.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7667e558b89132"></a> `FlashAttentionBackwardSm100.compute_loop`：`consumer_state_dPsum`。 [flash_bwd_sm100.py 第 3158 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3158)

<a id="args-3cc97d22b2fa45"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`consumer_state_dPsum`。 [flash_bwd_mla_sm100.py 第 1848 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1848)

[返回pipeline_dPsum.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
