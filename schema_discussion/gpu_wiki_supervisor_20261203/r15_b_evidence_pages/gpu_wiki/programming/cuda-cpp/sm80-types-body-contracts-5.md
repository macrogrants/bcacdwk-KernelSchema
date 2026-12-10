# SM80 · 类型如何绑定到实现（5）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-0b0bf1b7c07b27"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_sm80.cu#L9)

<a id="body-cb413b75485c8f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_softcap_sm80.cu#L9)

<a id="body-aa039801c7874c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_sm80.cu#L9)

<a id="body-6dc4f3c94e9c7e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_softcap_sm80.cu#L9)

<a id="body-189f8137857bda"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_split_sm80.cu#L9)

<a id="body-8250c26ddb09e9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_split_softcap_sm80.cu#L9)

<a id="body-5fa245e4e64e75"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_split_sm80.cu#L9)

<a id="body-90d73e400d2133"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, 64, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_split_softcap_sm80.cu#L9)

<a id="body-4299ac3cdc304f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_sm80.cu#L9)

<a id="body-4f45b59f6e4486"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_softcap_sm80.cu#L9)

<a id="body-25af8c7fe40bbe"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_sm80.cu#L9)

<a id="body-9830fc4b4cd025"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_softcap_sm80.cu#L9)

<a id="body-e1ed7e1ab47f62"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_split_sm80.cu#L9)

<a id="body-fbc25e4dd47e3d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_split_softcap_sm80.cu#L9)

<a id="body-1cf41fa64b8a21"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_split_sm80.cu#L9)

<a id="body-da017bf24d3b94"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, 96, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_split_softcap_sm80.cu#L9)

<a id="body-106e91c024d5ba"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_sm80.cu#L9)

<a id="body-fd826a0a5ea71a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_softcap_sm80.cu#L9)

<a id="body-fc6106d9808564"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_sm80.cu#L9)

<a id="body-a8e67f4f2d6cb8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_softcap_sm80.cu#L9)

<a id="body-6d3d7edad24311"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_split_sm80.cu#L9)

<a id="body-ed8635a0a88d7e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_split_softcap_sm80.cu#L9)

<a id="body-8e2c9f229535ce"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_split_sm80.cu#L9)

<a id="body-29366058769108"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 128, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_split_softcap_sm80.cu#L9)

<a id="body-9e009ec0cd00a0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_sm80.cu#L9)

<a id="body-ba34ed1167cc89"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_softcap_sm80.cu#L9)

<a id="body-fd721a4d632dcf"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_sm80.cu#L9)

<a id="body-bbe262685ec920"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_softcap_sm80.cu#L9)

<a id="body-68ffb796994eaa"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_split_sm80.cu#L9)

<a id="body-05b87f9eb31a1c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_split_softcap_sm80.cu#L9)

<a id="body-8479f8768bcbe7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_split_sm80.cu#L9)

<a id="body-cc8cea9cc024e4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 192, 192, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_split_softcap_sm80.cu#L9)

<a id="body-0f8e7887e3d964"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_sm80.cu#L9)

<a id="body-5246b841e6ad49"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_softcap_sm80.cu#L9)

<a id="body-fe26cf61f49b03"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_sm80.cu#L9)

<a id="body-7c0f40d3030c3d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_softcap_sm80.cu#L9)

<a id="body-5e44917b4e636b"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_split_sm80.cu#L9)

<a id="body-5ebd5e1483f21f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_split_softcap_sm80.cu#L9)

<a id="body-830fb2d4c12e7c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_split_sm80.cu#L9)

<a id="body-375b850862bc9e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 256, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_split_softcap_sm80.cu#L9)

<a id="body-25552bcefad865"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_sm80.cu#L9)

<a id="body-908f20516b984f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_softcap_sm80.cu#L9)

<a id="body-e7e6ca90ea66e7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_sm80.cu#L9)

<a id="body-d419d30e236f03"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_softcap_sm80.cu#L9)

