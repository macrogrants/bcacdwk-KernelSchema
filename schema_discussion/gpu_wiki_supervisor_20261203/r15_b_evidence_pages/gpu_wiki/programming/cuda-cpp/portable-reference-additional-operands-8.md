# PORTABLE · 参考实例与测试条件（8）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-1003cb3224c66f9"></a> `test_dict_init_per_field`。测试断言要求 `obj.x` 等于 `42`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L167)

<a id="operand-38036c138c09a5e"></a> `test_dict_init_per_field`。测试断言要求 `obj.inner.a` 等于 `10`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L168)

<a id="operand-0e58232e600467b"></a> `test_dict_init_per_field`。测试断言要求 `np.isclose(obj.inner.b, 3.14)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L169)

<a id="operand-e3a0a939babfe4b"></a> `test_dict_init_with_reduction`。测试断言要求 `result['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L240)

<a id="operand-88899e1c7756c85"></a> `test_dict_init_with_reduction`。测试断言要求 `result['inner']['a']` 等于 `expected_a`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L241)

<a id="operand-57f0e4036349656"></a> `test_dict_init_with_reduction`。测试断言要求 `np.isclose(result['inner']['b'], expected_b)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L242)

<a id="operand-94b02660a91a21e"></a> `test_explicit_backend_does_not_warn`。测试断言要求 `_make(buf, 'fa2')` 等于 `[]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_auto_backend_warning.py#L50)

<a id="operand-d5636e334d4867e"></a> `test_explicit_backend_does_not_warn`。测试断言要求 `_make(buf, 'cutlass')` 等于 `[]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_auto_backend_warning.py#L51)

<a id="operand-d5b586fb8a6f8de"></a> `test_fake_is_noop_under_torch_compile`。测试断言要求 以下条件不成立（`quack.cache.COMPILE_ONLY`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L90)

<a id="operand-483788fc005bcba"></a> `test_fake_is_noop_under_torch_compile`。测试断言要求 `fake_calls` 等于 `[]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L103)

<a id="operand-87944caa3c6aea1"></a> `test_fake_is_noop_under_torch_compile`。测试断言要求 `eager_calls` 等于 `[(37, 262144)]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L107)

<a id="operand-f7bf4255f3190e2"></a> `test_fake_runs_body_when_compile_only`。测试断言要求 `call_log` 等于 `[('fake', (8, 1024))]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L126)

<a id="operand-d32bb68a4d1c0f4"></a> `test_fake_skips_symint_under_compile_only_strict`。测试断言要求 （`all((isinstance(s, int) for s in shape))`） 且 （`isinstance(n, int)`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L235)

<a id="operand-d43c590654b8b8b"></a> `test_fake_skips_symint_under_compile_only_strict._impl`。测试断言要求 以下条件不成立（`isinstance(s, torch.SymInt)`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L204)

<a id="operand-327eec6cbeb6bc7"></a> `test_fake_skips_symint_under_compile_only_strict._impl`。测试断言要求 以下条件不成立（`isinstance(n, torch.SymInt)`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L207)

<a id="operand-97537ca6082f31e"></a> `test_fi_trace_creates_nested_save_dir`。测试断言要求 以下条件不成立（`nested.exists()`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L749)

<a id="operand-bb49b316771f65c"></a> `test_fi_trace_creates_nested_save_dir`。测试断言要求 `nested.exists()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L758)

<a id="operand-f465b54e7cc362f"></a> `test_fi_trace_creates_nested_save_dir`。测试断言要求 `len(files)` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L760)

<a id="operand-8914afff5781349"></a> `test_fi_trace_creates_nested_save_dir`。测试断言要求 `json.loads(files[0].read_text())['name']` 等于 `defn['name']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L761)

<a id="operand-0b561ca80014b30"></a> `test_fi_trace_env_var_writes_json_file`。测试断言要求 `expected_file.exists()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L740)

<a id="operand-3d123ea3a8f3989"></a> `test_fi_trace_env_var_writes_json_file`。测试断言要求 `json.loads(expected_file.read_text())['op_type']` 等于 `'sampling'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L741)

<a id="operand-465f932e14edceb"></a> `test_fi_trace_filename_matches_definition_name`。测试断言要求 `expected_file.exists()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L780)

<a id="operand-e4e9dfc6e325831"></a> `test_fi_trace_filename_matches_definition_name`。测试断言要求 `json.loads(expected_file.read_text())['name']` 等于 `expected_name`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L781)

<a id="operand-ff9826a29437f82"></a> `test_fi_trace_helper_writes_json_file`。测试断言要求 `expected_file.exists()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L720)

<a id="operand-91e9e7d22cc6265"></a> `test_fi_trace_helper_writes_json_file`。测试断言要求 `on_disk['axes']['hidden_size']['value']` 等于 `7168`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L722)

