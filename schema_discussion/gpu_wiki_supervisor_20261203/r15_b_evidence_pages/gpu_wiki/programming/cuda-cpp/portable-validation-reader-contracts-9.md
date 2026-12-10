# PORTABLE · 调用与编译的必要条件（9）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-014af0d8f22e11"></a> `d1 == 3.14`。该模板的必要谓词：`d1` 必须等于 `3.14`。 [make_tuple.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.creation/make_tuple.pass.cpp#L46)

<a id="read-fbd02738db1007"></a> `data.dtype != torch.uint8`。当 `data.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [utils.py 第 755 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L755)

<a id="read-c341bce2fdfad9"></a> `data.shape[-1] != expected_data_dim`。当 `data.shape[-1]` 不等于 `expected_data_dim` 成立时，拒绝或抛错。 [utils.py 第 786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L786)

<a id="read-5538c5b7214ad1"></a> `data.shape[:-1] != original_shape[:-1]`。当 `data.shape[:-1]` 不等于 `original_shape[:-1]` 成立时，拒绝或抛错。 [utils.py 第 778 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L778)

<a id="read-893af772fd6289"></a> `descs[i].device != tensor_type`。当 `descs[i].device` 不等于 `tensor_type` 成立时，返回 None。 [_api.py 第 1005 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/api/python/_api.py#L1005)

<a id="read-01167db2e94d9d"></a> `descs[i].device != tensor_type`。当 `descs[i].device` 不等于 `tensor_type` 成立时，返回 None。 [_api.py 第 1088 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/api/python/_api.py#L1088)

<a id="read-bcfac9c81400c9"></a> `device is None`。当 `device` 对象是 `None` 成立时，转到局部返回分支。 [cuda.py 第 38 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/cuda.py#L38)

<a id="read-14f05de87269da"></a> `device is None`。当 `device` 对象是 `None` 成立时，转到局部返回分支。 [torch.py 第 145 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/torch.py#L145)

<a id="read-1ef77af3e648b6"></a> `device.type != 'cuda'`。当 `device.type` 不等于 `'cuda'` 成立时，拒绝或抛错。 [utils.py 第 265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L265)

<a id="read-a8bf4bbad923ae"></a> `device.type != 'cuda'`。当 `device.type` 不等于 `'cuda'` 成立时，拒绝或抛错。 [utils.py 第 289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L289)

<a id="read-47baff2c1c5197"></a> `device.type != 'cuda'`。当 `device.type` 不等于 `'cuda'` 成立时，拒绝或抛错。 [torch.py 第 149 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/torch.py#L149)

<a id="read-4924d09672115a"></a> `device.type != 'cuda'`。当 `device.type` 不等于 `'cuda'` 成立时，返回 False。 [utils.py 第 697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L697)

<a id="read-f9882da35a6e4a"></a> `device.type == 'cuda'`。当 `device.type` 等于 `'cuda'` 成立时，转到局部返回分支。 [allreduce.py 第 188 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/allreduce.py#L188)

<a id="read-55c453f381d114"></a> `device_arch != 80`。当 `device_arch` 不等于 `80` 成立时，拒绝或抛错。 [decode.py 第 2176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2176)

<a id="read-92a9a6f8f6b31a"></a> `device_arch != <literal>`。当 `device_arch` 不等于 `'90'` 成立时，拒绝或抛错。 [core.py 第 993 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L993)

<a id="read-91dc80f1679041"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_cppgen/__init__.py#L204)

<a id="read-ae451d2462647f"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_cppgen/__init__.py#L204)

<a id="read-d7ee6d3a5d137f"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/__init__.py#L204)

<a id="read-b69e2fd80d0a6a"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/__init__.py#L204)

<a id="read-27dab6d28c9258"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_cppgen/__init__.py#L204)

<a id="read-37d803b7b659b5"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_cppgen/__init__.py#L204)

<a id="read-ed29639bd10332"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/__init__.py#L204)

<a id="read-cd73d9cf90d3e2"></a> `device_count <= 0`。当 `device_count` 不超过 `0` 成立时，拒绝或抛错。 [__init__.py 第 181 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/__init__.py#L181)

<a id="read-81d6ed95d180e1"></a> `device_index != torch.cuda.current_device()`。当 `device_index` 不等于 `torch.cuda.current_device()` 成立时，拒绝或抛错。 [nvshmem.py 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/nvshmem.py#L81)

<a id="read-63cbdbc1a2836c"></a> `device_obj.type != 'cuda'`。当 `device_obj.type` 不等于 `'cuda'` 成立时，拒绝或抛错。 [torch.py 第 154 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/torch.py#L154)

<a id="read-2dac880a8c7120"></a> `dmask_ffpa is not None and dmask_ref is not None`。当 （`dmask_ffpa` 对象不同于 `None`） 且 （`dmask_ref` 对象不同于 `None`） 成立时，转到局部返回分支。 [_runner_bwd.py 第 115 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L115)

<a id="read-696ca9e3e36ca6"></a> `dtype != ref_dtype`。当 `dtype` 不等于 `ref_dtype` 成立时，拒绝或抛错。 [op.py 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/op.py#L163)

<a id="read-3bb27d453a39fe"></a> `dtype != ref_dtype`。当 `dtype` 不等于 `ref_dtype` 成立时，拒绝或抛错。 [op.py 第 164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/op.py#L164)

<a id="read-e212085c2a60d5"></a> `dtype != ref_dtype`。当 `dtype` 不等于 `ref_dtype` 成立时，拒绝或抛错。 [op.py 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/op.py#L164)

<a id="read-53f87dc6315f2c"></a> `dtype != ref_type`。当 `dtype` 不等于 `ref_type` 成立时，拒绝或抛错。 [conv.py 第 694 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L694)

<a id="read-d00955aa376c53"></a> `dtype != ref_type`。当 `dtype` 不等于 `ref_type` 成立时，拒绝或抛错。 [conv.py 第 694 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L694)

<a id="read-53f2e231119fe4"></a> `dtype != ref_type`。当 `dtype` 不等于 `ref_type` 成立时，拒绝或抛错。 [conv.py 第 690 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L690)

<a id="read-fe91f8ac415232"></a> `dtype == <literal>`。当 `dtype` 等于 `'fp16'` 成立时，转到局部返回分支。 [functional.py 第 91 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L91)

<a id="read-0dde19de8e61fe"></a> `dtype == <literal>`。当 `dtype` 等于 `'fp32'` 成立时，转到局部返回分支。 [functional.py 第 93 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L93)

<a id="read-e7025a66b5d429"></a> `dtype == <literal> and C % 32 != 0`。当 （`dtype` 等于 `'nvfp4'`） 且 （`C % 32` 不等于 `0`） 成立时，返回 None。 [rmsnorm_silu.py 第 235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/rmsnorm_silu.py#L235)

<a id="read-6ec39a6cf34acd"></a> `dtype == DataType.f16`。当 `dtype` 等于 `DataType.f16` 成立时，转到局部返回分支。 [epilogue.py 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/epilogue.py#L80)

<a id="read-489d2c232ddae9"></a> `dtype == DataType.f16`。当 `dtype` 等于 `DataType.f16` 成立时，转到局部返回分支。 [epilogue.py 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/epilogue.py#L80)

<a id="read-8bc2cd219b85a8"></a> `dtype == DataType.f16`。当 `dtype` 等于 `DataType.f16` 成立时，转到局部返回分支。 [epilogue.py 第 81 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/epilogue.py#L81)

<a id="read-d51ab5b7558214"></a> `dtype == torch.bfloat16`。当 `dtype` 等于 `torch.bfloat16` 成立时，转到局部返回分支。 [generators.py 第 74 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L74)

<a id="read-492797ae18fa75"></a> `dtype == torch.bfloat16`。当 `dtype` 等于 `torch.bfloat16` 成立时，转到局部返回分支。 [generators.py 第 95 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L95)

<a id="read-a40f522b7699b0"></a> `dtype == torch.bfloat16`。当 `dtype` 等于 `torch.bfloat16` 成立时，返回预设值。 [_runner_bwd.py 第 68 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L68)

<a id="read-1fb4f08c29eb26"></a> `dtype == torch.bfloat16`。当 `dtype` 等于 `torch.bfloat16` 成立时，返回预设值。 [__init__.py 第 597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L597)

<a id="read-40571efbb92d1f"></a> `dtype == torch.bfloat16`。当 `dtype` 等于 `torch.bfloat16` 成立时，返回预设值。 [autotune.py 第 133 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/autotune.py#L133)

<a id="read-edb5dfeabb13f7"></a> `dtype == torch.bfloat16`。当 `dtype` 等于 `torch.bfloat16` 成立时，返回预设值。 [_runner_fwd.py 第 122 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_fwd.py#L122)

<a id="read-d87fab47dcc37a"></a> `dtype == torch.float16`。当 `dtype` 等于 `torch.float16` 成立时，返回预设值。 [_runner_bwd.py 第 66 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L66)

<a id="read-5998a2c516d98f"></a> `dtype == torch.float16`。当 `dtype` 等于 `torch.float16` 成立时，返回预设值。 [autotune.py 第 131 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/autotune.py#L131)

<a id="read-2d68e2570d0f1a"></a> `dtype == torch.float16`。当 `dtype` 等于 `torch.float16` 成立时，返回预设值。 [_runner_fwd.py 第 120 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_fwd.py#L120)

<a id="read-c486dc32ce796e"></a> `dtype == torch.float32`。当 `dtype` 等于 `torch.float32` 成立时，转到局部返回分支。 [bench_persistent_gemm.py 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_persistent_gemm.py#L43)

<a id="read-0c629370321bfa"></a> `dtype == torch.float8_e4m3fn`。当 `dtype` 等于 `torch.float8_e4m3fn` 成立时，返回预设值。 [__init__.py 第 599 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L599)

<a id="read-80b5192e682b78"></a> `dtype in (torch.float16, torch.float32)`。当 `dtype` 属于 `(torch.float16, torch.float32)` 成立时，转到局部返回分支。 [functional.py 第 95 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L95)

<a id="read-9de2bf212a1391"></a> `dtype is None`。当 `dtype` 对象是 `None` 成立时，返回 None。 [functional.py 第 89 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L89)

<a id="read-033a2489c3f678"></a> `dtype not in [torch.bfloat16, torch.float16]`。当 `dtype` 不属于 `[torch.bfloat16, torch.float16]` 成立时，拒绝或抛错。 [core.py 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L737)

<a id="read-88a383feb98f6c"></a> `dtype not in dtype_map`。当 `dtype` 不属于 `dtype_map` 成立时，拒绝或抛错。 [nccl_wrapper.py 第 86 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/python/nccl_ep/nccl_wrapper.py#L86)

<a id="read-1abaafe2a6ec7d"></a> `dtype not in dtype_sizes`。当 `dtype` 不属于 `dtype_sizes` 成立时，拒绝或抛错。 [measure_bandwidth_ceiling.py 第 57 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/measure_bandwidth_ceiling.py#L57)

<a id="read-3fb99c243bd857"></a> `dtype not in mapping`。当 `dtype` 不属于 `mapping` 成立时，拒绝或抛错。 [ndtensor.py 第 316 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/moe_ep/nccl_ep/ndtensor.py#L316)

<a id="read-c1ddb113a1a972"></a> `dtype.kind == <literal>`。当 `dtype.kind` 等于 `'c'` 成立时，转到局部返回分支。 [_cccl_interop.py 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_cccl_interop.py#L81)

<a id="read-cc72580cabe3ff"></a> `dtype.type == np.void`。当 `dtype.type` 等于 `np.void` 成立时，转到局部返回分支。 [_cccl_interop.py 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_cccl_interop.py#L183)

<a id="read-d255e602128236"></a> `dtype.type == np.void and dtype.fields is not None`。当 （`dtype.type` 等于 `np.void`） 且 （`dtype.fields` 对象不同于 `None`） 成立时，转到局部返回分支。 [_cccl_interop.py 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_cccl_interop.py#L78)

<a id="read-1fa737e8c0608f"></a> `dtype_kv == torch.uint8`。当 `dtype_kv` 等于 `torch.uint8` 成立时，返回 False。 [utils.py 第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L430)

<a id="read-fef32c191857dd"></a> `dtype_kv in [torch.float8_e4m3fn, torch.float8_e5m2]`。当 `dtype_kv` 属于 `[torch.float8_e4m3fn, torch.float8_e5m2]` 成立时，返回 False。 [utils.py 第 471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L471)

<a id="read-ff1e1ce775a503"></a> `dtype_kv in {torch.float8_e4m3fn, torch.float8_e5m2} and dtype_q not in {torch.float8_e4m3fn, torch.float8_e5m2}`。当 （`dtype_kv` 属于 `{torch.float8_e4m3fn, torch.float8_e5m2}`） 且 （`dtype_q` 不属于 `{torch.float8_e4m3fn, torch.float8_e5m2}`） 成立时，返回 False。 [utils.py 第 424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L424)

<a id="read-cd96152092c4dc"></a> `dtype_name == 'bfloat16'`。当 `dtype_name` 等于 `'bfloat16'` 成立时，转到局部返回分支。 [template.py 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L113)

<a id="read-a5cb5e6f176c3e"></a> `dtype_name in ('float16', <literal>)`。当 `dtype_name` 属于 `('float16', 'half')` 成立时，转到局部返回分支。 [template.py 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L111)

<a id="read-c2f75656324511"></a> `dtype_name in ('float32', <literal>)`。当 `dtype_name` 属于 `('float32', 'float')` 成立时，转到局部返回分支。 [template.py 第 109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L109)

<a id="read-002f1f3b212faa"></a> `dtype_name in ('float64', <literal>)`。当 `dtype_name` 属于 `('float64', 'double')` 成立时，转到局部返回分支。 [template.py 第 107 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L107)

<a id="read-00c88ba5ef60b4"></a> `dtype_name.startswith('float4') or <literal> in dtype_name`。当 （`dtype_name.startswith('float4')`） 或 （`'fp4'` 属于 `dtype_name`） 成立时，转到局部返回分支。 [template.py 第 117 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L117)

<a id="read-59ce97cca5e96b"></a> `dtype_name.startswith('float8')`。当 `dtype_name.startswith('float8')` 成立时，转到局部返回分支。 [template.py 第 115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L115)

<a id="read-a05331e1e2d3c6"></a> `dtype_q != dtype_kv`。当 `dtype_q` 不等于 `dtype_kv` 成立时，转到局部返回分支。 [aot.py 第 189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L189)

<a id="read-1f2cedae4bad62"></a> `dtype_q != dtype_o`。当 `dtype_q` 不等于 `dtype_o` 成立时，转到局部返回分支。 [aot.py 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L192)

<a id="read-aa5cd052103e7c"></a> `dtype_q in [torch.float8_e4m3fn, torch.float8_e5m2]`。当 `dtype_q` 属于 `[torch.float8_e4m3fn, torch.float8_e5m2]` 成立时，返回 False。 [utils.py 第 469 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L469)

<a id="read-b1dc484eec4fb5"></a> `dtype_qo.itemsize == 1`。当 `dtype_qo.itemsize` 等于 `1` 成立时，转到局部返回分支。 [aot.py 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L126)

<a id="read-12766725551458"></a> `dtype_qo.itemsize == dtype_kv.itemsize and dtype_qo != dtype_kv`。当 （`dtype_qo.itemsize` 等于 `dtype_kv.itemsize`） 且 （`dtype_qo` 不等于 `dtype_kv`） 成立时，转到局部返回分支。 [aot.py 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L124)

<a id="read-8a0d8d62ded42b"></a> `dtype_str == 'bfloat16'`。当 `dtype_str` 等于 `'bfloat16'` 成立时，转到局部返回分支。 [flashinfer_benchmark_utils.py 第 329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L329)

<a id="read-9c5dae7b57af4e"></a> `dtype_str == 'float16'`。当 `dtype_str` 等于 `'float16'` 成立时，转到局部返回分支。 [flashinfer_benchmark_utils.py 第 331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L331)

<a id="read-59348ce639694d"></a> `dtype_str == 'float32'`。当 `dtype_str` 等于 `'float32'` 成立时，转到局部返回分支。 [flashinfer_benchmark_utils.py 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L333)

<a id="read-2e106e030ad350"></a> `dtype_str == 'float64'`。当 `dtype_str` 等于 `'float64'` 成立时，转到局部返回分支。 [flashinfer_benchmark_utils.py 第 335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L335)

<a id="read-f507c9a7f63b52"></a> `dtype_str == <literal>`。当 `dtype_str` 等于 `'fp8_e4m3'` 成立时，转到局部返回分支。 [flashinfer_benchmark_utils.py 第 337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L337)

<a id="read-103b7f5d3a600d"></a> `dtype_str == <literal>`。当 `dtype_str` 等于 `'fp8_e5m2'` 成立时，转到局部返回分支。 [flashinfer_benchmark_utils.py 第 339 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L339)

<a id="read-e3cefffb6c9eb4"></a> `dtype_str == <literal>`。当 `dtype_str` 等于 `'nvfp4'` 成立时，转到局部返回分支。 [flashinfer_benchmark_utils.py 第 341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/flashinfer_benchmark_utils.py#L341)

<a id="read-89fddb6cd291a8"></a> `dtype_weights == DtypeTrtllmGen.Bfloat16 and dtype_act != DtypeTrtllmGen.Bfloat16`。当 （`dtype_weights` 等于 `DtypeTrtllmGen.Bfloat16`） 且 （`dtype_act` 不等于 `DtypeTrtllmGen.Bfloat16`） 成立时，返回 False。 [core.py 第 119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L119)

<a id="read-e9418c411ff418"></a> `dtype_weights == DtypeTrtllmGen.E2m1 and dtype_act != DtypeTrtllmGen.E2m1`。当 （`dtype_weights` 等于 `DtypeTrtllmGen.E2m1`） 且 （`dtype_act` 不等于 `DtypeTrtllmGen.E2m1`） 成立时，返回 False。 [core.py 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L126)

<a id="read-5cf6cf0dc689b7"></a> `dtype_weights == DtypeTrtllmGen.E4m3 and dtype_act != DtypeTrtllmGen.E4m3`。当 （`dtype_weights` 等于 `DtypeTrtllmGen.E4m3`） 且 （`dtype_act` 不等于 `DtypeTrtllmGen.E4m3`） 成立时，返回 False。 [core.py 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L124)

<a id="read-55f9b4b654f566"></a> `dtype_weights not in [DtypeTrtllmGen.Bfloat16, DtypeTrtllmGen.E4m3, DtypeTrtllmGen.E2m1, DtypeTrtllmGen.MxE2m1]`。当 `dtype_weights` 不属于 `[DtypeTrtllmGen.Bfloat16, DtypeTrtllmGen.E4m3, DtypeTrtllmGen.E2m1, DtypeTrtllmGen.MxE2m1]` 成立时，返回 False。 [core.py 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L112)

<a id="read-0eb50cadafb130"></a> `effective_sm >= 90`。当 `effective_sm` 至少为 `90` 成立时，转到局部返回分支。 [utils.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L501)

<a id="read-d972d349e94ff4"></a> `embedded_device_failure(job)`。当 `embedded_device_failure(job)` 成立时，拒绝或抛错。 [native_abba.py 第 281 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L281)

<a id="read-6df798f7df7a93"></a> `expected_device and x.device != expected_device`。当 （`expected_device`） 且 （`x.device` 不等于 `expected_device`） 成立时，拒绝或抛错。 [utils.py 第 661 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L661)

<a id="read-ad5bf452ae8e78"></a> `expected_dtype and x.dtype != expected_dtype`。当 （`expected_dtype`） 且 （`x.dtype` 不等于 `expected_dtype`） 成立时，拒绝或抛错。 [utils.py 第 657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L657)

<a id="read-8791299ba74cbe"></a> `expected_m <= 0 or m <= 0 or n <= 0 or (k <= 0) or (num_groups <= 0)`。当 （`expected_m` 不超过 `0`） 或 （`m` 不超过 `0`） 或 （`n` 不超过 `0`） 或 （`k` 不超过 `0`） 或 （`num_groups` 不超过 `0`） 成立时，拒绝或抛错。 [deep_gemm.py 第 1514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1514)

<a id="read-1df1e7e6a45128"></a> `expected_shape and x.shape != torch.Size(expected_shape)`。当 （`expected_shape`） 且 （`x.shape` 不等于 `torch.Size(expected_shape)`） 成立时，拒绝或抛错。 [utils.py 第 653 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L653)

<a id="read-032f5b6493617a"></a> `experts_per_group > 32`。当 `experts_per_group` 大于 `32` 成立时，拒绝或抛错。 [fused_routing_dsv3.py 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/fused_routing_dsv3.py#L79)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
