# PORTABLE · 算法实参和分发对象（40）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-78c27d5a04ecacb"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L149)

<a id="operand-cb8ded550de89ad"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `shared_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_system>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L149)

<a id="operand-dd121e262897687"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L150)

<a id="operand-e35ec5cdae56ec6"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `shared_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_device>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L150)

<a id="operand-60c8f1327d5e7be"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L151)

<a id="operand-253802cf71f5b94"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `shared_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_block>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L151)

<a id="operand-11a0a873b8e17d7"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L153)

<a id="operand-4104277bc5abfc9"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::atomic_ref<int*>`, `int*`, `global_memory_selector`。 模板 `cuda::std::atomic_ref<int*>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L153)

<a id="operand-e9501e080c0c8df"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L154)

<a id="operand-2da09ea35718781"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `global_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_system>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L154)

<a id="operand-c62c0ee28f79e38"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L155)

<a id="operand-125af140b918386"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `global_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_device>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L155)

<a id="operand-e3df0812bc563d1"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L156)

<a id="operand-8a898512601c3be"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `global_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_block>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L156)

<a id="operand-af79fc427a81985"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L136)

<a id="operand-271189eeb60a16c"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::std::atomic_ref<int*>`, `int*`, `local_memory_selector`。 模板 `const cuda::std::atomic_ref<int*>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L136)

<a id="operand-71456f9e243113b"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L137)

<a id="operand-48084cbf2919363"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L137)

<a id="operand-ddbfa8c916252d8"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L138)

<a id="operand-0a25a01092a6eab"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L138)

<a id="operand-ebe3b2aba7dda19"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L139)

<a id="operand-23e138d8e2fc17e"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L139)

<a id="operand-22c2a786a1b1c39"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L141)

<a id="operand-f1c5d8eabdc4b16"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::std::atomic_ref<int*>`, `int*`, `local_memory_selector`。 模板 `const cuda::std::atomic_ref<int*>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L141)

<a id="operand-66d55aa48eafa1b"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L142)

<a id="operand-939f6882c308678"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L142)

<a id="operand-f951a06bef28d72"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L143)

<a id="operand-c7fe5f5c7abd8ad"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L143)

<a id="operand-0038484505f5f0f"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L144)

<a id="operand-9b58ec68e61a3ae"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L144)

<a id="operand-a01b0a0e9c3d014"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L148)

<a id="operand-f9164c9dd628016"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::std::atomic_ref<int*>`, `int*`, `shared_memory_selector`。 模板 `const cuda::std::atomic_ref<int*>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L148)

<a id="operand-a599172f52f6b70"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L149)

<a id="operand-e8dd2a817eb618d"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L149)

<a id="operand-f5fca9429b22df4"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L150)

<a id="operand-0051ecdbdcd014c"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L150)

<a id="operand-dd822953f2fa4c0"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L151)

<a id="operand-6b691ef836cd760"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `shared_memory_selector`。 模板 `const cuda::std::atomic_ref<int*>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L151)

<a id="operand-e52abde2787fae5"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L153)

<a id="operand-c15013e20ee7638"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::std::atomic_ref<int*>`, `int*`, `global_memory_selector`。 模板 `const cuda::std::atomic_ref<int*>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L153)

<a id="operand-4ab43e6004e5355"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L154)

<a id="operand-449a56552e62213"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L154)

<a id="operand-ccc0892871a308a"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L155)

<a id="operand-da82cae24dc10e1"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L155)

<a id="operand-38303f68497d50c"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L156)

<a id="operand-325a4961a7a2bac"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `const cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L156)

<a id="operand-a35f460c7000901"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_least8_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L48)

<a id="operand-e392b2029d44c25"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_least8_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L51)

<a id="operand-98f4764393b24a4"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_least16_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L53)

<a id="operand-826dac9653d2bb1"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_least16_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L55)

<a id="operand-9f9b5bb0e77548a"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_least32_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L57)

<a id="operand-9a99d9183f8e607"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_least32_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L59)

<a id="operand-e7fb2e83c029544"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_least64_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L61)

<a id="operand-a0862f14f655271"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_least64_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L63)

<a id="operand-c48008639cb9deb"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_fast8_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L65)

<a id="operand-b8bc802c10bfab8"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_fast8_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L67)

<a id="operand-235962b0f71873a"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_fast16_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L69)

