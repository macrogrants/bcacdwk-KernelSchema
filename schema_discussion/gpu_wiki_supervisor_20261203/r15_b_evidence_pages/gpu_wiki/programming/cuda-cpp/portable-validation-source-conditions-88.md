# PORTABLE · 输入与测试条件（88）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-82c38efcd88e6"></a> `test_plugin_should_swallow_classification`。断言要求 `_should_swallow(TypeError)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L355)

<a id="rule-02652e4c05beb"></a> `test_plugin_should_swallow_classification`。断言要求 以下条件不成立（`_should_swallow(CompileOnlyStrictError)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L352)

<a id="rule-6c92f7e9c6ed8"></a> `test_plugin_should_swallow_classification`。断言要求 以下条件不成立（`_should_swallow(pytest.skip.Exception)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L350)

<a id="rule-553d6ef7a0dc1"></a> `test_pod_with_paged_kv_cache`。测试把 `'batch_size_d'` 轮换为 `[1, 17, 127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L78)

<a id="rule-761dc47845748"></a> `test_pod_with_paged_kv_cache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L77)

<a id="rule-89cc914ec4cde"></a> `test_pod_with_paged_kv_cache`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L88)

<a id="rule-dc31c37d581c0"></a> `test_pod_with_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L84)

<a id="rule-aecc386d0ba98"></a> `test_pod_with_paged_kv_cache`。测试把 `'kv_dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L87)

<a id="rule-e671d86d4083d"></a> `test_pod_with_paged_kv_cache`。测试把 `'kv_layout_d'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L81)

<a id="rule-82d74279ce14f"></a> `test_pod_with_paged_kv_cache`。测试把 `'kv_len_d'` 轮换为 `[127, 12288]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L79)

<a id="rule-ded47a610b1cd"></a> `test_pod_with_paged_kv_cache`。测试把 `'kv_len_p'` 轮换为 `[127, 12288]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L75)

<a id="rule-2525b2201445e"></a> `test_pod_with_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L82)

<a id="rule-1a49bb9067165"></a> `test_pod_with_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L83)

<a id="rule-6119c0e9ac6bd"></a> `test_pod_with_paged_kv_cache`。测试把 `'page_size_d'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L80)

<a id="rule-cb460df33fac9"></a> `test_pod_with_paged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L85)

<a id="rule-8b4574b11dc63"></a> `test_pod_with_paged_kv_cache`。测试把 `'q_dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L86)

<a id="rule-4b9c7c731a5b8"></a> `test_pod_with_paged_kv_cache`。测试把 `'qo_len_p'` 轮换为 `[127, 12288]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L76)

<a id="rule-00b3a06fcb901"></a> `test_precompile_handle_noop_is_safe`。断言要求 `time.time() - t0` 小于 `0.1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L42)

<a id="rule-bbdfcde440352"></a> `test_precompile_handle_noop_is_safe`。断言要求 以下条件不成立（`h.is_failed(0)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L43)

<a id="rule-671175c9a3fc5"></a> `test_precompile_handle_reader_thread_signals_events_in_order`。断言要求 `handle.events[0].is_set()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L90)

<a id="rule-183ce6fc75eb2"></a> `test_precompile_handle_reader_thread_signals_events_in_order`。断言要求 `handle.events[1].is_set()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L91)

<a id="rule-b5f941decb6f3"></a> `test_precompile_handle_reader_thread_signals_events_in_order`。断言要求 以下条件不成立（`handle.is_failed(0)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L92)

<a id="rule-b01ddee74b094"></a> `test_precompile_handle_reader_thread_signals_events_in_order`。断言要求 以下条件不成立（`handle.is_failed(1)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L93)

<a id="rule-c89e319d11e8b"></a> `test_precompile_handle_reader_thread_signals_events_in_order`。断言要求 以下条件不成立（`t.is_alive()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L88)

<a id="rule-c75cec0a89d39"></a> `test_precompile_handle_truncated_body_does_not_deadlock`。断言要求 `handle.events[0].is_set()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L150)

<a id="rule-4217ad6ade655"></a> `test_precompile_handle_truncated_body_does_not_deadlock`。断言要求 `handle.events[1].is_set()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L151)

<a id="rule-30d68ef2fab01"></a> `test_precompile_handle_truncated_body_does_not_deadlock`。断言要求 `handle.is_failed(0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L152)

<a id="rule-abe822d8562a3"></a> `test_precompile_handle_truncated_body_does_not_deadlock`。断言要求 `handle.is_failed(1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L153)

<a id="rule-37a0d4bf3a8f9"></a> `test_precompile_handle_truncated_body_does_not_deadlock`。断言要求 以下条件不成立（`t.is_alive()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L144)

<a id="rule-eb84c62c5e531"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 `'crashed'` 属于 `handle.failures[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L210)

<a id="rule-145a305cfec11"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 `'crashed'` 属于 `handle.failures[2]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L211)

<a id="rule-d991156f23b29"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 `handle.events[0].is_set()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L202)