<a id="operand-e30009e0bb9a2ac"></a> `test_fi_trace_writes_json_file`。测试断言要求 `expected_file.exists()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L699)

<a id="operand-f4afad62c36cb57"></a> `test_fi_trace_writes_json_file`。测试断言要求 `on_disk` 等于 `defn`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L702)

<a id="operand-04a98c54efae33f"></a> `test_fleet_init_calls_update_memory_and_connect`。测试断言要求 `len(fake_buffer_cls.instances)` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L145)

<a id="operand-abc337c85ca5bb8"></a> `test_fleet_init_calls_update_memory_and_connect`。测试断言要求 `'update_memory_buffers'` 属于 `methods`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L149)

<a id="operand-9d4f5bf0f2131a2"></a> `test_fleet_init_calls_update_memory_and_connect`。测试断言要求 `'connect_ranks'` 属于 `methods`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L150)

<a id="operand-eb0340dd985fa7c"></a> `test_fleet_init_calls_update_memory_and_connect`。测试断言要求 `umb[1]` 等于 `4`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L153)

<a id="operand-87e135ca8d0520f"></a> `test_fleet_init_calls_update_memory_and_connect`。测试断言要求 `umb[2]` 等于 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L154)

<a id="operand-6b0e346594f4231"></a> `test_fleet_init_calls_update_memory_and_connect`。测试断言要求 `umb[3]` 大于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L155)

<a id="operand-2599f7f1437aefd"></a> `test_fleet_init_calls_update_memory_and_connect`。测试断言要求 `cr[1]` 等于 `[0, 1, 2, 3]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L158)

<a id="operand-9a74c3d16f56347"></a> `test_forward_call_order`。测试断言要求 `log` 等于 `['fleet_init', 'create_handle', 'dispatch', 'combine', 'complete']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/test_layer_single_gpu.py#L84)

<a id="operand-8cd94b0a6ac611c"></a> `test_from_torch_calls_create`。测试断言要求 `nd.shape` 等于 `(32, 4096)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L93)

<a id="operand-df3ba7ccec6f4ea"></a> `test_from_torch_calls_create`。测试断言要求 `nd.dtype` 对象是 `torch.bfloat16`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L94)

<a id="operand-b9d00ea14954b97"></a> `test_from_torch_calls_create`。测试断言要求 `nd.tag` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L95)

<a id="operand-c16c978ad175145"></a> `test_from_torch_calls_create`。测试断言要求 以下条件不成立（`nd._owns`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L96)

<a id="operand-96a6fc93016a567"></a> `test_from_torch_calls_create`。测试断言要求 `len(fake_nccl_lib._calls['ncclEpTensorCreate'])` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L98)

<a id="operand-f3d5c2555c2f76f"></a> `test_from_torch_calls_create`。测试断言要求 `args[0].value` 等于 `51966`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L101)

<a id="operand-ba9e6bbd7e6e862"></a> `test_from_torch_calls_create`。测试断言要求 `args[2]` 等于 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L103)

<a id="operand-4a8a8b6fc70f82e"></a> `test_from_torch_calls_create`。测试断言要求 `args[3]` 等于 `9`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L104)

<a id="operand-1e0ea808a31d7a3"></a> `test_from_torch_calls_create`。测试断言要求 `args[4]` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L105)

<a id="operand-e70aeb4e49bca1d"></a> `test_from_torch_calls_create`。测试断言要求 `args[6:11]` 等于 `(32, 4096, 0, 0, 0)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nccl_ep/test_ndtensor.py#L107)

<a id="operand-1c859e92c0970c5"></a> `test_fused_add_rmsnorm_fi_trace`。测试断言要求 `defn['axes']['hidden_size']['value']` 等于 `5120`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L215)

<a id="operand-adaa7bb8825a481"></a> `test_fused_add_rmsnorm_fi_trace`。测试断言要求 `'residual'` 属于 `defn['inputs']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L216)

<a id="operand-29a73dfefd03db5"></a> `test_fused_add_rmsnorm_fi_trace`。测试断言要求 `'residual'` 属于 `defn['outputs']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L217)

<a id="operand-a999dcf163e849d"></a> `test_gdn_decode_fi_trace`。测试断言要求 `axes['seq_len']['value']` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L420)

<a id="operand-b4daa31e12b2288"></a> `test_gdn_decode_fi_trace`。测试断言要求 `axes['num_q_heads']['value']` 等于 `H`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L421)

<a id="operand-cbbd335a504cc02"></a> `test_gdn_decode_fi_trace`。测试断言要求 `axes['num_v_heads']['value']` 等于 `HV`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L422)

<a id="operand-ba1ba053d1b228f"></a> `test_gdn_decode_fi_trace`。测试断言要求 `axes['head_size']['value']` 等于 `K`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L423)

<a id="operand-6442cf6de0bfbf9"></a> `test_gdn_decode_fi_trace`。测试断言要求 `axes['batch_size']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L424)

