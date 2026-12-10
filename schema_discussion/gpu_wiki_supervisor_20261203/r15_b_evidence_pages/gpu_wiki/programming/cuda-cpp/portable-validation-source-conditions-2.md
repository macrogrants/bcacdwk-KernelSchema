# PORTABLE · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-abe1343b1b0ff"></a> `gemm_grouped`。断言要求 `cc` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm_grouped.py#L60)

<a id="rule-737a7023f0ef1"></a> `gemm_grouped`。断言要求 `cc` 至少为 `70`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm_grouped.py#L60)

<a id="rule-48e92f3e2c002"></a> `gemm`。断言要求 `np.allclose(tensor_D, tensor_D_ref, atol=1e-05)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/gemm.py#L330)

<a id="rule-afb677def7a2b"></a> `gemm`。断言要求 `np.allclose(tensor_D, tensor_D_ref, atol=1e-05)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/gemm.py#L330)

<a id="rule-8bf7cafa9d9f1"></a> `gemm`。断言要求 `np.allclose(tensor_D, tensor_D_ref, atol=1e-05)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/gemm.py#L330)

<a id="rule-0c2736d3fe1f1"></a> `gemm`。断言要求 `np.allclose(tensor_D, tensor_D_ref, atol=1e-05)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L151)

<a id="rule-73f56cd994f8a"></a> `gemm`。断言要求 `np.allclose(tensor_D, tensor_D_ref, atol=1e-05)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L151)

<a id="rule-9c5d7a128cee0"></a> `gemm_grouped`。断言要求 `np.allclose(tensor_d, tensor_d_ref, rtol=1e-05)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm_grouped.py#L170)

<a id="rule-539f99580575e"></a> `gemm_grouped`。断言要求 `np.allclose(tensor_d, tensor_d_ref, rtol=1e-05)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm_grouped.py#L170)

<a id="rule-5987e840dc3d1"></a> `gemm`。断言要求 `np.array_equal(tensor_D, tensor_D_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/gemm.py#L328)

<a id="rule-28306c11c1fa4"></a> `gemm`。断言要求 `np.array_equal(tensor_D, tensor_D_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/gemm.py#L328)

<a id="rule-b86d6447fbf81"></a> `gemm`。断言要求 `np.array_equal(tensor_D, tensor_D_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/gemm.py#L328)

<a id="rule-6d8e787ab7f1c"></a> `gemm`。断言要求 `np.array_equal(tensor_D, tensor_D_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm.py#L149)

<a id="rule-0e315db6a295c"></a> `gemm`。断言要求 `np.array_equal(tensor_D, tensor_D_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm.py#L149)

<a id="rule-77a425c98f8b6"></a> `gemm_grouped`。断言要求 `np.array_equal(tensor_d, tensor_d_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/gemm_grouped.py#L168)

<a id="rule-558b7dbcb0094"></a> `gemm_grouped`。断言要求 `np.array_equal(tensor_d, tensor_d_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/gemm_grouped.py#L168)

<a id="rule-57696d5470fe8"></a> `conv2d`。断言要求 `torch.allclose(tensor_D, tensor_D_ref, rtol=0.01)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/conv2d.py#L175)

<a id="rule-de1f8bf828ec8"></a> `conv2d`。断言要求 `torch.allclose(tensor_D, tensor_D_ref, rtol=0.01)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/conv2d.py#L175)

<a id="rule-15629ee3525d8"></a> `conv2d`。断言要求 `torch.equal(tensor_D, tensor_D_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/conv2d.py#L173)

<a id="rule-b88643b0cf4e9"></a> `conv2d`。断言要求 `torch.equal(tensor_D, tensor_D_ref)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/conv2d.py#L173)

<a id="rule-f272708690122"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_2d_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L98)

<a id="rule-fca790f7ed45c"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_2d_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L98)

<a id="rule-1d32c15d4d9a7"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_2d_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L98)

<a id="rule-42f94357cc3d3"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_2d_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L116)

<a id="rule-9a0d5e56636e8"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_2d_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L116)

<a id="rule-2fbc6b0010a5b"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_2d_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L116)

<a id="rule-2205b20878fbc"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3d_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L104)

<a id="rule-66aa24bb3ddbf"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3d_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L104)

<a id="rule-3fb07a58ce637"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3d_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L104)

<a id="rule-12174df8acd09"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3d_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L122)

<a id="rule-9cfab29ab3744"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3d_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L122)

<a id="rule-2816bd0f6f2a1"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3d_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L122)

<a id="rule-cbc2c47258d79"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3h_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L110)

<a id="rule-d811a6c17c35e"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3h_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L110)

<a id="rule-0ed72cc3916d1"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3h_d_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L110)

<a id="rule-6534f1e71ff28"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3h_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L128)

<a id="rule-9010151845ba8"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3h_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L128)

