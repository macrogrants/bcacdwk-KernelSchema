# PORTABLE primitives · 复合类型与条件选择（13）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-4444298cb0a539a"></a> `::test_kernel`。调用判定 `test_constexpr` 的结果须为真。 [原特化第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L271)

<a id="pred-35da22669fd02e8"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D, D>(1, 1))), unsigned(0), IntConfig<o, o, t, t>(0)`）。 [原特化第 198 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L198)

<a id="pred-5e118adb8e19545"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D, D>(1, 1))), unsigned(0), IntConfig<t, o, o, t>(0)`）。 [原特化第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L210)

<a id="pred-1b9520ed7076500"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), 0, 0`）。 [原特化第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L171)

<a id="pred-d45cffae2c2908a"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<unsigned char, D>(1))), IntType(0)`）。 [原特化第 181 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L181)

<a id="pred-ec824c513af7969"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<unsigned, D>(1))), IntType(0)`）。 [原特化第 177 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L177)

<a id="pred-096aa9a2c90d749"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D, D>(1, 1))), unsigned(0), IntConfig<o, t, o, t>(0)`。 [原特化第 206 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L206)

<a id="pred-50b7ea68df82d40"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D, D>(1, 1))), unsigned(0), IntConfig<o, t, t, t>(0)`。 [原特化第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L202)

<a id="pred-7a7a14c08d4da42"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D, D>(1, 1))), unsigned(0), IntConfig<t, o, t, o>(0)`。 [原特化第 214 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L214)

<a id="pred-e28db573256c379"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D, D>(1, 1))), unsigned(0), IntType(0)`。 [原特化第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L191)

<a id="pred-73fd634cbea78e7"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), 0`。 [原特化第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L169)

<a id="pred-d89de50e547c175"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), IntType(0)`。 [原特化第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L175)

<a id="pred-13934b2a68867ec"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS() 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<unsigned char, D, D>(1, 1))), int(0), size_t(0)`。 [原特化第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L187)

<a id="pred-ebb0aac1b33eae3"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS()，条件分支 (cuda::std::is_same_v<Layout, cuda::std::layout_left>) 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), array{IntConfig<o, o, t, t>(0)}`）。 [原特化第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L224)

<a id="pred-78287934123cc36"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS()，条件分支 (cuda::std::is_same_v<Layout, cuda::std::layout_left>) 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), array{IntConfig<o, t, t, t>(0)}`）。 [原特化第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L227)

<a id="pred-f8159e5c9840e8c"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS()，条件分支 (cuda::std::is_same_v<Layout, cuda::std::layout_left>) 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), array{IntConfig<t, o, o, t>(0)}`）。 [原特化第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L230)

<a id="pred-7c5a9f5526092b2"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS()，条件分支 (cuda::std::is_same_v<Layout, cuda::std::layout_left>) 生效时，排除以下情形（调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), array{IntConfig<t, t, o, t>(0)}`）。 [原特化第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L233)

<a id="pred-23f8afd62c451c9"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS()，条件分支 (cuda::std::is_same_v<Layout, cuda::std::layout_left>) 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), array{IntConfig<t, o, t, o>(0)}`。 [原特化第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L236)

<a id="pred-8d157322d917b93"></a> `::test_layout`。编译分支 _CCCL_HAS_MULTIARG_OPERATOR_BRACKETS()，条件分支 (cuda::std::is_same_v<Layout, cuda::std::layout_left>) 生效时，调用判定 `check_operator_constraints` 的结果须为真；判定实参 `cuda::shared_memory_mdspan(data, construct_mapping(Layout(), extents<int, D>(1))), array{IntConfig<t, t, t, t>(0)}`。 [原特化第 239 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L239)

<a id="pred-b0bbb8e95e9f5a8"></a> `::test_mdspan_types`。排除以下情形（编译期类型判定 `check_mdspan_ctor_implicit` 必须对 `MDS, H, Idxs...` 成立）。 [原特化第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_integers.pass.cpp#L84)


<a id="pred-bfab9c6de5d51ed"></a> `::test_mdspan_types`。排除以下情形（编译期类型判定 `check_mdspan_ctor_implicit` 必须对 `MDS, H, Idxs...` 成立）。 [原特化第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_integers.pass.cpp#L83)

<a id="pred-6b66f0fda891cec"></a> `::test_mdspan_types`。排除以下情形（编译期类型判定 `check_mdspan_ctor_implicit` 必须对 `MDS, H, Idxs...` 成立）。 [原特化第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_integers.pass.cpp#L92)

<a id="pred-e71431b0b1afeaf"></a> `::test_mdspan_types`。排除以下情形（编译期类型判定 `check_mdspan_ctor_implicit` 必须对 `MDS, H, Idxs...` 成立）。 [原特化第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_integers.pass.cpp#L84)

<a id="pred-0c5a3f754c978cd"></a> `::test_member_functions`。该表达式须保证不抛出异常；判定实参 `lane_mask{}.value()`。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L46)

<a id="pred-8b98822610f1c5a"></a> `::test_min_max`。该表达式须保证不抛出异常；判定实参 `Engine::max()`。 [原特化第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L149)

<a id="pred-b4e782c83eff033"></a> `::test_min_max`。该表达式须保证不抛出异常；判定实参 `Engine::min()`。 [原特化第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L148)

<a id="pred-4bbffea8ef4f1ab"></a> `::test_min_max`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H 生效时，该表达式须保证不抛出异常；判定实参 `d1.max()`。 [原特化第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L87)

<a id="pred-4ff502eb73ad10a"></a> `::test_min_max`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H 生效时，该表达式须保证不抛出异常；判定实参 `d1.min()`。 [原特化第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L86)

<a id="pred-5ebb2c9d012649d"></a> `::test_param`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H 生效时，该表达式须保证不抛出异常；判定实参 `p3 = p2`。 [原特化第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L125)

<a id="pred-c9d868ded182304"></a> `::test_query_as_signatures`。编译期类型判定 `__is_cuda_std_extents` 必须对 `ExtentsResult` 成立。 [原特化第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L61)

<a id="pred-feeb738cd895d02"></a> `::test_query_as_signatures`。编译期类型判定 `__is_cuda_std_extents` 必须对 `ExtentsResult` 成立。 [原特化第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L61)

<a id="pred-ece96f3b3bfd1a5"></a> `::test_query_as_signatures`。编译期类型判定 `__is_cuda_std_extents` 必须对 `ExtentsResult` 成立。 [原特化第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L61)

<a id="pred-e562281accd3d2e"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::count_as<T>(level)`。 [原特化第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L61)

