# PORTABLE · 调用与编译的必要条件（7）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-3fa981753da958"></a> `a.ndim != 2`。当 `a.ndim` 不等于 `2` 成立时，拒绝或抛错。 [core.py 第 313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L313)

<a id="read-44b569a433c676"></a> `a.ndim != 2`。当 `a.ndim` 不等于 `2` 成立时，拒绝或抛错。 [core.py 第 452 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L452)

<a id="read-1ee791b3ed12c1"></a> `a.shape[1] != b.shape[2]`。当 `a.shape[1]` 不等于 `b.shape[2]` 成立时，拒绝或抛错。 [core.py 第 65 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L65)

<a id="read-6bb6666887733d"></a> `a.shape[1] != b.shape[2]`。当 `a.shape[1]` 不等于 `b.shape[2]` 成立时，拒绝或抛错。 [core.py 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L185)

<a id="read-47a81dd746eaf6"></a> `a.shape[1] != b.shape[2]`。当 `a.shape[1]` 不等于 `b.shape[2]` 成立时，拒绝或抛错。 [core.py 第 332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L332)

<a id="read-868bad96a37b0e"></a> `a.shape[1] != b.shape[2]`。当 `a.shape[1]` 不等于 `b.shape[2]` 成立时，拒绝或抛错。 [core.py 第 471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L471)

<a id="read-1c55c21ad18b6a"></a> `a.shape[1] != k`。当 `a.shape[1]` 不等于 `k` 成立时，拒绝或抛错。 [gemm_bf16_fp4_cudnn.py 第 524 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L524)

<a id="read-5af34e07f90a71"></a> `a_descale.dtype != torch.float8_e4m3fn or b_descale.dtype != torch.float8_e4m3fn`。当 （`a_descale.dtype` 不等于 `torch.float8_e4m3fn`） 或 （`b_descale.dtype` 不等于 `torch.float8_e4m3fn`） 成立时，拒绝或抛错。 [core.py 第 489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L489)

<a id="read-a965b8c8248cdb"></a> `a_descale.dtype != torch.uint8`。当 `a_descale.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [core.py 第 305 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L305)

<a id="read-4b3908ad7490c8"></a> `a_descale.dtype != torch.uint8 or b_descale.dtype != torch.uint8`。当 （`a_descale.dtype` 不等于 `torch.uint8`） 或 （`b_descale.dtype` 不等于 `torch.uint8`） 成立时，拒绝或抛错。 [core.py 第 497 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L497)

<a id="read-657a18dd77b916"></a> `a_descale.ndim != 2`。当 `a_descale.ndim` 不等于 `2` 成立时，拒绝或抛错。 [core.py 第 317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L317)

<a id="read-26a07dd85d1616"></a> `a_descale.ndim != 2`。当 `a_descale.ndim` 不等于 `2` 成立时，拒绝或抛错。 [core.py 第 456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L456)

<a id="read-94bb0806672c0b"></a> `actual.dtype != expected.dtype`。当 `actual.dtype` 不等于 `expected.dtype` 成立时，拒绝或抛错。 [quantization.py 第 55 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L55)

<a id="read-c2b4faaf798e3a"></a> `actual.shape != expected.shape`。当 `actual.shape` 不等于 `expected.shape` 成立时，拒绝或抛错。 [quantization.py 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L50)

<a id="read-26ccbb937cef95"></a> `actual_row_stride != expected_row_stride`。当 `actual_row_stride` 不等于 `expected_row_stride` 成立时，拒绝或抛错。 [__init__.py 第 899 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L899)

<a id="read-f168441838a610"></a> `alignment_provided % default_alignment == 0`。当 `alignment_provided % default_alignment` 等于 `0` 成立时，转到局部返回分支。 [check.py 第 257 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L257)

<a id="read-7330f075c75c6a"></a> `alignment_provided % default_alignment == 0`。当 `alignment_provided % default_alignment` 等于 `0` 成立时，转到局部返回分支。 [check.py 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L257)

<a id="read-21934884a923b6"></a> `alignment_provided % default_alignment == 0`。当 `alignment_provided % default_alignment` 等于 `0` 成立时，转到局部返回分支。 [check.py 第 264 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L264)

<a id="read-ab1102038d6576"></a> `alignment_provided > default_alignment`。当 `alignment_provided` 大于 `default_alignment` 成立时，拒绝或抛错。 [check.py 第 235 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L235)

<a id="read-edabf276e3b967"></a> `alignment_provided > default_alignment`。当 `alignment_provided` 大于 `default_alignment` 成立时，拒绝或抛错。 [check.py 第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L235)

<a id="read-99209fdf29a304"></a> `alignment_provided > default_alignment`。当 `alignment_provided` 大于 `default_alignment` 成立时，拒绝或抛错。 [check.py 第 242 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L242)

<a id="read-81e0140b9f9814"></a> `all((dim == 1 for dim in shape))`。当 `all((dim == 1 for dim in shape))` 成立时，返回 True。 [protocols.py 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_utils/protocols.py#L99)

<a id="read-0af0e5d3089858"></a> `alpha is not None and alpha.device != a.device`。当 （`alpha` 对象不同于 `None`） 且 （`alpha.device` 不等于 `a.device`） 成立时，拒绝或抛错。 [gemm_bf16_fp4.py 第 53 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L53)

<a id="read-7948731a43a3b4"></a> `alpha.dim() != 1 or alpha.shape[0] != 1`。当 （`alpha.dim()` 不等于 `1`） 或 （`alpha.shape[0]` 不等于 `1`） 成立时，拒绝或抛错。 [gemm_bf16_fp4.py 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L184)

<a id="read-25e6a2d6287d53"></a> `alpha.dtype != torch.float32`。当 `alpha.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [core.py 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L188)

