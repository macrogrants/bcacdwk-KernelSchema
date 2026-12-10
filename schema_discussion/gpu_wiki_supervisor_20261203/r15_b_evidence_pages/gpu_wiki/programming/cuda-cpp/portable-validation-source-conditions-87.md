# PORTABLE · 输入与测试条件（87）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-86327a94c0a2d"></a> `test_norm`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L106)

<a id="rule-b4334994e9716"></a> `test_norm`。测试把 `'hidden_size'` 轮换为 `[111, 500, 1024, 3072, 3584, 4096, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L103)

<a id="rule-9e227e8a5421e"></a> `test_norm`。测试把 `'specify_out'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L105)

<a id="rule-8f48b749a5cae"></a> `test_norm_compilation_without_fp8`。断言要求 `module` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L739)

<a id="rule-3972ab751f753"></a> `test_norm_quant`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L130)

<a id="rule-9e9385ba3df65"></a> `test_norm_quant`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L135)

<a id="rule-3f808130b4f21"></a> `test_norm_quant`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L132)

<a id="rule-365ed830dae52"></a> `test_norm_quant`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L134)

<a id="rule-b804fd222704b"></a> `test_norm_quant`。测试把 `'hidden_size'` 轮换为 `[111, 500, 1024, 3072, 3584, 4096, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L131)

<a id="rule-df04c03bd6944"></a> `test_norm_quant`。测试把 `'quant_scale'` 轮换为 `[0.01, 1.0, 10.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L133)

<a id="rule-3e0cdf0d80c96"></a> `test_nvfp4_batched_quantize`。测试把 `'batch_shape'` 轮换为 `BATCH_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1316)

<a id="rule-222325674aaa2"></a> `test_nvfp4_batched_quantize`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1318)

<a id="rule-6984e93cfd9f5"></a> `test_nvfp4_batched_quantize`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1315)

<a id="rule-afc8e004c48ff"></a> `test_nvfp4_batched_quantize`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1317)

<a id="rule-2766a5509bf14"></a> `test_nvfp4_kv_dequant`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L80)

<a id="rule-1da95aced9780"></a> `test_nvfp4_kv_dequant`。测试把 `'shape'` 轮换为 `SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L79)

<a id="rule-9cafb66f2101b"></a> `test_nvfp4_kv_quant`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L112)

<a id="rule-51f291d1a2c9d"></a> `test_nvfp4_kv_quant`。测试把 `'shape'` 轮换为 `SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L111)

<a id="rule-1ec3676405e52"></a> `test_nvfp4_kv_roundtrip`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L139)

<a id="rule-2b435a03a7659"></a> `test_nvfp4_kv_roundtrip`。测试把 `'shape'` 轮换为 `SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L138)

<a id="rule-34da91ccc5566"></a> `test_nvfp4_output`。测试把 `'batch_size,seq_len'` 轮换为 `[(1, 768), (2, 1920)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L576)

<a id="rule-ebd2e8af1de43"></a> `test_nvfp4_output`。测试把 `'mode'` 轮换为 `['gate_residual_gamma_beta', 'residual_scale_shift']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L575)

<a id="rule-00e8d6985718b"></a> `test_nvfp4_quantize_backend_parity`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1017)

<a id="rule-ecf6cf204af61"></a> `test_nvfp4_quantize_backend_parity`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1014)

<a id="rule-f96ff0184966b"></a> `test_nvfp4_quantize_backend_parity`。测试把 `'sf_layout'` 轮换为 `NVFP4_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1016)

<a id="rule-fb56ead3c16ea"></a> `test_nvfp4_quantize_backend_parity`。测试把 `'shape'` 轮换为 `NVFP4_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1015)

<a id="rule-880a3fb6aff21"></a> `test_nvfp4_quantize_fp8_backend_parity`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1197)