<a id="pred-7f197f4f05e84db"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::count_as<T>(level, hier)`。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L67)

<a id="pred-825ffc802e6cf3b"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::dims_as<T>(level)`。 [原特化第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L53)

<a id="pred-6b8073efac6de4b"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::dims_as<T>(level, hier)`。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L57)

<a id="pred-7165934e72e011e"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::extents_as<T>(level)`。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L57)

<a id="pred-9e2b821e1afb97f"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::extents_as<T>(level, hier)`。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L63)

<a id="pred-a62261ed9bf31eb"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::index_as<T>(level)`。 [原特化第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L65)

<a id="pred-a0df8f60647b199"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::index_as<T>(level, hier)`。 [原特化第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L72)

<a id="pred-0c96d199a38aba9"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::rank_as<T>(level)`。 [原特化第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L69)

<a id="pred-8a25bfa7306ba28"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::rank_as<T>(level, hier)`。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L76)

<a id="pred-588a2c09669361b"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::count_as<T>(level)`。 [原特化第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L62)

<a id="pred-8fd56132015947b"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::count_as<T>(level, hier)`。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L67)

<a id="pred-ed754b592e60b3d"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::dims_as<T>(level)`。 [原特化第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L54)

<a id="pred-43053cc26dc6289"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::dims_as<T>(level, hier)`。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L57)

<a id="pred-5aee184c09d4ba4"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::extents_as<T>(level)`。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L58)

<a id="pred-f13453065d6db00"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::extents_as<T>(level, hier)`。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L63)

<a id="pred-d7e1293c6ef9b90"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::index_as<T>(level)`。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L67)

<a id="pred-1ecaa050387b683"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::index_as<T>(level, hier)`。 [原特化第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L72)

<a id="pred-2ca60b7795291a1"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::rank_as<T>(level)`。 [原特化第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L71)

<a id="pred-52c968ea678dd2c"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::rank_as<T>(level, hier)`。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L76)

<a id="pred-8b8f397d114180f"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::count_as<T>(level)`。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L67)

<a id="pred-89442445bcb1543"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::count_as<T>(level, hier)`。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L67)

<a id="pred-91361087a406dd2"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::dims_as<T>(level)`。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L57)

<a id="pred-31e1ae9937cef29"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::dims_as<T>(level, hier)`。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L57)

<a id="pred-ecd1344a9339d81"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::extents_as<T>(level)`。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L63)

<a id="pred-964e57a56b01687"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::extents_as<T>(level, hier)`。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L63)

<a id="pred-d895d1fd6730504"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::index_as<T>(level)`。 [原特化第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L72)

<a id="pred-3eb2aa31874bf52"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::index_as<T>(level, hier)`。 [原特化第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L72)

<a id="pred-31d7fa3b95bb59d"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::rank_as<T>(level)`。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L76)

<a id="pred-1575f764e000043"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::rank_as<T>(level, hier)`。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L76)

<a id="pred-ccf3dc90ffd2b06"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::count_as<T>(level)`。 [原特化第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L62)

<a id="pred-6f4297ba9cffab3"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::dims_as<T>(level)`。 [原特化第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L53)

<a id="pred-83eaf8187f43577"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::extents_as<T>(level)`。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L58)

<a id="pred-3001c70d88ff0dc"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::index_as<T>(level)`。 [原特化第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L66)

<a id="pred-c15d64202f3fcb7"></a> `::test_query_as_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::rank_as<T>(level)`。 [原特化第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L70)

<a id="pred-584de0a45dedb30"></a> `::test_query_signatures`。编译期类型判定 `__is_cuda_std_extents` 必须对 `ExtentsResult` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L33)

<a id="pred-9f2086ff58c4d15"></a> `::test_query_signatures`。编译期类型判定 `__is_cuda_std_extents` 必须对 `ExtentsResult` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L33)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
