# PORTABLE · 输入与测试条件（29）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3dd03979c0d8f"></a> `BatchPrefillWithPagedKVCacheWrapper.__init__`。分支 `backend == 'cudnn'`。断言要求 `kv_layout` 等于 `'NHD'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1670)

<a id="rule-73766879390f7"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'trtllm-gen'`） 且 （（以下条件不成立（`causal`）） 且 （`window_left` 至少为 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2105)

<a id="rule-ab404c260c411"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 `(self.is_cuda_graph_enabled) and (非（self._max_total_num_rows is None）) and (total_num_rows > self._max_total_num_rows)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1996)

<a id="rule-7713df6ff5253"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'trtllm-gen'`） 且 （`logits_soft_cap` 不等于 `0.0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2101)

<a id="rule-3a597c574903a"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self.is_cuda_graph_enabled`） 且 （`batch_size` 不等于 `self._fixed_batch_size`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2004)

<a id="rule-f9d7ef16a1670"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self.is_cuda_graph_enabled`） 且 （`len(paged_kv_indices)` 大于 `len(self._paged_kv_indices_buf)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2012)

<a id="rule-d566aa41b024f"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self.is_cuda_graph_enabled`） 且 （`packed_custom_mask` 对象不同于 `None`） 且 （以下条件不成立（`torch.is_tensor(self._custom_mask_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2028)

<a id="rule-19fe166143b20"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self.is_cuda_graph_enabled`） 且 （`packed_custom_mask` 对象不同于 `None`） 且 （以下条件不成立（`torch.is_tensor(self._mask_indptr_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2032)

<a id="rule-3102b9df47435"></a> `BatchPrefillWithPagedKVCacheWrapper.plan`。分支 `self._backend == 'trtllm-gen'；self._block_tables is None`。断言要求 `self._block_tables` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2123)

<a id="rule-6f02bce140da0"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（self._backend == 'cudnn'）) and (q.size(0) != self._qo_indptr_last)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2357)

<a id="rule-dc78fdd1ae1d9"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不等于 `o_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2375)

<a id="rule-9a96230634951"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cudnn'`） 且 （`q.numel()` 不等于 `self._qo_indptr_last`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2350)

<a id="rule-8f95b2a59b2e9"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。抛出 `ValueError` 的分支条件为 （（`k_cache.dtype` 等于 `torch.uint8`） 或 （`v_cache.dtype` 等于 `torch.uint8`）） 且 （`kv_cache_sf` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2366)

<a id="rule-e43cc4560c7ed"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `self._backend != 'trtllm-gen'`。断言要求 `window_left` 等于 `self._window_left`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2387)

<a id="rule-693b7e0086a17"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `非（self._backend == 'cudnn'）`。断言要求 `self._cached_module` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2562)

<a id="rule-9602907a9e887"></a> `BatchPrefillWithPagedKVCacheWrapper.run`。分支 `非（self._backend == 'cudnn'）；self._backend != 'trtllm-gen'`。断言要求 `self._plan_info` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2487)

<a id="rule-37170ab6f1f36"></a> `BatchPrefillWithRaggedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （`len(kv_indptr_buf)` 不等于 `self._fixed_batch_size + 1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2826)

<a id="rule-a2ddfc02dbc8a"></a> `BatchPrefillWithRaggedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （以下条件不成立（`torch.is_tensor(kv_indptr_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2821)

<a id="rule-0738b0deabc62"></a> `BatchPrefillWithRaggedKVCacheWrapper.__init__`。抛出 `ValueError` 的分支条件为 （`use_cuda_graph`） 且 （以下条件不成立（`torch.is_tensor(qo_indptr_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2817)

<a id="rule-0096ce4d73ed0"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'cute-dsl'`） 且 （`pos_encoding_mode` 不属于 `('NONE', 'ALIBI')`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3140)

<a id="rule-e860e9e205bcd"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'cute-dsl'`） 且 （`self._kv_layout` 等于 `'HND'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3138)

<a id="rule-7d19f578e7082"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'cute-dsl'`） 且 （（`custom_mask` 对象不同于 `None`） 或 （`packed_custom_mask` 对象不同于 `None`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3130)

<a id="rule-b12a0eaf8116a"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'cute-dsl'`） 且 （（`head_dim_vo` 对象不同于 `None`） 且 （`head_dim_vo` 不等于 `head_dim_qk`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3134)

