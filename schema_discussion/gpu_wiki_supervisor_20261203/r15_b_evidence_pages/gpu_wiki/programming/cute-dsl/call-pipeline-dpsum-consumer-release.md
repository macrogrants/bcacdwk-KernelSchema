# pipeline_dPsum.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-93c119fd842cfe"></a> `FlashAttentionBackwardSm100.compute_loop`：`consumer_state_dPsum`。 [flash_bwd_sm100.py 第 3268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3268)

<a id="args-ba6436095302d8"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`consumer_state_dPsum`。 [flash_bwd_mla_sm100.py 第 1940 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1940)

[返回pipeline_dPsum.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
