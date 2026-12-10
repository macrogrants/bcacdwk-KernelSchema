# PORTABLE · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d4fd2312bed20"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3h_d, tuple_3h_d) == 73` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L209)

<a id="rule-94048a06ac4a8"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3h_d, tuple_3h_d) == 73` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L209)

<a id="rule-fcec532a3bfa4"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3h_d, tuple_3h_d) == 73` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L209)

<a id="rule-69e6509eee784"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3h_m, tuple_3h_m) == 73` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L212)

<a id="rule-718e1f51e942a"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3h_m, tuple_3h_m) == 73` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L212)

<a id="rule-fdcdb91433294"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3h_m, tuple_3h_m) == 73` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L212)

<a id="rule-ad838dac9396a"></a> `TensorView / int4`。测试要求 `int(tensor.host_view().at({m, n})) == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L256)

<a id="rule-7e4d361118ac4"></a> `TensorView / uint4`。测试要求 `int(tensor.host_view().at({m, n})) == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L282)

<a id="rule-699e6937cfbcb"></a> `TensorView / int4`。测试要求 `int(tensor.host_view().at({m, n})) == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L256)

<a id="rule-127bbad22acb4"></a> `TensorView / uint4`。测试要求 `int(tensor.host_view().at({m, n})) == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L282)

<a id="rule-121a1f1d32e7a"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L96)

<a id="rule-a3b0259b01b88"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L96)

<a id="rule-e5ffeac1dcf1d"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L96)

<a id="rule-1c6461e113c39"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L114)

<a id="rule-0a19ea1035479"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L114)

<a id="rule-0339e8b1b4d19"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L114)

<a id="rule-e8e7f6e7b70c2"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L78)

<a id="rule-f05e3d9364efd"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L78)

<a id="rule-af791656f1246"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_2d_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L78)

<a id="rule-0e04cd6a582d9"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L102)

<a id="rule-ffacf25b2b63a"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L102)

<a id="rule-918d556e08c70"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L102)

<a id="rule-0e2f6dd903ea6"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L120)

<a id="rule-3b3ff13212105"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L120)

<a id="rule-f5e45687b35a5"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L120)

<a id="rule-dc8d5a1c1c9c9"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L84)

<a id="rule-e6a6ad6b7c356"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L84)

<a id="rule-84cfc1310d70e"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3d_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L84)

<a id="rule-894f7b88b1378"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L108)

<a id="rule-51dfe5391e2b8"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L108)

<a id="rule-ee01ed61a6e84"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_d_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L108)

<a id="rule-237c556d36acf"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L126)

<a id="rule-c4a88efc01a34"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L126)

<a id="rule-80a6b56b42e87"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_m_type>::value == false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L126)

<a id="rule-82ec436efea56"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L90)

<a id="rule-09e6336da27a1"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L90)

<a id="rule-43b2a7e22ab8b"></a> `CuTe_core / Tuple`。测试要求 `is_static<tuple_3h_s_type>::value == true` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L90)

<a id="rule-fc2ec04a0a9cf"></a> 测试要求 `layoutA == layout<0>(layoutR)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_product.cpp#L50)

<a id="rule-95b11902f6892"></a> 测试要求 `layoutA == layout<0>(layoutR)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_product.cpp#L50)

<a id="rule-cb65c272c836e"></a> 测试要求 `layoutR(i) < layoutR(j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/domain_distribute.cpp#L62)

<a id="rule-d2c5514643e84"></a> 测试要求 `layoutR(i) < layoutR(j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/domain_distribute.cpp#L62)

<a id="rule-e7fb56c911875"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_2d_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L168)

<a id="rule-e446d5afd4549"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_2d_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L168)

<a id="rule-1dfd08d991523"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_2d_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L168)

<a id="rule-21e9f1e5508fa"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_2d_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L175)

<a id="rule-b31a7a091b31a"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_2d_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L175)

<a id="rule-5a30c8a9386be"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_2d_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L175)

<a id="rule-941d1f18d467c"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3d_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L170)

<a id="rule-3e68ff4ede06a"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3d_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L170)

<a id="rule-29496d3dfa57a"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3d_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L170)

<a id="rule-f28acf31ad50d"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3d_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L177)

<a id="rule-c29f2c1a9b038"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3d_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L177)

<a id="rule-2264e27d1efe2"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3d_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L177)

<a id="rule-c69e706a89322"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3h_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L172)

<a id="rule-43361acc34b35"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3h_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L172)

<a id="rule-9f0442092447f"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3h_d) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L172)

<a id="rule-d4d689fea3fa5"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3h_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L179)

<a id="rule-eca75f496c54c"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3h_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L179)

<a id="rule-19a9456e4b2bc"></a> `CuTe_core / Tuple`。测试要求 `max(tuple_3h_m) == 8` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L179)

<a id="rule-5d9b18ba354aa"></a> 测试要求 `max_abs_diff < 0.001f && mean_abs_diff < 0.001f` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/rms_norm.cu#L113)

<a id="rule-660d70fbc901d"></a> 测试要求 `max_abs_diff < 0.001f && mean_abs_diff < 0.001f` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/rms_norm.cu#L113)

<a id="rule-6eda854ff272b"></a> `bfloat16_t / host_round`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L204)

<a id="rule-0bfc79fd0e7b1"></a> `bfloat16_t / host_round`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L204)

<a id="rule-3578f672ec235"></a> `Matrix / elementwise_add`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L71)

<a id="rule-6b31c11ef10ea"></a> `Matrix / elementwise_multiply`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L103)

<a id="rule-3f06ea658e564"></a> `Matrix / product_4x4_overloads`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L146)

<a id="rule-0d11ccd3f8096"></a> `Matrix / product_4x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L191)

