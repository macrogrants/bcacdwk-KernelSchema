# PORTABLE primitives · 编译时的形状与类型条件（10）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## hierarchy_query_signatures.compile.pass · `::test_query_as_signatures`

<a id="gate-b8c541711982c778"></a> `T`、`decltype(cuda::block_level::count_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L66)

<a id="gate-9a2051ae45c86970"></a> `T`、`decltype(cuda::block_level::rank_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L75)

<a id="gate-48bc199819c72432"></a> `T`、`decltype(cuda::cluster_level::count_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L66)

<a id="gate-df7f4d96963c3621"></a> `T`、`decltype(cuda::cluster_level::rank_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L75)

<a id="gate-35a1a362f48e2377"></a> `T`、`decltype(cuda::thread_level::count_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L66)

<a id="gate-92b861004aba71c8"></a> `T`、`decltype(cuda::thread_level::rank_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L75)

<a id="gate-a3e711486c880fa6"></a> `T`、`typename ExtentsResult::index_type` 必须满足“类型相同”。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L62)

<a id="gate-2005d401338e960e"></a> `T`、`typename ExtentsResult::index_type` 必须满足“类型相同”。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L62)

<a id="gate-ad101573e826b419"></a> `T`、`typename ExtentsResult::index_type` 必须满足“类型相同”。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L62)

<a id="gate-85b2dec10662738a"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::block_level::dims_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L55)

<a id="gate-26f5be96a0b478a2"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::block_level::index_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L70)

<a id="gate-4770529a2598d91b"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::cluster_level::dims_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L55)

<a id="gate-8ff74a13e8f29360"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::cluster_level::index_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L70)

<a id="gate-95a3a73c8c538728"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::thread_level::dims_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L55)

