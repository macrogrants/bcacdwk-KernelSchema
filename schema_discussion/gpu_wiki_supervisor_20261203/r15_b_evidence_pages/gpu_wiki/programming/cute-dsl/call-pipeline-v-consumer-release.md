# pipeline_v.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-94685a9a98abe7"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`：`v_consumer_state`。 [_fwd_d512_sm90.py 第 1400 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1400)

<a id="args-69471a84c3fd90"></a> `FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block`：`v_consumer_state`。 [_fwd_d512_sm90.py 第 1722 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1722)

<a id="args-951466f922d647"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`v_consumer_state`。 [_fwd_d512_sm90.py 第 1283 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1283)

<a id="args-104636c11c7cfa"></a> `FlashAttentionForwardSm90.last_half_block_overlap`：`kv_consumer_state`。 [flash_fwd_sm90.py 第 1344 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1344)

<a id="args-50b7f65f9771b5"></a> `FlashAttentionForwardSm90.mma_one_n_block`：`smem_pipe_read`。 [flash_fwd_sm90.py 第 1406 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1406)

<a id="args-969fcf5cdfe333"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`：`smem_pipe_read_v`。 [flash_fwd_sm90.py 第 1454 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1454)

[返回pipeline_v.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