<a id="rule-22bb7b4540b99"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'cute-dsl'`） 且 （（`logits_soft_cap` 对象不同于 `None`） 且 （`logits_soft_cap` 大于 `0`）） 且 （`variant` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3157)

<a id="rule-dfbd0f2398903"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 `(self.is_cuda_graph_enabled) and (非（self._max_total_num_rows is None）) and (total_num_rows > self._max_total_num_rows)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3064)

<a id="rule-5aac0a19cfb91"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 `len(kv_indptr)` 不等于 `batch_size + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3040)

<a id="rule-4d7372e6ab93c"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self.is_cuda_graph_enabled`） 且 （`batch_size` 不等于 `self._fixed_batch_size`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3072)

<a id="rule-b4f68d0ebd1ae"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self.is_cuda_graph_enabled`） 且 （`packed_custom_mask` 对象不同于 `None`） 且 （以下条件不成立（`torch.is_tensor(self._custom_mask_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3082)

<a id="rule-2d73051b3e60c"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self.is_cuda_graph_enabled`） 且 （`packed_custom_mask` 对象不同于 `None`） 且 （以下条件不成立（`torch.is_tensor(self._mask_indptr_buf)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3086)

<a id="rule-7e6aea4b6018b"></a> `BatchPrefillWithRaggedKVCacheWrapper.plan`。分支 `非（self._backend == 'cutlass'）；self._backend not in ('cudnn', 'cute-dsl')`。断言要求 `self._cached_module` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3220)

<a id="rule-e2e05999799fb"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'cute-dsl'`） 且 （`any((s is not None for s in (q_scale, k_scale, v_scale, o_scale)))`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3463)

<a id="rule-0c4dd52e40ddb"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。抛出 `NotImplementedError` 的分支条件为 （`self._backend` 等于 `'cute-dsl'`） 且 （`return_lse`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3459)

<a id="rule-48afcbfcc649f"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（self._backend == 'cudnn'）) and (q.size(0) != self._qo_indptr_last)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3394)

<a id="rule-a735864635674"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。抛出 `ValueError` 的分支条件为 （`self._backend` 等于 `'cudnn'`） 且 （`q.numel()` 不等于 `self._qo_indptr_last`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3387)

<a id="rule-4aae9b650c210"></a> `BatchPrefillWithRaggedKVCacheWrapper.run`。断言要求 `self._cached_module` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3591)

<a id="rule-e08158d0f45d0"></a> `CUDABackend.__post_init__`。断言要求 `self.acc` 属于 `('f16', 'f32')`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L160)

<a id="rule-3747605469fed"></a> `CUDABackend.__post_init__`。断言要求 以下条件不成立（`self.backward`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L159)

<a id="rule-2484530c3ca0b"></a> `CUDAEventProfiler.run_cutlass_profiler`。断言要求 `bytes` 等于 `self.bytes(problem_size, batch_count, beta)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/profiler.py#L151)

<a id="rule-b612b2c74c25c"></a> `CUDAEventProfiler.run_cutlass_profiler`。断言要求 `bytes` 等于 `self.bytes(problem_size, batch_count, beta)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/profiler.py#L162)

<a id="rule-864fc8780d6e7"></a> `CUDAEventProfiler.run_cutlass_profiler`。断言要求 `bytes` 等于 `self.bytes(problem_size, batch_count, beta)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/profiler.py#L162)

<a id="rule-cc65cb5f8ebd7"></a> `CUDAEventProfiler.run_cutlass_profiler`。断言要求 `flops` 等于 `self.flops(problem_size, batch_count, beta)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/profiler.py#L152)

<a id="rule-c4d694d3bb26a"></a> `CUDAEventProfiler.run_cutlass_profiler`。断言要求 `flops` 等于 `self.flops(problem_size, batch_count, beta)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/profiler.py#L163)

<a id="rule-2edf011808cc7"></a> `CUDAEventProfiler.run_cutlass_profiler`。断言要求 `flops` 等于 `self.flops(problem_size, batch_count, beta)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/profiler.py#L163)

<a id="rule-962c6338a5ddd"></a> `CXXCompiler.__init__`。断言要求 （以下条件不成立（`use_modules`）） 或 （`modules_flags` 对象不同于 `None`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L56)

<a id="rule-6c5fa4e218f89"></a> `CXXCompiler.__init__`。断言要求 （以下条件不成立（`use_verify`）） 或 （`verify_flags` 对象不同于 `None`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L53)

<a id="rule-c9dbe288cb3a8"></a> `CXXCompiler.__init__`。断言要求 （以下条件不成立（`use_verify`）） 或 （`verify_supported`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L52)

<a id="rule-10287bb46f43d"></a> `CXXCompiler._basicCmd`。分支 `self.use_verify`。断言要求 `mode` 属于 `[self.CM_Default, self.CM_Compile]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L268)

