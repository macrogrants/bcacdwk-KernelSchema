# HOPPER · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-c81f128440b430"></a> `dtype == torch.float8_e4m3fn`。当 `dtype` 等于 `torch.float8_e4m3fn` 成立时，转到局部返回分支。 [test_hopper_fp8_attention.py 第 14 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L14)

<a id="read-848fae6fe0b0a6"></a> `dtype == torch.float8_e5m2`。当 `dtype` 等于 `torch.float8_e5m2` 成立时，转到局部返回分支。 [test_hopper_fp8_attention.py 第 16 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L16)

<a id="read-6a86f482374504"></a> `initial_state is not None and initial_state.shape[0] != len(cu_seqlens) - 1`。当 （`initial_state` 对象不同于 `None`） 且 （`initial_state.shape[0]` 不等于 `len(cu_seqlens) - 1`） 成立时，拒绝或抛错。 [hopper_fused_fwd.py 第 213 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L213)

<a id="read-eebbbcb2af21eb"></a> `q.shape[0] != 1`。当 `q.shape[0]` 不等于 `1` 成立时，拒绝或抛错。 [hopper_fused_fwd.py 第 208 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L208)

<a id="read-e1e88829928493"></a> `scale.numel() == 1`。当 `scale.numel()` 等于 `1` 成立时，转到局部返回分支。 [test_hopper_fp8_attention.py 第 97 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L97)

<a id="read-c53ca3d70c1d4b"></a> `self.sm == 90`。当 `self.sm` 等于 `90` 成立时，转到局部返回分支。 [generate_kernels.py 第 115 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/generate_kernels.py#L115)

<a id="read-2c5f3925265aef"></a> `v.dtype == torch.float8_e4m3fn`。当 `v.dtype` 等于 `torch.float8_e4m3fn` 成立时，返回 False。 [test_flash_attn.py 第 82 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L82)

[返回HOPPER 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
