# PORTABLE · 输入与测试条件（66）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4eb73e95c8c17"></a> `test_checkpointing_state_update`。测试把 `'state_dtype,paged_cache,T,write_checkpoint,_cfg_idx'` 轮换为 `_STATE_UPDATE_CASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2984)

<a id="rule-4a8b81ebdab22"></a> `test_checkpointing_state_update_philox`。测试把 `'state_dtype,paged_cache,T,_cfg_idx'` 轮换为 `_STATE_UPDATE_PHILOX_CASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3372)

<a id="rule-de4ae172a629f"></a> `test_chunked_linear_cross_entropy`。测试把 `'B_L'` 轮换为 `[8, 16, 24]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L18)

<a id="rule-03afad90b83e0"></a> `test_chunked_linear_cross_entropy`。测试把 `'V'` 轮换为 `[32000, 50264, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L14)

<a id="rule-10599e89f6e76"></a> `test_chunked_linear_cross_entropy`。测试把 `'chunk_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L19)

<a id="rule-83e0e807dcd73"></a> `test_chunked_linear_cross_entropy`。测试把 `'d'` 轮换为 `[768, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L16)

<a id="rule-61bcb8444e734"></a> `test_chunked_linear_cross_entropy`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L12)

<a id="rule-68f19b9537548"></a> `test_chunked_linear_cross_entropy`。测试把 `'reduction'` 轮换为 `['mean', 'sum']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L13)

<a id="rule-dc08000e82228"></a> `test_chunked_linear_cross_entropy_ignore_index`。测试把 `'chunk_size'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L52)

<a id="rule-53619b0e3fd6a"></a> `test_chunked_linear_cross_entropy_ignore_index`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L50)

<a id="rule-9c315a7a8b5b3"></a> `test_chunked_linear_cross_entropy_ignore_index`。测试把 `'reduction'` 轮换为 `['mean', 'sum']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_cross_entropy.py#L51)

<a id="rule-05d177fca2b31"></a> `test_chunked_prefill`。测试把 `'alpha'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L525)

<a id="rule-a03268583442e"></a> `test_chunked_prefill`。测试把 `'beta'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L524)

<a id="rule-bf4847c6c1342"></a> `test_chunked_prefill`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L542)

<a id="rule-407076b70fd51"></a> `test_chunked_prefill`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L543)

<a id="rule-a9d4a91c377e1"></a> `test_chunked_prefill`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L527)

<a id="rule-cb06ee80bc536"></a> `test_chunked_prefill`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(6, 2, 2), (2, 2, 4), (16, 16, 32), (16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L528)

<a id="rule-57f2c491da3ea"></a> `test_chunked_prefill`。测试把 `'scale'` 轮换为 `[1.0, 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L526)

<a id="rule-cb73aee9a6851"></a> `test_clear_cache_cmd_mocked`。断言要求 `'Cache cleared successfully'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L130)

<a id="rule-df2bcd667d8dc"></a> `test_clear_cache_cmd_real`。断言要求 `'Cache cleared successfully'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L158)

<a id="rule-4048c8bee0f6e"></a> `test_clear_cache_cmd_real`。断言要求 `(dummy_module_dir / 'test_module.so').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L154)

<a id="rule-450df3760dff0"></a> `test_clear_cache_cmd_real`。断言要求 `temp_jit_dir.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L153)

<a id="rule-5301e5a570c3e"></a> `test_clear_cache_cmd_real`。断言要求 以下条件不成立（`temp_jit_dir.exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L161)

<a id="rule-9ccbc8d0903c1"></a> `test_clear_cubin_cmd_mocked`。断言要求 `'Cubin cleared successfully'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L173)

<a id="rule-14413219a8088"></a> `test_clear_cubin_cmd_real`。断言要求 `'Cubin cleared successfully'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L205)

<a id="rule-a730d636dfdb9"></a> `test_clear_cubin_cmd_real`。断言要求 `(dummy_cubin_subdir / 'test_kernel.cubin').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L201)

<a id="rule-84b37214da010"></a> `test_clear_cubin_cmd_real`。断言要求 `temp_cubin_dir.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L200)

