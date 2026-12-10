# torch.cuda.Event · 调用时的参数与作用域

构造事件以作跨流依赖或配对计时；计时需要启用 timing。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5c5acf5a8ff14f"></a> 调用未传显式数据参数。 [fused_moe.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/fused_moe.py#L94)

<a id="args-cf63de95629645"></a> `AutoTuner._profile_single_kernel.pure_profile`：事件选项为 `enable_timing=True`。 [autotuner.py 第 1449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/autotuner.py#L1449)

<a id="args-b51d8dd71ffbc2"></a> `FlashAttentionBenchmark.benchmark`：事件选项为 `enable_timing=True`。 [benchmark_mask_mod.py 第 539 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L539)

<a id="args-5fa3a9732c05a3"></a> `_bench_cuda_graph_l2_rotate`：事件选项为 `enable_timing=True`。 [bench_utils.py 第 122 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/bench/bench_utils.py#L122)

<a id="args-fb37868348940b"></a> `_time_kernel_cuda_graph`：事件选项为 `enable_timing=True`，`external=True`。 [bench_checkpointing_ssu.py 第 755 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L755)

<a id="args-67d31eaacba942"></a> `_time_kernel_eager`：事件选项为 `enable_timing=True`。 [bench_checkpointing_ssu.py 第 814 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L814)

<a id="args-824cbbe3b6701c"></a> `bench`：事件选项为 `enable_timing=True`。 [bench.py 第 25 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/testing/bench.py#L25)

<a id="args-a98598a14d7362"></a> `bench_bwd`：事件选项为 `enable_timing=True`。 [bench_sm90.py 第 181 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/bench_sm90.py#L181)

<a id="args-ccfb088e267240"></a> `bench_cuda_events`：事件选项为 `enable_timing=True`。 [benchmark_gemm_bf16xfp32.py 第 48 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/route_gemm/benchmark_gemm_bf16xfp32.py#L48)

<a id="args-f85aca69c75fdd"></a> `bench_event`：事件选项为 `enable_timing=True`。 [benchmark_sampler.py 第 221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/sampler/benchmark_sampler.py#L221)

<a id="args-ab3c09c5d14a06"></a> `bench_fwd`：事件选项为 `enable_timing=True`。 [bench_sm90.py 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/bench_sm90.py#L142)

<a id="args-b07da030b329a4"></a> `bench_gpu_time_with_cuda_event`：事件选项为 `enable_timing=True`。 [utils.py 第 876 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L876)

<a id="args-d9f0d87c5ad15e"></a> `bench_gpu_time_with_cudagraph`：事件选项为 `enable_timing=True`。 [utils.py 第 1435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L1435)

<a id="args-1447c063b514ac"></a> `bench_gpu_time_with_cupti`：事件选项为 `enable_timing=True`。 [utils.py 第 1202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L1202)

<a id="args-17492d15523865"></a> `bench_us`：事件选项为 `enable_timing=True`。 [bench_attention_decode_fp8.py 第 237 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L237)

<a id="args-3766b461a349f0"></a> `bench_us_graph`：事件选项为 `enable_timing=True`。 [benchmark_fuse_allreduce_rmsnorm.py 第 152 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L152)

<a id="args-296788a73ebb09"></a> `bench_us_mean`：事件选项为 `enable_timing=True`。 [bench_attention_decode_fp8.py 第 253 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L253)

<a id="args-79b8ac063fa87c"></a> `benchmark`：事件选项为 `enable_timing=True`。 [benchmark_gemm_epilogues.py 第 64 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L64)

<a id="args-a4a7c5294cdc2c"></a> `benchmark_cuda_fn`：事件选项为 `enable_timing=True`。 [utils.py 第 71 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L71)

<a id="args-a935a938a40390"></a> `cuda_event_timer`：事件选项为 `enable_timing=True`。 [moe_comm.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L142)

<a id="args-458656e8e49be8"></a> `decode`：事件选项为 `enable_timing=enable_timing`。 [generation.py 第 187 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L187)

<a id="args-1fe0dbc6395598"></a> `main`：事件选项为 `enable_timing=True`。 [pre_scan.py 第 1272 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L1272)

<a id="args-d269cf40a6d815"></a> `run`：事件选项为 `enable_timing=True`。 [dense_gemm_2sm.py 第 555 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L555)

<a id="args-064f025b1462b0"></a> `run_benchmark`：事件选项为 `enable_timing=True`。 [test_fwd_o.py 第 784 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L784)

<a id="args-b37afe57120e45"></a> `time_kernel`：事件选项为 `enable_timing=True`。 [bench_intracard_cp.py 第 125 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_intracard_cp.py#L125)

[返回torch.cuda.Event 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
