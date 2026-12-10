# SM120 · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3ebb892d78787"></a> `SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L116)

<a id="rule-689145bfa0cf4"></a> `SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L116)

<a id="rule-54cf28782a01b"></a> `SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L115)

<a id="rule-330407c394658"></a> `SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L115)

<a id="rule-5cfab9d457d07"></a> `SM120_Device_Sparse_Gemm_fe5m2t_fe3m2n_f16n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L115)

<a id="rule-b22c1e0d93d15"></a> `SM120_Device_Sparse_Gemm_fe5m2t_fe3m2n_f16n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L115)

<a id="rule-c7e2d7dde97c6"></a> `SM120_Device_Sparse_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L170)

<a id="rule-2f12c92fbacad"></a> `SM120_Device_Sparse_BlockScaled_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L175)

<a id="rule-67428149dcb30"></a> `SM120_Device_Sparse_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L170)

<a id="rule-a27e0e293d34a"></a> `SM120_Device_Sparse_BlockScaled_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32 / 128x64x256`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L175)

<a id="rule-7e1da3f0521cd"></a> `expand_values`。抛出 `ValueError` 的分支条件为 以下条件不成立（`values`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L182)

<a id="rule-6df3b7b4348a7"></a> `main`。抛出 `ValueError` 的分支条件为 `args.repeat` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L421)

<a id="rule-e23a15479174f"></a> `main`。抛出 `ValueError` 的分支条件为 `args.warmup` 小于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L419)

<a id="rule-ea7ba07abb878"></a> `skip_unless_sm120`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L161)

<a id="rule-93818365d868e"></a> `test_mm_mxfp8_sm120_swizzled`。测试把 `'k'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8_sm120.py#L43)

<a id="rule-c5b75f2236fce"></a> `test_mm_mxfp8_sm120_swizzled`。测试把 `'m'` 轮换为 `[1, 17, 100, 128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8_sm120.py#L41)

<a id="rule-1f24640ba752f"></a> `test_mm_mxfp8_sm120_swizzled`。测试把 `'n'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8_sm120.py#L42)

<a id="rule-93d36fc72c365"></a> `test_mm_mxfp8_sm120_swizzled`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8_sm120.py#L44)

<a id="rule-591754a1c84cb"></a> `test_nvfp4_attention_sm120_causal_mask_column_order`。断言要求 `cos_sim` 至少为 `0.98`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_nvfp4_attention_sm120.py#L222)

<a id="rule-39433dcee9b1f"></a> `test_nvfp4_attention_sm120_causal_mask_column_order`。断言要求 `suffix_max` 不超过 `1e-05`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_nvfp4_attention_sm120.py#L221)

<a id="rule-9169530f17ca7"></a> `test_sparse_mla_sm120_decode_dsv3_2`。测试把 `'num_heads'` 轮换为 `_DSV3_2_DECODE_HEADS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L553)

<a id="rule-fbcbd6ed210de"></a> `test_sparse_mla_sm120_decode_dsv3_2`。测试把 `'num_tokens'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L554)

<a id="rule-0798e5a944b97"></a> `test_sparse_mla_sm120_decode_dsv3_2`。测试把 `'with_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L555)

<a id="rule-3a5b874bda4da"></a> `test_sparse_mla_sm120_decode_dsv4`。测试把 `'num_heads,topk'` 轮换为 `_DSV4_DECODE_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L304)

<a id="rule-8839f395feb71"></a> `test_sparse_mla_sm120_decode_dsv4`。测试把 `'num_tokens'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L305)

<a id="rule-0f0cbc78a8381"></a> `test_sparse_mla_sm120_decode_dsv4`。测试把 `'with_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L306)

<a id="rule-812bc6a892164"></a> `test_sparse_mla_sm120_prefill_dsv3_2`。测试把 `'num_heads'` 轮换为 `_DSV3_2_PREFILL_HEADS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L722)

<a id="rule-75efa96f796a8"></a> `test_sparse_mla_sm120_prefill_dsv3_2`。测试把 `'num_tokens'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L723)

<a id="rule-aca8db81c3c4f"></a> `test_sparse_mla_sm120_prefill_dsv3_2`。测试把 `'with_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L724)

<a id="rule-f497c54d620cc"></a> `test_sparse_mla_sm120_prefill_dsv4`。测试把 `'num_heads,topk'` 轮换为 `_DSV4_PREFILL_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L899)

<a id="rule-003c6cb863323"></a> `test_sparse_mla_sm120_prefill_dsv4`。测试把 `'num_tokens'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L900)

<a id="rule-c80fd58ab9b37"></a> `test_sparse_mla_sm120_prefill_dsv4`。测试把 `'with_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L901)

<a id="rule-7b2f5e54407d7"></a> `test_sparse_mla_sm120_prefill_dsv4_dual`。测试把 `'extra_topk,extra_pbs'` 轮换为 `_DSV4_PREFILL_DUAL_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L973)

<a id="rule-3b7aefab7224d"></a> `test_sparse_mla_sm120_prefill_dsv4_dual`。测试把 `'num_heads'` 轮换为 `_DSV4_PREFILL_DUAL_HEADS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L972)

<a id="rule-35d5301342c45"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_extra_topk_length_truncation`。测试把 `'extra_topk_len'` 轮换为 `[0, 128, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1129)

<a id="rule-3112ddb6d1beb"></a> `test_sparse_mla_sm120_prefill_dsv4_dual_runtime_extra_topk`。测试把 `'extra_topk,extra_pbs'` 轮换为 `[(1024, 2), (1664, 2), (1024, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L1337)

<a id="rule-2b1c7239c431a"></a> `test_sparse_mla_sm120_prefill_glm_nsa_arbitrary_fp32`。测试把 `'num_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L840)

<a id="rule-cf62744872167"></a> `validate_config`。抛出 `ValueError` 的分支条件为 `config.batch_size` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L241)

<a id="rule-821721aa62635"></a> `validate_config`。抛出 `ValueError` 的分支条件为 `config.head_dim` 不属于 `(64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L249)

<a id="rule-69afb7c6fa46e"></a> `validate_config`。抛出 `ValueError` 的分支条件为 `config.num_heads` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L243)

<a id="rule-cbf62fe80aac1"></a> `validate_config`。抛出 `ValueError` 的分支条件为 （`config.seq_len` 不超过 `0`） 或 （`config.seq_len % 128` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_attention_sm120.py#L245)

[返回SM120 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-261ba1053)