<a id="rule-6a0947788f1c5"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 `handle.events[1].is_set()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L206)

<a id="rule-e09b70818e4c3"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 `handle.events[2].is_set()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L207)

<a id="rule-a8efc6b30bf2d"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 `handle.is_failed(1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L208)

<a id="rule-422b1fe263f6a"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 `handle.is_failed(2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L209)

<a id="rule-0f9d2f29f04a2"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 以下条件不成立（`handle.is_failed(0)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L203)

<a id="rule-58c975050075e"></a> `test_precompile_handle_worker_crash_marks_remaining_failed`。断言要求 以下条件不成立（`t.is_alive()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L199)

<a id="rule-fc41909387e95"></a> `test_prefill_kernel_basic`。测试把 `'alpha'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L175)

<a id="rule-241e9c6e02e7e"></a> `test_prefill_kernel_basic`。测试把 `'beta'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L174)

<a id="rule-336829a6eacf9"></a> `test_prefill_kernel_basic`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L193)

<a id="rule-349ec0e7ba450"></a> `test_prefill_kernel_basic`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L194)

<a id="rule-80211ad8b50b6"></a> `test_prefill_kernel_basic`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L178)

<a id="rule-a412f8275ab13"></a> `test_prefill_kernel_basic`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(1, 1, 1), (4, 1, 1), (3, 3, 3), (6, 2, 2), (1, 1, 2), (2, 2, 4), (16, 16, 32), (16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L179)

<a id="rule-f3cd29f4fb714"></a> `test_prefill_kernel_basic`。测试把 `'scale'` 轮换为 `[1.0, 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L176)

<a id="rule-8841cb3c493a1"></a> `test_prefill_kernel_basic`。测试把 `'seq_lens'` 轮换为 `[[64], [128], [256], [256, 256], [64, 128, 512]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L192)

<a id="rule-29f5ced19a0c8"></a> `test_prefill_kernel_basic`。测试把 `'use_cp'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L177)

<a id="rule-8de525ee3c770"></a> `test_prefill_kernel_nonfull`。测试把 `'alpha'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L229)

<a id="rule-a6a8beca0c04a"></a> `test_prefill_kernel_nonfull`。测试把 `'beta'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L228)

<a id="rule-c5fe45061788d"></a> `test_prefill_kernel_nonfull`。测试把 `'block_size'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L250)

<a id="rule-9a3ac4e076a37"></a> `test_prefill_kernel_nonfull`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L251)

<a id="rule-9cd4bfa88eeed"></a> `test_prefill_kernel_nonfull`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L232)

<a id="rule-37566a6d7f511"></a> `test_prefill_kernel_nonfull`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(1, 1, 1), (4, 1, 1), (3, 3, 3), (6, 2, 2), (1, 1, 2), (2, 2, 4), (16, 16, 32), (16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L233)

<a id="rule-e5a3eee541147"></a> `test_prefill_kernel_nonfull`。测试把 `'scale'` 轮换为 `[1.0, 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L230)

<a id="rule-d1d450e1f62c5"></a> `test_prefill_kernel_nonfull`。测试把 `'seq_lens'` 轮换为 `[[31], [61], [91], [121], [251], [511, 501], [31, 63, 93, 123, 150, 500]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L246)

<a id="rule-b335d0ce8ee91"></a> `test_prefill_kernel_nonfull`。测试把 `'use_cp'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L231)

<a id="rule-41258aa137c2e"></a> `test_prefill_kernel_state_dtype`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L1034)

<a id="rule-f11ee7b6a7e68"></a> `test_prefill_kernel_state_dtype`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L1024)

<a id="rule-da8d16bac8a25"></a> `test_prefill_kernel_state_dtype`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(1, 1, 1), (6, 2, 2), (16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L1025)

<a id="rule-4752a8448416b"></a> `test_prefill_kernel_state_dtype`。测试把 `'scale'` 轮换为 `['auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L1023)

<a id="rule-e10d97039a3ed"></a> `test_prefill_kernel_state_dtype`。测试把 `'seq_lens'` 轮换为 `[[64], [256], [256, 256], [64, 128, 512]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L1033)

<a id="rule-b4716459343ba"></a> `test_prefill_kernel_state_dtype`。测试把 `'state_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L1035)

<a id="rule-f73fd44079626"></a> `test_prefill_kernel_zero_length_sequence`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L290)

<a id="rule-0afc8e11b6291"></a> `test_prefill_kernel_zero_length_sequence`。测试把 `'num_q_heads,num_k_heads,num_v_heads'` 轮换为 `[(1, 1, 1), (16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L286)

<a id="rule-f0854638779a6"></a> `test_prefill_kernel_zero_length_sequence`。测试把 `'seq_len'` 轮换为 `[256, 255]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L289)

<a id="rule-283e3e09817e7"></a> `test_prefill_kernel_zero_length_sequence`。测试把 `'use_cp'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L285)

<a id="rule-b8c2d57b5980d"></a> `test_pretranspose_api_uses_gdn_decode_bf16_state`。测试把 `'batch_size'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1836)