<a id="gate-006e1ae2c5a5df6a"></a> `cuda::hierarchy_query_result<T>`、`decltype(cuda::thread_level::index_as<T>(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L70)

## hierarchy_query_signatures.compile.pass · `::test_query_signatures`

<a id="gate-942ba05f59209595"></a> `cuda::hierarchy_query_result<cuda::std::size_t>`、`decltype(cuda::block_level::static_dims(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L27)

<a id="gate-4aa9488dc99c5bfb"></a> `cuda::hierarchy_query_result<cuda::std::size_t>`、`decltype(cuda::cluster_level::static_dims(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L27)

<a id="gate-d8f8a9b2eec2d412"></a> `cuda::hierarchy_query_result<cuda::std::size_t>`、`decltype(cuda::thread_level::static_dims(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L27)

<a id="gate-8bcd100b02df2590"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::block_level::dims(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L22)

<a id="gate-a01f5081e109357e"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::block_level::index(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L42)

<a id="gate-91c2f12d2240f46f"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::cluster_level::dims(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L22)

<a id="gate-860d12da9096632b"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::cluster_level::index(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L42)

<a id="gate-17ef2ac55bef62d9"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::thread_level::dims(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L22)

<a id="gate-07cafa532c546cc8"></a> `cuda::hierarchy_query_result<unsigned>`、`decltype(cuda::thread_level::index(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L42)

<a id="gate-81a22be5c7137c3c"></a> `cuda::std::size_t`、`decltype(cuda::block_level::count(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L38)

<a id="gate-bd89fbb83840e631"></a> `cuda::std::size_t`、`decltype(cuda::block_level::rank(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L47)

<a id="gate-c9b2ab9280cd8144"></a> `cuda::std::size_t`、`decltype(cuda::cluster_level::count(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L38)

<a id="gate-346f3cac86f6a707"></a> `cuda::std::size_t`、`decltype(cuda::cluster_level::rank(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L47)

<a id="gate-46105dea6764d84b"></a> `cuda::std::size_t`、`decltype(cuda::thread_level::count(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L38)

<a id="gate-5835b92c86c652df"></a> `cuda::std::size_t`、`decltype(cuda::thread_level::rank(level, hier))` 必须满足“类型相同”。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L47)

<a id="gate-e371a3baa171d389"></a> `unsigned`、`typename ExtentsResult::index_type` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_query_signatures.compile.pass.cpp#L34)

<a id="gate-feb9d83ecd09c44e"></a> `unsigned`、`typename ExtentsResult::index_type` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_query_signatures.compile.pass.cpp#L34)

<a id="gate-6100d3c231716b0e"></a> `unsigned`、`typename ExtentsResult::index_type` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_query_signatures.compile.pass.cpp#L34)

## hierarchy_smoke · `basic_test_cluster`

<a id="gate-753f4682e6041e89"></a> `decltype(combined)`、`decltype(combined_the_other_way)` 必须不满足“类型相同”。 [cccl@87686768 第 545 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L545)

<a id="gate-18c9bc5abefee084"></a> `config.hierarchy().count(cuda::block, cuda::cluster)` 必须等于 `cluster_cnt`。 [cccl@87686768 第 254 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L254)

<a id="gate-ed7038364c6772ce"></a> `config.hierarchy().count(cuda::gpu_thread, cuda::block)` 必须等于 `block_size`。 [cccl@87686768 第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L252)

<a id="gate-81a03a1da87de78a"></a> `config.hierarchy().count(cuda::gpu_thread, cuda::cluster)` 必须等于 `cluster_cnt * block_size`。 [cccl@87686768 第 253 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L253)

<a id="gate-e4b03688ab74dee3"></a> `cuda::block.count(cuda::cluster, with_grid_cluster_replaced)` 必须等于 `8`。 [cccl@87686768 第 563 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L563)

<a id="gate-ca4e2463aa27f64f"></a> `cuda::block.count(cuda::grid, combined)` 必须等于 `2`。 [cccl@87686768 第 526 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L526)

<a id="gate-4c1b0e0f946103c5"></a> `cuda::block.count(cuda::grid, combined)` 必须等于 `6`。 [cccl@87686768 第 542 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L542)

<a id="gate-ebf3d6ed18af51d4"></a> `cuda::block.count(cuda::grid, combined_the_other_way)` 必须等于 `10`。 [cccl@87686768 第 548 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L548)

<a id="gate-ea6769c4e3ec0968"></a> `cuda::cluster.count(cuda::grid, with_grid_cluster_replaced)` 必须等于 `7`。 [cccl@87686768 第 564 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L564)

<a id="gate-ca3da951576ae3df"></a> `cuda::gpu_thread.count(cuda::block, combined)` 必须等于 `3`。 [cccl@87686768 第 525 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L525)

<a id="gate-3b3fd73e5dffc303"></a> `cuda::gpu_thread.count(cuda::block, combined)` 必须等于 `4`。 [cccl@87686768 第 541 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L541)

<a id="gate-cd4fc372831d4376"></a> `cuda::gpu_thread.count(cuda::block, combined_the_other_way)` 必须等于 `4`。 [cccl@87686768 第 547 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L547)

<a id="gate-d9f9839680367bb8"></a> 当 `编译分支 !_CCCL_COMPILER(GCC, <, 9)` 生效时，`cuda::gpu_thread.count(cuda::block, new_hierarchy)` 必须等于 `128`。 [cccl@87686768 第 436 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L436)

<a id="gate-704c9457d50e302a"></a> `cuda::gpu_thread.count(cuda::block, with_block_replaced)` 必须等于 `6`。 [cccl@87686768 第 557 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L557)

<a id="gate-367d34ad456d7497"></a> 当 `编译分支 !_CCCL_COMPILER(GCC, <, 9)` 生效时，`cuda::gpu_thread.count(cuda::cluster, hierarchy)` 必须等于 `4 * 8 * 8 * 8`。 [cccl@87686768 第 440 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L440)

<a id="gate-16b30f9c628c7051"></a> 当 `编译分支 !_CCCL_COMPILER(GCC, <, 9)` 生效时，`cuda::gpu_thread.count(cuda::cluster, hierarchy)` 必须等于 `4 * 8 * 8 * 8`。 [cccl@87686768 第 447 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L447)

<a id="gate-f1b9197185232fab"></a> `cuda::gpu_thread.count(cuda::grid, combined)` 必须等于 `24`。 [cccl@87686768 第 540 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L540)

<a id="gate-dc3b8261aee13631"></a> `cuda::gpu_thread.count(cuda::grid, combined)` 必须等于 `6`。 [cccl@87686768 第 524 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L524)

<a id="gate-7a7ec642a0a4e2a4"></a> `cuda::gpu_thread.count(cuda::grid, combined_the_other_way)` 必须等于 `40`。 [cccl@87686768 第 546 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L546)

<a id="gate-47ffb9eb330e427e"></a> `cuda::gpu_thread.count(cuda::grid, combined_the_other_way)` 必须等于 `6`。 [cccl@87686768 第 529 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L529)

<a id="gate-aadce310a697a352"></a> `cuda::gpu_thread.count(cuda::grid, ultimate_combination)` 必须等于 `24`。 [cccl@87686768 第 552 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L552)

<a id="gate-cd6983da6e898841"></a> `cuda::gpu_thread.count(cuda::grid, with_block_replaced)` 必须等于 `36`。 [cccl@87686768 第 556 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L556)

<a id="gate-c7e16d4b3d75083e"></a> `cuda::gpu_thread.count(cuda::grid, with_grid_cluster_replaced)` 必须等于 `7 * 8 * 4`。 [cccl@87686768 第 562 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L562)

<a id="gate-dea66d7f4b921e7d"></a> 当 `编译分支 !_CCCL_COMPILER(GCC, <, 9)` 生效时，`cuda::gpu_thread.extents(cuda::cluster, hierarchy).extent(0)` 必须等于 `4 * 8`。 [cccl@87686768 第 451 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L451)

<a id="gate-05982ea701b8f7e7"></a> 当 `编译分支 !_CCCL_COMPILER(GCC, <, 9)` 生效时，`cuda::gpu_thread.extents(cuda::cluster, hierarchy).extent(1)` 必须等于 `8`。 [cccl@87686768 第 452 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L452)

<a id="gate-5a386d710065df28"></a> 当 `编译分支 !_CCCL_COMPILER(GCC, <, 9)` 生效时，`cuda::gpu_thread.extents(cuda::cluster, hierarchy).extent(2)` 必须等于 `8`。 [cccl@87686768 第 453 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L453)

<a id="gate-3091a8ce4430b373"></a> `decltype(combined)`、`decltype(combined_the_other_way)` 必须满足“类型相同”。 [cccl@87686768 第 528 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L528)

<a id="gate-be2fc5ca1e522ea0"></a> `decltype(combined)`、`decltype(ultimate_combination)` 必须满足“类型相同”。 [cccl@87686768 第 551 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L551)

<a id="gate-ed57f59d05f76fc1"></a> `decltype(hierarchy1)`、`decltype(hierarchy2)` 必须满足“类型相同”。 [cccl@87686768 第 468 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L468)

<a id="gate-2989b68843fe8a91"></a> `decltype(hierarchy1)`、`decltype(hierarchy2)` 必须满足“类型相同”。 [cccl@87686768 第 475 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L475)

<a id="gate-6a47907623801d36"></a> `decltype(hierarchy.level(cuda::cluster).extents())::static_extent(0)` 必须等于 `4`。 [cccl@87686768 第 461 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L461)

<a id="gate-e3b222525709760e"></a> `decltype(config)`、`decltype(conf_weird_order)` 必须满足“类型相同”。 [cccl@87686768 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L250)

<a id="gate-cb1314104db5ecb5"></a> `decltype(config)`、`decltype(config2)` 必须满足“类型相同”。 [cccl@87686768 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L241)

<a id="gate-01c10cb8767ef926"></a> `decltype(config)`、`decltype(config3)` 必须满足“类型相同”。 [cccl@87686768 第 242 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L242)

<a id="gate-0e672cd2b0a9e2c0"></a> `decltype(config)`、`decltype(config4)` 必须满足“类型相同”。 [cccl@87686768 第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L243)

<a id="gate-b8c9d3d06fef0aff"></a> `decltype(config)`、`decltype(config5)` 必须满足“类型相同”。 [cccl@87686768 第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L244)

<a id="gate-f133ed99187fbe03"></a> `decltype(config)`、`decltype(config6)` 必须满足“类型相同”。 [cccl@87686768 第 245 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L245)

## hierarchy_smoke · `basic_test_cluster::run`

<a id="gate-2722a3b53c09d953"></a> `cuda::block.dims(cuda::grid, dims).x` 必须等于 `4 * 1024`。 [cccl@87686768 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L188)

<a id="gate-fcb5ce6cb8536cc6"></a> `cuda::block.static_dims(cuda::cluster, dims_mixed)[0]` 必须等于 `cuda::std::dynamic_extent`。 [cccl@87686768 第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L202)

<a id="gate-340ea8dba46d08e3"></a> `cuda::block.static_dims(cuda::grid, dims)[0]` 必须等于 `4 * 1024`。 [cccl@87686768 第 192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L192)

<a id="gate-f2357c65af28ed64"></a> `cuda::block.static_dims(cuda::grid, dims_mixed)[0]` 必须等于 `cuda::std::dynamic_extent`。 [cccl@87686768 第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L203)

<a id="gate-ed52eb8b6770ed5b"></a> `cuda::cluster.count(cuda::grid, dims)` 必须等于 `512`。 [cccl@87686768 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L190)

<a id="gate-6f7d8650dc08c146"></a> `cuda::gpu_thread.count(cuda::block, dims_mixed)` 必须等于 `256`。 [cccl@87686768 第 200 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L200)

<a id="gate-d13a125b30bbc2ae"></a> `cuda::gpu_thread.count(cuda::cluster, dims)` 必须等于 `2 * 1024`。 [cccl@87686768 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L189)

<a id="gate-d343ef3abb7beeb7"></a> `cuda::gpu_thread.count(cuda::grid, dims)` 必须等于 `1024 * 1024`。 [cccl@87686768 第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L184)

<a id="gate-df3953773c40b485"></a> `cuda::gpu_thread.dims(cuda::block, dims).x` 必须等于 `256`。 [cccl@87686768 第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L187)

<a id="gate-01c7e02768c47741"></a> `cuda::gpu_thread.dims(cuda::block, dims_mixed).x` 必须等于 `256`。 [cccl@87686768 第 199 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L199)

<a id="gate-b76311b20d34a207"></a> `cuda::gpu_thread.dims(cuda::grid, dims).x` 必须等于 `1024 * 1024`。 [cccl@87686768 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L183)

<a id="gate-6926628a174dcb84"></a> `cuda::gpu_thread.static_dims(cuda::block, dims)[0]` 必须等于 `256`。 [cccl@87686768 第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L191)

<a id="gate-f4c67e93bc209bee"></a> `cuda::gpu_thread.static_dims(cuda::block, dims_mixed)[0]` 必须等于 `256`。 [cccl@87686768 第 201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L201)

<a id="gate-c89690ce2bc1e4ec"></a> `cuda::gpu_thread.static_dims(cuda::grid, dims)[0]` 必须等于 `1024 * 1024`。 [cccl@87686768 第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L185)

## hierarchy_smoke · `basic_test_mixed::run`

<a id="gate-76b686fef76436b0"></a> `cuda::gpu_thread.count(cuda::block, dims_mixed)` 必须等于 `block_size`。 [cccl@87686768 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L145)

<a id="gate-9fb297afba8403ec"></a> `cuda::gpu_thread.dims(cuda::block, dims_mixed).x` 必须等于 `block_size`。 [cccl@87686768 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L144)

<a id="gate-e9f42804463e53d6"></a> `cuda::gpu_thread.static_dims(cuda::block, dims_mixed)[0]` 必须等于 `block_size`。 [cccl@87686768 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L146)

## hierarchy_smoke · `basic_test_multi_dim::run`

<a id="gate-c60e977b57c77258"></a> `cuda::block.count(cuda::grid, dims_multidim)` 必须等于 `64`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L109)

<a id="gate-5eb502ad8793afc9"></a> `cuda::block.dims(cuda::grid, dims_multidim)` 必须等于 `dim3(16, 4, 1)`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L107)

<a id="gate-464ae5ecdb95fcf5"></a> `cuda::block.static_dims(cuda::grid, dims_multidim)` 必须等于 `size_t3{16, 4, 1}`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L111)

<a id="gate-76f4afd0cf86a515"></a> `cuda::gpu_thread.count(cuda::block, dims_multidim)` 必须等于 `24`。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L108)

