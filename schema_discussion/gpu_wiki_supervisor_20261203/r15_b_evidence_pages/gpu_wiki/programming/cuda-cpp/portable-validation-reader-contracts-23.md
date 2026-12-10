# PORTABLE · 调用与编译的必要条件（23）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-07227ee62f2a1f"></a> `sizeof(variant<short>) == 2 * sizeof(short)`。该模板的必要谓词：`variant<short> 的字节数` 必须等于 `2 * short 的字节数`。 [object_size.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/variant/variant.variant/object_size.pass.cpp#L23)

<a id="read-7854b2a8b7cea4"></a> `sizeof(void*) == 8`。该模板的必要谓词：`void* 的字节数` 必须等于 `8`。 [architecture.compile.pass.cpp 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/macros/architecture.compile.pass.cpp#L31)

<a id="read-5aa93cd820088c"></a> `sizeof...(_Args) > 1`。该模板的必要谓词：`sizeof...(_Args)` 必须大于 `1`。 [is_constructible.h 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__type_traits/is_constructible.h#L129)

<a id="read-4d8eccf06687bb"></a> `sizeof...(_Constants) == _WordCount`。该模板的必要谓词：`sizeof...(_Constants)` 必须等于 `_WordCount`。 [philox_engine.h 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__random/philox_engine.h#L97)

<a id="read-22a7c7d5c45b48"></a> `sizeof...(_Idx) == 2`。该模板的必要谓词：`sizeof...(_Idx)` 必须等于 `2`。 [make_tuple_types.h 第 72 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__tuple_dir/make_tuple_types.h#L72)

<a id="read-42cba3b34cc31f"></a> `skip_softmax_threshold_scale_factor is not None`。当 `skip_softmax_threshold_scale_factor` 对象不同于 `None` 成立时，拒绝或抛错。 [_core.py 第 544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L544)

<a id="read-8eaf0fafb1392b"></a> `skip_softmax_threshold_scale_factor is not None`。当 `skip_softmax_threshold_scale_factor` 对象不同于 `None` 成立时，拒绝或抛错。 [_core.py 第 2784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2784)

<a id="read-7c52ef6397c076"></a> `skip_softmax_threshold_scale_factor is not None`。当 `skip_softmax_threshold_scale_factor` 对象不同于 `None` 成立时，返回预设值。 [_core.py 第 2117 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2117)

<a id="read-34572cdfcce0ac"></a> `skip_softmax_threshold_scale_factor is not None and sparse_mla_top_k != 0`。当 （`skip_softmax_threshold_scale_factor` 对象不同于 `None`） 且 （`sparse_mla_top_k` 不等于 `0`） 成立时，拒绝或抛错。 [_core.py 第 2858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2858)

<a id="read-fd4d5bb048d61e"></a> `sm < 80`。当 `sm` 小于 `80` 成立时，拒绝或抛错。 [__init__.py 第 853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L853)

<a id="read-83067a88d0c212"></a> `sm_count <= 0`。当 `sm_count` 不超过 `0` 成立时，拒绝或抛错。 [green_ctx.py 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/green_ctx.py#L269)

<a id="read-a6d399a5bdccae"></a> `sm_major >= 10`。当 `sm_major` 至少为 `10` 成立时，转到局部返回分支。 [selective_state_update.py 第 62 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/selective_state_update.py#L62)

<a id="read-4cd66844a46159"></a> `sm_major >= 9`。当 `sm_major` 至少为 `9` 成立时，转到局部返回分支。 [selective_state_update.py 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/selective_state_update.py#L64)

<a id="read-91707af0b1d75d"></a> `sm_version < 80`。当 `sm_version` 小于 `80` 成立时，拒绝或抛错。 [__init__.py 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L717)

<a id="read-62c302448c35da"></a> `smem_usage_mainloop > smem_arch`。当 `smem_usage_mainloop` 大于 `smem_arch` 成立时，转到局部返回分支。 [check.py 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L137)

<a id="read-83c34325a005dd"></a> `smem_usage_mainloop > smem_arch`。当 `smem_usage_mainloop` 大于 `smem_arch` 成立时，转到局部返回分支。 [check.py 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L137)

<a id="read-bcf20150826562"></a> `smem_usage_mainloop > smem_arch`。当 `smem_usage_mainloop` 大于 `smem_arch` 成立时，转到局部返回分支。 [check.py 第 135 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L135)

<a id="read-acbefe116a1faa"></a> `sparse_indices.device != query.device`。当 `sparse_indices.device` 不等于 `query.device` 成立时，拒绝或抛错。 [_core.py 第 892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L892)

<a id="read-5162ad06dc007f"></a> `sparse_indices.dtype != torch.int32`。当 `sparse_indices.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [_core.py 第 888 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L888)

<a id="read-d8ea6ece9ce51e"></a> `sparse_indices.ndim != 2`。当 `sparse_indices.ndim` 不等于 `2` 成立时，拒绝或抛错。 [_core.py 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L897)

<a id="read-78c9573c40d32f"></a> `sparse_indices.shape[:-1] != sparse_indices_prefix_shape`。当 `sparse_indices.shape[:-1]` 不等于 `sparse_indices_prefix_shape` 成立时，拒绝或抛错。 [_core.py 第 901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L901)

<a id="read-08389d51aecc06"></a> `spec not in _dtype_name_to_torch`。当 `spec` 不属于 `_dtype_name_to_torch` 成立时，拒绝或抛错。 [bench_ssu_sweep_mtp.py 第 355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_ssu_sweep_mtp.py#L355)

<a id="read-466d6ff971ee42"></a> `spec not in _dtype_name_to_torch`。当 `spec` 不属于 `_dtype_name_to_torch` 成立时，拒绝或抛错。 [bench_ssu_sweep_sol.py 第 467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_ssu_sweep_sol.py#L467)

<a id="read-bc556b8c95c23d"></a> `state_cache_batch_stride < contiguous_batch_stride`。当 `state_cache_batch_stride` 小于 `contiguous_batch_stride` 成立时，拒绝或抛错。 [utils.py 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/utils.py#L111)

<a id="read-a88e25a3ece7b8"></a> `state_layout == <literal>`。当 `state_layout` 等于 `'nontranspose'` 成立时，转到局部返回分支。 [gdn.py 第 602 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L602)

<a id="read-6d0ef3093747da"></a> `state_layout == <literal>`。当 `state_layout` 等于 `'nontranspose'` 成立时，转到局部返回分支。 [gdn.py 第 647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L647)

<a id="read-d92ed99ce89235"></a> `state_scale is not None`。当 `state_scale` 对象不同于 `None` 成立时，拒绝或抛错。 [selective_state_update.py 第 282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/selective_state_update.py#L282)

<a id="read-3c030e96bd1f13"></a> `stride != expected_stride`。当 `stride` 不等于 `expected_stride` 成立时，返回 False。 [protocols.py 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_utils/protocols.py#L109)

<a id="read-4f0236549aa579"></a> `stride != expected_stride`。当 `stride` 不等于 `expected_stride` 成立时，返回 False。 [protocols.py 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_utils/protocols.py#L117)

<a id="read-fcb295b3ab5078"></a> `stride is None`。当 `stride` 对象是 `None` 成立时，转到局部返回分支。 [evt_testbed.py 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/evt/utils/evt_testbed.py#L216)

<a id="read-d3af36f23af4ff"></a> `stride is None`。当 `stride` 对象是 `None` 成立时，转到局部返回分支。 [evt_testbed.py 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/evt/utils/evt_testbed.py#L216)

<a id="read-e43487b4c077ad"></a> `strideMN == (0, 0)`。当 `strideMN` 等于 `(0, 0)` 成立时，返回 True。 [load_nodes.py 第 263 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/load_nodes.py#L263)

<a id="read-60fbb6487dd52e"></a> `strideMN == (0, 0)`。当 `strideMN` 等于 `(0, 0)` 成立时，返回 True。 [store_nodes.py 第 228 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/store_nodes.py#L228)

<a id="read-f245c8d384ff7b"></a> `strideMN == (0, 1)`。当 `strideMN` 等于 `(0, 1)` 成立时，返回 True。 [load_nodes.py 第 164 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/load_nodes.py#L164)

<a id="read-64551608aa475f"></a> `strideMN == (0, 1)`。当 `strideMN` 等于 `(0, 1)` 成立时，返回 True。 [store_nodes.py 第 212 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/store_nodes.py#L212)

<a id="read-26a6af270e0a92"></a> `strideMN == (1, 0)`。当 `strideMN` 等于 `(1, 0)` 成立时，返回 True。 [load_nodes.py 第 204 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/load_nodes.py#L204)

<a id="read-8b75d21e6f36e8"></a> `strideMN == (1, 0)`。当 `strideMN` 等于 `(1, 0)` 成立时，返回 True。 [store_nodes.py 第 196 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/store_nodes.py#L196)

<a id="read-44cfb1ae37d37f"></a> `strideMN[0] == 1 and strideMN[1] != 0 or (strideMN[0] != 0 and strideMN[1] == 1)`。当 （（`strideMN[0]` 等于 `1`） 且 （`strideMN[1]` 不等于 `0`）） 或 （（`strideMN[0]` 不等于 `0`） 且 （`strideMN[1]` 等于 `1`）） 成立时，返回 True。 [load_nodes.py 第 123 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/load_nodes.py#L123)

<a id="read-4baf9e465294be"></a> `strideMN[0] == 1 and strideMN[1] != 0 or (strideMN[0] != 0 and strideMN[1] == 1)`。当 （（`strideMN[0]` 等于 `1`） 且 （`strideMN[1]` 不等于 `0`）） 或 （（`strideMN[0]` 不等于 `0`） 且 （`strideMN[1]` 等于 `1`）） 成立时，返回 True。 [store_nodes.py 第 117 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/store_nodes.py#L117)

<a id="read-c62a0ac54ced54"></a> `stride[0] != 1 or stride[1] != 1`。当 （`stride[0]` 不等于 `1`） 或 （`stride[1]` 不等于 `1`） 成立时，转到局部返回分支。 [conv.py 第 447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L447)

<a id="read-6afe26a4c64aac"></a> `stride[0] != 1 or stride[1] != 1`。当 （`stride[0]` 不等于 `1`） 或 （`stride[1]` 不等于 `1`） 成立时，转到局部返回分支。 [conv.py 第 447 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L447)

<a id="read-c15869235b4993"></a> `stride[0] != 1 or stride[1] != 1`。当 （`stride[0]` 不等于 `1`） 或 （`stride[1]` 不等于 `1`） 成立时，转到局部返回分支。 [conv.py 第 443 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L443)

<a id="read-443d8b2d67b0f9"></a> `stride[0] == 1 and stride[1] == 1`。当 （`stride[0]` 等于 `1`） 且 （`stride[1]` 等于 `1`） 成立时，转到局部返回分支。 [conv.py 第 536 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L536)

<a id="read-28b1e93bfd2ec1"></a> `stride[0] == 1 and stride[1] == 1`。当 （`stride[0]` 等于 `1`） 且 （`stride[1]` 等于 `1`） 成立时，转到局部返回分支。 [conv.py 第 536 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L536)

<a id="read-292bf3184f46a7"></a> `stride[0] == 1 and stride[1] == 1`。当 （`stride[0]` 等于 `1`） 且 （`stride[1]` 等于 `1`） 成立时，转到局部返回分支。 [conv.py 第 532 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L532)

<a id="read-99846c478004ef"></a> `strides is None`。当 `strides` 对象是 `None` 成立时，返回 True。 [protocols.py 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_utils/protocols.py#L90)

<a id="read-85667639cacacc"></a> `suffix.startswith(<literal>) or suffix.startswith(<literal>)`。当 （`suffix.startswith('host_vector')`） 或 （`suffix.startswith('device_vector')`） 成立时，转到局部返回分支。 [gdb-pretty-printers.py 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/scripts/gdb-pretty-printers.py#L169)

<a id="read-dff8cec6b7be9b"></a> `swa_kv_cache.dtype != query.dtype`。当 `swa_kv_cache.dtype` 不等于 `query.dtype` 成立时，拒绝或抛错。 [_core.py 第 931 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L931)

<a id="read-553a636b47b7f6"></a> `swa_kv_cache.dtype != query.dtype`。当 `swa_kv_cache.dtype` 不等于 `query.dtype` 成立时，拒绝或抛错。 [_core.py 第 1068 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1068)

<a id="read-d1862e6d927d8c"></a> `t is None or di >= t.ndim`。当 （`t` 对象是 `None`） 或 （`di` 至少为 `t.ndim`） 成立时，返回 None。 [template.py 第 586 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L586)

<a id="read-1ea6d541c6959a"></a> `t1 != t2`。该模板的必要谓词：`t1` 必须不同于 `t2`。 [eq.pass.cpp 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.rel/eq.pass.cpp#L152)

<a id="read-4632f7fac3eea2"></a> `t_shape[scatter_idx] % world_size != 0`。当 `t_shape[scatter_idx] % world_size` 不等于 `0` 成立时，拒绝或抛错。 [parallel_wrapper.py 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L36)

<a id="read-45b8dd10541cf7"></a> `td.stages <= 0`。当 `td.stages` 不超过 `0` 成立时，转到局部返回分支。 [check.py 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L123)

<a id="read-dfb120f7b2a140"></a> `td.stages <= 0`。当 `td.stages` 不超过 `0` 成立时，转到局部返回分支。 [check.py 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L123)

<a id="read-7f61eb3840fd67"></a> `td.stages <= 0`。当 `td.stages` 不超过 `0` 成立时，转到局部返回分支。 [check.py 第 121 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L121)

<a id="read-3134c5ff51c0ae"></a> `td.stages is None or td.stages == 0`。当 （`td.stages` 对象是 `None`） 或 （`td.stages` 等于 `0`） 成立时，转到局部返回分支。 [check.py 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L112)

<a id="read-0d880be9c57e8e"></a> `td.stages is None or td.stages == 0`。当 （`td.stages` 对象是 `None`） 或 （`td.stages` 等于 `0`） 成立时，转到局部返回分支。 [check.py 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L112)

<a id="read-f676dfb416d357"></a> `td.stages is None or td.stages == 0`。当 （`td.stages` 对象是 `None`） 或 （`td.stages` 等于 `0`） 成立时，转到局部返回分支。 [check.py 第 110 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L110)

<a id="read-48f51a9f21cfdf"></a> `tensor is not None and len(tensor.shape) > 2`。当 （`tensor` 对象不同于 `None`） 且 （`len(tensor.shape)` 大于 `2`） 成立时，转到局部返回分支。 [gemm.py 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/gemm.py#L556)

<a id="read-3e58a4778f8838"></a> `tensor is not None and len(tensor.shape) > 2`。当 （`tensor` 对象不同于 `None`） 且 （`len(tensor.shape)` 大于 `2`） 成立时，转到局部返回分支。 [gemm.py 第 548 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/gemm.py#L548)

<a id="read-ef65f9ff1f7985"></a> `tensor is not None and len(tensor.shape) > 2`。当 （`tensor` 对象不同于 `None`） 且 （`len(tensor.shape)` 大于 `2`） 成立时，转到局部返回分支。 [gemm.py 第 556 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/gemm.py#L556)

<a id="read-abe4c7ec94cb5d"></a> `tensor is not None and tensor.device != input.device`。当 （`tensor` 对象不同于 `None`） 且 （`tensor.device` 不等于 `input.device`） 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 758 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L758)

<a id="read-5dfa7cfb515e5c"></a> `tensor.device != device`。当 `tensor.device` 不等于 `device` 成立时，拒绝或抛错。 [__init__.py 第 934 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L934)

<a id="read-98a27a2f349dd7"></a> `tensor.dtype != torch.bfloat16`。当 `tensor.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [__init__.py 第 882 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L882)

<a id="read-035dbea1d336c2"></a> `tensor.dtype != torch.float32`。当 `tensor.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [__init__.py 第 921 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L921)

<a id="read-531b1550f8924c"></a> `tensor.dtype != torch.float32`。当 `tensor.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [__init__.py 第 932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L932)

<a id="read-b1e723348fb995"></a> `tensor.dtype not in _GPU_STATS_SUPPORTED_DTYPES`。当 `tensor.dtype` 不属于 `_GPU_STATS_SUPPORTED_DTYPES` 成立时，返回 None。 [api_logging.py 第 1852 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1852)

<a id="read-1037490dc25f8a"></a> `tensor.ndim not in (1, 2)`。当 `tensor.ndim` 不属于 `(1, 2)` 成立时，拒绝或抛错。 [__init__.py 第 914 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L914)

<a id="read-a380aefb11cc97"></a> `tensor.ndim not in (2, 3)`。当 `tensor.ndim` 不属于 `(2, 3)` 成立时，拒绝或抛错。 [__init__.py 第 874 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L874)

<a id="read-4e134f112fb23a"></a> `tensor.shape != (1,)`。当 `tensor.shape` 不等于 `(1,)` 成立时，拒绝或抛错。 [__init__.py 第 930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L930)

<a id="read-dc247d694b26d8"></a> `tensor.shape[-1] != hidden_dim`。当 `tensor.shape[-1]` 不等于 `hidden_dim` 成立时，拒绝或抛错。 [__init__.py 第 877 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L877)

<a id="read-525f57aa6d4496"></a> `tensor.shape[-1] != input.shape[2]`。当 `tensor.shape[-1]` 不等于 `input.shape[2]` 成立时，拒绝或抛错。 [__init__.py 第 916 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L916)

<a id="read-b22dd8a32ecd8c"></a> `tensor.stride(-1) != 1`。当 `tensor.stride(-1)` 不等于 `1` 成立时，拒绝或抛错。 [__init__.py 第 894 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L894)

<a id="read-c4d21b7727d4c3"></a> `tensor_layout not in [<literal>, <literal>]`。当 `tensor_layout` 不属于 `['HND', 'NHD']` 成立时，拒绝或抛错。 [attention_ops.py 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/attention_ops.py#L79)

<a id="read-9812403b51d691"></a> `tensor_layout not in [<literal>, <literal>]`。当 `tensor_layout` 不属于 `['HND', 'NHD']` 成立时，拒绝或抛错。 [attention_ops.py 第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/attention_ops.py#L193)

<a id="read-181e2f776f47e7"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 186 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_cppgen/__init__.py#L186)

<a id="read-d36596a20c30db"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 186 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_cppgen/__init__.py#L186)

<a id="read-58f9846b3021e8"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 186 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/__init__.py#L186)

<a id="read-27a5a8814bd97f"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/__init__.py#L186)

<a id="read-ab0b898f4a2d8d"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 186 行](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_cppgen/__init__.py#L186)

<a id="read-8736ecc70e1ec8"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 186 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_cppgen/__init__.py#L186)

<a id="read-f431e3861e5c04"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/__init__.py#L186)

<a id="read-ebf4d8deaae2f6"></a> `this._device_id is not None`。当 `this._device_id` 对象不同于 `None` 成立时，转到局部返回分支。 [__init__.py 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/__init__.py#L163)

<a id="read-dee16fec618834"></a> `tile_m not in [64, 128]`。当 `tile_m` 不属于 `[64, 128]` 成立时，返回 False。 [generate_kernels.py 第 396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L396)

<a id="read-492cf667df3fa2"></a> `tile_n % 32 != 0 or tile_n < 32 or tile_n > 256`。当 （`tile_n % 32` 不等于 `0`） 或 （`tile_n` 小于 `32`） 或 （`tile_n` 大于 `256`） 成立时，返回 False。 [generate_kernels.py 第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L430)

<a id="read-99b9c8b0c61917"></a> `tile_n not in [64, 128, 256] or tile_m != 128`。当 （`tile_n` 不属于 `[64, 128, 256]`） 或 （`tile_m` 不等于 `128`） 成立时，返回 False。 [generate_kernels.py 第 401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L401)

<a id="read-36f0bcabe90c5f"></a> `tile_n not in [64, 128, 256] or tile_m != 128`。当 （`tile_n` 不属于 `[64, 128, 256]`） 或 （`tile_m` 不等于 `128`） 成立时，返回 False。 [generate_kernels.py 第 412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L412)

<a id="read-0ecdd5c40b86d3"></a> `tile_scheduler == cutlass.TileSchedulerType.StreamK and kernel_schedule not in cooperative_kernels`。当 （`tile_scheduler` 等于 `cutlass.TileSchedulerType.StreamK`） 且 （`kernel_schedule` 不属于 `cooperative_kernels`） 成立时，转到局部返回分支。 [check.py 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L223)

<a id="read-d5f6b73fce2079"></a> `tile_scheduler in [TileSchedulerType.Default, TileSchedulerType.Persistent]`。当 `tile_scheduler` 属于 `[TileSchedulerType.Default, TileSchedulerType.Persistent]` 成立时，转到局部返回分支。 [c_types.py 第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/c_types.py#L142)

<a id="read-4e99354810a3ff"></a> `tile_scheduler in [TileSchedulerType.Default, TileSchedulerType.Persistent]`。当 `tile_scheduler` 属于 `[TileSchedulerType.Default, TileSchedulerType.Persistent]` 成立时，转到局部返回分支。 [c_types.py 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/c_types.py#L142)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
