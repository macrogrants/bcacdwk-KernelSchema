# SM80 · 类型如何绑定到实现（4）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-f92006d06d174c"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_sm80.cu#L10)

<a id="body-a7130b41b4387b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_softcap_sm80.cu#L10)

<a id="body-16868c043e3d89"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_sm80.cu#L10)

<a id="body-5d6f49b7cfcdd9"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_softcap_sm80.cu#L10)

<a id="body-29bbdc253dac83"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_sm80.cu#L10)

<a id="body-7e236af6d87fee"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_softcap_sm80.cu#L10)

<a id="body-abf5bce017189e"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_sm80.cu#L14)

<a id="body-d52f4cb92e2216"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_softcap_sm80.cu#L14)

<a id="body-3cdf9121a28986"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_sm80.cu#L14)

<a id="body-59376eb155f98e"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_softcap_sm80.cu#L14)

<a id="body-d4fa5cacce65a8"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_sm80.cu#L14)

<a id="body-f001851a9f94d3"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_softcap_sm80.cu#L14)

<a id="body-0582dba30987d4"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_sm80.cu#L14)

<a id="body-9d6ab1917e8613"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_softcap_sm80.cu#L14)

<a id="body-6e0c229b66457b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_sm80.cu#L14)

<a id="body-231b340a6770e6"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_softcap_sm80.cu#L14)

<a id="body-1fb8862dbbf348"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_sm80.cu#L14)

<a id="body-8b9dbc20b184be"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_softcap_sm80.cu#L14)

<a id="body-3f7bf5c24b38a9"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_sm80.cu#L14)

<a id="body-d4bfdbbb2ccd27"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_softcap_sm80.cu#L14)

<a id="body-9865e8bb402dc6"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_sm80.cu#L14)

<a id="body-89e027e8a05019"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_softcap_sm80.cu#L14)

<a id="body-9accee536c372e"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_sm80.cu#L14)

<a id="body-69f7c70f56fd41"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_softcap_sm80.cu#L14)

<a id="body-083bfa61251f4a"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_sm80.cu#L14)

<a id="body-88bf3e75a92d4b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `86, cutlass::half_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_softcap_sm80.cu#L14)

<a id="body-2cb8aca2b9be99"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `80, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_sm80.cu#L11)

<a id="body-34bbcb52042642"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `80, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_softcap_sm80.cu#L11)

<a id="body-8a8c78d00a3f1f"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `80, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_sm80.cu#L11)

<a id="body-fd15471f2490a5"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `80, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_softcap_sm80.cu#L11)

<a id="body-ab26c040b9c3ed"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `86, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_sm80.cu#L15)

<a id="body-4d93147470e08e"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `86, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_softcap_sm80.cu#L15)

<a id="body-46c0b66d8ff223"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `86, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_sm80.cu#L15)

<a id="body-a7e9f30d71b0e5"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `86, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_softcap_sm80.cu#L15)

<a id="body-e54db0364e471a"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `80, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_sm80.cu#L11)

<a id="body-2788bd4c3db61e"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `80, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_softcap_sm80.cu#L11)

<a id="body-f281df27785230"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `80, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_sm80.cu#L11)

<a id="body-c55bae0c1bba6a"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `80, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_softcap_sm80.cu#L11)

<a id="body-898704104c8306"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `86, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_sm80.cu#L15)

<a id="body-03eaf87ce78c2e"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `86, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_softcap_sm80.cu#L15)

<a id="body-88771b8430ebba"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `86, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_sm80.cu#L15)

<a id="body-d351969bd56e11"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `86, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_softcap_sm80.cu#L15)

<a id="body-a62c5613827c5f"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `80, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_sm80.cu#L11)

<a id="body-45d67c5e7ed713"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `80, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_softcap_sm80.cu#L11)

<a id="body-fa5d20474b280a"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `80, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_sm80.cu#L11)

<a id="body-52a374fc49a3ce"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `80, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_softcap_sm80.cu#L11)

<a id="body-854556b85a52e9"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `86, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_sm80.cu#L15)

<a id="body-a64ff6e15cb723"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `86, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_softcap_sm80.cu#L15)

<a id="body-2d56fed636a74d"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `86, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_sm80.cu#L15)

<a id="body-6d572076a1d352"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `86, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_softcap_sm80.cu#L15)

<a id="body-24b010c0c3e67c"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `80, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_sm80.cu#L11)

<a id="body-64a5461132e35d"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `80, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_softcap_sm80.cu#L11)

<a id="body-a853b50506e262"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `80, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_sm80.cu#L11)

<a id="body-f94c76292b2bdf"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `80, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_softcap_sm80.cu#L11)

<a id="body-3edcc0ab6b1e49"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `86, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_sm80.cu#L15)

<a id="body-1a710d58f38374"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `86, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_softcap_sm80.cu#L15)

<a id="body-8c0408211f1f4f"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `86, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_sm80.cu#L15)

<a id="body-5d41ef024b8dab"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `86, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_softcap_sm80.cu#L15)

<a id="body-c7d88e7f0eacc6"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `80, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_sm80.cu#L11)

<a id="body-91c2405c6b78dc"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `80, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_softcap_sm80.cu#L11)

<a id="body-143bffceb5befc"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `80, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_sm80.cu#L11)

<a id="body-8602843da5ad35"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `80, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_softcap_sm80.cu#L11)

<a id="body-7b57bb4be88fd2"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `86, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_sm80.cu#L15)

<a id="body-6d5af45a6d1191"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `86, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_softcap_sm80.cu#L15)

<a id="body-a9e31af0df4d6c"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `86, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_sm80.cu#L15)

<a id="body-6503bf07e7fc38"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `86, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_softcap_sm80.cu#L15)

<a id="body-0501af0203f87a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_sm80.cu#L9)

<a id="body-6b275549dd454c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_softcap_sm80.cu#L9)

<a id="body-5a88e1ae9736b4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_sm80.cu#L9)

<a id="body-b953de2fa1a271"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_softcap_sm80.cu#L9)

<a id="body-1719464795c466"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_split_sm80.cu#L9)

<a id="body-b43bf1da61eb0c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_split_softcap_sm80.cu#L9)

<a id="body-07afbde0a0ab20"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_split_sm80.cu#L9)

<a id="body-0c80f98aa4bdfe"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_split_softcap_sm80.cu#L9)

<a id="body-40eba85d91b95e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_sm80.cu#L9)

<a id="body-04dda746ee9977"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_softcap_sm80.cu#L9)

<a id="body-f1a8ec32c8e36f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_sm80.cu#L9)

<a id="body-be44fe536db91c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_softcap_sm80.cu#L9)

<a id="body-58a0d3fbbe321d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_split_sm80.cu#L9)

<a id="body-eda60e573def12"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_split_softcap_sm80.cu#L9)

<a id="body-6369a8ddb2cca9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_split_sm80.cu#L9)

<a id="body-444e3bb7ceeb48"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, 192, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_split_softcap_sm80.cu#L9)

<a id="body-d3757a9af2a5eb"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_sm80.cu#L9)

<a id="body-85ad471d284a6c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_softcap_sm80.cu#L9)

<a id="body-f167c33e9a6477"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_sm80.cu#L9)

<a id="body-e7f612dbc7aa97"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_softcap_sm80.cu#L9)

<a id="body-ddcf6ee78519d5"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_split_sm80.cu#L9)

<a id="body-9b8b021469fac8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_split_softcap_sm80.cu#L9)

<a id="body-22f2d3920a44f3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_split_sm80.cu#L9)

<a id="body-c687c763fca3c2"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_split_softcap_sm80.cu#L9)

[返回SM80 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
