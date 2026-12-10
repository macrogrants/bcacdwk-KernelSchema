# nixl · 按真实参数检查库调用

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-c9d46c4fc5924"></a> **`NIXL_ASSERT`**（`::extractTransferParams`）。在所选构建中检查 NIXL 调用的前提。实参 `handle`。 [实际使用处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gds_mt/gds_mt_backend.cpp#L177)

<a id="api-d23084fe456b0"></a> **`NIXL_ASSERT`**（`::nixlUcxEp::closeImpl`）。在所选构建中检查 NIXL 调用的前提。实参 `eph == nullptr`。 [实际使用处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/ucx/ucx_utils.cpp#L133)

<a id="api-cef157cc4f2ef"></a> **`NIXL_ASSERT`**（`::nixlUcxEp::err_cb`）。在所选构建中检查 NIXL 调用的前提。实参 `eph == ucp_ep`。 [实际使用处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/ucx/ucx_utils.cpp#L95)

<a id="api-2d324b74731a7"></a> **`NIXL_ASSERT`**（`::nixlUcxEp::setState`）。在所选构建中检查 NIXL 调用的前提。实参 `new_state != state`。 [实际使用处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/ucx/ucx_utils.cpp#L118)

<a id="api-47662c8b5312b"></a> **`cuMemMap`**（`::vmm_region::vmm_region`）。把物理分配映射进预留虚拟地址范围，访问权限另由相应接口设置。实参 `ptr_`, `size_`, `0`, `handle_`, `0`。 [实际使用处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/vmm.cpp#L155)

[返回nixl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
