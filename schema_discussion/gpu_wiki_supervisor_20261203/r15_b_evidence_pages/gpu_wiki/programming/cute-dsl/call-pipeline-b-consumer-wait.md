# pipeline_B.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c7bbbf3ab86652"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`：`consumer_state_B`，`pipeline_B.consumer_try_wait(consumer_state_B)`。 [_dq_d512_sm90.py 第 1213 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1213)

<a id="args-afe48eb34d7c1f"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`：`consumer_state_B`，`pipeline_B.consumer_try_wait(consumer_state_B)`。 [_dq_d512_sm90.py 第 1561 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1561)

<a id="args-fef5ae64192cf0"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`：`consumer_state_B`，`pipeline_B.consumer_try_wait(consumer_state_B)`。 [_dq_d384_sm90.py 第 1397 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1397)

<a id="args-bd9646b513a778"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`：`consumer_state_B`，`pipeline_B.consumer_try_wait(consumer_state_B)`。 [_dq_d384_sm90.py 第 1779 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1779)

[返回pipeline_B.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
