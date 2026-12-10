# PORTABLE · 算法实参和分发对象（42）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-4c3095f1c8e49e5"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_device>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_device>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L68)

<a id="operand-11ea70c706b78ae"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L68)

<a id="operand-a9f0d57319319e4"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_system>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_system>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L69)

<a id="operand-79c28e9d83f2af8"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L69)

<a id="operand-328c882eb8e9ccd"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::barrier<>`, `local_memory_selector`。 模板 `cuda::std::barrier<>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L47)

<a id="operand-77b6f519a39feed"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L48)

<a id="operand-9605e359342d472"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L48)

<a id="operand-a921e8c7e8d9e92"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_device>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_device>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L49)

<a id="operand-215bf82a1a12659"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L49)

<a id="operand-221c417544950f0"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_system>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_system>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L50)

<a id="operand-b2d55c0dc918d94"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L50)

<a id="operand-d38c49f52b0843c"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::barrier<>`, `shared_memory_selector`。 模板 `cuda::std::barrier<>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L51)

<a id="operand-822d1e8463f2dae"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L52)

<a id="operand-6e3fff37d3434e8"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L52)

<a id="operand-bf535474d0ede01"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_device>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_device>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L53)

<a id="operand-df925e595b265a1"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L53)

<a id="operand-5c150d1995442f8"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_system>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_system>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L54)

<a id="operand-8362f75342195d9"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L54)

<a id="operand-154c1e8f32e07f2"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::barrier<>`, `global_memory_selector`。 模板 `cuda::std::barrier<>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L56)

<a id="operand-3829e789d34f5ab"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L57)

<a id="operand-0890dee10307296"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L57)

<a id="operand-a274def66a5a9ce"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_device>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_device>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L58)

<a id="operand-63ca49d8a9d53b0"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L58)

<a id="operand-c724d16f72091c0"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_system>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_system>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L59)

<a id="operand-7d7f62b5ca1234b"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L59)

<a id="operand-39a2490728ad09a"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::barrier<>`, `local_memory_selector`。 模板 `cuda::std::barrier<>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L44)

<a id="operand-913c0eaec140616"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L45)

<a id="operand-d0b41517927c56f"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L45)

<a id="operand-1436a2e09c2a699"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_device>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_device>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L46)

<a id="operand-45f5c2991c25a9b"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L46)

<a id="operand-4d3b6128f271972"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_system>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_system>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L47)

<a id="operand-01bf716c8c9ae80"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L47)

<a id="operand-754de184f6a6b2f"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::barrier<>`, `shared_memory_selector`。 模板 `cuda::std::barrier<>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L48)

<a id="operand-b19be7a74961da7"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L49)

<a id="operand-6b986f0b2d469f5"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L49)

<a id="operand-493c49836f15e4b"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_device>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_device>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L50)

<a id="operand-e25be3d7c7e7a2c"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L50)

<a id="operand-a99ced5672ced7a"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_system>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_system>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L51)

<a id="operand-5f1194347e77efd"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L51)

<a id="operand-17b296770292b2b"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::barrier<>`, `global_memory_selector`。 模板 `cuda::std::barrier<>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L53)

<a id="operand-0430b38f2b95317"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L54)

<a id="operand-fa7d8d93d5d4a2d"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L54)

<a id="operand-b857945e146ce66"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_device>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_device>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L55)

<a id="operand-993cc252a9f4104"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L55)

<a id="operand-887fa1a282093c3"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_system>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_system>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L56)

<a id="operand-42d800b31c66d3c"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L56)

<a id="operand-88112908079d418"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L20)

<a id="operand-df46ee994b95529"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L21)

<a id="operand-3db9e86ba28526b"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 `void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L21)

<a id="operand-bd7aa834af3c9a0"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L22)

<a id="operand-59ba66e78b2edf6"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 `cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L22)

<a id="operand-b687222a939846b"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_system, void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L23)

