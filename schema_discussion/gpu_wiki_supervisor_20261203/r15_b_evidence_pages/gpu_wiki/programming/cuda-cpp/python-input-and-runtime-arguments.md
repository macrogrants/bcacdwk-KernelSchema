# Python 调用 · 流水、张量和测试实参

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-78bd2b420d032d"></a> `IncludePaths.as_tuple`。返回元组按顺序为 `self.thrust`, `self.cub`, `self.libcudacxx`, `self.cuda`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/cccl/headers/include_paths.py#L25)

<a id="python-f6981c07f021e2"></a> `IteratorBase.children`。返回元组按顺序为 。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_base.py#L97)

<a id="python-4a8ace68598fad"></a> `IteratorBase.kind`。返回元组按顺序为 `type(self).__name__`, `self._value_type`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_base.py#L185)

<a id="python-d322dda971516d"></a> `PermutationIterator.children`。返回元组按顺序为 `self._values`, `self._indices`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_permutation.py#L201)

<a id="python-bc8826910f4304"></a> `PointerIterator.kind`。返回元组按顺序为 `type(self).__name__`, `self._value_type`, `self._cpp_type`, `self._element_size`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_pointer.py#L186)

<a id="python-a58c18570706b3"></a> `ReverseIterator.children`。返回元组按顺序为 `self._underlying`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_reverse.py#L132)

<a id="python-858cc59aa3d4de"></a> `_get_arrays`。返回元组按顺序为 `d_in_keys_array`, `d_out_keys_array`, `d_in_values_array`, `d_out_values_array`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/algorithms/_sort/_sort_common.py#L54)

<a id="python-d11a73d067c0d9"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'orchestration'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L390)

<a id="python-d9aa3c53bbde5e"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'phases'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L318)

<a id="python-3c6fef65280921"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'phases'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L381)

<a id="python-5be6d2fe467cbd"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'reason_codes'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L366)

<a id="python-491610555dacda"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'reconciliation_status'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L380)

<a id="python-c1a1e46df6822c"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'terminal_usage'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L290)

<a id="python-77530b1a382587"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'terminal_usage'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L377)

<a id="python-952f91511a6341"></a> `aggregate_attempt_tokens`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'unattributed'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/telemetry/phase_tokens.py#L393)

<a id="python-e607475e8ad61b"></a> `compose_iterator_states`。返回元组按顺序为 `combined`, `max_alignment`, `offsets`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_base.py#L260)

<a id="python-76cc87c341e5b0"></a> `diff`。返回元组按顺序为 `added`, `removed`, `changed`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/sym_check/diff.py#L53)

<a id="python-a984c6e9a06815"></a> `entry_for`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'measured_on'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/reindex_kernel_wiki.py#L43)

<a id="python-f8ffd7c3c150ca"></a> `filtered_param`。返回元组按顺序为 `rtn_template_args`, `specialized_template_arg_str`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_ir.py#L223)

<a id="python-55f72889fbfa3a"></a> `filtered_param`。返回元组按顺序为 `rtn_template_args`, `specialized_template_arg_str`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_ir.py#L223)

<a id="python-941f4b5089d573"></a> `gate_evidence_tier`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'confidence'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/validate_store.py#L586)

<a id="python-6dc0a1c0a442a6"></a> `gateway_schema`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `kind`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/host/request_feedback.py#L283)

<a id="python-0f19ed3b120467"></a> `main`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `major`，`f'SM{major}{minor}'`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_prefill.py#L213)

<a id="python-cfd80eb5d795fe"></a> `operation_request`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `kind`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/requests.py#L79)

<a id="python-77c4ccc9bd94ca"></a> `parse_model_shape`。返回元组按顺序为 `name`, `spec`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L151)

<a id="python-f1ba7b4aadfc72"></a> `portable_inputs`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `'PROFILE_SHAPE_ID'`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/private_inputs.py#L73)

<a id="python-b579c91bc264aa"></a> `prepare_candidate_manifest`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `framework`，`framework`。 [原调用](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/manifest.py#L10)

<a id="python-ed025b3f1e8ce7"></a> `segment_packbits`。返回元组按顺序为 `y`, `indptr_new`。解包时应保留每项的角色和次序，原位写回由相应函数合同另核。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/packbits.py#L139)

[返回Python 调用 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
