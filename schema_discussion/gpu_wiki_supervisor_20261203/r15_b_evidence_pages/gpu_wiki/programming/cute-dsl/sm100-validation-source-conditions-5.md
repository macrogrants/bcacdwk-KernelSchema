# SM100 · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6ec926e38e04a"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L92)

<a id="rule-5a1ef4fe0beef"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L168)

<a id="rule-dd9bb1c4a90fc"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L116)

<a id="rule-6971f5cc5910f"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L116)

<a id="rule-a090bd6cf473b"></a> `test_dense_blockscaled_gemm_prefetch`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L120)

<a id="rule-bb11db5ba9de2"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'a_major, b_major, c_major'` 轮换为 `[('k', 'k', 'n'), ('m', 'n', 'm')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L240)

<a id="rule-3df822ae50a98"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'a_major, b_major, c_major'` 轮换为 `[('k', 'k', 'n'), ('m', 'n', 'm')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L186)

<a id="rule-6f705e9a11677"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'a_major, b_major, c_major'` 轮换为 `[('k', 'k', 'n'), ('m', 'n', 'm')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L186)

<a id="rule-02561a8e29115"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'a_major, b_major, c_major'` 轮换为 `[('k', 'k', 'n'), ('m', 'n', 'm')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L192)

<a id="rule-ea2087f77c8cc"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L236)

<a id="rule-fea2293780d60"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L182)

<a id="rule-1bc10d132d8ba"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L182)

<a id="rule-5b7f9995401c5"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L188)

<a id="rule-b3d89aa5419cf"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 192), (128, 256), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L232)

<a id="rule-b06d32dc6057f"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 192), (128, 256), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L178)

<a id="rule-164ea5d96377b"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 192), (128, 256), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L178)

<a id="rule-9e019a9cc1854"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 192), (128, 256), (256, 64), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L184)

<a id="rule-6d2f5c9d0502c"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L218)

<a id="rule-f9e14970f072e"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L164)

<a id="rule-7441002487b00"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L164)

<a id="rule-ebfed8bd16377"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (64, 64, 32, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L170)

<a id="rule-770f1a6880528"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'prefetch_dist'` 轮换为 `[None, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L243)

<a id="rule-e79a5c34a6da5"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'prefetch_dist'` 轮换为 `[None, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L189)

<a id="rule-2ac42e0d5cc04"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'prefetch_dist'` 轮换为 `[None, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L189)

<a id="rule-5af7b32f011b7"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'prefetch_dist'` 轮换为 `[None, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L195)

<a id="rule-9d9c5f4d4f613"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L231)

<a id="rule-008980176362c"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L177)

<a id="rule-841016e36e259"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L177)

<a id="rule-46be0440356b1"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'sf_vec_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L183)

<a id="rule-160ac0af0d2ae"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L250)

<a id="rule-a0f8671ba9e78"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L196)

<a id="rule-95e50e32a8141"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L196)

<a id="rule-338dfd0277684"></a> `test_dense_blockscaled_gemm_prefetch_L0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L202)

<a id="rule-5312fcc663850"></a> `test_dense_gemm_prefetch`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L80)

<a id="rule-d563d5c991136"></a> `test_dense_gemm_prefetch`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L79)

<a id="rule-a6aa1d20e714c"></a> `test_dense_gemm_prefetch`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L80)

<a id="rule-8dc2e035a5535"></a> `test_dense_gemm_prefetch`。测试把 `'ab_dtype, c_dtype, acc_dtype'` 轮换为 `[(cutlass.Float16, cutlass.Float16, cutlass.Float32), (cutlass.BFloat16, cutlass.BFloat16, cutlass.Float32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L59)

<a id="rule-7be51d5d38141"></a> `test_dense_gemm_prefetch`。测试把 `'ab_dtype, c_dtype, acc_dtype'` 轮换为 `[(cutlass.Float16, cutlass.Float16, cutlass.Float32), (cutlass.BFloat16, cutlass.BFloat16, cutlass.Float32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L58)

<a id="rule-84f6d931a5ba5"></a> `test_dense_gemm_prefetch`。测试把 `'ab_dtype, c_dtype, acc_dtype'` 轮换为 `[(cutlass.Float16, cutlass.Float16, cutlass.Float32), (cutlass.BFloat16, cutlass.BFloat16, cutlass.Float32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L59)

<a id="rule-fdec54ef22ca4"></a> `test_dense_gemm_prefetch`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L81)

<a id="rule-f3c8160aac3a3"></a> `test_dense_gemm_prefetch`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L80)