<a id="gate-5ad575a6090442f4"></a> `cuda::gpu_thread.count(cuda::grid, dims_multidim)` 必须等于 `512 * 3`。 [cccl@87686768 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L103)

<a id="gate-7798d2cdaad292aa"></a> `cuda::gpu_thread.dims(cuda::block, dims_multidim)` 必须等于 `dim3(2, 3, 4)`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L106)

<a id="gate-bf97f3b559f282db"></a> `cuda::gpu_thread.dims(cuda::grid, dims_multidim)` 必须等于 `dim3(32, 12, 4)`。 [cccl@87686768 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L99)

<a id="gate-d85c3b00e6361b06"></a> `cuda::gpu_thread.extents(cuda::grid, dims_multidim).extent(0)` 必须等于 `32`。 [cccl@87686768 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L100)

<a id="gate-bba3344f53e69b3d"></a> `cuda::gpu_thread.extents(cuda::grid, dims_multidim).extent(1)` 必须等于 `12`。 [cccl@87686768 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L101)

<a id="gate-2363df1d1bdba718"></a> `cuda::gpu_thread.extents(cuda::grid, dims_multidim).extent(2)` 必须等于 `4`。 [cccl@87686768 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L102)

<a id="gate-16fa74aae8264337"></a> `cuda::gpu_thread.static_dims(cuda::block, dims_multidim)` 必须等于 `size_t3{2, 3, 4}`。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L110)

