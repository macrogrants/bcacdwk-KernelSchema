# PORTABLE primitives · 复合类型与条件选择（14）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-197b9d18fce4f46"></a> `::test_query_signatures`。编译期类型判定 `__is_cuda_std_extents` 必须对 `ExtentsResult` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L33)

<a id="pred-00faf68ce353440"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::count(level)`。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L36)

<a id="pred-64575f83c90018d"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::count(level, hier)`。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L39)

<a id="pred-bd2cc7f1cf7e473"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::dims(level)`。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L23)

<a id="pred-3a6660627fa6f33"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::dims(level, hier)`。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L24)

<a id="pred-e4a3e9fe26bf3fd"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::extents(level)`。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L32)

<a id="pred-9904aee58051add"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::extents(level, hier)`。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L35)

<a id="pred-96e4622e60e0027"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::index(level)`。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L41)

<a id="pred-5371feaac273a02"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::index(level, hier)`。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L44)

<a id="pred-65c83fc1ef7e6fa"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::rank(level)`。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L45)

<a id="pred-364865f767560e9"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::rank(level, hier)`。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L48)

<a id="pred-689a127b6e69069"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::static_dims(level)`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_query_signatures.compile.pass.cpp#L28)

<a id="pred-af819b05b091859"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::block_level::static_dims(level, hier)`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L29)

<a id="pred-cdffcceecb91c09"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::count(level)`。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L36)

<a id="pred-c01cc31e790cb50"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::count(level, hier)`。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L39)

<a id="pred-0a4eaca243e3bf3"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::dims(level)`。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L23)

<a id="pred-206f0b7265ea91e"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::dims(level, hier)`。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L24)

<a id="pred-b2386d6d7974771"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::extents(level)`。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L32)

<a id="pred-7f0bf98254f4d6d"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::extents(level, hier)`。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L35)

<a id="pred-4c0e5cdd1ee6a3b"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::index(level)`。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L41)

<a id="pred-47336ea33beb171"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::index(level, hier)`。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L44)

<a id="pred-b2abf294c659807"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::rank(level)`。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L45)

<a id="pred-99cd84f1b71f147"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::rank(level, hier)`。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L48)

<a id="pred-ad6aa2e59ff71e4"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::static_dims(level)`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_query_signatures.compile.pass.cpp#L28)

<a id="pred-3f15563c21f4ec6"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::cluster_level::static_dims(level, hier)`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L29)

<a id="pred-1e11b9b36c5a2b9"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::count(level)`。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L40)

<a id="pred-00cc5984c0eb744"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::count(level, hier)`。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L39)

<a id="pred-366f5b4fc29c2ab"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::dims(level)`。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L24)

<a id="pred-7d96fd11ca35e1f"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::dims(level, hier)`。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L24)

<a id="pred-03312ca808163e4"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::extents(level)`。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L36)

<a id="pred-f72a3ae1ee1edd9"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::extents(level, hier)`。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L35)

<a id="pred-8d2ab07de29a052"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::index(level)`。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L45)

<a id="pred-bbffc086600669f"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::index(level, hier)`。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L44)

<a id="pred-4c9a7699ff4dd88"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::rank(level)`。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L49)

<a id="pred-e9fb1a0e0335238"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::rank(level, hier)`。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L48)

<a id="pred-3def6dc4d6bed89"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::static_dims(level)`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L29)

<a id="pred-df95c468dce05c4"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::thread_level::static_dims(level, hier)`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L29)

<a id="pred-3803ed296424e82"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::count(level)`。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L37)

<a id="pred-17958225f81f1ec"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::dims(level)`。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L23)

<a id="pred-fe0f26b6d8c5e4a"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::extents(level)`。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L33)

<a id="pred-ecb0a1fd2e34dbf"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::index(level)`。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L41)

