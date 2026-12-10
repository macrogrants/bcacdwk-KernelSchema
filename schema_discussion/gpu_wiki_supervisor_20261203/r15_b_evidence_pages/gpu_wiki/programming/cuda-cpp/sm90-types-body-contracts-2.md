# SM90 · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-062647756afba8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_sm90.cu#L8)

<a id="body-6f4429661b398b"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_packgqa_sm90.cu#L8)

<a id="body-2bfc346b0738eb"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_softcap_sm90.cu#L8)

<a id="body-7162c819894689"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-18d87c19c1f289"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_sm90.cu#L8)

<a id="body-7c1fbceac5f9d9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_softcap_sm90.cu#L8)

<a id="body-76d8b37d8f6262"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_split_sm90.cu#L8)

<a id="body-bb5afb7fdb4036"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_split_softcap_sm90.cu#L8)

<a id="body-c5739be2e71703"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_split_sm90.cu#L8)

<a id="body-f56422c1e4961d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_bf16_paged_split_softcap_sm90.cu#L8)

<a id="body-862ac455a1876e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_sm90.cu#L8)

<a id="body-a62aebdc60b9f3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_packgqa_sm90.cu#L8)

<a id="body-22c20cf0208d0e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_softcap_sm90.cu#L8)

<a id="body-131bd52c1fa4fc"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-20898c7bd3ddf6"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_paged_sm90.cu#L8)

<a id="body-91d750cf2ebd4a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_paged_softcap_sm90.cu#L8)

<a id="body-24ced500b3ac01"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_split_sm90.cu#L8)

<a id="body-b83a2269077cb2"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_split_softcap_sm90.cu#L8)

<a id="body-91df0ef17ccc76"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_paged_split_sm90.cu#L8)

<a id="body-672933208b597f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_bf16_paged_split_softcap_sm90.cu#L8)

<a id="body-e9d3b5bc040908"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_sm90.cu#L8)

<a id="body-8266605cc2af75"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_packgqa_sm90.cu#L8)

<a id="body-f449c36d345322"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_softcap_sm90.cu#L8)

<a id="body-2dc59574ada32a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-4411084efc9d8f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_paged_sm90.cu#L8)

<a id="body-2458da3b003f0c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_paged_softcap_sm90.cu#L8)

<a id="body-f310700914959b"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_split_sm90.cu#L8)

<a id="body-2716c650a85334"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_split_softcap_sm90.cu#L8)

<a id="body-458a85c5c5fc1e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_paged_split_sm90.cu#L8)

<a id="body-0f6ea908f7f43c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 512, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_bf16_paged_split_softcap_sm90.cu#L8)

<a id="body-5b693354c423b7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_sm90.cu#L8)

<a id="body-c2f3d8146a4ab4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_packgqa_sm90.cu#L8)

<a id="body-ccc8fbfeb5609b"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_softcap_sm90.cu#L8)

<a id="body-2dd394f660ffda"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-81928092547af7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_sm90.cu#L8)

<a id="body-88f61b4f1cf509"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_softcap_sm90.cu#L8)

<a id="body-d0b4654458318e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_split_sm90.cu#L8)

<a id="body-0b14ab29db9ae8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_split_softcap_sm90.cu#L8)

<a id="body-36faa22af4b4fd"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_split_sm90.cu#L8)

<a id="body-4740c0207e01f8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, 64, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_bf16_paged_split_softcap_sm90.cu#L8)

<a id="body-dda212df1c9a78"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_sm90.cu#L8)

<a id="body-646a58de7d174a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_packgqa_sm90.cu#L8)

<a id="body-55e4c12a3ff714"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_softcap_sm90.cu#L8)

<a id="body-918ad165f55aec"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-e67166c1578a64"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_sm90.cu#L8)

<a id="body-13992ee9340432"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_softcap_sm90.cu#L8)

<a id="body-06c7798f15e018"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_split_sm90.cu#L8)

<a id="body-00bb4d8f0c0059"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_split_softcap_sm90.cu#L8)

<a id="body-52b7b4ed0adacf"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_split_sm90.cu#L8)

<a id="body-6165f2af638f3c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, 96, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_bf16_paged_split_softcap_sm90.cu#L8)

<a id="body-66888d6fba32eb"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_sm90.cu#L8)

<a id="body-49a0ca0a89822c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_packgqa_sm90.cu#L8)

<a id="body-c5d7b0aade1462"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_softcap_sm90.cu#L8)

<a id="body-cc3100d2cddbcb"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_softcap_packgqa_sm90.cu#L8)

<a id="body-8db7b5d9a2176f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_paged_sm90.cu#L8)

<a id="body-8e68767cfa9a47"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_paged_softcap_sm90.cu#L8)

<a id="body-afe1fb1f41a6de"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_split_sm90.cu#L8)

<a id="body-19adb667568637"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_split_softcap_sm90.cu#L8)

<a id="body-f325f189b93bcd"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_paged_split_sm90.cu#L8)

<a id="body-adef7f0c90cdcd"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_e4m3_paged_split_softcap_sm90.cu#L8)

<a id="body-c8999a1e8eafef"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_sm90.cu#L8)

<a id="body-7ab6ab7f1dace0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_packgqa_sm90.cu#L8)

<a id="body-dcdf647a5d9f21"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_softcap_sm90.cu#L8)

<a id="body-e91473be8ba59a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_softcap_packgqa_sm90.cu#L8)

<a id="body-a26ad2085c4a6d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_paged_sm90.cu#L8)

<a id="body-e002c2b8023330"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_paged_softcap_sm90.cu#L8)

<a id="body-ce51cf2a82eeda"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_split_sm90.cu#L8)

<a id="body-f9f4e68d367cc9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_split_softcap_sm90.cu#L8)

<a id="body-f6500da807fbab"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_paged_split_sm90.cu#L8)

<a id="body-a8bfb209cfd1bc"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_e4m3_paged_split_softcap_sm90.cu#L8)

<a id="body-46099ca13897ce"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_sm90.cu#L8)

<a id="body-c3a74c51943a9f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_packgqa_sm90.cu#L8)

<a id="body-d40285bd568bc0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_softcap_sm90.cu#L8)

<a id="body-cbceb15452e215"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_softcap_packgqa_sm90.cu#L8)

<a id="body-7da4a213172258"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_paged_sm90.cu#L8)

<a id="body-a373af3012e953"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_paged_softcap_sm90.cu#L8)

<a id="body-e757ef103a8ace"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_split_sm90.cu#L8)

<a id="body-1892ecb773f796"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_split_softcap_sm90.cu#L8)

<a id="body-8508e67320b741"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_paged_split_sm90.cu#L8)

<a id="body-4224b48b743c22"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_e4m3_paged_split_softcap_sm90.cu#L8)

<a id="body-fa58fda9678076"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_sm90.cu#L8)

<a id="body-eea78a214e087f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_packgqa_sm90.cu#L8)

<a id="body-c0977241f048b4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_softcap_sm90.cu#L8)

<a id="body-f15a24bab36b57"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_softcap_packgqa_sm90.cu#L8)

<a id="body-6bf275cd55a39d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_paged_sm90.cu#L8)

<a id="body-fd67279d13310e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_paged_softcap_sm90.cu#L8)

<a id="body-e9aa680dc1dcba"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_split_sm90.cu#L8)

<a id="body-d379314eef18c3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_split_softcap_sm90.cu#L8)

<a id="body-7bde8f498d7952"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_paged_split_sm90.cu#L8)

<a id="body-2e518ef60d07d5"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_e4m3_paged_split_softcap_sm90.cu#L8)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
