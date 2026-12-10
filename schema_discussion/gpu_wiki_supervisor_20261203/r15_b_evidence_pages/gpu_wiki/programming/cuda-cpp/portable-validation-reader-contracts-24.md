# PORTABLE · 调用与编译的必要条件（24）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-7076b656340b0e"></a> `tile_scheduler in [TileSchedulerType.Default, TileSchedulerType.Persistent]`。当 `tile_scheduler` 属于 `[TileSchedulerType.Default, TileSchedulerType.Persistent]` 成立时，转到局部返回分支。 [c_types.py 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/c_types.py#L142)

<a id="read-f9ec71ae687ae3"></a> `topk_group * n_group < topk or topk_group > n_group`。当 （`topk_group * n_group` 小于 `topk`） 或 （`topk_group` 大于 `n_group`） 成立时，拒绝或抛错。 [fused_routing_dsv3.py 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/fused_routing_dsv3.py#L64)

<a id="read-cf6dafe90c2a24"></a> `topk_lens.device != device`。当 `topk_lens.device` 不等于 `device` 成立时，拒绝或抛错。 [_core.py 第 767 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L767)

<a id="read-dd30e12f9c6004"></a> `topk_lens.dtype != torch.int32`。当 `topk_lens.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [_core.py 第 765 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L765)

<a id="read-89f3b07b2202e3"></a> `topk_lens.ndim != 1`。当 `topk_lens.ndim` 不等于 `1` 成立时，拒绝或抛错。 [_core.py 第 769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L769)

<a id="read-44c3bb3df4c670"></a> `torch.cuda.get_device_capability()[0] != 9`。当 `torch.cuda.get_device_capability()[0]` 不等于 `9` 成立时，拒绝或抛错。 [benchmark_gemm_bf16xfp32.py 第 401 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/route_gemm/benchmark_gemm_bf16xfp32.py#L401)

<a id="read-bce962791cdc99"></a> `torch_dtype in _torch_to_nccl`。当 `torch_dtype` 属于 `_torch_to_nccl` 成立时，转到局部返回分支。 [torch.py 第 117 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/torch.py#L117)

<a id="read-d0ffcf0757b183"></a> `torch_dtype in _unsupported_dtypes`。当 `torch_dtype` 属于 `_unsupported_dtypes` 成立时，拒绝或抛错。 [torch.py 第 110 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/torch.py#L110)

<a id="read-2cf12d61f2162e"></a> `torch_dtype is None`。当 `torch_dtype` 对象是 `None` 成立时，拒绝或抛错。 [measure_bandwidth_ceiling.py 第 141 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/measure_bandwidth_ceiling.py#L141)

<a id="read-6e86c7b83b186c"></a> `tuple(block_scale.shape) != expected_shape`。当 `tuple(block_scale.shape)` 不等于 `expected_shape` 成立时，拒绝或抛错。 [__init__.py 第 759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L759)

<a id="read-90df44838aee54"></a> `tuple(block_tables.shape) != expected_block_tables_shape`。当 `tuple(block_tables.shape)` 不等于 `expected_block_tables_shape` 成立时，拒绝或抛错。 [_core.py 第 587 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L587)

<a id="read-2cb71f8eab049e"></a> `tuple(buf.shape) != expected_shape`。当 `tuple(buf.shape)` 不等于 `expected_shape` 成立时，拒绝或抛错。 [__init__.py 第 1681 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1681)

<a id="read-11ebdc60449910"></a> `tuple(comb_res_mix.shape) != outer_shape + (hc, hc)`。当 `tuple(comb_res_mix.shape)` 不等于 `outer_shape + (hc, hc)` 成立时，拒绝或抛错。 [mhc.py 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L67)

<a id="read-175f3e295b768c"></a> `tuple(dot_mix.shape) != expected_dot_shape`。当 `tuple(dot_mix.shape)` 不等于 `expected_dot_shape` 成立时，拒绝或抛错。 [mhc.py 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L270)

<a id="read-bc2ca080f07163"></a> `tuple(dot_mix.shape) != expected_dot_shape`。当 `tuple(dot_mix.shape)` 不等于 `expected_dot_shape` 成立时，拒绝或抛错。 [mhc.py 第 283 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L283)

<a id="read-253b8c09b8c8a6"></a> `tuple(indices.shape) != expected_shape`。当 `tuple(indices.shape)` 不等于 `expected_shape` 成立时，拒绝或抛错。 [_core.py 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L188)

<a id="read-3885329f8dbdcb"></a> `tuple(indices.shape) != expected_shape`。当 `tuple(indices.shape)` 不等于 `expected_shape` 成立时，拒绝或抛错。 [_core.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L196)

<a id="read-13a27bf983cbb8"></a> `tuple(lens.shape) != expected_lens_shape`。当 `tuple(lens.shape)` 不等于 `expected_lens_shape` 成立时，拒绝或抛错。 [_core.py 第 218 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L218)

<a id="read-7e8bfb6f8f2d69"></a> `tuple(lens.shape) != expected_lens_shape`。当 `tuple(lens.shape)` 不等于 `expected_lens_shape` 成立时，拒绝或抛错。 [_core.py 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L226)

<a id="read-0bc890c4e5b188"></a> `tuple(norm_out.shape) != expected_norm_shape`。当 `tuple(norm_out.shape)` 不等于 `expected_norm_shape` 成立时，拒绝或抛错。 [__init__.py 第 1016 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1016)

<a id="read-59bc0d4f754ba4"></a> `tuple(out.shape) != (a.shape[0], n)`。当 `tuple(out.shape)` 不等于 `(a.shape[0], n)` 成立时，拒绝或抛错。 [gemm_bf16_fp4_cudnn.py 第 533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L533)

<a id="read-1a0af1aa03de19"></a> `tuple(out.shape) != expected_shape`。当 `tuple(out.shape)` 不等于 `expected_shape` 成立时，拒绝或抛错。 [__init__.py 第 710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L710)

<a id="read-309963aca57cd4"></a> `tuple(out.shape) != expected_shape`。当 `tuple(out.shape)` 不等于 `expected_shape` 成立时，拒绝或抛错。 [prefill.py 第 3966 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3966)

<a id="read-cfc44523363cba"></a> `tuple(out.shape) != tuple(input.shape)`。当 `tuple(out.shape)` 不等于 `tuple(input.shape)` 成立时，拒绝或抛错。 [__init__.py 第 700 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L700)

<a id="read-3c7b706ceeab07"></a> `tuple(post_layer_mix.shape) not in (outer_shape + (hc,), outer_shape + (hc, 1))`。当 `tuple(post_layer_mix.shape)` 不属于 `(outer_shape + (hc,), outer_shape + (hc, 1))` 成立时，拒绝或抛错。 [mhc.py 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L59)

<a id="read-60c55fac4a3337"></a> `tuple(quant_out.shape) != expected_quant_shape`。当 `tuple(quant_out.shape)` 不等于 `expected_quant_shape` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L699)

<a id="read-7257d5794909bf"></a> `tuple(sf_out.shape) != expected_sf_shape`。当 `tuple(sf_out.shape)` 不等于 `expected_sf_shape` 成立时，拒绝或抛错。 [__init__.py 第 1034 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1034)

<a id="read-f43c72d4a6f8b6"></a> `tuple(sqrsum.shape) != expected_sq_shape`。当 `tuple(sqrsum.shape)` 不等于 `expected_sq_shape` 成立时，拒绝或抛错。 [mhc.py 第 274 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L274)

<a id="read-26d92dccbe7d3f"></a> `tuple(sqrsum.shape) != expected_sq_shape`。当 `tuple(sqrsum.shape)` 不等于 `expected_sq_shape` 成立时，拒绝或抛错。 [mhc.py 第 287 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L287)

<a id="read-f8e5fbc70efb90"></a> `tuple(x.shape) != outer_shape + (hidden_size,)`。当 `tuple(x.shape)` 不等于 `outer_shape + (hidden_size,)` 成立时，拒绝或抛错。 [mhc.py 第 55 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L55)

<a id="read-6e7ee5a0bb7658"></a> `type(self.expose_evaluator_shapes) is not bool`。当 `type(self.expose_evaluator_shapes)` 对象不同于 `bool` 成立时，拒绝或抛错。 [campaign.py 第 174 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/campaign.py#L174)

<a id="read-97d24676b21b22"></a> `type(self.shape_batch_size) is not int or self.shape_batch_size <= 0`。当 （`type(self.shape_batch_size)` 对象不同于 `int`） 或 （`self.shape_batch_size` 不超过 `0`） 成立时，拒绝或抛错。 [campaign.py 第 191 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/campaign.py#L191)

<a id="read-21525fc7ab62ed"></a> `type(self.shape_batch_size) is not int or self.shape_batch_size <= 0`。当 （`type(self.shape_batch_size)` 对象不同于 `int`） 或 （`self.shape_batch_size` 不超过 `0`） 成立时，拒绝或抛错。 [supervisor_runtime.py 第 219 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/supervisor_runtime.py#L219)

<a id="read-d13f1c18b474e1"></a> `type(shape_batch_size) is not int or shape_batch_size < 1`。当 （`type(shape_batch_size)` 对象不同于 `int`） 或 （`shape_batch_size` 小于 `1`） 成立时，拒绝或抛错。 [cli_adapter.py 第 36 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/cli_adapter.py#L36)

<a id="read-853857a5143f1f"></a> `type(shape_batch_size) is not int or shape_batch_size < 1`。当 （`type(shape_batch_size)` 对象不同于 `int`） 或 （`shape_batch_size` 小于 `1`） 成立时，拒绝或抛错。 [gateway_command.py 第 26 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_command.py#L26)

<a id="read-387712e74fdaf1"></a> `unknown_shape_ids`。当 `unknown_shape_ids` 成立时，拒绝或抛错。 [gateway_request.py 第 136 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_request.py#L136)

<a id="read-b9dec2a4c0e090"></a> `unsupported_n is not None and x.shape[-1] == unsupported_n`。当 （`unsupported_n` 对象不同于 `None`） 且 （`x.shape[-1]` 等于 `unsupported_n`） 成立时，拒绝或抛错。 [test_torch_library_op.py 第 54 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L54)

<a id="read-7c3c822d1a0764"></a> `use_custom_mask`。当 `use_custom_mask` 成立时，返回 False。 [utils.py 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L417)

<a id="read-e824af6dd99dae"></a> `use_custom_mask`。当 `use_custom_mask` 成立时，返回 False。 [utils.py 第 463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L463)

<a id="read-a89287ac4013e2"></a> `uses_chunked and is_sm12x_supported(query.device)`。当 （`uses_chunked`） 且 （`is_sm12x_supported(query.device)`） 成立时，拒绝或抛错。 [prefill.py 第 4733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4733)

<a id="read-7a11d0bea70ea6"></a> `ushortseq2::size() == 2`。该模板的必要谓词：`ushortseq2::size()` 必须等于 `2`。 [integer_seq.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/intseq/intseq.intseq/integer_seq.pass.cpp#L43)

<a id="read-a2e43b2fb02fc4"></a> `v.index() == 0`。该模板的必要谓词：`v.index()` 必须等于 `0`。 [index.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/variant.status/index.pass.cpp#L45)

<a id="read-1277e538862ecb"></a> `v.index() == 1`。该模板的必要谓词：`v.index()` 必须等于 `1`。 [index.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/variant.status/index.pass.cpp#L55)

<a id="read-e0223706be0cf3"></a> `value != __ambiguous`。该模板的必要谓词：`value` 必须不同于 `__ambiguous`。 [get.h 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__tuple_dir/get.h#L80)

<a id="read-0edabfcc5ccb1a"></a> `value != __not_found`。该模板的必要谓词：`value` 必须不同于 `__not_found`。 [get.h 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__tuple_dir/get.h#L79)

<a id="read-c2656bf211165e"></a> `value == {<literal>: archive.path, <literal>: archive.entry_point}`。当 `value` 等于 `{'archive': archive.path, 'entry_point': archive.entry_point}` 成立时，返回 True。 [source_archives.py 第 47 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/source_archives.py#L47)

<a id="read-e56d5043ae763a"></a> `value.shape[head_dim] % ulysses_size != 0`。当 `value.shape[head_dim] % ulysses_size` 不等于 `0` 成立时，拒绝或抛错。 [parallel_wrapper.py 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L297)

<a id="read-05f82a13ce8a59"></a> `wd.c_encoding() == 2`。该模板的必要谓词：`wd.c_encoding()` 必须等于 `2`。 [ctor.local_days.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.local_days.pass.cpp#L60)

<a id="read-04f5524ee52e63"></a> `wd.c_encoding() == 2`。该模板的必要谓词：`wd.c_encoding()` 必须等于 `2`。 [ctor.sys_days.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.sys_days.pass.cpp#L60)

<a id="read-335fbcdbfd4748"></a> `wd.c_encoding() == 3`。该模板的必要谓词：`wd.c_encoding()` 必须等于 `3`。 [ctor.local_days.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.local_days.pass.cpp#L52)

<a id="read-34b26a8b732c8f"></a> `wd.c_encoding() == 3`。该模板的必要谓词：`wd.c_encoding()` 必须等于 `3`。 [ctor.sys_days.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.sys_days.pass.cpp#L52)

<a id="read-c31b7ba86a01ca"></a> `wd.c_encoding() == 4`。该模板的必要谓词：`wd.c_encoding()` 必须等于 `4`。 [ctor.local_days.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.local_days.pass.cpp#L44)

<a id="read-8a447a9f5b2eec"></a> `wd.c_encoding() == 4`。该模板的必要谓词：`wd.c_encoding()` 必须等于 `4`。 [ctor.sys_days.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.weekday/time.cal.weekday.members/ctor.sys_days.pass.cpp#L44)

<a id="read-c8d48587834d55"></a> `wdi.month() == February`。该模板的必要谓词：`wdi.month()` 必须等于 `February`。 [month_weekday.pass.cpp 第 61 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_weekday.pass.cpp#L61)

<a id="read-524663b2c6d617"></a> `wdi.month() == February`。该模板的必要谓词：`wdi.month()` 必须等于 `February`。 [month_weekday_last.pass.cpp 第 56 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_weekday_last.pass.cpp#L56)

<a id="read-671147ff61d61a"></a> `wdi.weekday_indexed() == Tuesday[3]`。该模板的必要谓词：`wdi.weekday_indexed()` 必须等于 `Tuesday[3]`。 [month_weekday.pass.cpp 第 62 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_weekday.pass.cpp#L62)

<a id="read-391616df977684"></a> `wdi.weekday_indexed() == Tuesday[3]`。该模板的必要谓词：`wdi.weekday_indexed()` 必须等于 `Tuesday[3]`。 [month_weekday_last.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_weekday_last.pass.cpp#L87)

<a id="read-c97e47dd1fdaad"></a> `wdi.weekday_last() == Tuesday[last]`。该模板的必要谓词：`wdi.weekday_last()` 必须等于 `Tuesday[last]`。 [month_weekday_last.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_weekday_last.pass.cpp#L57)

<a id="read-84934abde0e5b6"></a> `weight.device != input.device`。当 `weight.device` 不等于 `input.device` 成立时，拒绝或抛错。 [__init__.py 第 683 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L683)

<a id="read-564523aa506047"></a> `weight.dtype != torch.bfloat16`。当 `weight.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [__init__.py 第 675 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L675)

<a id="read-ce2e2d821cc1de"></a> `weight.dtype != torch.bfloat16`。当 `weight.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [routergemm.py 第 348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L348)

<a id="read-33c697e91bc0c8"></a> `weight.dtype != torch.uint8`。当 `weight.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [core.py 第 789 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L789)

<a id="read-fce0ec5e59b8ed"></a> `weight.ndim != 1`。当 `weight.ndim` 不等于 `1` 成立时，拒绝或抛错。 [__init__.py 第 681 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L681)

<a id="read-07a2df77b30b5b"></a> `workspace is None or capabilities is None`。当 （`workspace` 对象是 `None`） 或 （`capabilities` 对象是 `None`） 成立时，拒绝或抛错。 [native_abba.py 第 77 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L77)

<a id="read-a18ac81b39c448"></a> `workspace_buffer.device != query.device`。当 `workspace_buffer.device` 不等于 `query.device` 成立时，拒绝或抛错。 [_core.py 第 371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L371)

<a id="read-04bf53344d146a"></a> `workspace_buffer.device != query.device`。当 `workspace_buffer.device` 不等于 `query.device` 成立时，拒绝或抛错。 [_core.py 第 570 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L570)

<a id="read-51c4b5db69e5a7"></a> `x.is_cuda and weight.is_cuda and (bias is None or bias.is_cuda) and dtype_eligible`。当 （`x.is_cuda`） 且 （`weight.is_cuda`） 且 （（`bias` 对象是 `None`） 或 （`bias.is_cuda`）） 且 （`dtype_eligible`） 成立时，转到局部返回分支。 [fused_dense.py 第 129 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/fused_dense.py#L129)

<a id="read-c817b1271497a5"></a> `x.ndim != 2`。当 `x.ndim` 不等于 `2` 成立时，拒绝或抛错。 [utils_fp4.py 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L154)

<a id="read-6152e6f09edf0a"></a> `x.ndim != 2`。当 `x.ndim` 不等于 `2` 成立时，拒绝或抛错。 [utils_fp4.py 第 309 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L309)

<a id="read-cfb0c7d851be25"></a> `x.ndim not in [3, 4]`。当 `x.ndim` 不属于 `[3, 4]` 成立时，拒绝或抛错。 [utils.py 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L90)

<a id="read-4de582da0d8542"></a> `x.ndim not in [4, 5]`。当 `x.ndim` 不属于 `[4, 5]` 成立时，拒绝或抛错。 [utils.py 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L72)

<a id="read-e8993e4b9043f5"></a> `x.shape[0] > 5`。当 `x.shape[0]` 大于 `5` 成立时，转到局部返回分支。 [test_decorators.py 第 414 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_decorators.py#L414)

<a id="read-4361ab8e561a99"></a> `x_in.device != handler.device`。当 `x_in.device` 不等于 `handler.device` 成立时，拒绝或抛错。 [mixed_comm.py 第 1381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1381)

<a id="read-c52ff0b723fd99"></a> `x_in.dtype != handler.dtype`。当 `x_in.dtype` 不等于 `handler.dtype` 成立时，拒绝或抛错。 [mixed_comm.py 第 1379 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1379)

<a id="read-f71f7ea3a848e3"></a> `x_in.ndim < 2`。当 `x_in.ndim` 小于 `2` 成立时，拒绝或抛错。 [mixed_comm.py 第 1377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1377)

<a id="read-f4f0ca84b79a66"></a> `x_in.shape[0] % handler.para_info.dp_size != 0`。当 `x_in.shape[0] % handler.para_info.dp_size` 不等于 `0` 成立时，拒绝或抛错。 [mixed_comm.py 第 1384 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1384)

<a id="read-5fc2f1ff97e57d"></a> `x_out.device != x_in.device`。当 `x_out.device` 不等于 `x_in.device` 成立时，拒绝或抛错。 [mixed_comm.py 第 1391 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1391)

<a id="read-150107426231f2"></a> `x_out.dtype != x_in.dtype`。当 `x_out.dtype` 不等于 `x_in.dtype` 成立时，拒绝或抛错。 [mixed_comm.py 第 1389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1389)

<a id="read-96e1b6bd6b84d5"></a> `x_out.ndim != x_in.ndim`。当 `x_out.ndim` 不等于 `x_in.ndim` 成立时，拒绝或抛错。 [mixed_comm.py 第 1387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1387)

<a id="read-f94a3d8b7660bf"></a> `x_out.shape[0] != x_in.shape[0] * handler.para_info.dp_size`。当 `x_out.shape[0]` 不等于 `x_in.shape[0] * handler.para_info.dp_size` 成立时，拒绝或抛错。 [mixed_comm.py 第 1401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1401)

<a id="read-5d988e7f68655c"></a> `x_out.shape[0] * handler.para_info.dp_size != x_in.shape[0]`。当 `x_out.shape[0] * handler.para_info.dp_size` 不等于 `x_in.shape[0]` 成立时，拒绝或抛错。 [mixed_comm.py 第 1396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1396)

<a id="read-2bd20489fa5f5d"></a> `x_out.shape[1:] != x_in.shape[1:]`。当 `x_out.shape[1:]` 不等于 `x_in.shape[1:]` 成立时，拒绝或抛错。 [mixed_comm.py 第 1393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1393)

<a id="read-b921bf102f2c8f"></a> `year_month_day_last{year{2020}, month_day_last{month{10}}}.day() == day{31}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{10}}}.day()` 必须等于 `day{31}`。 [day.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L42)

<a id="read-48402539fc2bd1"></a> `year_month_day_last{year{2020}, month_day_last{month{11}}}.day() == day{30}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{11}}}.day()` 必须等于 `day{30}`。 [day.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L43)

<a id="read-ee947733e9ea91"></a> `year_month_day_last{year{2020}, month_day_last{month{12}}}.day() == day{31}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{12}}}.day()` 必须等于 `day{31}`。 [day.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L44)

<a id="read-57cfda13225453"></a> `year_month_day_last{year{2020}, month_day_last{month{1}}}.day() == day{31}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{1}}}.day()` 必须等于 `day{31}`。 [day.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L33)

<a id="read-5c58eec36ee8b7"></a> `year_month_day_last{year{2020}, month_day_last{month{2}}}.day() == day{29}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{2}}}.day()` 必须等于 `day{29}`。 [day.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L34)

<a id="read-55e6641b74ebf3"></a> `year_month_day_last{year{2020}, month_day_last{month{3}}}.day() == day{31}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{3}}}.day()` 必须等于 `day{31}`。 [day.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L35)

<a id="read-89e0e21d2d39d3"></a> `year_month_day_last{year{2020}, month_day_last{month{4}}}.day() == day{30}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{4}}}.day()` 必须等于 `day{30}`。 [day.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L36)

<a id="read-902cbfbad03f52"></a> `year_month_day_last{year{2020}, month_day_last{month{5}}}.day() == day{31}`。该模板的必要谓词：`year_month_day_last{year{2020}, month_day_last{month{5}}}.day()` 必须等于 `day{31}`。 [day.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.ymdlast/time.cal.ymdlast.members/day.pass.cpp#L37)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