<a id="operand-410922b9f76b2df"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 `cuda::thread_scope_system`, `void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L23)

<a id="operand-8ade6cf0bb1f959"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L24)

<a id="operand-7053f14d94dc72f"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 `cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L24)

<a id="operand-df73d6c8fae6664"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_device, void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L25)

<a id="operand-9cccdc485db3bf7"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 `cuda::thread_scope_device`, `void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L25)

<a id="operand-306c38b18509cae"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L26)

<a id="operand-bc4a74995fc33f3"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L26)

<a id="operand-66f2f99a529cd45"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block, void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L27)

<a id="operand-47a05c3cd575eec"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 `cuda::thread_scope_block`, `void (*)()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/max.pass.cpp#L27)

<a id="operand-62c76fb91041903"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L93)

<a id="operand-e1a8fdff2bb35d9"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L93)

<a id="operand-c5e5e954de50c00"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L94)

<a id="operand-2ff053cba27f74c"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L94)

<a id="operand-0785bf2329fef4d"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L95)

<a id="operand-b3b3091acd24e8b"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L95)

<a id="operand-c700f428d31453b"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L96)

<a id="operand-0fa10afa12db2f2"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L96)

<a id="operand-e2dccf2283f9f33"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L97)

<a id="operand-85cf9248b910449"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L97)

<a id="operand-b658a7fab3f756e"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L98)

<a id="operand-5d827087f9b94d6"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L98)

<a id="operand-745d46fd2c90b2a"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L69)

<a id="operand-ea56e7fdab06127"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L69)

<a id="operand-81d6d28597c96e5"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L70)

<a id="operand-59d60cf655b232e"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L70)

<a id="operand-98044242c3c8159"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L71)

<a id="operand-4eadfff82025530"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L71)

<a id="operand-10b544f51d6714f"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L72)

<a id="operand-31cae510592c938"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L72)

<a id="operand-3ce8a023c0a9da7"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L73)

<a id="operand-e3f61fb04e24684"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L73)

<a id="operand-bcb583c3443ab7a"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L74)

<a id="operand-85e161550a53bd2"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L74)

<a id="operand-461f45421f6fe43"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L71)

<a id="operand-96bffce06bf4839"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L71)

<a id="operand-74f43c727ae82aa"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L72)

<a id="operand-bd7142a64d3bd0f"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L72)

<a id="operand-29eae9d6ec82adb"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L73)

<a id="operand-6edf812d6f2220b"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L73)

<a id="operand-d2e9e5f9755ba35"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L74)

<a id="operand-d4f94b2d2a91897"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L74)

<a id="operand-878c68094d89739"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L75)

<a id="operand-fa8583a718ccc6c"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L75)

<a id="operand-b22e9c115423e80"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L76)

<a id="operand-e981f123a6e2759"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L76)

<a id="operand-275b9e6cdf414f3"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `local_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L68)

<a id="operand-6e9bd07d27fefef"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L68)

<a id="operand-abaaa0dde237f4f"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L69)

<a id="operand-2234f70bd8a7130"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L69)

<a id="operand-e991ba2af3781f1"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `shared_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L70)

<a id="operand-13970fbf4d96ec5"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L70)

<a id="operand-0d65d17b8e5c1ed"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::barrier<cuda::thread_scope_block>`, `global_memory_selector`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L71)

<a id="operand-b60876ee3e3a884"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L71)

<a id="operand-0a689fcc5f47980"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L72)

<a id="operand-de7edba0f6239ec"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L72)

<a id="operand-d46ece3da2a6b0f"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `true`。 模板 `cuda::barrier<cuda::thread_scope_block>, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L73)

<a id="operand-d39e7fd7392160f"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L73)

<a id="operand-136ea7722b9b47b"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::latch<cuda::thread_scope_block>`, `local_memory_selector`。 模板 `cuda::latch<cuda::thread_scope_block>, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.latch/arrive_and_wait.pass.cpp#L43)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
