# SM90 · 类型如何绑定到实现（3）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-559aaf18cad789"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_sm90.cu#L8)

<a id="body-e8a85856b3c81a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_packgqa_sm90.cu#L8)

<a id="body-6115bf16646496"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_softcap_sm90.cu#L8)

<a id="body-0c36182f30e450"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_softcap_packgqa_sm90.cu#L8)

<a id="body-fef58fef873e90"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_paged_sm90.cu#L8)

<a id="body-1d20207e32b498"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_paged_softcap_sm90.cu#L8)

<a id="body-ece41fd35a58e2"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_split_sm90.cu#L8)

<a id="body-8c8f88bee24447"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_split_softcap_sm90.cu#L8)

<a id="body-f4578adf9115d5"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_paged_split_sm90.cu#L8)

<a id="body-4360e04d23580f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_e4m3_paged_split_softcap_sm90.cu#L8)

<a id="body-1c556082e96673"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_sm90.cu#L8)

<a id="body-3ed95838231d4d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_packgqa_sm90.cu#L8)

<a id="body-438e6c4575d816"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_softcap_sm90.cu#L8)

<a id="body-a397d8307c4072"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_softcap_packgqa_sm90.cu#L8)

<a id="body-732c45473b8799"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_paged_sm90.cu#L8)

<a id="body-e178fe5a5bffca"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_paged_softcap_sm90.cu#L8)

<a id="body-08d338b6749715"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_split_sm90.cu#L8)

<a id="body-6d7e8b9763e854"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_split_softcap_sm90.cu#L8)

<a id="body-7230800bce8085"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_paged_split_sm90.cu#L8)

<a id="body-d62637ec204029"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_e4m3_paged_split_softcap_sm90.cu#L8)

<a id="body-164da55df162a1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_sm90.cu#L8)

<a id="body-ab2f570e87263c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_packgqa_sm90.cu#L8)

<a id="body-8f3a1921c695df"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_softcap_sm90.cu#L8)

<a id="body-5011661358a4f9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-4f3d5da3fd3aec"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_sm90.cu#L8)

<a id="body-1c47377de1cfae"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_softcap_sm90.cu#L8)

<a id="body-ccecab893f6846"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_split_sm90.cu#L8)

<a id="body-3090b5341d4869"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_split_softcap_sm90.cu#L8)

<a id="body-901229b846549b"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_split_sm90.cu#L8)

<a id="body-4c2b583a5bd289"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 128, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_fp16_paged_split_softcap_sm90.cu#L8)

<a id="body-405c46c2953bb8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_sm90.cu#L8)

<a id="body-da14be8c61b6ce"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_packgqa_sm90.cu#L8)

<a id="body-4c9e848e38067f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_softcap_sm90.cu#L8)

<a id="body-4b6bedf6439eee"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-d1e46db9d1da5c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_paged_sm90.cu#L8)

<a id="body-2bf34cf713a914"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_paged_softcap_sm90.cu#L8)

<a id="body-2a0d6adbaa22aa"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_split_sm90.cu#L8)

<a id="body-147b73ea37eed1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_split_softcap_sm90.cu#L8)

<a id="body-274a93cd96b271"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_paged_split_sm90.cu#L8)

<a id="body-5836699ea25524"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_fp16_paged_split_softcap_sm90.cu#L8)

<a id="body-3e27097dcc3937"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_sm90.cu#L8)

<a id="body-2a79595d7ae0a1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_packgqa_sm90.cu#L8)

<a id="body-18ba9e3f0fc120"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_softcap_sm90.cu#L8)

<a id="body-f24419e6fdafc8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-e8067cef50f2d4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_sm90.cu#L8)

<a id="body-6af989e17b2828"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_softcap_sm90.cu#L8)

<a id="body-447fa6cd581a1c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_split_sm90.cu#L8)

<a id="body-1112e58082cd47"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_split_softcap_sm90.cu#L8)

<a id="body-699599872b0ae8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_split_sm90.cu#L8)

<a id="body-33bc85a219b3e4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 192, 192, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_fp16_paged_split_softcap_sm90.cu#L8)

<a id="body-5066f62dbc05ea"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_sm90.cu#L8)

<a id="body-164b33eb7fffc6"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_packgqa_sm90.cu#L8)

<a id="body-f281f6935a0936"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_softcap_sm90.cu#L8)

<a id="body-503e5ba5999801"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-828380b5e3c190"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_sm90.cu#L8)

<a id="body-eb2da687eb6fc1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_softcap_sm90.cu#L8)

<a id="body-757067962b4772"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_split_sm90.cu#L8)

<a id="body-6ceedb5938d078"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_split_softcap_sm90.cu#L8)

<a id="body-d498b31b80b45d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_split_sm90.cu#L8)

<a id="body-4a972dce9e708c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 256, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim256_fp16_paged_split_softcap_sm90.cu#L8)

<a id="body-3d4c5e151b53de"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_sm90.cu#L8)

<a id="body-1d363cd38fe7da"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_packgqa_sm90.cu#L8)

<a id="body-ceed77944ca771"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_softcap_sm90.cu#L8)

<a id="body-8ad6b4ea4cac49"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-abbdaa5dea9f87"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_paged_sm90.cu#L8)

<a id="body-9ba84f829f464c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_paged_softcap_sm90.cu#L8)

<a id="body-6c6f65b1cc055c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_split_sm90.cu#L8)

<a id="body-fdd18d903417f0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_split_softcap_sm90.cu#L8)

<a id="body-3e05d62bad9588"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_paged_split_sm90.cu#L8)

<a id="body-748ea6be032d24"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 256, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_256_fp16_paged_split_softcap_sm90.cu#L8)

<a id="body-0c19a55d7db762"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_sm90.cu#L8)

<a id="body-3508b8a2a3127e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_packgqa_sm90.cu#L8)

<a id="body-8756d4dcb3f342"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_softcap_sm90.cu#L8)

<a id="body-c0acde0b061d85"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-d3566a2d4c40e4"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_paged_sm90.cu#L8)

<a id="body-194f5cb6604502"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_paged_softcap_sm90.cu#L8)

<a id="body-f6a6db0558033d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_split_sm90.cu#L8)

<a id="body-806b38db7eca9e"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_split_softcap_sm90.cu#L8)

<a id="body-60f3c1d2f29eaa"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_paged_split_sm90.cu#L8)

<a id="body-e42cdcca5f39e5"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 512, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_512_fp16_paged_split_softcap_sm90.cu#L8)

<a id="body-d4d0ee26657b1a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_sm90.cu#L8)

<a id="body-acd6a0571e150d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_packgqa_sm90.cu#L8)

<a id="body-b2fa88af50016a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_softcap_sm90.cu#L8)

<a id="body-1251f75d0f27af"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-2d11f959a77827"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_sm90.cu#L8)

<a id="body-b6436065ce0ead"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_softcap_sm90.cu#L8)

<a id="body-190e978b05938f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_split_sm90.cu#L8)

<a id="body-d4b18c110db836"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_split_softcap_sm90.cu#L8)

<a id="body-d6cc31bbee63df"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_split_sm90.cu#L8)

<a id="body-2d09679c5b5364"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 64, 64, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim64_fp16_paged_split_softcap_sm90.cu#L8)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