<a id="rule-bd31cd04dd496"></a> `test_nvfp4_quantize_fp8_backend_parity`。测试把 `'sf_layout'` 轮换为 `NVFP4_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1196)

<a id="rule-9b7b24fc6d70e"></a> `test_nvfp4_quantize_fp8_backend_parity`。测试把 `'shape'` 轮换为 `NVFP4_FP8_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1195)

<a id="rule-8158675fed790"></a> `test_nvfp4_quantize_fp8_input_cute_dsl`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1127)

<a id="rule-b3c8856ffe179"></a> `test_nvfp4_quantize_fp8_input_cute_dsl`。测试把 `'sf_layout'` 轮换为 `NVFP4_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1126)

<a id="rule-c74d55454e7d6"></a> `test_nvfp4_quantize_fp8_input_cute_dsl`。测试把 `'shape'` 轮换为 `NVFP4_FP8_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1125)

<a id="rule-f415e8fdbbd22"></a> `test_nvfp4_quantize_global_scale_dtype_regression`。测试把 `'m'` 轮换为 `[128, 256, 384, 512, 1024, 1152, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1467)

<a id="rule-422b27858769c"></a> `test_nvfp4_quantize_global_scale_dtype_regression`。测试把 `'scale_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1468)

<a id="rule-63c3394009b69"></a> `test_nvfp4_quantize_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(device='cuda', M=64, K=128), dict(device='cuda', M=17, K=256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_nvfp4_quantize_reference_correctness.py#L12)

<a id="rule-6a77ec8fc6db4"></a> `test_nvfp4_quantize_roundtrip`。测试把 `'backend'` 轮换为 `NVFP4_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L914)

<a id="rule-d8489aa713540"></a> `test_nvfp4_quantize_roundtrip`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L924)

<a id="rule-f05afe288baa8"></a> `test_nvfp4_quantize_roundtrip`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L915)

<a id="rule-17a6e53e0a2b8"></a> `test_nvfp4_quantize_roundtrip`。测试把 `'nvfp4_4over6_config'` 轮换为 `NVFP4_DEFAULT_4OVER6_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L919)

<a id="rule-df7a0be24fd2a"></a> `test_nvfp4_quantize_roundtrip`。测试把 `'per_token_activation'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L918)

<a id="rule-fee32017ea505"></a> `test_nvfp4_quantize_roundtrip`。测试把 `'sf_layout'` 轮换为 `NVFP4_ROUNDTRIP_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L917)

<a id="rule-78623bc00269b"></a> `test_nvfp4_quantize_roundtrip`。测试把 `'shape'` 轮换为 `NVFP4_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L916)

<a id="rule-329a0cbabc937"></a> `test_nvfp4_quantize_te_reference`。测试把 `'backend'` 轮换为 `NVFP4_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L803)

<a id="rule-0f7513161a7cc"></a> `test_nvfp4_quantize_te_reference`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L804)

<a id="rule-82f4417358125"></a> `test_nvfp4_quantize_te_reference`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L793)

<a id="rule-4d6cc77795115"></a> `test_nvfp4_quantize_te_reference`。测试把 `'init_data'` 轮换为 `['random', 'boundary', 'zeros', 'maxes']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L796)

<a id="rule-3dcd8ad6095fa"></a> `test_nvfp4_quantize_te_reference`。测试把 `'nvfp4_4over6_config'` 轮换为 `NVFP4_TE_REFERENCE_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L798)

<a id="rule-a37b287581ec6"></a> `test_nvfp4_quantize_te_reference`。测试把 `'per_token_activation'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L797)

<a id="rule-2d47f50815a75"></a> `test_nvfp4_quantize_te_reference`。测试把 `'sf_layout'` 轮换为 `NVFP4_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L795)

<a id="rule-85d1911f7e5c3"></a> `test_nvfp4_quantize_te_reference`。测试把 `'shape'` 轮换为 `NVFP4_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L794)

<a id="rule-5ff2c3a0550d7"></a> `test_nvfp4_quantize_tma_backend_parity`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1265)

