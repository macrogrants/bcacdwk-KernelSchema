# HOPPER · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-555f6371037ab"></a> 入口要求 `!params.pack_gqa &#124;&#124; params.arch < 90 &#124;&#124; (params.page_table && !params.pagedkv_tma) &#124;&#124; params.num_splits > 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1158)

<a id="rule-aa2945b14ffd5"></a> 入口要求 `cu_seqlens_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L752)

<a id="rule-6d6ff660ce992"></a> 入口要求 `cu_seqlens_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1330)

<a id="rule-39a4a11ababa6"></a> 入口要求 `cu_seqlens_k_new.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L939)

<a id="rule-23549f505e48f"></a> 入口要求 `cu_seqlens_q.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L744)

<a id="rule-49ac052710167"></a> 入口要求 `cu_seqlens_q.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1322)

<a id="rule-a86a3d5f1c01b"></a> 入口要求 `dk.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1445)

<a id="rule-09d01eb928efd"></a> 入口要求 `dk.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1447)

<a id="rule-300fa7592c0dc"></a> 入口要求 `dout.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1306)

<a id="rule-12912c773da1a"></a> 入口要求 `dout.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1315)

<a id="rule-3cf4f28f60e46"></a> 入口要求 `dq.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1432)

<a id="rule-204e601e7fdc3"></a> 入口要求 `dq.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1434)

<a id="rule-884c54c80215b"></a> 入口要求 `dv.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1458)

<a id="rule-1df7b630bb0af"></a> 入口要求 `dv.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1460)

<a id="rule-fcdd55bfbef43"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L411)

<a id="rule-9b1aa972f67b3"></a> 入口要求 `head_size % alignment == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L855)

<a id="rule-96e634b35e01c"></a> 入口要求 `head_size_v % alignment == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L856)

<a id="rule-fb2683e1262a6"></a> 入口要求 `is_sm8x` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L712)

<a id="rule-8a4febb6e4c54"></a> 入口要求 `is_sm8x` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1298)

<a id="rule-ce7732cd0b23f"></a> 入口要求 `is_sm8x` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1579)

<a id="rule-1b93d44de0e45"></a> 入口要求 `k.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1303)

<a id="rule-00db35eab559b"></a> 入口要求 `k.scalar_type() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L721)

<a id="rule-f1dd9e203fc6f"></a> 入口要求 `k.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L727)

<a id="rule-b35bcdc070096"></a> 入口要求 `k.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1312)

<a id="rule-9d42676a7e5c2"></a> 入口要求 `k_new.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L943)

<a id="rule-9e4d2dc5d60c9"></a> 入口要求 `k_new.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L946)

<a id="rule-32680c911edc6"></a> 入口要求 `kv_batch_idx.scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1088)

<a id="rule-16720abf47955"></a> 入口要求 `leftpad_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L843)

<a id="rule-ea4edf709709f"></a> 入口要求 `lse_partial.scalar_type() == at::ScalarType::Float` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1583)

<a id="rule-35baf5fcb3501"></a> 入口要求 `lse_partial.stride(-2) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1588)

<a id="rule-04bf04e4b65c8"></a> 入口要求 `out.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1305)

<a id="rule-63e9e340b73f8"></a> 入口要求 `out.scalar_type() == out_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L863)

<a id="rule-2546717661ec2"></a> 入口要求 `out.scalar_type() == out_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1618)

<a id="rule-699b5c779b2b2"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L865)

<a id="rule-14a9d284b2941"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1314)

<a id="rule-009a9b7fb9a1d"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1620)

<a id="rule-d29fd4a82b6ed"></a> 入口要求 `out_partial.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1587)

<a id="rule-1cc5bb04f822d"></a> 入口要求 `out_partial_type == at::ScalarType::Float` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1582)

<a id="rule-7144ec72382fb"></a> 入口要求 `out_type == at::ScalarType::Float &#124;&#124; out_type == at::ScalarType::BFloat16 &#124;&#124; out_type == at::ScalarType::Half` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1614)

<a id="rule-ee40127790c82"></a> 入口要求 `page_table.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L735)

<a id="rule-b70e3b9ee9267"></a> 入口要求 `page_table.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L736)

<a id="rule-bd22cf6d44875"></a> 入口要求 `params.arch == 90` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1033)

<a id="rule-78b84f0b06055"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L726)

<a id="rule-10b652e975a35"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1311)

<a id="rule-bfe4562b49609"></a> 入口要求 `q_type == at::ScalarType::Half &#124;&#124; q_type == at::ScalarType::BFloat16 &#124;&#124; q_type == at::ScalarType::Float8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L715)

<a id="rule-d477617d2ea3d"></a> 入口要求 `q_type == at::ScalarType::Half &#124;&#124; q_type == at::ScalarType::BFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L718)