<a id="rule-8cb0279b1b7d3"></a> `test_dense_gemm_prefetch`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L81)

<a id="rule-a74846d98ac3b"></a> `test_dense_gemm_prefetch`。测试把 `'c_major'` 轮换为 `['n', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L82)

<a id="rule-12f60250b7e6f"></a> `test_dense_gemm_prefetch`。测试把 `'c_major'` 轮换为 `['n', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L81)

<a id="rule-5df2a26836981"></a> `test_dense_gemm_prefetch`。测试把 `'c_major'` 轮换为 `['n', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L82)

<a id="rule-317f0faeca5e3"></a> `test_dense_gemm_prefetch`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L73)

<a id="rule-7dc30755d18bb"></a> `test_dense_gemm_prefetch`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L72)

<a id="rule-23183c51bba9a"></a> `test_dense_gemm_prefetch`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1), (2, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L73)

<a id="rule-8f9e41c438542"></a> `test_dense_gemm_prefetch`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 256), (64, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L66)

<a id="rule-6ad0b8d93f128"></a> `test_dense_gemm_prefetch`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 256), (64, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L65)

<a id="rule-480facc992aed"></a> `test_dense_gemm_prefetch`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 256), (64, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L66)

<a id="rule-cc6825205d319"></a> `test_dense_gemm_prefetch`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (512, 512, 64, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L52)

<a id="rule-eb1714e1cca58"></a> `test_dense_gemm_prefetch`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (512, 512, 64, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L51)

<a id="rule-c184b911177ae"></a> `test_dense_gemm_prefetch`。测试把 `'mnkl'` 轮换为 `[(512, 512, 1024, 1), (512, 512, 64, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L52)

<a id="rule-8cae718a3c280"></a> `test_dense_gemm_prefetch`。测试把 `'prefetch_dist'` 轮换为 `[None, 0, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L91)

<a id="rule-db429efbb9262"></a> `test_dense_gemm_prefetch`。测试把 `'prefetch_dist'` 轮换为 `[None, 0, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L90)

<a id="rule-e6478e1e3b342"></a> `test_dense_gemm_prefetch`。测试把 `'prefetch_dist'` 轮换为 `[None, 0, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L91)

<a id="rule-319731b4daa77"></a> `test_dense_gemm_prefetch`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L99)

<a id="rule-993b1ed732e84"></a> `test_dense_gemm_prefetch`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L98)

<a id="rule-6b5df8062241a"></a> `test_dense_gemm_prefetch`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L99)

<a id="rule-412867ed658d3"></a> `test_dense_gemm_prefetch`。测试把 `'use_2cta_instrs'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L83)

<a id="rule-8eb5f127cd695"></a> `test_dense_gemm_prefetch`。测试把 `'use_2cta_instrs'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L82)

<a id="rule-d63676aa00c1b"></a> `test_dense_gemm_prefetch`。测试把 `'use_2cta_instrs'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L83)

<a id="rule-3fd2fa83a2190"></a> `test_dense_gemm_prefetch`。测试把 `'use_tma_store'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L87)

<a id="rule-38d5cd555f929"></a> `test_dense_gemm_prefetch`。测试把 `'use_tma_store'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L86)

<a id="rule-d23466379e48a"></a> `test_dense_gemm_prefetch`。测试把 `'use_tma_store'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L87)

<a id="rule-e87089b3b6ff2"></a> `test_dense_gemm_prefetch_L0`。测试把 `'a_major, b_major, c_major'` 轮换为 `[('k', 'k', 'n'), ('m', 'n', 'm')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L164)

<a id="rule-e3283820fa2f9"></a> `test_dense_gemm_prefetch_L0`。测试把 `'a_major, b_major, c_major'` 轮换为 `[('k', 'k', 'n'), ('m', 'n', 'm')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L163)

<a id="rule-3858895a90c35"></a> `test_dense_gemm_prefetch_L0`。测试把 `'a_major, b_major, c_major'` 轮换为 `[('k', 'k', 'n'), ('m', 'n', 'm')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L164)

<a id="rule-8949bb3efe06d"></a> `test_dense_gemm_prefetch_L0`。测试把 `'ab_dtype, c_dtype, acc_dtype, tolerance'` 轮换为 `[(cutlass.Float16, cutlass.Float16, cutlass.Float32, 1e-05)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L149)

<a id="rule-c7c71569350c2"></a> `test_dense_gemm_prefetch_L0`。测试把 `'ab_dtype, c_dtype, acc_dtype, tolerance'` 轮换为 `[(cutlass.Float16, cutlass.Float16, cutlass.Float32, 1e-05)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L148)

