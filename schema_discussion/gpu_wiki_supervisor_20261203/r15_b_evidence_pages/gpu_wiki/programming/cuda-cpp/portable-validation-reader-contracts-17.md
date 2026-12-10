# PORTABLE · 调用与编译的必要条件（17）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-f0faa41b2a0d40"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 1711 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L1711)

<a id="read-6416cfb4cdbea6"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 1859 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L1859)

<a id="read-c29e252b326a9c"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 2007 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L2007)

<a id="read-7443cf1693645d"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [gdn.py 第 733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L733)

<a id="read-7b92024f80ede5"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [gdn.py 第 1018 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L1018)

<a id="read-2239a30c67894d"></a> `not assignment[<literal>] or not assignment[<literal>]`。当 （以下条件不成立（`assignment['devices']`）） 或 （以下条件不成立（`assignment['environment']`）） 成立时，拒绝或抛错。 [sandbox.py 第 1167 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/sandbox.py#L1167)

<a id="read-ec74c76e140676"></a> `not capabilities.prepared_inputs`。当 以下条件不成立（`capabilities.prepared_inputs`） 成立时，拒绝或抛错。 [supervisor_runtime.py 第 882 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L882)

<a id="read-2cc1c81634bf85"></a> `not command.source_archives`。当 以下条件不成立（`command.source_archives`） 成立时，转到局部返回分支。 [source_archives.py 第 97 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/source_archives.py#L97)

<a id="read-2ea2433bf27024"></a> `not complete_evaluation(raw, shapes)`。当 以下条件不成立（`complete_evaluation(raw, shapes)`） 成立时，拒绝或抛错。 [native_abba.py 第 246 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L246)

<a id="read-2eee9c1a54cd7a"></a> `not device.startswith(<literal>) or <literal> in PurePosixPath(device).parts`。当 （以下条件不成立（`device.startswith('/dev/')`）） 或 （`'..'` 属于 `PurePosixPath(device).parts`） 成立时，拒绝或抛错。 [sandbox.py 第 1175 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/sandbox.py#L1175)

<a id="read-c4468abf98ed4d"></a> `not dtype.isalignedstruct`。当 以下条件不成立（`dtype.isalignedstruct`） 成立时，拒绝或抛错。 [types.py 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/types.py#L75)

<a id="read-73f67241521502"></a> `not dtypes`。当 以下条件不成立（`dtypes`） 成立时，拒绝或抛错。 [autotune.py 第 112 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/autotune.py#L112)

<a id="read-e35cda1f80fe1a"></a> `not files or archive.entry_point not in files`。当 （以下条件不成立（`files`）） 或 （`archive.entry_point` 不属于 `files`） 成立时，拒绝或抛错。 [source_archives.py 第 77 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/source_archives.py#L77)

<a id="read-8774c0491d9dd9"></a> `not grouped`。当 以下条件不成立（`grouped`） 成立时，转到局部返回分支。 [library.py 第 684 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L684)

<a id="read-a554c93f90f0d5"></a> `not grouped`。当 以下条件不成立（`grouped`） 成立时，转到局部返回分支。 [library.py 第 912 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L912)

<a id="read-1cbe04d4abf545"></a> `not grouped`。当 以下条件不成立（`grouped`） 成立时，转到局部返回分支。 [library.py 第 987 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L987)

<a id="read-535a2877ede98c"></a> `not grouped`。当 以下条件不成立（`grouped`） 成立时，转到局部返回分支。 [library.py 第 987 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L987)

<a id="read-2e41ab1114507a"></a> `not grouped`。当 以下条件不成立（`grouped`） 成立时，转到局部返回分支。 [library.py 第 1004 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1004)

<a id="read-7adf38da5982ee"></a> `not grouped`。当 以下条件不成立（`grouped`） 成立时，转到局部返回分支。 [cutlass_library.py 第 798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L798)

<a id="read-3a11b2ee4ede5b"></a> `not has_sm90 and (not has_sm100) and (not has_sm120) and (not has_sm121)`。当 （以下条件不成立（`has_sm90`）） 且 （以下条件不成立（`has_sm100`）） 且 （以下条件不成立（`has_sm120`）） 且 （以下条件不成立（`has_sm121`）） 成立时，转到局部返回分支。 [aot.py 第 412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L412)

<a id="read-b9b6f62501f10a"></a> `not hasattr(TensorLayout, kv_layout)`。当 以下条件不成立（`hasattr(TensorLayout, kv_layout)`） 成立时，拒绝或抛错。 [utils.py 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L154)

<a id="read-64a6e111bfacb7"></a> `not hasattr(common_check, <literal>)`。当 以下条件不成立（`hasattr(common_check, 'is_compute_capability_supported')`） 成立时，拒绝或抛错。 [utils.py 第 1114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1114)

<a id="read-a61a616080355a"></a> `not hasattr(cudnn, <literal>)`。当 以下条件不成立（`hasattr(cudnn, 'moe_grouped_matmul_mode')`） 成立时，拒绝或抛错。 [core.py 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L95)

<a id="read-f551275c617295"></a> `not hasattr(numba, dtype)`。当 以下条件不成立（`hasattr(numba, dtype)`） 成立时，拒绝或抛错。 [_common.py 第 269 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/_common.py#L269)

<a id="read-bb0e902e8d60f1"></a> `not is_arch_enabled`。当 以下条件不成立（`is_arch_enabled`） 成立时，转到局部返回分支。 [generate_kernels.py 第 567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L567)

<a id="read-9c8be7d67370c7"></a> `not is_arch_enabled`。当 以下条件不成立（`is_arch_enabled`） 成立时，转到局部返回分支。 [generate_kernels.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L651)

<a id="read-6b3fe02bf70242"></a> `not is_arch_enabled`。当 以下条件不成立（`is_arch_enabled`） 成立时，转到局部返回分支。 [generate_kernels.py 第 756 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L756)

<a id="read-798359a0efc20d"></a> `not is_arch_enabled`。当 以下条件不成立（`is_arch_enabled`） 成立时，转到局部返回分支。 [generate_kernels.py 第 855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L855)

<a id="read-b4c4222651deff"></a> `not is_compute_capability_supported(capability)`。当 以下条件不成立（`is_compute_capability_supported(capability)`） 成立时，拒绝或抛错。 [utils.py 第 1240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1240)

<a id="read-7b574920189cec"></a> `not is_cuda_tile_available()`。当 以下条件不成立（`is_cuda_tile_available()`） 成立时，拒绝或抛错。 [fp8_quantization.py 第 436 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L436)

<a id="read-8152bfad7c2d10"></a> `not is_sm12x_supported(query.device)`。当 以下条件不成立（`is_sm12x_supported(query.device)`） 成立时，拒绝或抛错。 [prefill.py 第 4484 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4484)

<a id="read-8e48d6f9122288"></a> `not is_sm12x_supported(query.device)`。当 以下条件不成立（`is_sm12x_supported(query.device)`） 成立时，拒绝或抛错。 [_core.py 第 361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L361)

<a id="read-056594aa28aa2d"></a> `not is_sm12x_supported(query.device)`。当 以下条件不成立（`is_sm12x_supported(query.device)`） 成立时，拒绝或抛错。 [_core.py 第 2766 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2766)

<a id="read-4247407eca2d5e"></a> `not is_sm12x_supported(query.device)`。当 以下条件不成立（`is_sm12x_supported(query.device)`） 成立时，拒绝或抛错。 [_core.py 第 3247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3247)

<a id="read-860979d7e47f29"></a> `not isinstance(buffer, torch.Tensor) or buffer.dtype != torch.uint8 or buffer.ndim != 1`。当 （以下条件不成立（`isinstance(buffer, torch.Tensor)`）） 或 （`buffer.dtype` 不等于 `torch.uint8`） 或 （`buffer.ndim` 不等于 `1`） 成立时，拒绝或抛错。 [adapter.py 第 106 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/adapter.py#L106)

<a id="read-93524e7aca737b"></a> `not isinstance(executor.capabilities, BackendCapabilities)`。当 以下条件不成立（`isinstance(executor.capabilities, BackendCapabilities)`） 成立时，拒绝或抛错。 [execution.py 第 457 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/contracts/execution.py#L457)

<a id="read-feb10b1541de3f"></a> `not isinstance(shape, dict)`。当 以下条件不成立（`isinstance(shape, dict)`） 成立时，返回 None。 [native_harness.py 第 276 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L276)

<a id="read-4dc2a75bac4eee"></a> `not isinstance(shape_id, str) or not shape_id`。当 （以下条件不成立（`isinstance(shape_id, str)`）） 或 （以下条件不成立（`shape_id`）） 成立时，拒绝或抛错。 [profile_driver.py 第 138 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/profile_driver.py#L138)

<a id="read-ec693c75b2bb96"></a> `not isinstance(shapes, dict) or not shapes`。当 （以下条件不成立（`isinstance(shapes, dict)`）） 或 （以下条件不成立（`shapes`）） 成立时，拒绝或抛错。 [profile_driver.py 第 145 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/profile_driver.py#L145)

<a id="read-f2bad838198d4a"></a> `not isinstance(shapes, dict) or not shapes`。当 （以下条件不成立（`isinstance(shapes, dict)`）） 或 （以下条件不成立（`shapes`）） 成立时，拒绝或抛错。 [private_inputs.py 第 70 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/private_inputs.py#L70)

<a id="read-bf0036da42a2cd"></a> `not isinstance(shapes, dict) or not shapes`。当 （以下条件不成立（`isinstance(shapes, dict)`）） 或 （以下条件不成立（`shapes`）） 成立时，拒绝或抛错。 [inputs.py 第 88 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/problem/inputs.py#L88)

<a id="read-23155771fad8a8"></a> `not isinstance(shapes, dict) or not shapes`。当 （以下条件不成立（`isinstance(shapes, dict)`）） 或 （以下条件不成立（`shapes`）） 成立时，拒绝或抛错。 [local_gateway.py 第 468 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/runtime_tools/local_gateway.py#L468)

<a id="read-b0396004acca9b"></a> `not isinstance(stride, int)`。当 以下条件不成立（`isinstance(stride, int)`） 成立时，拒绝或抛错。 [conv.py 第 438 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L438)

<a id="read-df9b9fd48aab19"></a> `not isinstance(stride, int)`。当 以下条件不成立（`isinstance(stride, int)`） 成立时，拒绝或抛错。 [conv.py 第 438 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L438)

<a id="read-27b6ec6e69e62a"></a> `not isinstance(stride, int)`。当 以下条件不成立（`isinstance(stride, int)`） 成立时，拒绝或抛错。 [conv.py 第 434 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L434)

<a id="read-4c5a54f4b2c921"></a> `not m or m.group(1) not in STATE_DTYPE_MAP`。当 （以下条件不成立（`m`）） 或 （`m.group(1)` 不属于 `STATE_DTYPE_MAP`） 成立时，拒绝或抛错。 [bench_checkpointing_ssu.py 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L126)

<a id="read-63932971e17979"></a> `not mask.is_cuda`。当 以下条件不成立（`mask.is_cuda`） 成立时，拒绝或抛错。 [fp8_quantization.py 第 427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L427)

<a id="read-123fbc6d9451b1"></a> `not masked_m.is_contiguous()`。当 以下条件不成立（`masked_m.is_contiguous()`） 成立时，拒绝或抛错。 [deep_gemm.py 第 1489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1489)

<a id="read-795f6be379f718"></a> `not math.isfinite(ckv_scale_f) or ckv_scale_f <= 0.0`。当 （以下条件不成立（`math.isfinite(ckv_scale_f)`）） 或 （`ckv_scale_f` 不超过 `0.0`） 成立时，拒绝或抛错。 [_core.py 第 1883 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1883)

<a id="read-c2823c2ec3c75a"></a> `not math.isfinite(kpe_scale_f) or kpe_scale_f <= 0.0`。当 （以下条件不成立（`math.isfinite(kpe_scale_f)`）） 或 （`kpe_scale_f` 不超过 `0.0`） 成立时，拒绝或抛错。 [_core.py 第 1887 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1887)

<a id="read-e277e7fe84db26"></a> `not math.isfinite(output_scale) or output_scale <= 0.0`。当 （以下条件不成立（`math.isfinite(output_scale)`）） 或 （`output_scale` 不超过 `0.0`） 成立时，拒绝或抛错。 [_core.py 第 1807 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1807)

<a id="read-ede8914a02fa0c"></a> `not measurement.shape_ids`。当 以下条件不成立（`measurement.shape_ids`） 成立时，拒绝或抛错。 [gateway_command.py 第 179 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_command.py#L179)

<a id="read-f27f2262d3d541"></a> `not permits_hidden_shapes(self.optimization_mode, specify_dsl=self.specify_dsl)`。当 以下条件不成立（`permits_hidden_shapes(self.optimization_mode, specify_dsl=self.specify_dsl)`） 成立时，拒绝或抛错。 [campaign.py 第 241 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/campaign.py#L241)

<a id="read-6c55619c564d71"></a> `not permits_hidden_shapes(self.optimization_mode, specify_dsl=self.specify_dsl)`。当 以下条件不成立（`permits_hidden_shapes(self.optimization_mode, specify_dsl=self.specify_dsl)`） 成立时，拒绝或抛错。 [campaign.py 第 316 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/campaign.py#L316)

<a id="read-69682e474d7cd7"></a> `not protocols.is_device_array(d_data)`。当 以下条件不成立（`protocols.is_device_array(d_data)`） 成立时，拒绝或抛错。 [_binary_search.py 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/algorithms/_binary_search.py#L50)

<a id="read-23b02e82fe181f"></a> `not protocols.is_device_array(d_out)`。当 以下条件不成立（`protocols.is_device_array(d_out)`） 成立时，拒绝或抛错。 [_binary_search.py 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/algorithms/_binary_search.py#L52)

<a id="read-9bf09f6a626e98"></a> `not self._live(capability)`。当 以下条件不成立（`self._live(capability)`） 成立时，拒绝或抛错。 [supervisor_runtime.py 第 739 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L739)

<a id="read-de83a0ba40d7ff"></a> `not self._live(capability)`。当 以下条件不成立（`self._live(capability)`） 成立时，拒绝或抛错。 [supervisor_runtime.py 第 761 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L761)

<a id="read-59fbaee705046d"></a> `not self.agent.capabilities.filesystem_isolation`。当 以下条件不成立（`self.agent.capabilities.filesystem_isolation`） 成立时，返回 None。 [supervisor_runtime.py 第 778 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L778)

<a id="read-96a33f96056249"></a> `not self.execution_capabilities.prepared_inputs`。当 以下条件不成立（`self.execution_capabilities.prepared_inputs`） 成立时，拒绝或抛错。 [gateway_command.py 第 39 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_command.py#L39)

<a id="read-0ed0755593fa42"></a> `not self.opclass_supports_combination(op_class, datatype_comb, layout_comb, math_operation)`。当 以下条件不成立（`self.opclass_supports_combination(op_class, datatype_comb, layout_comb, math_operation)`） 成立时，拒绝或抛错。 [library_defaults.py 第 538 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L538)

<a id="read-9d117ccbe851df"></a> `not self.opclass_supports_combination(op_class, datatype_comb, layout_comb, math_operation)`。当 以下条件不成立（`self.opclass_supports_combination(op_class, datatype_comb, layout_comb, math_operation)`） 成立时，拒绝或抛错。 [library_defaults.py 第 552 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L552)

<a id="read-c41ea6def1af15"></a> `not self.opclass_supports_combination(op_class, datatype_comb, layout_comb, math_operation)`。当 以下条件不成立（`self.opclass_supports_combination(op_class, datatype_comb, layout_comb, math_operation)`） 成立时，拒绝或抛错。 [library_defaults.py 第 538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L538)

<a id="read-6076b9af80f2dc"></a> `not shapes or len(shapes) != len(set(shapes)) or job.get(<literal>) != <literal> or job.get(<literal>)`。当 （以下条件不成立（`shapes`）） 或 （`len(shapes)` 不等于 `len(set(shapes))`） 或 （`job.get('status')` 不等于 `'succeeded'`） 或 （`job.get('error')`） 成立时，拒绝或抛错。 [native_abba.py 第 278 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L278)

<a id="read-6e32e3400ead3e"></a> `not shapes or not isinstance(passed, dict) or result.get(<literal>)`。当 （以下条件不成立（`shapes`）） 或 （以下条件不成立（`isinstance(passed, dict)`）） 或 （`result.get('error')`） 成立时，返回 False。 [native_abba.py 第 202 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L202)

<a id="read-c2cc69f2608092"></a> `not should_use_intracard_cp(cu, num_sms, H, BT)`。当 以下条件不成立（`should_use_intracard_cp(cu, num_sms, H, BT)`） 成立时，转到局部返回分支。 [bench_intracard_cp.py 第 161 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_intracard_cp.py#L161)

<a id="read-efe6ef7a4ff5b7"></a> `not should_use_intracard_cp(cu_seqlens_cpu, num_sms, H, chunk_size)`。当 以下条件不成立（`should_use_intracard_cp(cu_seqlens_cpu, num_sms, H, chunk_size)`） 成立时，转到局部返回分支。 [chunk_delta_h.py 第 432 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/chunk_delta_h.py#L432)

<a id="read-70198fdfd43b1d"></a> `not suitable_auto_backends(capability, **kwargs_with_defaults)`。当 以下条件不成立（`suitable_auto_backends(capability, **kwargs_with_defaults)`） 成立时，拒绝或抛错。 [utils.py 第 1220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1220)

<a id="read-de69df3ed5f173"></a> `not torch.cuda.is_available() or torch.cuda.device_count() == 0`。当 （以下条件不成立（`torch.cuda.is_available()`）） 或 （`torch.cuda.device_count()` 等于 `0`） 成立时，拒绝或抛错。 [env.py 第 192 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L192)

<a id="read-e9681444c35021"></a> `not torch.cuda.is_available() or torch.device(device).type != 'cuda'`。当 （以下条件不成立（`torch.cuda.is_available()`）） 或 （`torch.device(device).type` 不等于 `'cuda'`） 成立时，拒绝或抛错。 [gemm.py 第 585 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L585)

<a id="read-abe92faa8d806f"></a> `not torch.cuda.is_available() or torch.device(device).type != 'cuda'`。当 （以下条件不成立（`torch.cuda.is_available()`）） 或 （`torch.device(device).type` 不等于 `'cuda'`） 成立时，拒绝或抛错。 [gemm.py 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L639)

<a id="read-5390cab9b90728"></a> `not torch.is_tensor(self._custom_mask_buf)`。当 以下条件不成立（`torch.is_tensor(self._custom_mask_buf)`） 成立时，拒绝或抛错。 [prefill.py 第 2027 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2027)

<a id="read-2a7088a365dc13"></a> `not torch.is_tensor(self._custom_mask_buf)`。当 以下条件不成立（`torch.is_tensor(self._custom_mask_buf)`） 成立时，拒绝或抛错。 [prefill.py 第 3081 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3081)

<a id="read-71663b0b070b4a"></a> `not torch.is_tensor(self._mask_indptr_buf)`。当 以下条件不成立（`torch.is_tensor(self._mask_indptr_buf)`） 成立时，拒绝或抛错。 [prefill.py 第 2031 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2031)

<a id="read-24312d657fb52d"></a> `not torch.is_tensor(self._mask_indptr_buf)`。当 以下条件不成立（`torch.is_tensor(self._mask_indptr_buf)`） 成立时，拒绝或抛错。 [prefill.py 第 3085 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3085)

<a id="read-3f5a7dbc52ccf0"></a> `not uses_shared_paged_kv_idx and block_tables.shape[1] != 2`。当 （以下条件不成立（`uses_shared_paged_kv_idx`）） 且 （`block_tables.shape[1]` 不等于 `2`） 成立时，拒绝或抛错。 [utils.py 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L639)

<a id="read-d4a35785342ae1"></a> `not workspace.is_buffer_size_sufficient(workspace.tp_size, input.shape[0], input.shape[1], input.dtype, strategy)`。当 以下条件不成立（`workspace.is_buffer_size_sufficient(workspace.tp_size, input.shape[0], input.shape[1], input.dtype, strategy)`） 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L442)

<a id="read-bf6b133ae5fad5"></a> `not workspace.is_buffer_size_sufficient(workspace.tp_size, input.shape[0], input.shape[1], input.dtype, strategy)`。当 以下条件不成立（`workspace.is_buffer_size_sufficient(workspace.tp_size, input.shape[0], input.shape[1], input.dtype, strategy)`） 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 541 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L541)

<a id="read-ff7b158e4c0ccc"></a> `not workspace.is_buffer_size_sufficient(workspace.tp_size, token_num, hidden_dim, input.dtype, strategy)`。当 以下条件不成立（`workspace.is_buffer_size_sufficient(workspace.tp_size, token_num, hidden_dim, input.dtype, strategy)`） 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 743 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L743)

<a id="read-372d4b108a8120"></a> `np_dtype.name == 'bfloat16'`。当 `np_dtype.name` 等于 `'bfloat16'` 成立时，转到局部返回分支。 [cupy.py 第 81 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/cupy.py#L81)

<a id="read-d4f625c8dbd7a8"></a> `np_dtype.name == <literal>`。当 `np_dtype.name` 等于 `'float8_e4m3fn'` 成立时，转到局部返回分支。 [cupy.py 第 83 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/cupy.py#L83)

<a id="read-ed412cb7d0e3bf"></a> `np_dtype.name == <literal>`。当 `np_dtype.name` 等于 `'float8_e5m2'` 成立时，转到局部返回分支。 [cupy.py 第 85 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/cupy.py#L85)

<a id="read-2ec880c5b09a0e"></a> `num_frame_channels + num_height_channels + num_width_channels != head_dim`。当 `num_frame_channels + num_height_channels + num_width_channels` 不等于 `head_dim` 成立时，拒绝或抛错。 [__init__.py 第 1487 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1487)

<a id="read-4edf97d0390aa8"></a> `num_groups != num_groups_ or num_groups != num_groups__ or num_groups != num_groups___`。当 （`num_groups` 不等于 `num_groups_`） 或 （`num_groups` 不等于 `num_groups__`） 或 （`num_groups` 不等于 `num_groups___`） 成立时，拒绝或抛错。 [deep_gemm.py 第 1502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1502)

<a id="read-91b505e9ee329d"></a> `num_sms <= 0`。当 `num_sms` 不超过 `0` 成立时，拒绝或抛错。 [varlen_helper.py 第 46 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L46)

<a id="read-6f790058b08801"></a> `numeric_limits<_FloatT>::radix == 2`。该模板的必要谓词：`numeric_limits<_FloatT>::radix` 必须等于 `2`。 [poisson_distribution.h 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__random/poisson_distribution.h#L117)

<a id="read-2772e7b18f0980"></a> `o_scale is not None`。当 `o_scale` 对象不同于 `None` 成立时，拒绝或抛错。 [_core.py 第 1845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1845)

<a id="read-5e787ee3c4a39e"></a> `o_sf_scale is not None or o_sf_vec_size is not None`。当 （`o_sf_scale` 对象不同于 `None`） 或 （`o_sf_vec_size` 对象不同于 `None`） 成立时，拒绝或抛错。 [decode.py 第 2739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2739)

<a id="read-38024591155f81"></a> `o_sf_start_index < 0 or o_sf_start_index + out.shape[0] > out_scale_factor.shape[0]`。当 （`o_sf_start_index` 小于 `0`） 或 （`o_sf_start_index + out.shape[0]` 大于 `out_scale_factor.shape[0]`） 成立时，拒绝或抛错。 [prefill.py 第 4341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4341)

<a id="read-08ca0285c7013c"></a> `o_sf_start_index < 0 or o_sf_start_index + out.shape[0] > out_scale_factor.shape[0]`。当 （`o_sf_start_index` 小于 `0`） 或 （`o_sf_start_index + out.shape[0]` 大于 `out_scale_factor.shape[0]`） 成立时，拒绝或抛错。 [decode.py 第 2847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2847)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
