# SM80 · 类型如何绑定到实现（11）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-08795dd6124c07"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim128` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim128_bf16_causal_sm80.cu#L11)

<a id="body-84a134522b7f08"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim128` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim128_fp16_sm80.cu#L11)

<a id="body-a94226982409b5"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim128` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim128_fp16_causal_sm80.cu#L11)

<a id="body-2ecccb5dfd02aa"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim192` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim192_bf16_sm80.cu#L11)

<a id="body-ee6ee16c794eba"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim192` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim192_bf16_causal_sm80.cu#L11)

<a id="body-fb17a8177c2d03"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim192` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim192_fp16_sm80.cu#L11)

<a id="body-30bc91358b4e43"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim192` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim192_fp16_causal_sm80.cu#L11)

<a id="body-78f3efdb2deaa8"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim256` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim256_bf16_sm80.cu#L11)

<a id="body-99c5478ba82ff7"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim256` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim256_bf16_causal_sm80.cu#L11)

<a id="body-08a5b7ce527aa1"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim256` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim256_fp16_sm80.cu#L11)

<a id="body-fe6adf3e83d8d9"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim256` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim256_fp16_causal_sm80.cu#L11)

<a id="body-183773ee102458"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim32` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim32_bf16_sm80.cu#L11)

<a id="body-be9d8c697caedd"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim32` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim32_bf16_causal_sm80.cu#L11)

<a id="body-8bd352cf7a9c68"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim32` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim32_fp16_sm80.cu#L11)

<a id="body-c6b3e94d0ece02"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim32` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim32_fp16_causal_sm80.cu#L11)

<a id="body-66889dbf5b32f2"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim64` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim64_bf16_sm80.cu#L11)

<a id="body-98b68e11102f58"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim64` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim64_bf16_causal_sm80.cu#L11)

<a id="body-13f06a62358bbf"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim64` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim64_fp16_sm80.cu#L11)

<a id="body-e3035cb1b2e239"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim64` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim64_fp16_causal_sm80.cu#L11)

<a id="body-29ca1e190febf4"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim96` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim96_bf16_sm80.cu#L11)

<a id="body-ccebbdec78c83d"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim96` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim96_bf16_causal_sm80.cu#L11)

<a id="body-913316b760fea4"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim96` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim96_fp16_sm80.cu#L11)

<a id="body-c7820831d10af6"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_hdim96` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_hdim96_fp16_causal_sm80.cu#L11)

<a id="body-50c9b7d17befd4"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_bf16_sm80.cu#L10)

<a id="body-b44cd5c22c5850"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_bf16_causal_sm80.cu#L10)

<a id="body-0282c2c644ca92"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_bf16_sm80.cu#L10)

<a id="body-c469fbbd390d70"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_bf16_causal_sm80.cu#L10)

<a id="body-07ee731917d588"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_bf16_sm80.cu#L10)

<a id="body-3c71f034919d06"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_bf16_causal_sm80.cu#L10)

<a id="body-1e62444ce39048"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 32, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_bf16_sm80.cu#L10)

<a id="body-a5883ca555ab15"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 32, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_bf16_causal_sm80.cu#L10)

<a id="body-9d97d7ea15f3e9"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_bf16_sm80.cu#L10)

<a id="body-af300a3ff31f5d"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_bf16_causal_sm80.cu#L10)

<a id="body-284256eb101338"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_bf16_sm80.cu#L10)

<a id="body-9f3e6a86ea98ea"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::bfloat16_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_bf16_causal_sm80.cu#L10)

<a id="body-a049127cf3938f"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_fp16_sm80.cu#L10)

<a id="body-9b2048dad967da"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_fp16_causal_sm80.cu#L10)

<a id="body-d96df4a440c638"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_fp16_sm80.cu#L10)

<a id="body-2ccfa75ec2dd81"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_fp16_causal_sm80.cu#L10)

<a id="body-eed03490f21c05"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_fp16_sm80.cu#L10)

<a id="body-e61d32528372e3"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_fp16_causal_sm80.cu#L10)

<a id="body-c96ee7bee0fa92"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 32, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_fp16_sm80.cu#L10)

<a id="body-ec34063f8dcf8d"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 32, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_fp16_causal_sm80.cu#L10)

<a id="body-8eca805999eb8d"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_fp16_sm80.cu#L10)

<a id="body-6ca823a4211508"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_fp16_causal_sm80.cu#L10)

<a id="body-ed891edf2980ac"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_fp16_sm80.cu#L10)