<a id="rule-1b1ba82362f35"></a> `CuTe_core / Tuple`。测试要求 `!std::is_empty<tuple_3h_m_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L128)

<a id="rule-a686c143b2622"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L90)

<a id="rule-218fb74816299"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L95)

<a id="rule-120566022a974"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L90)

<a id="rule-f4180b309d867"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L95)

<a id="rule-4a2f864e3f0c1"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(1, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L91)

<a id="rule-738611849b858"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(1, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L91)

<a id="rule-f3d99b6d4b1f5"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L92)

<a id="rule-c89f33d9ed506"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L96)

<a id="rule-ab219106d4b06"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L92)

<a id="rule-60f9152e76d8b"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L96)

<a id="rule-1b507938d2464"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(8, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L93)

<a id="rule-fed4f6c820e35"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(8, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L93)

<a id="rule-275f198d424a1"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L101)

<a id="rule-e80d9e1a93312"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L107)

<a id="rule-963188630c30c"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L113)

<a id="rule-22d18693e89a4"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L119)

<a id="rule-9c0742faa480b"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L125)

<a id="rule-4d1320ad111d0"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L131)

<a id="rule-7b93251d0e22d"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L101)

<a id="rule-9ece77ce48567"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L107)

<a id="rule-308d057ea08ae"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L113)

<a id="rule-77a6be66bcfe8"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L119)

<a id="rule-7cbab909432bf"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L125)

<a id="rule-110a4aeadc55b"></a> `CuTe_core / CompactColMajor_Dynamic`。测试要求 `(compact_col_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L131)

<a id="rule-2c3e6b18dc428"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_2d_d) == make_tuple(_1{},8))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L222)

<a id="rule-888abb4dd2bad"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_2d_d) == make_tuple(_1{},8))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L222)

<a id="rule-24689d2740147"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_2d_d) == make_tuple(_1{},8))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L222)

<a id="rule-802de604b46b5"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_2d_m) == make_tuple(_1{},_8{}))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L229)

<a id="rule-2f119e508ea82"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_2d_m) == make_tuple(_1{},_8{}))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L229)

<a id="rule-117a89eb8b335"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_2d_m) == make_tuple(_1{},_8{}))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L229)

<a id="rule-4e146fc25fbf6"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3d_d) == make_tuple(_1{},8,32))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L224)

<a id="rule-67f0a5cdd1f48"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3d_d) == make_tuple(_1{},8,32))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L224)

<a id="rule-e369d1af6a743"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3d_d) == make_tuple(_1{},8,32))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L224)

<a id="rule-0971bcdff7e2e"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3d_m) == make_tuple(_1{},8,32))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L231)

<a id="rule-008f10292a72b"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3d_m) == make_tuple(_1{},8,32))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L231)

<a id="rule-4e58d16cdef3d"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3d_m) == make_tuple(_1{},8,32))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L231)

<a id="rule-cfbc31a25b40b"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3h_d) == make_tuple(make_tuple(_1{},1),2,16))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L226)

<a id="rule-9c51914476f64"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3h_d) == make_tuple(make_tuple(_1{},1),2,16))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L226)

<a id="rule-ca56c48fd829f"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3h_d) == make_tuple(make_tuple(_1{},1),2,16))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L226)

<a id="rule-dd8fbfb4d4cea"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3h_m) == make_tuple(make_tuple(_1{},1),2,16))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L233)

<a id="rule-5c27339968d55"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3h_m) == make_tuple(make_tuple(_1{},1),2,16))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L233)

<a id="rule-d6f1cefbd8baa"></a> `CuTe_core / Tuple`。测试要求 `(compact_col_major(tuple_3h_m) == make_tuple(make_tuple(_1{},1),2,16))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L233)

<a id="rule-d4d1b34a1ac7c"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L188)

<a id="rule-135e0b5489005"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L193)

<a id="rule-89d129491f689"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L188)

<a id="rule-7ba5c4b117261"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(1) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L193)

<a id="rule-935d3246fb96d"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(1, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L189)

<a id="rule-0bdb3f4602b98"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(1, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L189)

<a id="rule-97236feb0a368"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L190)

<a id="rule-205f520aa4368"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L194)

<a id="rule-4f31896e89e5d"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L190)

<a id="rule-fca564c250a3b"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(8) == 1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L194)

<a id="rule-4f3ecea292e60"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(8, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L191)

<a id="rule-09425071ee594"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(8, 3) == 3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L191)

<a id="rule-70ceac8a1c4db"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L199)

<a id="rule-c0c0f2cbc0c58"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L205)

<a id="rule-ac31568abaee4"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L211)

<a id="rule-ed01bad3ceaea"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L217)

<a id="rule-217f136e510ee"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L223)

<a id="rule-192bacaf23e38"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L229)

<a id="rule-06b7e7161a9c3"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L199)

<a id="rule-1d704710b722c"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L205)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