<a id="operand-e23fe26f0d9ff96"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 `mm_bf16_trace.check([ref], [torch.tensor([1.0, 0.05])])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L138)

<a id="operand-a2d575fa31acb60"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`mm_bf16_trace.check([ref], [torch.tensor([0.0, 1.0])])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L139)

<a id="operand-cce5383aef92bd5"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 `mm_mxfp8_trace.check([ref], [torch.tensor([1.0, 0.6])])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L141)

<a id="operand-d64e4cf9de974af"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`mm_mxfp8_trace.check([ref], [torch.tensor([1.0, 0.7])])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L142)

<a id="operand-a5818ec608c23dd"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 `mm_fp4_trace.check([ref], [torch.tensor([1.0, 0.2])])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L144)

<a id="operand-2c97c3d6d632f8c"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`mm_fp4_trace.check([ref], [torch.tensor([1.0, 0.3])])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L145)

<a id="operand-bc8bff209a9d684"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 `bmm_mxfp8_trace.check([ref], [torch.tensor([1.0, 0.45])])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L147)

<a id="operand-bbad08822683ed7"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`bmm_mxfp8_trace.check([ref], [torch.tensor([1.0, 0.6])])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L148)

<a id="operand-9fd8c3893c15ef6"></a> `test_gen_fused_moe_symlink_race_condition`。测试断言要求 `all(results)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_gen_module_symlink_race_condition.py#L112)

<a id="operand-9576ba979c0d438"></a> `test_get_available_cubin_files`。测试断言要求 `len(available_cubin_files)` 等于 `3`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L236)

<a id="operand-10b29f757de1804"></a> `test_get_available_cubin_files`。测试断言要求 `actual_cubin_files` 等于 `expected_gemm_cubin_files`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L240)

<a id="operand-7490cbe13fca278"></a> `test_get_available_cubin_files`。测试断言要求 `expected_file` 属于 `available_cubin_files`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L246)

<a id="operand-2fd0eb024856e45"></a> `test_get_available_cubin_files_non_200_response`。测试断言要求 `available_cubin_files` 等于 `()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L262)

<a id="operand-650b76bd1a6c8a2"></a> `test_get_available_cubin_files_non_200_response`。测试断言要求 `available_cubin_files` 等于 `()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L270)

<a id="operand-2b5705cf952c6dc"></a> `test_get_available_cubin_files_non_200_response`。测试断言要求 `available_cubin_files` 等于 `()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L278)

<a id="operand-92e0a12ca419890"></a> `test_get_subdir_file_list`。测试断言要求 `any((expected_file_path in url for url in cubin_file_paths))`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L379)

<a id="operand-a0c8e2bdcdb041e"></a> `test_get_subdir_file_list`。测试断言要求 `any((expected_file_path in url for url in cubin_file_paths))`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L387)

<a id="operand-472b7e73a538104"></a> `test_get_subdir_file_list`。测试断言要求 `any((expected_file_path in url for url in cubin_file_paths))`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L395)

<a id="operand-a147ba659a66941"></a> `test_get_subdir_file_list`。测试断言要求 `any((expected_file_path in url for url in cubin_file_paths))`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L401)

<a id="operand-4c4f0103411d1f6"></a> `test_get_subdir_file_list`。测试断言要求 `len(meta_info_headers)` 等于 `3`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L413)

<a id="operand-48ad18b54296672"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `axes['num_qo_heads']['value']` 等于 `num_qo_heads`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L318)

<a id="operand-2bd662bbb7c9938"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `axes['num_kv_heads']['value']` 等于 `num_kv_heads`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L319)

<a id="operand-a862d345bbef848"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `axes['head_dim']['value']` 等于 `head_dim`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L320)

<a id="operand-c8b03d506b74c36"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `axes['page_size']['value']` 等于 `page_size`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L321)

<a id="operand-df5e2fb32fab23d"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `axes['batch_size']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L322)

<a id="operand-37da4614f9a412e"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `axes['num_pages']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L323)

<a id="operand-1ff0cd42ac854cf"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `'k_cache'` 属于 `defn['inputs']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L325)

<a id="operand-d0db0fe4bd32075"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `'v_cache'` 属于 `defn['inputs']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L326)

<a id="operand-c566b33954441cd"></a> `test_gqa_paged_decode_fi_trace`。测试断言要求 `defn['inputs']['k_cache']['shape']` 等于 `['num_pages', 'page_size', 'num_kv_heads', 'head_dim']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L327)

<a id="operand-1dda1aeb9e506dd"></a> `test_gqa_ragged_prefill_fi_trace`。测试断言要求 `axes['num_qo_heads']['value']` 等于 `num_qo_heads`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L356)

<a id="operand-656fef00415448e"></a> `test_gqa_ragged_prefill_fi_trace`。测试断言要求 `axes['num_kv_heads']['value']` 等于 `num_kv_heads`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L357)

<a id="operand-c61e982e9086803"></a> `test_gqa_ragged_prefill_fi_trace`。测试断言要求 `axes['head_dim']['value']` 等于 `head_dim`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L358)

<a id="operand-41950113072e028"></a> `test_gqa_ragged_prefill_fi_trace`。测试断言要求 `axes['total_q']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L359)