<a id="read-d283fcd289461e"></a> `alpha.dtype != torch.float32`。当 `alpha.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [core.py 第 474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L474)

<a id="read-b0f4fec875bf3f"></a> `alpha.dtype != torch.float32`。当 `alpha.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [gemm_bf16_fp4.py 第 186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L186)

<a id="read-d25626b6ae158d"></a> `alpha.shape != (1,)`。当 `alpha.shape` 不等于 `(1,)` 成立时，拒绝或抛错。 [core.py 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L190)

<a id="read-e009c60d9734bc"></a> `alpha.shape != (1,)`。当 `alpha.shape` 不等于 `(1,)` 成立时，拒绝或抛错。 [core.py 第 476 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L476)

<a id="read-1797b8bb8f4422"></a> `any((_is_fp4_dtype(metadata.get(field)) for field in (<literal>, <literal>)))`。当 `any((_is_fp4_dtype(metadata.get(field)) for field in ('dtype', 'dtype_compute')))` 成立时，返回 True。 [gateway_request.py 第 65 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_request.py#L65)

<a id="read-b1b8cfb3097be9"></a> `any((_is_fp4_dtype(metadata.get(field)) for field in (<literal>, <literal>)))`。当 `any((_is_fp4_dtype(metadata.get(field)) for field in ('dtype', 'dtype_compute')))` 成立时，返回 True。 [native_harness.py 第 112 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L112)

<a id="read-c1400f6c861465"></a> `any((cap.workspace == workspace for cap in self.capabilities.values()))`。当 `any((cap.workspace == workspace for cap in self.capabilities.values()))` 成立时，拒绝或抛错。 [supervisor_runtime.py 第 593 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L593)

<a id="read-ce805052909a65"></a> `any((dim == 0 for dim in shape))`。当 `any((dim == 0 for dim in shape))` 成立时，返回 True。 [protocols.py 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_utils/protocols.py#L95)

<a id="read-65704dc71bd206"></a> `any((not isinstance(item, PreparedSourceArchive) for item in archives))`。当 `any((not isinstance(item, PreparedSourceArchive) for item in archives))` 成立时，拒绝或抛错。 [execution.py 第 110 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/contracts/execution.py#L110)

<a id="read-52643c5acb0358"></a> `any((s is not None for s in (q_scale, k_scale, v_scale, o_scale)))`。当 `any((s is not None for s in (q_scale, k_scale, v_scale, o_scale)))` 成立时，拒绝或抛错。 [prefill.py 第 3462 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3462)

<a id="read-84c7ab4a5e0b89"></a> `arch == NEUTRAL_ARCH or vendor in (want, <literal>, None)`。当 （`arch` 等于 `NEUTRAL_ARCH`） 或 （`vendor` 属于 `(want, 'generic', None)`） 成立时，返回预设值。 [query_wiki.py 第 412 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/query_wiki.py#L412)

<a id="read-60803744b86877"></a> `arch >= 90 and opclass == OpcodeClass.TensorOp and (dtype != DataType.f64)`。当 （`arch` 至少为 `90`） 且 （`opclass` 等于 `OpcodeClass.TensorOp`） 且 （`dtype` 不等于 `DataType.f64`） 成立时，转到局部返回分支。 [library.py 第 474 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/library.py#L474)

<a id="read-634dd9843fa042"></a> `arch in [90, 100, 101, 103] and opclass == OpcodeClass.TensorOp and (dtype != DataType.f64)`。当 （`arch` 属于 `[90, 100, 101, 103]`） 且 （`opclass` 等于 `OpcodeClass.TensorOp`） 且 （`dtype` 不等于 `DataType.f64`） 成立时，转到局部返回分支。 [library.py 第 495 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/library.py#L495)

<a id="read-ac217016d17737"></a> `arch in [90, 100, 101, 103] and opclass == OpcodeClass.TensorOp and (dtype != DataType.f64)`。当 （`arch` 属于 `[90, 100, 101, 103]`） 且 （`opclass` 等于 `OpcodeClass.TensorOp`） 且 （`dtype` 不等于 `DataType.f64`） 成立时，转到局部返回分支。 [library.py 第 495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/library.py#L495)

<a id="read-d052e458305843"></a> `arch[0] < 10`。当 `arch[0]` 小于 `10` 成立时，返回 False。 [core.py 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L110)

<a id="read-ad443f737d85c9"></a> `archive is None or not archive_matches(value, archive)`。当 （`archive` 对象是 `None`） 或 （以下条件不成立（`archive_matches(value, archive)`）） 成立时，拒绝或抛错。 [source_archives.py 第 102 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/source_archives.py#L102)

<a id="read-19e321094a85a1"></a> `archive is not None`。当 `archive` 对象不同于 `None` 成立时，拒绝或抛错。 [source_archives.py 第 109 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/source_archives.py#L109)

<a id="read-6e3159c40f5c1c"></a> `archive_references is None`。当 `archive_references` 对象是 `None` 成立时，拒绝或抛错。 [journal.py 第 3530 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/host/journal.py#L3530)

<a id="read-d403482ed9ca54"></a> `args.D < MIN_BENCHMARK_HEAD_DIM or args.D > max_head_dim or args.D % HEAD_DIM_ALIGNMENT != 0`。当 （`args.D` 小于 `MIN_BENCHMARK_HEAD_DIM`） 或 （`args.D` 大于 `max_head_dim`） 或 （`args.D % HEAD_DIM_ALIGNMENT` 不等于 `0`） 成立时，拒绝或抛错。 [_bench.py 第 487 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L487)

<a id="read-1bd70fe3d7b52e"></a> `args.config_tile_n is None`。当 `args.config_tile_n` 对象是 `None` 成立时，返回 None。 [benchmark_gemm_autotuned.py 第 249 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_autotuned.py#L249)

<a id="read-47a18f0d6d5c63"></a> `args.nheads % args.ngroups != 0`。当 `args.nheads % args.ngroups` 不等于 `0` 成立时，拒绝或抛错。 [mamba.py 第 186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/mamba.py#L186)

<a id="read-ea4f3a0070002b"></a> `args.profile_shape_id not in request[<literal>][<literal>]`。当 `args.profile_shape_id` 不属于 `request['reference']['shapes']` 成立时，拒绝或抛错。 [tool_requests.py 第 223 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/tool_requests.py#L223)

<a id="read-fc2484e397fb6c"></a> `args.routine == <literal>`。当 `args.routine` 等于 `'top_k_mask_logits'` 成立时，转到局部返回分支。 [sampling.py 第 65 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L65)

<a id="read-bc670864f733ad"></a> `args.shape_batch_size is not None and args.shape_batch_size <= 0`。当 （`args.shape_batch_size` 对象不同于 `None`） 且 （`args.shape_batch_size` 不超过 `0`） 成立时，拒绝或抛错。 [sandbox.py 第 2099 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/sandbox.py#L2099)

<a id="read-1c0d6d18d86ca1"></a> `args.state_layout != <literal>`。当 `args.state_layout` 不等于 `'pretranspose'` 成立时，拒绝或抛错。 [gdn.py 第 251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L251)

<a id="read-6aa4822dfd4ac3"></a> `artifact.layout.framework == 'cuda'`。当 `artifact.layout.framework` 等于 `'cuda'` 成立时，返回预设值。 [source_export.py 第 92 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/observability/_internal/source_export.py#L92)

<a id="read-796cd6ecc502ba"></a> `attn_mask is None`。当 `attn_mask` 对象是 `None` 成立时，返回 None。 [_runner_bwd.py 第 156 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L156)

<a id="read-82acba440daccc"></a> `attn_mask is None`。当 `attn_mask` 对象是 `None` 成立时，返回 None。 [functional.py 第 650 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L650)

<a id="read-a9a13108650db4"></a> `attn_mask is None or not attn_mask.requires_grad`。当 （`attn_mask` 对象是 `None`） 或 （以下条件不成立（`attn_mask.requires_grad`）） 成立时，返回预设值。 [_runner_bwd.py 第 584 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L584)

<a id="read-6a697371787645"></a> `attn_mask is not None`。当 `attn_mask` 对象不同于 `None` 成立时，拒绝或抛错。 [attention_ops.py 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/attention_ops.py#L87)

<a id="read-112aba056881bb"></a> `attn_mask is not None`。当 `attn_mask` 对象不同于 `None` 成立时，拒绝或抛错。 [attention_ops.py 第 201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/attention_ops.py#L201)

<a id="read-421780e95dcb4a"></a> `attn_mask is not None`。当 `attn_mask` 对象不同于 `None` 成立时，拒绝或抛错。 [parallel_wrapper.py 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L108)

<a id="read-c4086d26cfd975"></a> `attn_mask is not None and attn_mask.dtype == torch.bool and attn_mask.requires_grad`。当 （`attn_mask` 对象不同于 `None`） 且 （`attn_mask.dtype` 等于 `torch.bool`） 且 （`attn_mask.requires_grad`） 成立时，拒绝或抛错。 [functional.py 第 564 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L564)

<a id="read-2e9cd1ed1b8369"></a> `attn_mask is not None and is_causal`。当 （`attn_mask` 对象不同于 `None`） 且 （`is_causal`） 成立时，拒绝或抛错。 [functional.py 第 560 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L560)

<a id="read-0f44d6bdb72e13"></a> `attn_mask is not None and isinstance(self.forward_meta, CuTeDSLBackend)`。当 （`attn_mask` 对象不同于 `None`） 且 （`isinstance(self.forward_meta, CuTeDSLBackend)`） 成立时，拒绝或抛错。 [functional.py 第 555 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L555)

<a id="read-2136018123e75d"></a> `attn_mask is not None and mask_grad_skip_reason is not None`。当 （`attn_mask` 对象不同于 `None`） 且 （`mask_grad_skip_reason` 对象不同于 `None`） 成立时，转到局部返回分支。 [_runner_bwd.py 第 118 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L118)

<a id="read-c83a4da93b1584"></a> `attn_mask.device != query.device`。当 `attn_mask.device` 不等于 `query.device` 成立时，拒绝或抛错。 [functional.py 第 653 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L653)

<a id="read-305d3318b225b0"></a> `attn_mask.dim() == 3 and attn_mask.size(0) not in (1, batch)`。当 （`attn_mask.dim()` 等于 `3`） 且 （`attn_mask.size(0)` 不属于 `(1, batch)`） 成立时，拒绝或抛错。 [functional.py 第 368 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L368)

<a id="read-18858d4698555b"></a> `attn_mask.dim() not in (2, 3, 4)`。当 `attn_mask.dim()` 不属于 `(2, 3, 4)` 成立时，拒绝或抛错。 [functional.py 第 353 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L353)

<a id="read-5cd6bfd8a96b81"></a> `attn_mask.dtype not in (torch.bool, torch.float32, query.dtype)`。当 `attn_mask.dtype` 不属于 `(torch.bool, torch.float32, query.dtype)` 成立时，拒绝或抛错。 [functional.py 第 658 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L658)

<a id="read-358b78576622ff"></a> `attn_mask.size(-1) not in (1, seqlen_k)`。当 `attn_mask.size(-1)` 不属于 `(1, seqlen_k)` 成立时，拒绝或抛错。 [functional.py 第 363 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L363)

<a id="read-c99c3711d92360"></a> `attn_mask.size(-2) not in (1, seqlen_q)`。当 `attn_mask.size(-2)` 不属于 `(1, seqlen_q)` 成立时，拒绝或抛错。 [functional.py 第 358 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L358)

<a id="read-36407bec3469cb"></a> `attn_mask.size(0) not in (1, batch)`。当 `attn_mask.size(0)` 不属于 `(1, batch)` 成立时，拒绝或抛错。 [functional.py 第 374 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L374)

<a id="read-b77a522117d60e"></a> `attn_mask.size(1) not in (1, nheads_q)`。当 `attn_mask.size(1)` 不属于 `(1, nheads_q)` 成立时，拒绝或抛错。 [functional.py 第 379 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L379)

<a id="read-abea14d1f7055b"></a> `b is not None and b.dtype == torch.int32`。当 （`b` 对象不同于 `None`） 且 （`b.dtype` 等于 `torch.int32`） 成立时，转到局部返回分支。 [gemm.py 第 757 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L757)

<a id="read-32bfc02f62abb6"></a> `b.dtype != torch.float8_e4m3fn`。当 `b.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [deep_gemm.py 第 1407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1407)

<a id="read-0e018ebb03dc97"></a> `b.dtype != torch.float8_e4m3fn`。当 `b.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [deep_gemm.py 第 1520 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1520)

<a id="read-2abe45977b840c"></a> `b.dtype != torch.int32`。当 `b.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [gemm_bf16_fp4.py 第 107 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L107)

<a id="read-a5deb80412f901"></a> `b.dtype != torch.uint8`。当 `b.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [gemm_bf16_fp4.py 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L78)

<a id="read-ce991738c8d5d0"></a> `b.dtype != torch.uint8`。当 `b.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [gemm_bf16_fp4.py 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L169)

<a id="read-2b790688e58ebe"></a> `b.dtype not in (torch.float4_e2m1fn_x2, torch.uint8)`。当 `b.dtype` 不属于 `(torch.float4_e2m1fn_x2, torch.uint8)` 成立时，拒绝或抛错。 [core.py 第 446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L446)

<a id="read-740bf474c89560"></a> `b.dtype not in (torch.float8_e4m3fn, torch.float8_e5m2)`。当 `b.dtype` 不属于 `(torch.float8_e4m3fn, torch.float8_e5m2)` 成立时，拒绝或抛错。 [core.py 第 168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L168)

<a id="read-854d835937a02d"></a> `b.dtype not in (torch.float8_e4m3fn, torch.float8_e5m2)`。当 `b.dtype` 不属于 `(torch.float8_e4m3fn, torch.float8_e5m2)` 成立时，拒绝或抛错。 [core.py 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L303)

<a id="read-1443f1c289c70f"></a> `b.ndim != 3`。当 `b.ndim` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 56 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L56)

<a id="read-275a6ff1c86052"></a> `b.ndim != 3`。当 `b.ndim` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L176)

<a id="read-0df838064b9d2b"></a> `b.ndim != 3`。当 `b.ndim` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L315)

<a id="read-7a1187c7cb775c"></a> `b.ndim != 3`。当 `b.ndim` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 454 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L454)

<a id="read-7d08caece0ff6e"></a> `b_descale.dtype != torch.uint8`。当 `b_descale.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [core.py 第 307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L307)

<a id="read-154e223bbe41f4"></a> `b_descale.ndim != 3`。当 `b_descale.ndim` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 321 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L321)

<a id="read-e10f4fdfec956a"></a> `b_descale.ndim != 3`。当 `b_descale.ndim` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 460 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L460)

<a id="read-b5ec16f1434f4b"></a> `beta.dtype != torch.float32`。当 `beta.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [__init__.py 第 1142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1142)

<a id="read-47ee0a95afdd2c"></a> `beta.shape != gamma.shape`。当 `beta.shape` 不等于 `gamma.shape` 成立时，拒绝或抛错。 [__init__.py 第 1138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1138)

<a id="read-bdf43bd9fc6b67"></a> `bias.dtype != torch.bfloat16`。当 `bias.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [routergemm.py 第 360 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L360)

<a id="read-4888fc5b23118b"></a> `bias.shape[0] != weight.shape[0]`。当 `bias.shape[0]` 不等于 `weight.shape[0]` 成立时，拒绝或抛错。 [routergemm.py 第 356 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L356)

<a id="read-c5c03e01fd487c"></a> `block_quant_group_size <= 0`。当 `block_quant_group_size` 不超过 `0` 成立时，拒绝或抛错。 [allreduce.py 第 788 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L788)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