<a id="body-eaecd3f491abfb"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::half_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_fp16_causal_sm80.cu#L10)

<a id="body-8f47b418c1443f"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim128` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_bf16_sm80.cu#L11)

<a id="body-42101223d6eefd"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim128` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_bf16_causal_sm80.cu#L11)

<a id="body-8886fd9e7d8d6f"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim128` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_fp16_sm80.cu#L11)

<a id="body-63506a8a08f39c"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim128` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim128_fp16_causal_sm80.cu#L11)

<a id="body-20869f560b3b93"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim192` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_bf16_sm80.cu#L11)

<a id="body-de9cc2c44b0997"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim192` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_bf16_causal_sm80.cu#L11)

<a id="body-955623c80e5bed"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim192` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_fp16_sm80.cu#L11)

<a id="body-55f8d99a3ed325"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim192` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim192_fp16_causal_sm80.cu#L11)

<a id="body-f0ecb89b268c79"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim256` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_bf16_sm80.cu#L11)

<a id="body-cb26c3a81e02e6"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim256` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_bf16_causal_sm80.cu#L11)

<a id="body-511ad9da60f9fa"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim256` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_fp16_sm80.cu#L11)

<a id="body-fc93337be72ed1"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim256` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim256_fp16_causal_sm80.cu#L11)

<a id="body-2cac09cebdc7fa"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim32` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_bf16_sm80.cu#L11)

<a id="body-778d24b00967f1"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim32` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_bf16_causal_sm80.cu#L11)

<a id="body-7659cfa83f11d8"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim32` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_fp16_sm80.cu#L11)

<a id="body-24fff096bff44d"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim32` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim32_fp16_causal_sm80.cu#L11)

<a id="body-8d2b3bef2b0b1c"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim64` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_bf16_sm80.cu#L11)

<a id="body-41003ded86bc18"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim64` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_bf16_causal_sm80.cu#L11)

<a id="body-1bc9e5adad50eb"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim64` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_fp16_sm80.cu#L11)

<a id="body-32442deff557a7"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim64` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim64_fp16_causal_sm80.cu#L11)

<a id="body-711a075ac64c3b"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim96` 实例中显式绑定 `cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_bf16_sm80.cu#L11)

<a id="body-f9b5385969d708"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim96` 实例中显式绑定 `cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_bf16_causal_sm80.cu#L11)

<a id="body-baa36f5a7af169"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim96` 实例中显式绑定 `cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_fp16_sm80.cu#L11)

<a id="body-88fdef11beb283"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_hdim96` 实例中显式绑定 `cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_hdim96_fp16_causal_sm80.cu#L11)

<a id="body-cde8595cb54a3a"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim128_bf16_sm80.cu#L9)

<a id="body-c29746440444fb"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim128_bf16_causal_sm80.cu#L9)

<a id="body-6af8f44c5fe9f5"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim192_bf16_sm80.cu#L9)

<a id="body-249564e4a13113"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim192_bf16_causal_sm80.cu#L9)

<a id="body-435023d59e1f88"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim256_bf16_sm80.cu#L9)

<a id="body-26281b75c11d1a"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim256_bf16_causal_sm80.cu#L9)

<a id="body-131a9c91cd64dc"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 32, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim32_bf16_sm80.cu#L9)

<a id="body-da9d27d71ff61f"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 32, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim32_bf16_causal_sm80.cu#L9)

<a id="body-d614c909051f39"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim64_bf16_sm80.cu#L9)

<a id="body-0c4d9bad83a601"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim64_bf16_causal_sm80.cu#L9)

<a id="body-4e52b6f0aa06e5"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim96_bf16_sm80.cu#L9)

<a id="body-55f00d368563b0"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::bfloat16_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim96_bf16_causal_sm80.cu#L9)

<a id="body-23b4d885e6aed8"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim128_fp16_sm80.cu#L9)

<a id="body-e629f1cc17e5fe"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim128_fp16_causal_sm80.cu#L9)

<a id="body-9ce3d0f16b3faa"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim192_fp16_sm80.cu#L9)

<a id="body-47117deb5bdac6"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim192_fp16_causal_sm80.cu#L9)

<a id="body-8a0e45139a8286"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim256_fp16_sm80.cu#L9)

<a id="body-f173cda3546eb9"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim256_fp16_causal_sm80.cu#L9)

<a id="body-08cca147284621"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `cutlass::half_t, 32, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_split_hdim32_fp16_sm80.cu#L9)

[返回SM80 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