<a id="body-5652097a088fa3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_split_sm80.cu#L9)

<a id="body-6cb4711a0c2669"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_split_softcap_sm80.cu#L9)

<a id="body-509924f1e2518c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_split_sm80.cu#L9)

<a id="body-86702028673e5c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 64, 64, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_split_softcap_sm80.cu#L9)

<a id="body-4bf3e8c47b5071"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_sm80.cu#L9)

<a id="body-5af0d88ee95b33"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_softcap_sm80.cu#L9)

<a id="body-712435d7037fa3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_sm80.cu#L9)

<a id="body-83a4419ed3af78"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_softcap_sm80.cu#L9)

<a id="body-053f2b9629f2dc"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_split_sm80.cu#L9)

<a id="body-7e09a42f7779ee"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_split_softcap_sm80.cu#L9)

<a id="body-19b90daf73f799"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_split_sm80.cu#L9)

<a id="body-a8666e037a97d8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `80, cutlass::half_t, 96, 96, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_split_softcap_sm80.cu#L9)

<a id="body-55e3f5d5a2fdd4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_sm80.cu#L10)

<a id="body-c8671161678dc9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_softcap_sm80.cu#L10)

<a id="body-900f27999d3601"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_sm80.cu#L10)

<a id="body-40ef827140f055"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_softcap_sm80.cu#L10)

<a id="body-70da1847f35deb"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_split_sm80.cu#L10)

<a id="body-e9bd73305a0225"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_split_softcap_sm80.cu#L10)

<a id="body-68d21d8d7cc7b0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_split_sm80.cu#L10)

<a id="body-75b9b77e2610cc"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 128, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_split_softcap_sm80.cu#L10)

<a id="body-eae7559de02e14"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_sm80.cu#L10)

<a id="body-e5c246eacff64f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_softcap_sm80.cu#L10)

<a id="body-728bce6da0192c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_sm80.cu#L10)

<a id="body-bccd7cbfa3ab06"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_softcap_sm80.cu#L10)

<a id="body-f1320f259ce80c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_split_sm80.cu#L10)

<a id="body-70d3eaff0da601"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_split_softcap_sm80.cu#L10)

<a id="body-727c0107b55602"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_split_sm80.cu#L10)

<a id="body-d4bc6d5251de46"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 192, 192, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_split_softcap_sm80.cu#L10)

<a id="body-cf08a437e4cae0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_sm80.cu#L10)

<a id="body-cb402f839eced7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_softcap_sm80.cu#L10)

<a id="body-46512c506261a1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_sm80.cu#L10)

<a id="body-b926a3e463eed7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_softcap_sm80.cu#L10)

<a id="body-645fb5e903fb73"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_split_sm80.cu#L10)

<a id="body-f8c0c6cb8ad41e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_split_softcap_sm80.cu#L10)

<a id="body-fd09e435aabec7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_split_sm80.cu#L10)

<a id="body-500edffb7e0d69"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 256, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_split_softcap_sm80.cu#L10)

<a id="body-324de381624a5d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_sm80.cu#L10)

<a id="body-a916a44c566afc"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_softcap_sm80.cu#L10)

<a id="body-983830801acbc2"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_sm80.cu#L10)

<a id="body-941657b3bd432c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_softcap_sm80.cu#L10)

<a id="body-d02edadc8ef375"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_split_sm80.cu#L10)

<a id="body-b173018ab930cd"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_split_softcap_sm80.cu#L10)

<a id="body-f699ce0b1fa753"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_split_sm80.cu#L10)

<a id="body-d012115f7ce5af"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 64, 64, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_split_softcap_sm80.cu#L10)

<a id="body-5ec9d4dc1d9014"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 96, 96, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_sm80.cu#L10)

<a id="body-c230f519a4bac9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `86, cutlass::bfloat16_t, 96, 96, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_softcap_sm80.cu#L10)

[返回SM80 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