<a id="rule-3d34d74d826c9"></a> `test_dense_gemm_prefetch_L0`。测试把 `'ab_dtype, c_dtype, acc_dtype, tolerance'` 轮换为 `[(cutlass.Float16, cutlass.Float16, cutlass.Float32, 1e-05)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L149)

<a id="rule-956994c1b4dd7"></a> `test_dense_gemm_prefetch_L0`。测试把 `'cluster_shape_mn, use_2cta_instrs'` 轮换为 `[((1, 1), False), ((2, 1), False), ((2, 2), True), ((2, 2), False)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L155)

<a id="rule-d17fb8f5cae0e"></a> `test_dense_gemm_prefetch_L0`。测试把 `'cluster_shape_mn, use_2cta_instrs'` 轮换为 `[((1, 1), False), ((2, 1), False), ((2, 2), True), ((2, 2), False)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L154)

<a id="rule-82dd8ddb29806"></a> `test_dense_gemm_prefetch_L0`。测试把 `'cluster_shape_mn, use_2cta_instrs'` 轮换为 `[((1, 1), False), ((2, 1), False), ((2, 2), True), ((2, 2), False)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L155)

<a id="rule-0f4ce661022ad"></a> `test_dense_gemm_prefetch_L0`。测试把 `'mnkl, use_tma_store'` 轮换为 `[((256, 256, 1024, 1), False), ((256, 256, 64, 2), True), ((256, 224, 64, 2), True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L140)

<a id="rule-621b886492e7e"></a> `test_dense_gemm_prefetch_L0`。测试把 `'mnkl, use_tma_store'` 轮换为 `[((256, 256, 1024, 1), False), ((256, 256, 64, 2), True), ((256, 224, 64, 2), True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L139)

<a id="rule-c88c757b18ee2"></a> `test_dense_gemm_prefetch_L0`。测试把 `'mnkl, use_tma_store'` 轮换为 `[((256, 256, 1024, 1), False), ((256, 256, 64, 2), True), ((256, 224, 64, 2), True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L140)

<a id="rule-4c7e616e5c68b"></a> `test_dense_gemm_prefetch_L0`。测试把 `'prefetch_dist'` 轮换为 `[None, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L167)

<a id="rule-c40d867ba131d"></a> `test_dense_gemm_prefetch_L0`。测试把 `'prefetch_dist'` 轮换为 `[None, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L166)

<a id="rule-5295d455be484"></a> `test_dense_gemm_prefetch_L0`。测试把 `'prefetch_dist'` 轮换为 `[None, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L167)

<a id="rule-0f7e073208bdd"></a> `test_fp16_gemm_0`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L42)

<a id="rule-5d72d97ca8f0e"></a> `test_fp16_gemm_0`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L36)

<a id="rule-a46233a809f9e"></a> `test_fp16_gemm_0`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L42)

<a id="rule-49f4a6de725a8"></a> `test_fp16_gemm_0`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L36)

<a id="rule-5371cd3182087"></a> `test_fp16_gemm_0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L46)

<a id="rule-911889685ad9a"></a> `test_fp16_gemm_0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L40)

<a id="rule-ca6d44b21e8f6"></a> `test_fp16_gemm_0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L46)

<a id="rule-1267ce96f6c0e"></a> `test_fp16_gemm_0`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L40)

<a id="rule-635bd641c6509"></a> `test_fp16_gemm_1`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L54)

<a id="rule-c2ec4f1d5f18b"></a> `test_fp16_gemm_1`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L48)

<a id="rule-ca01118516c6a"></a> `test_fp16_gemm_1`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L54)

<a id="rule-cbb5ddda8500f"></a> `test_fp16_gemm_1`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L48)

<a id="rule-9edf2c4f33a48"></a> `test_fp16_gemm_1`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L58)

<a id="rule-5aa900bbb5cd1"></a> `test_fp16_gemm_1`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L52)

<a id="rule-eb3f38abbea0f"></a> `test_fp16_gemm_1`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L58)

<a id="rule-3b1434c6789d7"></a> `test_fp16_gemm_1`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L52)

<a id="rule-d89994225b670"></a> `test_fp16_gemm_2`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L67)

<a id="rule-49e7529e198c4"></a> `test_fp16_gemm_2`。测试把 `'mnk'` 轮换为 `[(512, 512, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L66)

<a id="rule-95b87452f5fd6"></a> `test_fp16_gemm_2`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/test/examples/CuTeDSL/sm_100a/test_tutorial_gemm.py#L71)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