<a id="operand-341c2ff97b967b1"></a> `test_gqa_ragged_prefill_fi_trace`。测试断言要求 `axes['total_kv']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L360)

<a id="operand-eab11c9089a2431"></a> `test_gqa_ragged_prefill_fi_trace`。测试断言要求 `'constraints'` 属于 `defn`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L362)

<a id="operand-975b6ffc2bedcdf"></a> `test_has_symint_unit`。测试断言要求 `isinstance(sym, torch.SymInt)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L144)

<a id="operand-4e50ee52c0cbe52"></a> `test_has_symint_unit`。测试断言要求 `_has_symint(sym)` 对象是 `True`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L147)

<a id="operand-8cdc55a1be5a52d"></a> `test_has_symint_unit`。测试断言要求 `_has_symint(7)` 对象是 `False`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L148)

<a id="operand-90106f190a791e1"></a> `test_has_symint_unit`。测试断言要求 `_has_symint((1, 2, sym))` 对象是 `True`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L151)

<a id="operand-de73476226e3f66"></a> `test_has_symint_unit`。测试断言要求 `_has_symint([1, [2, [sym]]])` 对象是 `True`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L152)

<a id="operand-29d338b9ac04044"></a> `test_has_symint_unit`。测试断言要求 `_has_symint({'a': 1, 'b': {'c': sym}})` 对象是 `True`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L153)

<a id="operand-3ed62873c188aab"></a> `test_has_symint_unit`。测试断言要求 `_has_symint((1, 2, 3))` 对象是 `False`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L154)

<a id="operand-e2a4670995efc66"></a> `test_has_symint_unit`。测试断言要求 `_has_symint(t)` 对象是 `False`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L158)

<a id="operand-7c83d2a243bdc26"></a> `test_has_symint_unit`。测试断言要求 `_has_symint({'x': t, 'n': sym})` 对象是 `True`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L161)

<a id="operand-b3f0480dcdaa6e8"></a> `test_has_symint_unit`。测试断言要求 `_has_symint({'x': t, 'n': 5})` 对象是 `False`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_torch_library_op.py#L162)

<a id="operand-3121c534c741585"></a> `test_large_num_segments_nonuniform_segment_sizes_uniform_input`。测试断言要求 `res.size` 等于 `num_segments`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L205)

<a id="operand-681309e26765bce"></a> `test_large_num_segments_uniform_segment_sizes_nonuniform_input`。测试断言要求 `res.size` 等于 `num_segments`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L144)

<a id="operand-791b87a63d5b0f8"></a> `test_list_modules_cmd_mocked`。测试断言要求 `'Available compilation modules:'` 属于 `out`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds_gpu.py#L143)

<a id="operand-194c5385257f1a2"></a> `test_list_modules_cmd_with_module_name`。测试断言要求 `'not found'` 属于 `out`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds_gpu.py#L181)

<a id="operand-d65ac5253ae39fa"></a> `test_locale`。测试断言要求 `loc` 对象不同于 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/target_info.py#L52)

<a id="operand-d6464075cf6ecf5"></a> `test_mixed_tuple_and_direct_construction`。测试断言要求 `result['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L378)

<a id="operand-cb6cbb15ed36ae5"></a> `test_mixed_tuple_and_direct_construction`。测试断言要求 `result['inner1']['a']` 等于 `expected_a`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L379)

<a id="operand-67141cfe53c00af"></a> `test_mixed_tuple_and_direct_construction`。测试断言要求 `result['inner1']['b']` 等于 `expected_b`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L380)

<a id="operand-5dbec1a84ba6a29"></a> `test_mixed_tuple_and_direct_construction`。测试断言要求 `np.isclose(result['inner2']['c'], expected_c)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L381)

<a id="operand-4e5606183e4335c"></a> `test_mixed_tuple_and_direct_construction`。测试断言要求 `np.isclose(result['inner2']['d'], expected_d)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L382)

<a id="operand-599a634830016be"></a> `test_mla_paged_fi_trace`。测试断言要求 `axes['num_qo_heads']['value']` 等于 `num_qo_heads`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L390)

<a id="operand-8b8b6e4fe3f73ed"></a> `test_mla_paged_fi_trace`。测试断言要求 `axes['head_dim_ckv']['value']` 等于 `head_dim_ckv`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L391)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-48e870b2a)
