# PORTABLE · 数值参考和测试输入（5）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-9ea50cc16ccba5"></a> `test_batch_pod_run_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_batch_pod_run_reference_correctness.py#L88)

<a id="body-65d1ef59e799ea"></a> `test_multi_level_cascade_run_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_multi_level_cascade_run_reference_correctness.py#L70)

<a id="body-047dcf881e2c9d"></a> `test_pod_with_paged_kv_cache_run_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_pod_with_paged_kv_cache_run_reference_correctness.py#L88)

<a id="body-4d0a6143956a8f"></a> `test_rope_quantize_fp8_append_paged_kv_cache_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_rope_quantize_fp8_append_paged_kv_cache_reference_correctness.py#L100)

<a id="body-71b2ba8f1cbbf5"></a> `test_rope_quantize_fp8_reference_correctness`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_rope_quantize_fp8_reference_correctness.py#L76)

<a id="body-2a6563680803b2"></a> `test_tgv_gemm_bf16_sm100_correctness`。构造测试 tensor，数据分布或初值取 `randn`。 规模或参照对象 `n, k`。 显式属性 `device`=`'cuda'`, `dtype`=`torch.bfloat16`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_tgv_gemm.py#L166)

<a id="body-c104a7a1f4ad7a"></a> `test_tgv_gemm_bf16_sm100_perf`。构造测试 tensor，数据分布或初值取 `randn`。 规模或参照对象 `n, k`。 显式属性 `device`=`'cuda'`, `dtype`=`torch.bfloat16`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_tgv_gemm.py#L72)

<a id="body-0d2b8294e4d6b5"></a> `test_tgv_gemm_bf16_sm100_perf`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_tgv_gemm.py#L82)

<a id="body-8c64fea77993b0"></a> `test_tgv_gemm_bf16_sm100_perf`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_tgv_gemm.py#L102)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