<a id="rule-f302298647420"></a> `test_pretranspose_api_uses_gdn_decode_bf16_state`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1837)

<a id="rule-e1afdf5d5109f"></a> `test_pretranspose_api_uses_gdn_decode_bf16_state`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1838)

<a id="rule-3a3df38d07a32"></a> `test_pretranspose_api_uses_gdn_decode_bf16_state`。测试把 `'seq_len'` 轮换为 `[1, 2, 3, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1835)

<a id="rule-b02361a0227c2"></a> `test_public_api_symbols_resolve`。断言要求 `hasattr(quack.cache, name)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L63)

<a id="rule-cb5e76f6fc65a"></a> `test_pure_inter_chunk`。测试把 `'seq_lens'` 轮换为 `[[64, 128], [100, 200, 64], [256, 512]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L487)

<a id="rule-8f0bc15551149"></a> `test_pure_intra_chunk`。测试把 `'seq_lens'` 轮换为 `[[64, 128], [100, 200, 64], [256, 512]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L506)

<a id="rule-ecb48a579e50d"></a> `test_qk_rmsnorm_contiguous_overflow`。断言要求 `B * N * head_dim` 大于 `2 ** 31`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L691)

<a id="rule-b177bb9423b0d"></a> `test_qk_rmsnorm_contiguous_overflow`。断言要求 `x.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L695)

<a id="rule-d647f025aad0e"></a> `test_qknorm`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L159)

<a id="rule-e1d4c924cce97"></a> `test_qknorm`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L165)

<a id="rule-5f7ab2ae312d6"></a> `test_qknorm`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L162)

<a id="rule-fc25e95e63ab6"></a> `test_qknorm`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L164)

<a id="rule-78fb6d34a8573"></a> `test_qknorm`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L161)

<a id="rule-3d98cad26a764"></a> `test_qknorm`。测试把 `'num_heads'` 轮换为 `[4, 7, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L160)

<a id="rule-67966bb381cb1"></a> `test_qknorm`。测试把 `'specify_out'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L163)

<a id="rule-bf36f4e5732f6"></a> `test_qkpertoken_perhead_vperhead_e2e`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L433)

<a id="rule-dfb0783e216c1"></a> `test_qkpertoken_perhead_vperhead_e2e`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L435)

<a id="rule-1bc8f97bad13e"></a> `test_qkpertoken_perhead_vperhead_e2e`。测试把 `'seq_len'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L434)

<a id="rule-5ec18a7344bce"></a> `test_qkpertoken_perhead_vperhead_fp8_view`。测试把 `'kv_block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L380)

<a id="rule-db586dfa3932e"></a> `test_qkpertoken_perhead_vperhead_fp8_view`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L377)

<a id="rule-80ce97907e2ac"></a> `test_qkpertoken_perhead_vperhead_fp8_view`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L379)

<a id="rule-2c2487d14bea9"></a> `test_qkpertoken_perhead_vperhead_fp8_view`。测试把 `'seq_len'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L378)

<a id="rule-6bd080ddf8046"></a> `test_qkpertoken_perhead_vperhead_prep_paged_kv`。测试把 `'kv_block_size'` 轮换为 `[32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L310)

<a id="rule-be1066ac074c0"></a> `test_qkpertoken_perhead_vperhead_prep_paged_kv`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L307)

<a id="rule-d29a3f7455c69"></a> `test_qkpertoken_perhead_vperhead_prep_paged_kv`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L309)

<a id="rule-eda2553209114"></a> `test_qkpertoken_perhead_vperhead_prep_paged_kv`。测试把 `'seq_len'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L308)

<a id="rule-718050fa2d29b"></a> `test_radix_sort_keys`。测试把 `'dtype, num_items'` 轮换为 `DTYPE_SIZE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_radix_sort.py#L146)

<a id="rule-26616ef05004f"></a> `test_radix_sort_keys_double_buffer`。测试把 `'dtype, num_items'` 轮换为 `DTYPE_SIZE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_radix_sort.py#L218)

<a id="rule-d27b4f5a4d479"></a> `test_radix_sort_pairs`。测试把 `'dtype, num_items'` 轮换为 `DTYPE_SIZE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_radix_sort.py#L179)

<a id="rule-52f2274a3c9cc"></a> `test_radix_sort_pairs_bit_window`。测试把 `'dtype, num_items'` 轮换为 `DTYPE_SIZE_BIT_WINDOW`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_radix_sort.py#L304)

<a id="rule-524b6b1f822c3"></a> `test_radix_sort_pairs_double_buffer`。测试把 `'dtype, num_items'` 轮换为 `DTYPE_SIZE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_radix_sort.py#L253)

<a id="rule-2b9b0e1d9b1e2"></a> `test_radix_sort_pairs_double_buffer_bit_window`。测试把 `'dtype, num_items'` 轮换为 `DTYPE_SIZE_BIT_WINDOW`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_radix_sort.py#L361)

<a id="rule-722dae5de00df"></a> `test_ragged_transform_algorithms`。测试把 `'algo'` 轮换为 `['auto', 'multi_cta', 'filtered']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1387)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