<a id="rule-f7351bfb64778"></a> `test_clear_cubin_cmd_real`。断言要求 以下条件不成立（`temp_cubin_dir.exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L208)

<a id="rule-2ed4f0909cffa"></a> `test_common_check`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_decorators.py#L296)

<a id="rule-53b62f60d1c9e"></a> `test_compare_with_sglang_style_page_table`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1177)

<a id="rule-a9da5c35bcaf9"></a> `test_compare_with_sglang_style_page_table`。测试把 `'k'` 轮换为 `[256, 512, 1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1176)

<a id="rule-aa814323dcf98"></a> `test_compare_with_sglang_style_page_table`。测试把 `'max_len'` 轮换为 `[4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1175)

<a id="rule-4040ae83e1975"></a> `test_compare_with_sglang_style_page_table`。测试把 `'num_rows'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1174)

<a id="rule-c331d3df011bd"></a> `test_compare_with_sglang_style_prefill_mode`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1254)

<a id="rule-b02f9a9715732"></a> `test_compare_with_sglang_style_prefill_mode`。测试把 `'max_len'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1253)

<a id="rule-32ddf4c998c91"></a> `test_compare_with_sglang_style_prefill_mode`。测试把 `'num_rows'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1252)

<a id="rule-9f5e3907f6427"></a> `test_compare_with_sglang_style_ragged`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1218)

<a id="rule-0e2810cd50416"></a> `test_compare_with_sglang_style_ragged`。测试把 `'k'` 轮换为 `[256, 512, 1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1217)

<a id="rule-3edf5e7e0b508"></a> `test_compare_with_sglang_style_ragged`。测试把 `'max_len'` 轮换为 `[4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1216)

<a id="rule-040390e3874e8"></a> `test_compare_with_sglang_style_ragged`。测试把 `'num_rows'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1215)

<a id="rule-2299ba9788330"></a> `test_compile_backward`。测试把 `'B,H,N,D'` 轮换为 `BWD_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L106)

<a id="rule-6fc924088383f"></a> `test_compile_backward`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L105)

<a id="rule-54a5a92bee205"></a> `test_compile_backward`。测试把 `'fw,bw'` 轮换为 `_BACKEND_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L107)

<a id="rule-37178cdf4ab3c"></a> `test_compile_causal`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L211)

<a id="rule-b000b6eb83790"></a> `test_compile_causal`。测试把 `'fw,bw'` 轮换为 `[('cuda', 'triton'), ('triton', 'triton')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L212)

<a id="rule-d0ffd01571037"></a> `test_compile_forward_cuda`。测试把 `'B,H,N,D'` 轮换为 `FWD_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L52)

<a id="rule-4c421fbdd8a4c"></a> `test_compile_forward_cuda`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L51)

<a id="rule-dc013222d121d"></a> `test_compile_forward_triton`。测试把 `'B,H,N,D'` 轮换为 `FWD_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L72)

<a id="rule-b30b7f11d4908"></a> `test_compile_forward_triton`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L71)

<a id="rule-4fafb7a6a4fdd"></a> `test_compile_gqa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L161)

<a id="rule-822d13f0aa7ae"></a> `test_compile_modes_forward`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L142)

<a id="rule-6a2805749ca35"></a> `test_compile_modes_forward`。测试把 `'mode'` 轮换为 `['default', 'reduce-overhead']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_compile.py#L141)

<a id="rule-57fe9091cd3e8"></a> `test_compile_only_depth_token_pops_to_prior_value`。断言要求 `observed` 等于 `[0, 1, 2, 1, 0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L185)

<a id="rule-bef14d0d552ee"></a> `test_compile_only_mode_nested`。断言要求 `quack.cache.is_compile_only()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L157)

<a id="rule-302d0be7962ba"></a> `test_compile_only_mode_nested`。断言要求 `quack.cache.is_compile_only()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L159)

<a id="rule-bf2975fb112df"></a> `test_compile_only_mode_nested`。断言要求 `quack.cache.is_compile_only()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L162)

