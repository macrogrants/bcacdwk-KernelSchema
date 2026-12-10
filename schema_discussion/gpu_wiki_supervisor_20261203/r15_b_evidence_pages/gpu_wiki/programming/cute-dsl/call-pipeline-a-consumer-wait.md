# pipeline_A.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-784c57d2b4f73e"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`：`consumer_state_A`，`pipeline_A.consumer_try_wait(consumer_state_A)`。 [_dkdv_d512_sm90.py 第 1173 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1173)

<a id="args-5747b1ffb22f77"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`：`consumer_state_A`，`pipeline_A.consumer_try_wait(consumer_state_A)`。 [_dkdv_d512_sm90.py 第 1452 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1452)

<a id="args-4a411ecf82627d"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`：`consumer_state_A`，`pipeline_A.consumer_try_wait(consumer_state_A)`。 [_dkdv_d384_sm90.py 第 1594 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1594)

<a id="args-856672450f62d2"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`：`consumer_state_A`，`pipeline_A.consumer_try_wait(consumer_state_A)`。 [_dkdv_d384_sm90.py 第 1956 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1956)

[返回pipeline_A.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