<a id="rule-2d3559558b503"></a> `test_nvfp4_quantize_tma_backend_parity`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1262)

<a id="rule-34038d2bc40a5"></a> `test_nvfp4_quantize_tma_backend_parity`。测试把 `'sf_layout'` 轮换为 `NVFP4_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1264)

<a id="rule-1146f29846d8b"></a> `test_nvfp4_quantize_tma_backend_parity`。测试把 `'shape'` 轮换为 `NVFP4_TMA_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1263)

<a id="rule-8782fe40d27f3"></a> `test_nvfp4_roundtrip_dequantize`。测试把 `'num_tokens,hidden_size'` 轮换为 `ROUNDTRIP_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L617)

<a id="rule-d7bfc3c633a0b"></a> `test_nvshmem_allreduce`。测试把 `'world_size'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_nvshmem_allreduce.py#L99)

<a id="rule-7daa96952a19b"></a> `test_only_logits`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L172)

<a id="rule-d760793f8b756"></a> `test_only_logits`。测试把 `'vocab_size'` 轮换为 `[120832]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L171)

<a id="rule-d48e69c8060bc"></a> `test_opt_generation`。测试把 `'model_name'` 轮换为 `['facebook/opt-125m', 'facebook/opt-350m', 'facebook/opt-1.3b', 'facebook/opt-2.7b', 'facebook/opt-6.7b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_opt.py#L89)

<a id="rule-7c2799a7715a1"></a> `test_opt_optimized`。测试把 `'model_name'` 轮换为 `['facebook/opt-125m', 'facebook/opt-350m', 'facebook/opt-1.3b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_opt.py#L29)

<a id="rule-1c39ad9bb863a"></a> `test_opt_state_dict`。测试把 `'model_name'` 轮换为 `['facebook/opt-125m', 'facebook/opt-350m', 'facebook/opt-1.3b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_opt.py#L15)

<a id="rule-984e40b8d7e78"></a> `test_output_state_indices`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2927)

<a id="rule-e23706dcdcdbf"></a> `test_output_state_indices`。测试把 `'state_dtype'` 轮换为 `['bfloat16', 'float32']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2926)

<a id="rule-548f8011b4562"></a> `test_output_state_indices_same_as_input`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3031)

<a id="rule-77fd9281531d5"></a> `test_output_state_indices_same_as_input`。测试把 `'state_dtype'` 轮换为 `['bfloat16', 'float32']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3030)

<a id="rule-0dfc7d9fd8f66"></a> `test_output_vs_torch_ref`。测试把 `'B'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L118)

<a id="rule-cb0cb5e0712c5"></a> `test_output_zip_iterator_with_scan`。测试把 `'num_items'` 轮换为 `[10, 1000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L241)

<a id="rule-e3048eeca8a4a"></a> `test_padded_logits_stride`。测试把 `'pad'` 轮换为 `[4, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L340)

<a id="rule-9d4ba5d744f1e"></a> `test_page_table_transform_algorithms`。测试把 `'algo'` 轮换为 `['auto', 'multi_cta', 'filtered']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1348)

<a id="rule-c734e21a38d0f"></a> `test_page_table_transform_algorithms`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1352)

<a id="rule-d7c48d0332772"></a> `test_page_table_transform_algorithms`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1351)

<a id="rule-2960d51c4969a"></a> `test_page_table_transform_algorithms`。测试把 `'max_len'` 轮换为 `[4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1350)

<a id="rule-f3c7e4eda99b9"></a> `test_page_table_transform_algorithms`。测试把 `'num_rows'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1349)

<a id="rule-f30fbe32a19eb"></a> `test_page_table_transform_large_scale`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L916)

<a id="rule-d989cf4b3cf95"></a> `test_page_table_transform_large_scale`。测试把 `'max_len'` 轮换为 `[8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L915)

<a id="rule-0eadf5b4f6197"></a> `test_page_table_transform_large_scale`。测试把 `'num_rows'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L914)