<a id="rule-3e2696f211167"></a> `test_compile_only_mode_nested`。断言要求 以下条件不成立（`quack.cache.is_compile_only()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L155)

<a id="rule-4506b6aaf3164"></a> `test_compile_only_mode_nested`。断言要求 以下条件不成立（`quack.cache.is_compile_only()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L163)

<a id="rule-13fdf5032dc39"></a> `test_compile_only_mode_restores_on_exception`。断言要求 `quack.cache.is_compile_only()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L141)

<a id="rule-a2f35c4367f6f"></a> `test_compile_only_mode_restores_on_exception`。断言要求 以下条件不成立（`quack.cache.is_compile_only()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L138)

<a id="rule-28abde7a716cb"></a> `test_compile_only_mode_restores_on_exception`。断言要求 以下条件不成立（`quack.cache.is_compile_only()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L143)

<a id="rule-2efab854a1e4c"></a> `test_compile_only_mode_round_trip`。断言要求 `quack.cache.COMPILE_ONLY` 对象是 `False`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L126)

<a id="rule-cd0505b50c42e"></a> `test_compile_only_mode_round_trip`。断言要求 `quack.cache.COMPILE_ONLY` 对象是 `False`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L131)

<a id="rule-ffcbfdb143938"></a> `test_compile_only_mode_round_trip`。断言要求 `quack.cache.COMPILE_ONLY` 对象是 `True`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L129)

<a id="rule-c32cb5f012f29"></a> `test_compile_only_mode_round_trip`。断言要求 `quack.cache.is_compile_only()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L128)

<a id="rule-9d4158f24250a"></a> `test_compile_only_mode_round_trip`。断言要求 以下条件不成立（`quack.cache.is_compile_only()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L125)

<a id="rule-090d12947617f"></a> `test_compile_only_mode_round_trip`。断言要求 以下条件不成立（`quack.cache.is_compile_only()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L130)

<a id="rule-3cf312b96f034"></a> `test_compile_worker_watchdog_terminates_orphan`。断言要求 `parent.returncode` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L331)

<a id="rule-d933c920cc3b4"></a> `test_compile_worker_watchdog_terminates_orphan`。断言要求 `pid_path.exists()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L334)

<a id="rule-e1c40e2808923"></a> `test_compile_worker_watchdog_terminates_orphan._worker_has_stopped`。返回 `True` 的分支条件为 `sys.platform.startswith('linux')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L342)

<a id="rule-e035087f64d53"></a> `test_compile_worker_watchdog_terminates_orphan._worker_has_stopped`。返回 `True` 的分支条件为 （`sys.platform.startswith('linux')`） 且 （`stat`） 且 （（`state_fields`） 且 （`state_fields[0]` 等于 `'Z'`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L350)

<a id="rule-30c747b1414b6"></a> `test_complex64_class_attributes`。断言要求 `Complex64.is_float` 对象是 `True`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L493)

<a id="rule-05d77ab377325"></a> `test_complex64_class_attributes`。断言要求 `Complex64.is_same_kind(Float32)` 对象是 `True`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L496)

<a id="rule-d23a9af391b21"></a> `test_complex64_class_attributes`。断言要求 `Complex64.is_same_kind(Float64)` 对象是 `True`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L497)

<a id="rule-e946828d56594"></a> `test_complex64_class_attributes`。断言要求 `Complex64.width` 等于 `64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L492)

<a id="rule-123e3c7e91f19"></a> `test_complex64_class_attributes`。断言要求 `isinstance(Complex64(complex(0, 0)), Float32)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L494)

<a id="rule-a63470a95e66a"></a> `test_complex64_mlir_type_is_f64`。断言要求 `Complex64.mlir_type` 等于 `T.f64()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L504)

<a id="rule-8262184b20710"></a> `test_complex_scale_tvm_ffi`。测试把 `'batch'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L87)