<a id="gate-e86e67bc62592e34"></a> `cuda::gpu_thread.static_dims(cuda::grid, dims_multidim)` 必须等于 `size_t3{32, 12, 4}`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L104)

## hierarchy_smoke · `basic_test_single_dim::run`

<a id="gate-610a2fa1d98b03cd"></a> `cuda::block.count(cuda::grid, dims)` 必须等于 `grid_size`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L57)

<a id="gate-f399123316aa1f99"></a> `cuda::block.dims(cuda::grid, dims).x` 必须等于 `grid_size`。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L55)

<a id="gate-a9cca624eecc3d3e"></a> `cuda::gpu_thread.count(cuda::block, dims)` 必须等于 `block_size`。 [cccl@87686768 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L56)

<a id="gate-55876cb4de51716b"></a> `cuda::gpu_thread.count(cuda::grid, dims)` 必须等于 `grid_size * block_size`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L51)

<a id="gate-5f01d1fdfc896911"></a> `cuda::gpu_thread.dims(cuda::block, dims).x` 必须等于 `block_size`。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L54)

<a id="gate-ff873451b017bee0"></a> `cuda::gpu_thread.dims(cuda::grid, dims).x` 必须等于 `grid_size * block_size`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L50)

<a id="gate-e06940015b3eb522"></a> `cuda::gpu_thread.static_dims(cuda::block, dims)[0]` 必须等于 `block_size`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L58)

<a id="gate-51b3f5f53efe8010"></a> `cuda::gpu_thread.static_dims(cuda::block, dims_dyn)[0]` 必须等于 `cuda::std::dynamic_extent`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L64)

<a id="gate-372459e30059ebfe"></a> `cuda::gpu_thread.static_dims(cuda::grid, dims)[0]` 必须等于 `grid_size * block_size`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L52)

<a id="gate-85bd8e81d8c3022c"></a> `cuda::gpu_thread.static_dims(cuda::grid, dims_dyn)[0]` 必须等于 `cuda::std::dynamic_extent`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L65)

## host_device_comparison · `calculate_problem_sizes<T, 0, Bitpatterns>`

<a id="gate-5cc58c55a4e94f98"></a> `Bitpatterns` 必须等于 `0`。 [cccl@87686768 第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/host_device_comparison.h#L130)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