<a id="operand-da7037317abf98c"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_fast16_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L72)

<a id="operand-dffa75e59395557"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_fast32_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L73)

<a id="operand-10157dfb256787f"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_fast32_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L76)

<a id="operand-49a93204115cc23"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::int_fast64_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L77)

<a id="operand-2b922e0833f0e26"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uint_fast64_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L80)

<a id="operand-3aa1ef406e75507"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::intptr_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L82)

<a id="operand-c788504f04bdf32"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uintptr_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L83)

<a id="operand-eaa61bfabc0c917"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L84)

<a id="operand-87df9815707e924"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::ptrdiff_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L85)

<a id="operand-3e6c3b7b0a957f4"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::intmax_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L86)

<a id="operand-faee6dd4752ed6d"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `cuda::std::uintmax_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/cstdint_typedefs.pass.cpp#L87)

<a id="operand-154789eca2ad690"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_system>`, `foo_bar_enum`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L82)

<a id="operand-2aaf1478bba5d54"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L82)

<a id="operand-b228893ddc52a8f"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_device>`, `foo_bar_enum`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L83)

<a id="operand-d9b4399737d0cda"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L83)

<a id="operand-21ee7ed34e49579"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_block>`, `foo_bar_enum`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L84)

<a id="operand-3187125ee6e66e7"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L84)

<a id="operand-d0212e8bc5c13da"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_system>`, `foo_bar_enum`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L86)

<a id="operand-fdaa2bdd32fa5b2"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L86)

<a id="operand-b0369dafa864a72"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_device>`, `foo_bar_enum`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L87)

<a id="operand-9d870a4c48497f6"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L87)

<a id="operand-d459bbdf3a7b58e"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_block>`, `foo_bar_enum`, `local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L88)

<a id="operand-2aae8f7ec62e305"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L88)

<a id="operand-7760402a9769992"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_system>`, `foo_bar_enum`, `shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L92)

<a id="operand-ffacd7171a1675c"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L92)

<a id="operand-4cbce40bd9eb599"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_device>`, `foo_bar_enum`, `shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L93)

<a id="operand-2b83937dfe9bf93"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L93)

<a id="operand-006fead1c3d3f68"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_block>`, `foo_bar_enum`, `shared_memory_selector`。 模板 `cuda::std::atomic<foo_bar_enum>, foo_bar_enum, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L94)

<a id="operand-86c577e4e55aca1"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L94)

<a id="operand-23d54b04419c5ee"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::atomic<foo_bar_enum>`, `foo_bar_enum`, `global_memory_selector`。 模板 `cuda::std::atomic<foo_bar_enum>, foo_bar_enum, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L96)

<a id="operand-00bf852e7e898a1"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L96)

<a id="operand-9545d81a0b087b4"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_system>`, `foo_bar_enum`, `global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L97)

<a id="operand-13dc6e6c7b40c2c"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L97)

<a id="operand-18a9fcb87ed6bcb"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_device>`, `foo_bar_enum`, `global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L98)

<a id="operand-72b6b804a57d84a"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L98)

<a id="operand-83ac1052c39d905"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<foo_bar_enum, cuda::thread_scope_block>`, `foo_bar_enum`, `global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L99)

<a id="operand-be1df1a06b1a579"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `foo_bar_enum, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L99)

<a id="operand-d5f17a00a37134b"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L48)

<a id="operand-580830b1a883693"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed char`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L49)

<a id="operand-4f6f79b0ee25108"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned char`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L50)

<a id="operand-1298f09459cf34c"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `short`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L51)

<a id="operand-cf72392d64908c8"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned short`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L52)

<a id="operand-e4a9ef463a009d5"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L53)

<a id="operand-a3e6ef448738c5c"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L54)

<a id="operand-3f66a9ccf02eb5d"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L55)

<a id="operand-0bf920c3620c347"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L56)

<a id="operand-a3ead89d7e7e2f3"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L57)

<a id="operand-586a3354aa0d9b3"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L58)

<a id="operand-19499661461b501"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `wchar_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L59)

<a id="operand-b7e30e4c24441c2"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `char16_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L60)

<a id="operand-93939f6d3abec5e"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `char32_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L61)

<a id="operand-65c20451d14d814"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `intptr_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L64)

<a id="operand-7b34d502e1bcc24"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uintptr_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/integral_typedefs.pass.cpp#L65)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