<a id="rule-ab1284ff0f9bc"></a> `test_page_table_transform_trivial_case`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L718)

<a id="rule-5f0f91c6eb044"></a> `test_page_table_transform_trivial_case`。测试把 `'max_len'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L717)

<a id="rule-6806ef7ce8d60"></a> `test_page_table_transform_trivial_case`。测试把 `'num_rows'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L716)

<a id="rule-964d628530ab5"></a> `test_page_table_transform_variable_lengths`。测试把 `'k'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L842)

<a id="rule-ffd4bc48d56c0"></a> `test_page_table_transform_variable_lengths`。测试把 `'max_len'` 轮换为 `[4096, 131072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L841)

<a id="rule-0a650d65fc7e3"></a> `test_page_table_transform_variable_lengths`。测试把 `'num_rows'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L840)

<a id="rule-e0c89ecb319c8"></a> `test_page_table_transform_with_row_to_batch`。测试把 `'k'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L795)

<a id="rule-b506ea8be82f1"></a> `test_page_table_transform_with_row_to_batch`。测试把 `'max_len'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L794)

<a id="rule-6d42ac37d28f5"></a> `test_page_table_transform_with_row_to_batch`。测试把 `'num_rows'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L793)

<a id="rule-30e5b1ae61d69"></a> `test_parse_concat_layout_roundtrip`。断言要求 `_parse_concat_layout('')` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L559)

<a id="rule-2ac60b245f7fa"></a> `test_parse_concat_layout_roundtrip`。断言要求 `_parse_concat_layout('a')` 等于 `('a',)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L560)

<a id="rule-e3d20f1681c09"></a> `test_parse_concat_layout_roundtrip`。断言要求 `_parse_concat_layout('a,b')` 等于 `('a', 'b')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L561)

<a id="rule-2f05f5dac1e62"></a> `test_parse_concat_layout_roundtrip`。断言要求 `_parse_concat_layout(('a', 'b'))` 等于 `('a', 'b')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L564)

<a id="rule-2686891f9bc03"></a> `test_parse_concat_layout_roundtrip`。断言要求 `_parse_concat_layout(())` 等于 `()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L565)

<a id="rule-4795b76c1212a"></a> `test_parse_concat_layout_roundtrip`。断言要求 `_parse_concat_layout(None)` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L558)

<a id="rule-caa38ba5bde08"></a> `test_persistent_non_varlen_consistency`。测试把 `'seq_lens,H'` 轮换为 `[([128, 64], 4), ([256, 128, 64], 4), ([100, 200, 300], 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L630)

<a id="rule-45d56c1636667"></a> `test_philox_randint`。断言要求 `mismatches` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L488)

<a id="rule-6540b380204c9"></a> `test_philox_randint`。测试把 `'n_rounds'` 轮换为 `[1, 4, 10]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L470)

<a id="rule-f9945d851bcdd"></a> `test_philox_randint`。测试把 `'seed'` 轮换为 `[0, 42, 123456, 2 ** 31 - 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L471)

<a id="rule-eeef41d979ad3"></a> `test_philox_randint_large_offsets`。断言要求 `mismatches` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L547)

<a id="rule-6dfb3c684ab58"></a> `test_philox_randint_large_offsets`。测试把 `'n_rounds'` 轮换为 `[10]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L497)

<a id="rule-43985db28a78e"></a> `test_philox_randint_large_offsets`。测试把 `'seed'` 轮换为 `[0, 42, 3735928559]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L498)

<a id="rule-4ffc89b391899"></a> `test_plugin_should_swallow_classification`。断言要求 `_should_swallow(AssertionError)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L356)

<a id="rule-ffbe67f5d16b1"></a> `test_plugin_should_swallow_classification`。断言要求 `_should_swallow(RuntimeError)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L354)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
