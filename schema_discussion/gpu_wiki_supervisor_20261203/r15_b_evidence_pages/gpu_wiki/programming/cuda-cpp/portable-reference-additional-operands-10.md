# PORTABLE · 参考实例与测试条件（10）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-c317ef77030e5d2"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['axes']['num_pages']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L506)

<a id="operand-04b5a27f573e718"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['axes']['num_qo_heads']` 等于 `{'type': 'const', 'value': num_qo_heads}`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L507)

<a id="operand-2aac5108ce9be0f"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['axes']['num_kv_heads']` 等于 `{'type': 'const', 'value': num_kv_heads}`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L508)

<a id="operand-b5021c05bc0356f"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['axes']['head_dim']` 等于 `{'type': 'const', 'value': head_dim}`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L509)

<a id="operand-474891b51e76f0e"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['axes']['page_size']` 等于 `{'type': 'const', 'value': page_size}`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L510)

<a id="operand-b4f332739c5e529"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['inputs']['q']['shape']` 等于 `['batch_size', 'num_qo_heads', 'head_dim']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L513)

<a id="operand-5ab98e0ec09e91a"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['inputs']['k_cache']['shape']` 等于 `['num_pages', 'page_size', 'num_kv_heads', 'head_dim']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L514)

<a id="operand-5ba1d2f0309ac40"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['inputs']['k_cache']['dtype']` 等于 `'bfloat16'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L520)

<a id="operand-dc0c1e539cfaf54"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['outputs']['output']['shape']` 等于 `['batch_size', 'num_qo_heads', 'head_dim']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L523)

<a id="operand-4f1c434e7e25ffb"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['outputs']['output']['dtype']` 等于 `'bfloat16'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L528)

<a id="operand-9a73175ff051452"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['outputs']['lse']['shape']` 等于 `['batch_size', 'num_qo_heads']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L529)

<a id="operand-df08176ddacd362"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['outputs']['lse']['dtype']` 等于 `'float32'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L530)

<a id="operand-0ac2c523eec31f9"></a> `test_usecase_llama31_decode_step`。测试断言要求 `json_file.exists()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L534)

<a id="operand-5c2313da2857141"></a> `test_usecase_llama31_decode_step`。测试断言要求 `on_disk['axes']['num_qo_heads']['value']` 等于 `num_qo_heads`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L536)

<a id="operand-3b96c9d517ade61"></a> `test_usecase_llama31_decode_step`。测试断言要求 `json.loads(json_file.read_text())['axes']['num_qo_heads']['value']` 等于 `32`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L538)

<a id="operand-d3fbfe13c7123fb"></a> `test_usecase_sampling_vocab_discovery`。测试断言要求 `defn['axes']['vocab_size']['type']` 等于 `'const'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L608)

<a id="operand-798630a6584b211"></a> `test_usecase_sampling_vocab_discovery`。测试断言要求 `defn['axes']['vocab_size']['value']` 等于 `vocab_size`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L609)

<a id="operand-6850fffc2ff99c0"></a> `test_usecase_sampling_vocab_discovery`。测试断言要求 `str(vocab_size)` 属于 `defn['name']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L612)

<a id="operand-ef2c2581117e641"></a> `test_usecase_sampling_vocab_discovery`。测试断言要求 `parsed['inputs']['probs']['dtype']` 等于 `'float32'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L616)

<a id="operand-12653185da5d688"></a> `test_usecase_sampling_vocab_discovery`。测试断言要求 `parsed['outputs']['samples']['dtype']` 等于 `'int64'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L617)

<a id="operand-c3aece3da0a5493"></a> `test_vecload_smem_bytes_are_unstaged`。测试断言要求 `op.smem_bytes(_ArgTensor(), (64, 128, 64), (64, 32))` 等于 `EpiSmemBytes(unstaged=128 * 4)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_epi_ops.py#L33)

<a id="operand-a3ee7bef71b2ab8"></a> `test_zip_iterator_of_permutation_iterators`。测试断言要求 `result['value_0']` 等于 `d_values1[indices1].sum()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L119)

<a id="operand-d0a4dde70513857"></a> `test_zip_iterator_of_permutation_iterators`。测试断言要求 `result['value_1']` 等于 `d_values2[indices2].sum()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L120)

<a id="operand-1cdc2708f8dedbf"></a> `xqa`。测试断言要求 `get_compute_capability(torch.device(device='cuda'))[0]` 属于 `[12]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/xqa.py#L311)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-48e870b2a)