<a id="rule-ca6a9213a711f"></a> 入口要求 `q_type == at::ScalarType::Half &#124;&#124; q_type == at::ScalarType::BFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L789)

<a id="rule-fcc732b90b599"></a> 入口要求 `q_type == at::ScalarType::Half &#124;&#124; q_type == at::ScalarType::BFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1031)

<a id="rule-b60c75e6a6192"></a> 入口要求 `q_v.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1035)

<a id="rule-dd5a8ac68e8a3"></a> 入口要求 `q_v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1037)

<a id="rule-c0010504514ff"></a> 入口要求 `qkv_dtype == at::ScalarType::Half &#124;&#124; qkv_dtype == at::ScalarType::BFloat16 &#124;&#124; qkv_dtype == at::ScalarType::Float8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L548)

<a id="rule-dcde6830fcd3b"></a> 入口要求 `rotary_cos.scalar_type() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1064)

<a id="rule-3bad118c942b4"></a> 入口要求 `rotary_sin.scalar_type() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1070)

<a id="rule-0f6fcd91408a6"></a> 入口要求 `scheduler_metadata.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1010)

<a id="rule-674d83185d4d6"></a> 入口要求 `seqlens_rotary.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1077)

<a id="rule-d9cfe91fe1844"></a> 入口要求 `seqused_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L836)

<a id="rule-9f0bcbb32b90e"></a> 入口要求 `seqused_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1424)

<a id="rule-dbd0856ec985f"></a> 入口要求 `seqused_q.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L830)

<a id="rule-64103f2d9fbd8"></a> 入口要求 `seqused_q.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1418)

<a id="rule-61e48a59f97bc"></a> 入口要求 `v.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1304)

<a id="rule-1eaa40d10920a"></a> 入口要求 `v.scalar_type() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L722)

<a id="rule-f4c138ccf1c6c"></a> 入口要求 `v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L728)

<a id="rule-68511d5fd3d43"></a> 入口要求 `v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1313)

<a id="rule-3e49adf6405ca"></a> 入口要求 `v_new.dtype() == q_type` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L944)

<a id="rule-04d58349f84eb"></a> 入口要求 `v_new.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L947)

<a id="rule-37915d2d80aae"></a> `bench_hopper_attention`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_hopper_attention.py#L204)

<a id="rule-a3e8fa69088d0"></a> `bench_hopper_fp8_attention`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_hopper_fp8_attention.py#L324)

<a id="rule-e17e8a6709499"></a> `bench_hopper_grouped_gemm`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_hopper_grouped_gemm.py#L57)

<a id="rule-5e0bd73aabd52"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L40)

<a id="rule-6f21e6fe30cc8"></a> `test_flash_attn_bwd_determinism`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L37)

<a id="rule-aa4d196214a09"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L139)

<a id="rule-6c9026ab33a25"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L156)

<a id="rule-fb5191c1e8991"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L173)

<a id="rule-b1895a8e09c25"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L199)

<a id="rule-c8c1399aa82e5"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L221)

<a id="rule-6dab5e5d41d67"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L243)

<a id="rule-c11482d3a3622"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L265)

<a id="rule-4c1291c2fc4fc"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L287)

<a id="rule-967776dda0976"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L309)

<a id="rule-a84659d609ea9"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L331)

<a id="rule-17743d4e7ada9"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L353)

<a id="rule-bb566573e5f1c"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L375)

<a id="rule-dedd8047154f4"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L397)

<a id="rule-acad8bd23e5ed"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L419)

<a id="rule-4b7b00f89798c"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L139)

<a id="rule-328194f46f39d"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L156)

<a id="rule-e4066282bb9d5"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L173)

<a id="rule-64548ee786cd9"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L199)

<a id="rule-e79d04786882b"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L221)

<a id="rule-680d74aee2bba"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L243)

<a id="rule-a04bec3eaabc6"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L265)

<a id="rule-60efa9cef2e9f"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L287)

<a id="rule-3eae147c3eb9c"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L309)

<a id="rule-ea4ef6ee7cafb"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L331)

<a id="rule-4e68d45f42073"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L353)

<a id="rule-781ed4218c4e3"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L375)

<a id="rule-4b7d3610b3aa4"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L397)

<a id="rule-1557fe30dee16"></a> `SM90_CuTe_Hopper / Stsm`。测试要求 `h_out[i]` 等于 `h_in[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L419)

<a id="rule-b02cded7a8696"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L355)

<a id="rule-40b2edd7f6674"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L368)

[返回HOPPER 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-c81fd6164)