<a id="rule-c53239a8e2336"></a> `CXXCompiler._basicCmdCl`。分支 `self.use_verify`。断言要求 `mode` 属于 `[self.CM_Default, self.CM_Compile]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L211)

<a id="rule-bd9891da596e4"></a> `CXXCompiler.addCompileFlagIfSupported`。返回 `False` 的分支条件为 `(非（self.hasCompileFlag(flags)）)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L493)

<a id="rule-a21395bdce75c"></a> `CXXCompiler.addCompileFlagIfSupported`。返回 `True` 的分支条件为 `self.hasCompileFlag(flags)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L491)

<a id="rule-cd63cb268feb9"></a> `CXXCompiler.addFlagIfSupported`。返回 `False` 的分支条件为 `(非（self.hasCompileFlag(flags)）)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L482)

<a id="rule-59173d186aa38"></a> `CXXCompiler.addFlagIfSupported`。返回 `True` 的分支条件为 `self.hasCompileFlag(flags)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L480)

<a id="rule-1df4575e75fa8"></a> `CXXCompiler.addWarningFlagIfSupported`。返回 `True` 的分支条件为 `self.hasWarningFlag(flag)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L529)

<a id="rule-d337e192288ef"></a> `CXXCompiler.hasCompileFlag`。返回 `False` 的分支条件为 `err.find('flag is not supported with the configured host compiler')` 不等于 `-1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L470)

<a id="rule-e4ba67e03fa91"></a> `CXXCompiler.hasCompileFlag`。返回 `False` 的分支条件为 `out.find('flag is not supported with the configured host compiler')` 不等于 `-1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L468)

<a id="rule-58247b06e4e4d"></a> `CXXCompiler.hasWarningFlag`。断言要求 `flag.startswith('-W')`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L504)

<a id="rule-e255c29483ad3"></a> `CXXCompiler.hasWarningFlag`。断言要求 `isinstance(flag, str)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L503)

<a id="rule-f9e924c85e200"></a> `CXXCompiler.hasWarningFlag`。断言要求 `rc` 不等于 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L520)

<a id="rule-7fe92e52dc630"></a> `CXXCompiler.hasWarningFlag`。返回 `False` 的分支条件为 `flag` 属于 `err`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L522)

<a id="rule-967dcf8c969c6"></a> `CXXCompiler.useModules`。断言要求 （以下条件不成立（`self.use_modules`）） 或 （`self.modules_flags` 对象不同于 `None`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L90)

<a id="rule-1f5e812bc5adc"></a> `CXXCompiler.useVerify`。断言要求 （以下条件不成立（`self.use_verify`）） 或 （`self.verify_flags` 对象不同于 `None`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/compiler.py#L86)

<a id="rule-4b11653510971"></a> `ChunkDeltaRuleMerge.__init__`。断言要求 `BV % _N_THR` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L128)

<a id="rule-cbc2a93c53ef1"></a> `ChunkDeltaRuleMerge.__init__`。断言要求 `BV // _N_THR` 等于 `_VEC`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L129)

<a id="rule-1ea6e07c6bffc"></a> `ChunkDeltaRuleMerge.__init__`。断言要求 `K % _M_THR` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L127)

<a id="rule-c3872b904a055"></a> `ChunkDeltaRuleMerge.__init__`。断言要求 `K % _N_THR` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L130)

<a id="rule-adbe14953b978"></a> `ChunkDeltaRuleMerge.__init__`。断言要求 `K // _N_THR % _VEC` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L131)

<a id="rule-d9769c3a723bb"></a> `ChunkDeltaRuleMerge.__init__`。断言要求 `V % BV` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L126)

<a id="rule-844d1750e1d74"></a> `ChunkDeltaRulePreScanFused.__init__`。断言要求 （`head_dim_k` 等于 `128`） 且 （`head_dim_v` 等于 `128`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L65)

<a id="rule-589b082a02782"></a> `ChunkDeltaRulePreScanFused._plan_tmem_offsets`。断言要求 `total` 不超过 `SM100_TMEM_CAPACITY_COLS`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L146)

<a id="rule-c5fff59ce0f7a"></a> 测试要求 `imag(add_e)` 等于 `imag(add_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L529)

<a id="rule-9f21cc8407f2e"></a> 测试要求 `imag(add_e)` 等于 `imag(add_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L528)

