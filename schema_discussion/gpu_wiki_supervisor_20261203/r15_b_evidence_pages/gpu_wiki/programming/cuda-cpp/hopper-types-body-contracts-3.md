# HOPPER · 类型如何绑定到实现（3）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-547e8a80ce65fa"></a> `tsa`。在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::half_t, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L470)

<a id="body-f77f36fb66461e"></a> `tsa`。在 `run_mha_fwd_combine_` 实例中显式绑定 `float, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L460)

<a id="body-8f20c6f60213ea"></a> `tsa`。在 `run_mha_fwd_combine_` 实例中显式绑定 `float, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L458)

<a id="body-6240487eedf5d7"></a> `tsa`。在 `run_mha_fwd_constexpr` 实例中显式绑定 `Arch, Split, PagedKVNonTMA, PackGQA, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L444)

[返回HOPPER 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
