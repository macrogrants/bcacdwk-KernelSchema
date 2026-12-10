# pipeline_P.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ae3512f617383c"></a> `FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block`：`pipeline_state_P_consumer`。 [_fwd_d512_sm90.py 第 1708 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1708)

<a id="args-96d8f5ec404c54"></a> `FlashAttentionMLAForwardSm100.mma`：`consumer_state_P`。 [flash_fwd_mla_sm100.py 第 2362 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2362)

<a id="args-f92e76c4e604a2"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`consumer_state_P`。 [flash_bwd_mla_sm100.py 第 1857 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1857)

[返回pipeline_P.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