<a id="pred-742d238387bbbd5"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::rank(level)`。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L45)

<a id="pred-b3b42efaa665d49"></a> `::test_query_signatures`。该表达式须保证不抛出异常；判定实参 `cuda::warp_level::static_dims(level)`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_query_signatures.compile.pass.cpp#L28)

<a id="pred-6b445c09e49f822"></a> `::test_real_and_imag`。该表达式须保证不抛出异常；判定实参 `declval<C>().imag(T{})`。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L39)

<a id="pred-63cb67d234643ed"></a> `::test_real_and_imag`。该表达式须保证不抛出异常；判定实参 `declval<C>().real(T{})`。 [原特化第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L31)

<a id="pred-dbc973d42ee133b"></a> `::test_real_and_imag`。该表达式须保证不抛出异常；判定实参 `declval<const C>().imag()`。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L35)

<a id="pred-d811c9561929402"></a> `::test_real_and_imag`。该表达式须保证不抛出异常；判定实参 `declval<const C>().real()`。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L27)

<a id="pred-6a5d9b30e7d45f0"></a> `::test_real_and_imag_volatile`。该表达式须保证不抛出异常；判定实参 `declval<const volatile C>().imag()`。 [原特化第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L73)

<a id="pred-c954ea78cbd7feb"></a> `::test_real_and_imag_volatile`。该表达式须保证不抛出异常；判定实参 `declval<const volatile C>().real()`。 [原特化第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L65)

<a id="pred-5345ef6c0341cba"></a> `::test_real_and_imag_volatile`。该表达式须保证不抛出异常；判定实参 `declval<volatile C>().imag(T{})`。 [原特化第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L77)

<a id="pred-0dbbc04fe83498d"></a> `::test_real_and_imag_volatile`。该表达式须保证不抛出异常；判定实参 `declval<volatile C>().real(T{})`。 [原特化第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/real_imag.pass.cpp#L69)

<a id="pred-d73f134f9728361"></a> `::test_ref`。该表达式须保证不抛出异常；判定实参 `cuda::dynamic_shared_memory<T>()`。 [原特化第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/dynamic_shared_memory.cu#L65)

<a id="pred-03b0c276ff5a961"></a> `::test_seed`。该表达式须保证不抛出异常；判定实参 `e1.seed()`。 [原特化第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L69)

<a id="pred-c034d4273e65635"></a> `::test_seed`。该表达式须保证不抛出异常；判定实参 `e1.seed(23)`。 [原特化第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L70)

<a id="pred-cf3c103de1f94e0"></a> `::test_span`。排除以下情形（该表达式须保证不抛出异常；判定实参 `cuda::dynamic_shared_memory<T[]>(N * 1024 * 1024)`）。 [原特化第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/dynamic_shared_memory.cu#L80)

<a id="pred-e5c60ce4de32c00"></a> `::test_span`。该表达式须保证不抛出异常；判定实参 `cuda::dynamic_shared_memory<T[N]>()`。 [原特化第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/dynamic_shared_memory.cu#L83)

<a id="pred-07ba16b4d24b521"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::all()`。 [原特化第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L196)

<a id="pred-00d0c634aff45f8"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::all_active()`。 [原特化第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L204)

<a id="pred-609b6aa48c71b7a"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::all_greater()`。 [原特化第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L236)

<a id="pred-7eacc2266e3baf9"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::all_greater_equal()`。 [原特化第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L244)

<a id="pred-cd9c5cbcd193724"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::all_less()`。 [原特化第 220 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L220)

<a id="pred-b1f5a210db045a9"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::all_less_equal()`。 [原特化第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L228)

<a id="pred-96e8aab4e6917ad"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::all_not_equal()`。 [原特化第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L252)

<a id="pred-558351d11b5b65f"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::none()`。 [原特化第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L188)

<a id="pred-c33c96137c9dd64"></a> `::test_static_methods`。该表达式须保证不抛出异常；判定实参 `lane_mask::this_lane()`。 [原特化第 212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L212)

<a id="pred-974cada752fe593"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `T` 成立）。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L26)

<a id="pred-94fb50c1d183598"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `const T` 成立）。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L33)

<a id="pred-c1382db6303884e"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `const volatile T` 成立）。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L47)

<a id="pred-99d916ebf172bb3"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `volatile T` 成立）。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L40)

<a id="pred-8dee834e0aaf22a"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `T` 成立）。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L25)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