<a id="rule-8d6e9a93ebf76"></a> `test_complex_scale_tvm_ffi`。测试把 `'n'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L86)

<a id="rule-0252fd5e7a4db"></a> `test_complex_static_unpack_pack_roundtrip`。断言要求 （`re` 等于 `c.real`） 且 （`im` 等于 `c.imag`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L201)

<a id="rule-e95a5bc2cfcd9"></a> `test_complex_storage_passthrough_for_float64`。断言要求 `complex_storage(t)` 对象是 `t`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L535)

<a id="rule-93272351dd4e8"></a> `test_complex_storage_view_for_complex64`。断言要求 `v.dtype` 等于 `torch.float64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L542)

<a id="rule-7d0216d06a0a4"></a> `test_complex_storage_view_for_complex64`。断言要求 `v.numel()` 等于 `c.numel()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L545)

<a id="rule-94ad7f8f606e3"></a> `test_complex_storage_view_for_complex64`。分支 `not quack.cache.COMPILE_ONLY`。断言要求 `v.data_ptr()` 等于 `c.data_ptr()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L544)

<a id="rule-1488236247ccc"></a> `test_concat_mla_k_correctness`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16, pytest.param(torch.float8_e4m3fn, id='fp8_e4m3'), pytest.param(torch.float8_e5m2, id='fp8_e5m2')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_concat_mla.py#L61)

<a id="rule-9e7a1ba8f5098"></a> `test_concat_mla_k_correctness`。测试把 `'num_tokens'` 轮换为 `[1, 32, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_concat_mla.py#L60)

<a id="rule-c8588cd06f4bd"></a> `test_concat_mla_k_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(num_tokens=2048, num_heads=128, nope_dim=128, rope_dim=64), dict(num_tokens=257, num_heads=64, nope_dim=128, rope_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_concat_mla_k_reference_correctness.py#L12)

<a id="rule-868570f53215c"></a> `test_concat_mla_k_strided_inputs`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, pytest.param(torch.float8_e4m3fn, id='fp8_e4m3')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_concat_mla.py#L115)

<a id="rule-b7d8ad1b83399"></a> `test_concat_mla_k_zero_tokens`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_concat_mla.py#L97)

<a id="rule-d0a5de8d37c66"></a> `test_conj_basic`。断言要求 `out[0]` 等于 `complex(3.0, 4.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L442)

<a id="rule-3fb602afcf997"></a> `test_conj_basic`。断言要求 `out[1]` 等于 `complex(3.0, -4.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L443)

<a id="rule-a2e3faf511a18"></a> `test_conj_self_product_is_real`。断言要求 `abs(out[0].real - expected_norm_sq)` 小于 `1e-05`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L455)

<a id="rule-6511201296e93"></a> `test_conj_self_product_is_real`。断言要求 `out[0].imag` 等于 `0.0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L456)

<a id="rule-04e00b6c4599f"></a> `test_constexpr_in_namedtuple`。测试把 `'op'` 轮换为 `[MyEnum.ADD, MyEnum.MUL]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L115)

<a id="rule-e7c71dc9eb6ce"></a> `test_constructor_from_f32_ir_value_kernel`。断言要求 `out[0]` 等于 `complex(2.5, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L291)

<a id="rule-bd2faa7d4fd67"></a> `test_constructor_from_float32_kernel`。断言要求 `out[0]` 等于 `complex(7.0, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L302)

<a id="rule-0fbd4c926d810"></a> `test_constructor_from_float32_kernel`。断言要求 `out[1]` 等于 `complex(-3.5, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L303)

<a id="rule-516c0bf492eb2"></a> `test_constructor_from_other_numeric_kernel`。断言要求 `out[0]` 等于 `complex(5.0, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L314)

<a id="rule-7ce13aa613582"></a> `test_constructor_from_other_numeric_kernel`。断言要求 `out[1]` 等于 `complex(1.5, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L315)

<a id="rule-8b1c1d5b1b8ce"></a> `test_constructor_from_python_int_float_kernel`。断言要求 `out[0]` 等于 `complex(3.0, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L327)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
