# pipeline_P.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-cb77020e50a1e1"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`：`pipeline_state_P_producer`。 [_fwd_d512_sm90.py 第 1467 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1467)

<a id="args-af143cc8698bc7"></a> `FlashAttentionMLAForwardSm100.softmax_step`：`producer_state_P`。 [flash_fwd_mla_sm100.py 第 2855 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2855)

[返回pipeline_P.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
