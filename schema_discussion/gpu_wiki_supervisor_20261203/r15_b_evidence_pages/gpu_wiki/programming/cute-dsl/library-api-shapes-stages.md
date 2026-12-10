# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-a43026f92a9c10"></a> 入口 `_patched_load_cuda_library(self)` 转调 cuda_runtime.cudaLibraryLoadData, self._get_cuda_init_and_load, _original_load_cuda_library, _compile_ptx, cuda_load_to_device, cuda_runtime.cudaLibrary_t。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cute_dsl_ptxas.py，81](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_ptxas.py#L81)

<a id="source-a4e8e3232f13a3"></a> 入口 `make_prefill_mainloop_spec(config,warp_schedule,has_logits_transform)` 转调 TmemLayout.from_config。静态转调只能确定调用链，不证明一次指定输入实际运行。 [mainloop_spec.py，107](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mainloop_spec.py#L107)

<a id="source-2f03fc3119d275"></a> `generate_num_tokens_per_expert(self,num_tokens,approx_max_load)`：该函数显式返回 per_expert。 [_inputs_helper.py，80](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/_inputs_helper.py#L80)

<a id="source-31b4545be3ac50"></a> 入口 `_patched_load_cuda_library(self)` 转调 cuda_runtime.cudaLibraryLoadData, self._get_cuda_init_and_load, _original_load_cuda_library, _compile_ptx, cuda_load_to_device, cuda_runtime.cudaLibrary_t。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cute_dsl_ptxas.py，167](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_dsl_ptxas.py#L167)

<a id="source-ad287479d210d3"></a> 入口 `_get_sm100_configs(epilogue)` 转调 GemmConfigCls。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gemm_config.py，109](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L109)

<a id="source-b010879ca04924"></a> 入口 `_get_sm120_configs(epilogue,tune_coop)` 转调 GemmConfig。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gemm_config.py，147](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L147)

<a id="source-1ce59bdcd37b79"></a> 入口 `_get_sm90_configs(epilogue,tune_coop)` 转调 GemmConfig。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gemm_config.py，28](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L28)

[返回接口的参数、形状和实际转调专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
