# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-7dd559ebd47763"></a> 入口 `sequential_ct_perftest(config_file,verify_buffers,print_recv_buffers,json_output_path)` 转调 cli.command。静态转调只能确定调用链，不证明一次指定输入实际运行。 [main.py，336](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/main.py#L336)

<a id="source-205183b89718a5"></a> 入口 `ct_perftest(config_file,verify_buffers,print_recv_buffers)` 转调 cli.command。静态转调只能确定调用链，不证明一次指定输入实际运行。 [main.py，391](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/main.py#L391)

<a id="source-f5f3a8b47ecf09"></a> 入口 `check_determinism(num_seqs,T,H,iters)` 转调 run_cula_recompute_wu。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_recompute_wu.py，258](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_recompute_wu.py#L258)

<a id="source-6f84de7540db17"></a> 入口 `compile(self,custom_fusion_rules,custom_validity_checks)` 转调 compile_pipeline。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pipeline.py，168](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/logits_processor/pipeline.py#L168)

<a id="source-bca6d6f7749c03"></a> 入口 `__init__(self,processors,compile,input_type,custom_fusion_rules,custom_validity_checks)` 转调 self.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pipeline.py，91](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/logits_processor/pipeline.py#L91)

[返回接口的参数、形状和实际转调专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