<a id="rule-764db94f204cd"></a> 测试要求 `imag(add_e)` 等于 `imag(add_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L529)

<a id="rule-dc717e998fa88"></a> 测试要求 `imag(mul_e)` 等于 `imag(mul_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L535)

<a id="rule-cd2df3e63bd97"></a> 测试要求 `imag(mul_e)` 等于 `imag(mul_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L534)

<a id="rule-22aea350305eb"></a> 测试要求 `imag(mul_e)` 等于 `imag(mul_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L535)

<a id="rule-abe7a81e8c9d5"></a> 测试要求 `imag(sub_e)` 等于 `imag(sub_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L532)

<a id="rule-9377925731275"></a> 测试要求 `imag(sub_e)` 等于 `imag(sub_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L531)

<a id="rule-128a203947a76"></a> 测试要求 `imag(sub_e)` 等于 `imag(sub_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L532)

<a id="rule-e3f74aba8c842"></a> 测试要求 `real(add_e)` 等于 `real(add_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L528)

<a id="rule-1f07426984344"></a> 测试要求 `real(add_e)` 等于 `real(add_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L527)

<a id="rule-c97161c474e21"></a> 测试要求 `real(add_e)` 等于 `real(add_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L528)

<a id="rule-dc1f918ab4c88"></a> 测试要求 `real(mul_e)` 等于 `real(mul_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L534)

<a id="rule-a3d9cad63ef3a"></a> 测试要求 `real(mul_e)` 等于 `real(mul_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L533)

<a id="rule-2662eca36b1e9"></a> 测试要求 `real(mul_e)` 等于 `real(mul_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L534)

<a id="rule-61257f9bc1bc7"></a> 测试要求 `real(sub_e)` 等于 `real(sub_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L531)

<a id="rule-e34ebafbcbabb"></a> 测试要求 `real(sub_e)` 等于 `real(sub_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L530)

<a id="rule-6c670f42197d9"></a> 测试要求 `real(sub_e)` 等于 `real(sub_r)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L531)

<a id="rule-5e9e2a6f2454d"></a> 将 `imag(div_e)` 与 `imag(div_r)` 比较，允许的绝对偏差为 `kRange`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L545)

<a id="rule-9df418f8c71a6"></a> 将 `imag(div_e)` 与 `imag(div_r)` 比较，允许的绝对偏差为 `kRange`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L544)

<a id="rule-5447d7be57b8f"></a> 将 `imag(div_e)` 与 `imag(div_r)` 比较，允许的绝对偏差为 `kRange`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L545)

<a id="rule-3e14984b70101"></a> 将 `real(div_e)` 与 `real(div_r)` 比较，允许的绝对偏差为 `kRange`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L544)

<a id="rule-fafa10855479f"></a> 将 `real(div_e)` 与 `real(div_r)` 比较，允许的绝对偏差为 `kRange`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L543)

<a id="rule-b2a68ce3876fd"></a> 将 `real(div_e)` 与 `real(div_r)` 比较，允许的绝对偏差为 `kRange`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L544)

<a id="rule-80e6dba49a35f"></a> `Configuration._configure_clang_cl`。断言要求 `self.cxx_is_clang_cl`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L503)

<a id="rule-99e3358feb3c8"></a> `Configuration._dump_macros_verbose`。断言要求 `isinstance(macros_or_error, dict)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L523)

<a id="rule-85f0ab2629425"></a> `Configuration.can_use_deployment`。返回 `False` 的分支条件为 以下条件不成立（`self.cxx.type.endswith('clang')`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1638)

<a id="rule-e75e8552d3ace"></a> `Configuration.can_use_deployment`。返回 `False` 的分支条件为 以下条件不成立（`self.target_info.is_host_macosx()`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1636)

<a id="rule-1a305a231debd"></a> `Configuration.can_use_deployment`。返回 `False` 的分支条件为 以下条件不成立（`self.target_info.platform()` 等于 `'darwin'`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L1634)

<a id="rule-9cdb4d7e756c1"></a> `Configuration.configure_cxx`。分支 `非（nvrtc is True）；cxx_type is not None`。断言要求 `self.cxx.version` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L437)

<a id="rule-f33a395b4ac2b"></a> `Configuration.configure_cxx`。分支 `非（nvrtc is True）；self.cxx.type == 'nvcc'；self.host_cxx_type is not None`。断言要求 `self.cxx.host_cxx.version` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L471)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
