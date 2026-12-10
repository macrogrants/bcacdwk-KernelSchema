# PORTABLE · 参考实例与测试条件（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-923d2f85ff86f84"></a> 测试断言要求 `torch.equal(tensor_D, tensor_D_ref)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L328)

<a id="operand-827986d60746abf"></a> 测试断言要求 `torch.allclose(tensor_D, tensor_D_ref, rtol=0.01)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L330)

<a id="operand-183053e2976c3ca"></a> 测试断言要求 `torch.equal(tensor_D, tensor_D_ref)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L328)

<a id="operand-102b5865f460b72"></a> 测试断言要求 `torch.allclose(tensor_D, tensor_D_ref, rtol=0.01)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L330)

<a id="operand-767f40df3085393"></a> 测试断言要求 `torch.equal(tensor_D, tensor_D_ref)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L328)

<a id="operand-99eb55cc8233eda"></a> 测试断言要求 `torch.allclose(tensor_D, tensor_D_ref, rtol=0.01)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L330)

<a id="operand-1c47fba6f985753"></a> 测试断言要求 （`sys.platform.startswith('linux')`） 或 （`sys.platform.startswith('darwin')`） 或 （`sys.platform.startswith('cygwin')`） 或 （`sys.platform.startswith('freebsd')`） 或 （`sys.platform.startswith('netbsd')`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/filesystem_dynamic_test_helper.py#L6)

<a id="operand-2796549ae648402"></a> 测试断言要求 `torch.cuda.device_count()` 至少为 `world_size`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single.py#L104)

<a id="operand-d528b2ff45d8d75"></a> 测试断言要求 `np.array_equal(got, expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/binary_search/lower_bound_basic.py#L22)

<a id="operand-f674c3b314431fa"></a> 测试断言要求 `np.array_equal(got, expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/binary_search/lower_bound_object.py#L23)

<a id="operand-7a60627e6e6025d"></a> 测试断言要求 `np.array_equal(got, expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/binary_search/upper_bound_basic.py#L22)

<a id="operand-c2ae1ed289af60a"></a> 测试断言要求 `np.array_equal(got, expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/binary_search/upper_bound_object.py#L23)

<a id="operand-2e07d62cb8c64d8"></a> 测试断言要求 `(d_output == expected_output).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/cache_modified_iterator_basic.py#L37)

<a id="operand-f899621caad08b4"></a> 测试断言要求 `(d_output == expected_output).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/constant_iterator_basic.py#L37)

<a id="operand-0347d87ee569b86"></a> 测试断言要求 `(d_output == expected_output).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/counting_iterator_basic.py#L41)

<a id="operand-4868cee286d95ff"></a> 测试断言要求 `np.array_equal(h_out_keys, expected_keys)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/discard_iterator_basic.py#L46)

<a id="operand-d4b8cfe891bc5cb"></a> 测试断言要求 `d_output[0]` 等于 `expected_output`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/permutation_iterator_basic.py#L34)

<a id="operand-8c3f781ab20e8a4"></a> 测试断言要求 `d_output[0]` 等于 `expected_output`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/permutation_iterator_composed.py#L49)

<a id="operand-c92dddb0aa79ae8"></a> 测试断言要求 `np.array_equal(d_values.get(), expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/permutation_iterator_output.py#L45)

<a id="operand-932e9f512daf3bb"></a> 测试断言要求 `d_output[0]` 等于 `expected_output`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/transform_iterator_basic.py#L33)

<a id="operand-f9d04af047edcd3"></a> 测试断言要求 `d_output[0]` 等于 `expected_output`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/transform_iterator_lambda.py#L42)

<a id="operand-7113ac2eb8e5cf0"></a> 测试断言要求 `cp.allclose(d_output, cp.sqrt(cp.sum(d_input)), atol=1e-06)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/transform_output_iterator.py#L44)

<a id="operand-49c029cf943f209"></a> 测试断言要求 `result['index']` 等于 `expected_index`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/zip_iterator_counting.py#L50)

<a id="operand-900d4176469a7ef"></a> 测试断言要求 `result['value']` 等于 `expected_value`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/zip_iterator_counting.py#L51)

<a id="operand-391c22d5db1b359"></a> 测试断言要求 `result['first']` 等于 `expected_first`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/zip_iterator_reduction.py#L53)

<a id="operand-0d46947539173a7"></a> 测试断言要求 `result['second']` 等于 `expected_second`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/iterator/zip_iterator_reduction.py#L54)

<a id="operand-a022a981c2a04ce"></a> 测试断言要求 `result` 等于 `expected_output`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/reduction/min_reduction.py#L34)

<a id="operand-cd295f60ab17b8f"></a> 测试断言要求 `actual` 等于 `expected`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/reduction/minmax_reduction.py#L58)

<a id="operand-44e71d15576793f"></a> 测试断言要求 `actual_result` 等于 `expected_result`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/reduction/reduce_object.py#L41)

<a id="operand-f3230976e9a4226"></a> 测试断言要求 `(d_output == expected_output).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/reduction/sum_custom_reduction.py#L33)

<a id="operand-75302be73980b6f"></a> 测试断言要求 `(d_output == expected_output).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/reduction/sum_reduction.py#L27)

<a id="operand-0414c7476682eb8"></a> 测试断言要求 `(d_output == expected_output).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/reduction/sum_reduction_lambda.py#L30)

<a id="operand-06e68e1f677437a"></a> 测试断言要求 `0.0` 小于 `alpha` 小于 `1.0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/ema_example.py#L38)

<a id="operand-79fa56310d91359"></a> 测试断言要求 `np.allclose(h_ema, d_ema.get())`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/ema_example.py#L96)

<a id="operand-c6f31d9e184239e"></a> 测试断言要求 `np.array_equal(d_output.get(), expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/inclusive_scan_custom.py#L32)

<a id="operand-3eb1d83bf60c517"></a> 测试断言要求 `n + 1` 等于 `logpdf.size`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/logcdf_example.py#L32)

<a id="operand-a43cd6092f95fd1"></a> 测试断言要求 `cp.all(logcdf2[:-1] <= logcdf2[1:])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/logcdf_example.py#L60)

<a id="operand-80ffa498eedec46"></a> 测试断言要求 `float(cp.max(logcdf2))` 不超过 `0.0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/logcdf_example.py#L62)

<a id="operand-d993568a9da4871"></a> 测试断言要求 `q25` 等于 `q25_ref`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/logcdf_example.py#L70)

<a id="operand-9210274586afbc7"></a> 测试断言要求 `q75` 等于 `q75_ref`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/logcdf_example.py#L71)

<a id="operand-29a314fcc3e6f44"></a> 测试断言要求 `np.array_equal(result['value'], expected_prefix)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/scan/segmented_sum.py#L63)

<a id="operand-9d9475f84cce8c8"></a> 测试断言要求 `(d_output == expected_output).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/segmented/segmented_reduce_basic.py#L51)

<a id="operand-4e0a404cc824af2"></a> 测试断言要求 `num_selected` 等于 `4`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_basic.py#L32)

<a id="operand-93e230be7054b90"></a> 测试断言要求 `(result == [2, 4, 6, 8]).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_basic.py#L33)

<a id="operand-872ecd3dfd35430"></a> 测试断言要求 `num_selected` 等于 `5`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_object.py#L53)

<a id="operand-33a87ace63fb5a9"></a> 测试断言要求 `(result == [6, 7, 8, 9, 10]).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_object.py#L54)

<a id="operand-fed7901fcae4706"></a> 测试断言要求 `num_selected` 等于 `4`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_with_iterator.py#L41)

<a id="operand-ce54376dd44c7b4"></a> 测试断言要求 `(result == [25, 36, 49, 64]).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_with_iterator.py#L42)

<a id="operand-3e1f68a4464b719"></a> 测试断言要求 `num_selected` 等于 `50`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_with_side_effect.py#L47)

<a id="operand-2de076661c4b031"></a> 测试断言要求 `num_rejected` 等于 `50`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/select/select_with_side_effect.py#L48)

<a id="operand-c733564519cb7e1"></a> 测试断言要求 `np.array_equal(h_out_keys, expected_keys)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/merge_sort_basic.py#L45)

<a id="operand-4d1890acb94da48"></a> 测试断言要求 `np.array_equal(h_out_values, expected_values)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/merge_sort_basic.py#L46)

<a id="operand-6988f0319441018"></a> 测试断言要求 `np.array_equal(h_out_keys, expected_keys)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/radix_sort_basic.py#L49)

<a id="operand-a6ee7dcf8aeeb2e"></a> 测试断言要求 `np.array_equal(h_out_values, expected_values)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/radix_sort_basic.py#L50)

<a id="operand-ee943146181e43f"></a> 测试断言要求 `np.array_equal(h_out_keys, h_expected_keys)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/radix_sort_buffer.py#L53)

<a id="operand-7de4d7be3225553"></a> 测试断言要求 `np.array_equal(h_out_values, h_expected_values)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/radix_sort_buffer.py#L54)

<a id="operand-461a7bff085b089"></a> 测试断言要求 `np.array_equal(h_out_keys, expected_keys)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/segmented_sort_basic.py#L53)

<a id="operand-6e4abc753ecdda0"></a> 测试断言要求 `np.array_equal(h_out_vals, expected_vals)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/segmented_sort_basic.py#L54)

<a id="operand-172f54da1d1dc30"></a> 测试断言要求 `np.array_equal(h_out_keys, expected_keys)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/segmented_sort_buffer.py#L59)

<a id="operand-7f1b6d8fecddbd9"></a> 测试断言要求 `np.array_equal(h_out_vals, expected_vals)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/sort/segmented_sort_buffer.py#L60)

<a id="operand-12b6d6da3fc8f04"></a> 测试断言要求 `result['id']` 等于 `expected_id`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_reduction.py#L68)

<a id="operand-763ecbb5a5a67b2"></a> 测试断言要求 `result['position']['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_reduction.py#L69)

<a id="operand-8da50a41e379ae5"></a> 测试断言要求 `result['position']['y']` 等于 `expected_y`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_reduction.py#L70)

<a id="operand-9b87a60684001d1"></a> 测试断言要求 `result['value']` 等于 `expected_value`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_tuple_construction.py#L73)

<a id="operand-30aff585fef912a"></a> 测试断言要求 `result['stats']['count']` 等于 `expected_count`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_tuple_construction.py#L74)

<a id="operand-711f5aed0cd9b18"></a> 测试断言要求 `np.isclose(result['stats']['sum'], expected_sum)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_tuple_construction.py#L75)

<a id="operand-c9f9322d480b43b"></a> 测试断言要求 `result['position']['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_zip_iterator.py#L85)

<a id="operand-1aa710144f00963"></a> 测试断言要求 `result['position']['y']` 等于 `expected_y`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_zip_iterator.py#L86)

<a id="operand-ea166bea4ed369c"></a> 测试断言要求 `result['color']['r']` 等于 `expected_r`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_zip_iterator.py#L87)

<a id="operand-f77bc05b1e10350"></a> 测试断言要求 `result['color']['g']` 等于 `expected_g`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_zip_iterator.py#L88)

<a id="operand-825d8c15d97879e"></a> 测试断言要求 `result['color']['b']` 等于 `expected_b`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/nested_struct_zip_iterator.py#L89)

<a id="operand-f2adc2f9708163a"></a> 测试断言要求 `expected['g']` 等于 `d_out.get()['g']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/struct/struct_reduction.py#L46)

<a id="operand-182915dcd2cfc4c"></a> 测试断言要求 `np.array_equal(h_out_keys, expected_keys)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/unique/unique_by_key_basic.py#L48)

<a id="operand-d79f7e38c73c462"></a> 测试断言要求 `np.array_equal(h_out_values, expected_values)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/examples/unique/unique_by_key_basic.py#L49)

<a id="operand-de6d4466afec537"></a> `CTPerftest.__init__`。测试断言要求 `'UCX'` 属于 `self.nixl_agent.get_plugin_list()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/custom_traffic_perftest.py#L145)

<a id="operand-ccfbe42da538bd8"></a> `CTPerftest._check_tp_config`。测试断言要求 `tp.matrix.shape` 等于 `(self.world_size, self.world_size)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/custom_traffic_perftest.py#L310)

<a id="operand-49469a5861fe7c3"></a> `CTPerftest._run_tp`。测试断言要求 `status` 不等于 `'ERR'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/custom_traffic_perftest.py#L266)

<a id="operand-ffb8d24bb5d018d"></a> `CTPerftest._verify_tp`。测试断言要求 `torch.all(full_recv_buf == expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/custom_traffic_perftest.py#L337)

<a id="operand-ebfe4bf7c2cac7c"></a> `CTPerftest._verify_tp`。测试断言要求 `full_recv_buf.size(0)` 等于 `tp.matrix[r][self.my_rank]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/custom_traffic_perftest.py#L340)

<a id="operand-dadf246915fa643"></a> `CTPerftest._wait`。测试断言要求 `state` 不等于 `'ERR'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/custom_traffic_perftest.py#L282)

<a id="operand-1b15521f731a6c2"></a> `CrossEntropyLoss.forward`。测试断言要求 （`input.is_cuda`） 且 （`target.is_cuda`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/losses/cross_entropy.py#L56)

<a id="operand-270473d03ceb917"></a> `DarwinLocalTI.add_cxx_compile_flags`。测试断言要求 `isinstance(sdk_path, str)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/target_info.py#L152)

<a id="operand-60e02c835a329c0"></a> `DarwinLocalTI.get_macosx_version`。测试断言要求 `self.is_host_macosx()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/target_info.py#L96)

<a id="operand-b121ef3055f2070"></a> `DarwinLocalTI.get_sdk_version`。测试断言要求 `self.is_host_macosx()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/target_info.py#L102)

<a id="operand-6d546a2cf500b64"></a> `EpilogueFunctorVisitor.__init__`。测试断言要求 `self.epilogue_stages` 不超过 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/epilogue.py#L82)

<a id="operand-431c621a8ec8398"></a> `EpilogueFunctorVisitor.__init__`。测试断言要求 `self.epilogue_stages` 不超过 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/epilogue.py#L83)

<a id="operand-81c5b27650c0e0f"></a> `EpilogueFunctorVisitor.__init__`。测试断言要求 `self.epilogue_stages` 不超过 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/epilogue.py#L83)

<a id="operand-768e512aaa4c368"></a> `ExpectException.__exit__`。测试断言要求 `self.exception_expected` 等于 `exception_raised`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/utils.py#L63)

<a id="operand-861543fb2b2bee6"></a> `ExpectException.__exit__`。测试断言要求 `exc_message` 等于 `self.message`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/interface/utils.py#L66)

<a id="operand-47506138534f5db"></a> `ExpectException.__exit__`。测试断言要求 `self.exception_expected` 等于 `exception_raised`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/utils.py#L63)

<a id="operand-4ae52fd11347b06"></a> `ExpectException.__exit__`。测试断言要求 `exc_message` 等于 `self.message`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/interface/utils.py#L66)

<a id="operand-104375356257367"></a> `NixlBuffer.__init__`。测试断言要求 `nixl_agent.register_memory(self.reg_descs)` 对象不同于 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/custom_traffic_perftest.py#L82)

<a id="operand-125fd1373f67e2c"></a> `RayAll2AllWorker.__init__`。测试断言要求 `world_size` 不超过 `4`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L20)

<a id="operand-66a017a6bffe6f9"></a> `RayAll2AllWorker.__init__`。测试断言要求 `rank` 小于 `world_size`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L21)

<a id="operand-2d650e0942adeeb"></a> `RayAll2AllWorker.run`。测试断言要求 `input_t` 对象不同于 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L84)

<a id="operand-293989584343310"></a> `ReadElfExtractor.__init__`。测试断言要求 （以下条件不成立（`static_lib`）） 且 （`'RealElf does not yet support static libs'`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/sym_check/extract.py#L138)

<a id="operand-488f1563fd72762"></a> `ReadElfExtractor.get_dynsym_table`。测试断言要求 `start` 不等于 `-1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/sym_check/extract.py#L187)

<a id="operand-33f8c8a74a09ea7"></a> `ReadElfExtractor.process_syms`。测试断言要求 （`len(parts)` 等于 `7`） 或 （`len(parts)` 等于 `8`） 或 （`len(parts)` 等于 `9`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/sym_check/extract.py#L159)

<a id="operand-4a15cbb7c6bb46a"></a> `ReadElfExtractor.process_syms`。测试断言要求 `new_sym['type']` 属于 `['OBJECT', 'FUNC', 'NOTYPE', 'TLS']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/sym_check/extract.py#L168)

<a id="operand-af7e90f807e35d2"></a> `SequentialCTPerftest.__init__`。测试断言要求 `'UCX'` 属于 `self.nixl_agent.get_plugin_list()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/sequential_custom_traffic_perftest.py#L74)

<a id="operand-8a66e25dc8409a3"></a> `_assert_finite`。测试断言要求 `torch.isfinite(t.float()).all()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/reference_utils.py#L59)

<a id="operand-43dde513938c5fe"></a> `_check`。测试断言要求 `template.check(reference_outputs, actual_outputs, **thresholds)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/reference_utils.py#L37)

<a id="operand-ebf132899e0e657"></a> `_check_defn`。测试断言要求 `isinstance(defn, dict)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L33)

<a id="operand-7e68b00f2b25190"></a> `_check_defn`。测试断言要求 `defn['op_type']` 等于 `op_type`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L34)

<a id="operand-16941715f062f7a"></a> `_check_defn`。测试断言要求 （`'name'` 属于 `defn`） 且 （`isinstance(defn['name'], str)`） 且 （`defn['name']`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L35)

<a id="operand-198d2651aa313de"></a> `_check_defn`。测试断言要求 （`'axes'` 属于 `defn`） 且 （`isinstance(defn['axes'], dict)`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L36)

<a id="operand-ceed88dad657bb4"></a> `_check_defn`。测试断言要求 （`'inputs'` 属于 `defn`） 且 （`isinstance(defn['inputs'], dict)`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L37)

<a id="operand-732d4cd68e68f12"></a> `_check_defn`。测试断言要求 （`'outputs'` 属于 `defn`） 且 （`isinstance(defn['outputs'], dict)`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L38)

<a id="operand-4a015bbbfe6158b"></a> `_check_defn`。测试断言要求 `any((fi_api_substr in t for t in defn['tags']))`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L39)

<a id="operand-0dfbb0f41d20112"></a> `_reduce`。测试断言要求 `items_per_thread` 大于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/block/_block_reduce.py#L87)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-48e870b2a)