<a id="rule-9dd6e4dbf8275"></a> `Matrix / elementwise_add`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L71)

<a id="rule-9c399198a6152"></a> `Matrix / elementwise_multiply`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L103)

<a id="rule-8184afdfa5729"></a> `Matrix / product_4x4_overloads`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L146)

<a id="rule-98fed619f402f"></a> `Matrix / product_4x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L191)

<a id="rule-6f59005e6d6bb"></a> `tfloat32_t / host_round_nearest`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L122)

<a id="rule-bb3da8376ac6d"></a> `tfloat32_t / host_round_nearest`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L122)

<a id="rule-47053de17bc40"></a> `Epilogue_threadblock_epilogue / planar_complex_f32_f32_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L129)

<a id="rule-9384f54e105c0"></a> `Epilogue_threadblock_epilogue / planar_complex_f16_f32_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L198)

<a id="rule-337df72a154ea"></a> `Epilogue_threadblock_epilogue / planar_complex_f16_f16_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L267)

<a id="rule-31325be48efa0"></a> `Epilogue_threadblock_epilogue / planar_complex_f32_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L351)

<a id="rule-b9f8dc444e034"></a> `Epilogue_threadblock_epilogue / planar_complex_simt_f32_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L428)

<a id="rule-af32a2d7c6b8a"></a> `Epilogue_threadblock_epilogue / planar_complex_simt_f64_64x64_16x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L507)

<a id="rule-a6af0d7f7b93c"></a> `Epilogue_threadblock_epilogue / planar_complex_f32_f32_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L129)

<a id="rule-a73101fa9aeed"></a> `Epilogue_threadblock_epilogue / planar_complex_f16_f32_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L198)

<a id="rule-35e17348fe2b3"></a> `Epilogue_threadblock_epilogue / planar_complex_f16_f16_tensor_op_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L267)

<a id="rule-4ba8be70d8ac3"></a> `Epilogue_threadblock_epilogue / planar_complex_f32_f32_volta_tensor_op_64x64_32x32x4`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L351)

<a id="rule-3599ccd17f341"></a> `Epilogue_threadblock_epilogue / planar_complex_simt_f32_64x64_32x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L428)

<a id="rule-e17d7ebf21e35"></a> `Epilogue_threadblock_epilogue / planar_complex_simt_f64_64x64_16x32x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L507)

<a id="rule-b901ffad73169"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L127)

<a id="rule-76994c020e355"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L200)

<a id="rule-9a035044ab8a3"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L273)

<a id="rule-5aeb45b3784e1"></a> `SM50_Epilogue_threadblock_epilogue / simt_f32_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L346)

<a id="rule-fdac1b2270b21"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L425)

<a id="rule-dd3726fb4b8a1"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L498)

<a id="rule-891d16e847e3f"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_64x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L571)

<a id="rule-be5b0e1d0a15f"></a> `SM50_Epilogue_threadblock_epilogue / simt_f64_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L644)

<a id="rule-3885f91263e62"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f32_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L722)

<a id="rule-72d43f8f0b641"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f32_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L796)

<a id="rule-f0279693a2e2f"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f32_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L868)

<a id="rule-0c4475d1fbcce"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f64_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L947)

<a id="rule-f6d3c13ff7b27"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f64_32x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L1021)

<a id="rule-3692653ee49c0"></a> `SM50_Epilogue_threadblock_epilogue / simt_complex_f64_128x128_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L1093)

<a id="rule-f2094cf0d96f2"></a> `SM50_Epilogue_threadblock_epilogue / simt_quaternion_f32_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L1171)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
