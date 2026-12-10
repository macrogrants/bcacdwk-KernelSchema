# PORTABLE · 读具名调用的输入（12）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-f1b83af6599964"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_parity_until.pass.cpp 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L75)

<a id="read-5368b28a1b098c"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_for.pass.cpp 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L97)

<a id="read-46962325b9cd5f"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_parity_for.pass.cpp 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L73)

<a id="read-594267fe77100e"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_until.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L71)

<a id="read-52c063e6766e5d"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_parity_until.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L74)

<a id="read-8cfac58f3fad21"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_for.pass.cpp 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L96)

<a id="read-7099d32f93d117"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [arrive_and_wait.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L54)

<a id="read-a137ab323bc38c"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [arrive.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L67)

<a id="read-80651ae93e02c8"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [arrive_and_drop.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L57)

<a id="read-21d3b0831d2116"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_parity_for.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L72)

<a id="read-96ae7405b1d91a"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_until.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L68)

<a id="read-1723df9482fad8"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_parity_until.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L71)

<a id="read-f727bd8b58b3b8"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_for.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L93)

<a id="read-8eab342deee6f3"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [arrive_and_wait.pass.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L45)

<a id="read-5a6f60c955b801"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [arrive.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L58)

<a id="read-662ec913855c1f"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [arrive_and_drop.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L48)

<a id="read-b5684747beaa51"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_parity_for.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L69)

<a id="read-cdb9684f69d858"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_until.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L70)

<a id="read-732103a208a229"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_parity_until.pass.cpp 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L73)

<a id="read-e2837d72fb57d3"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_for.pass.cpp 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L95)

<a id="read-0459c78a986d32"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [arrive_and_wait.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L49)

<a id="read-96ee997d5cdc7e"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [arrive.pass.cpp 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L62)

<a id="read-337d72c5c57c5f"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [arrive_and_drop.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L52)

<a id="read-92e54ae06e9926"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_parity_for.pass.cpp 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L71)

<a id="read-6836636aee2c0b"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, global_memory_selector`。 [arrive_and_wait.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L55)

<a id="read-859e2a05e08a86"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, global_memory_selector`。 [arrive.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L68)

<a id="read-2252df006e1985"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, global_memory_selector`。 [arrive_and_drop.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L58)

<a id="read-84e115221dbc67"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, local_memory_selector`。 [arrive_and_wait.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L46)

<a id="read-35bd1cd22b72d1"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, local_memory_selector`。 [arrive.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L59)

<a id="read-cadc46a838dd80"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, local_memory_selector`。 [arrive_and_drop.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L49)

<a id="read-d725fafaa688ce"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, shared_memory_selector`。 [arrive_and_wait.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L50)

<a id="read-e914804804f515"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, shared_memory_selector`。 [arrive.pass.cpp 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L63)

<a id="read-37b7960ce37d3e"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, shared_memory_selector`。 [arrive_and_drop.pass.cpp 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L53)

<a id="read-47e2c7cfd97792"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, global_memory_selector`。 [arrive_and_wait.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L56)

<a id="read-b7bd846ba16cd1"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, global_memory_selector`。 [arrive.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L69)

<a id="read-ee98d3b5b68fd3"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, global_memory_selector`。 [arrive_and_drop.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L59)

<a id="read-0f29b1b94ab52a"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, local_memory_selector`。 [arrive_and_wait.pass.cpp 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L47)

<a id="read-16262b6f4304b7"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, local_memory_selector`。 [arrive.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L60)

<a id="read-47bc84a56b7850"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, local_memory_selector`。 [arrive_and_drop.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L50)

<a id="read-bd58c5edc43b5b"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, shared_memory_selector`。 [arrive_and_wait.pass.cpp 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L51)

<a id="read-b8b51c6a149f77"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, shared_memory_selector`。 [arrive.pass.cpp 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L64)

<a id="read-59a7dd92e2efcc"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, shared_memory_selector`。 [arrive_and_drop.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L54)

<a id="read-aeca48c34b1ab1"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `int{max_smem_per_block} / (target_type_size * items_per_thread), 32`。 [util_arch.cuh 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L131)

<a id="read-c5fc39a653db90"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `larger_t{1} << (num_bits + BitSize - BitOffset), static_cast<larger_t>(divisor)`。 [fast_modulo_division.cuh 第 163 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/fast_modulo_division.cuh#L163)

<a id="read-8960fc6a9cadfd"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `n, align`。 [alignment.h 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/alignment.h#L65)

<a id="read-6499a7e6dfef18"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `n, num_threads`。 [scan.h 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/omp/detail/scan.h#L106)

<a id="read-1038595201be50"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `n, num_threads`。 [scan.h 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/omp/detail/scan.h#L135)

<a id="read-aebd8b3f9f64df"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `num_items, Offset{tile_size}`。 [dispatch_transform.cuh 第 274 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L274)

<a id="read-cfdf89eb3f5004"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `num_items, Offset{tile_size}`。 [dispatch_transform.cuh 第 411 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L411)

<a id="read-5a203d5357302a"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `num_items, sm_count * policy.block_threads * max_occupancy`。 [dispatch_transform.cuh 第 181 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L181)

<a id="read-c96bbba4f8a211"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `num_items, tile_items`。 [catch2_test_grid_even_share.cu 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_grid_even_share.cu#L72)

<a id="read-76a250a6cee5f5"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `num_tiles, init_block_size`。 [dispatch_adjacent_difference.cuh 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_adjacent_difference.cuh#L178)

<a id="read-dfa6583bbcfd5c"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `policy.min_bytes_in_flight, config->max_occupancy * block_threads * loaded_bytes_per_iter`。 [dispatch_transform.cuh 第 403 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L403)

<a id="read-13e792a52010f6"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `sizeof(_Up), sizeof(uint32_t)`。 [warp_shuffle.h 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L74)

<a id="read-ec8fbe90ad7867"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `sizeof(_Up), sizeof(uint32_t)`。 [warp_shuffle.h 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L122)

<a id="read-6bb7c33d91f344"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `sizeof(_Up), sizeof(uint32_t)`。 [warp_shuffle.h 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L170)

<a id="read-b20d9d9a19644a"></a> `cuda::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `sizeof(_Up), sizeof(uint32_t)`。 [warp_shuffle.h 第 218 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L218)

<a id="read-2e4b51dcac3c26"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0ULL`。 [catch2_test_device_select_unique_by_key.cu 第 433 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L433)

<a id="read-4e76c80a58f0ee"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0U`。 [catch2_test_device_select_unique_by_key.cu 第 391 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L391)

<a id="read-e81e1c2a8744fa"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `sample_t`。 [catch2_test_device_histogram.cu 第 588 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L588)

<a id="read-c5e10d3188a1f2"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `type`。 [catch2_test_device_select_unique.cu 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L118)

<a id="read-e6bf328fe79e4f"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `type`。 [catch2_test_device_select_unique_by_key.cu 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L155)

<a id="read-450de89af55fa3"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `buffer_offset_t{0}`。 [catch2_test_device_memcpy_batched.cu 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L194)

<a id="read-5e944cc492bb52"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `buffer_offset_t{0}`。 [catch2_test_device_memcpy_batched.cu 第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L205)

<a id="read-a5834b801d8b77"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `item_offset_t{42}`。 [catch2_test_device_copy_batched.cu 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L258)

<a id="read-cc1227e1271fdc"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `key_t{}`。 [catch2_test_device_merge_sort_iterators.cu 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L60)

<a id="read-11af4c97cb9fa3"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `num_items`。模板选择 `offset_t`。 [catch2_test_device_partition_flagged.cu 第 409 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L409)

<a id="read-854e17c26afe33"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `num_items`。模板选择 `offset_t`。 [catch2_test_device_partition_if.cu 第 320 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L320)

<a id="read-8ced5309a9a49d"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{0}`。 [catch2_test_device_partition_flagged.cu 第 405 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L405)

<a id="read-fe988fd459edc1"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{0}`。 [catch2_test_device_partition_flagged.cu 第 412 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L412)

<a id="read-6f295863d30b14"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{0}`。 [catch2_test_device_select_if.cu 第 383 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if.cu#L383)

<a id="read-5ab98eca49c0ad"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{0}`。 [catch2_test_device_partition_if.cu 第 323 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L323)

<a id="read-bb56af092b436e"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{}`。 [catch2_test_device_merge_sort.cu 第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L219)

<a id="read-ccf242c08f59e4"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{}`。 [catch2_test_device_merge_sort.cu 第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L243)

<a id="read-2bde3635539026"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{}`。 [catch2_test_device_merge_sort.cu 第 263 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L263)

<a id="read-85b234664e6aae"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{}`。 [catch2_test_device_merge_sort.cu 第 330 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L330)

<a id="read-31361b284836b8"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{}`。 [catch2_test_device_merge_sort.cu 第 332 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L332)

<a id="read-d8dba626d27ca6"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{}`。 [catch2_test_device_merge_sort.cu 第 360 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L360)

<a id="read-af45db37ffd0ab"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `offset_t{}`。 [catch2_test_device_merge_sort.cu 第 362 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L362)

<a id="read-616d55bd111cf1"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `range_offset_t{0}`。 [catch2_test_device_copy_batched.cu 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L157)

<a id="read-382c7a989be7e5"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `range_offset_t{0}`。 [catch2_test_device_copy_batched.cu 第 255 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L255)

<a id="read-9683c654c352e4"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `range_offset_t{0}`。 [catch2_test_device_copy_batched.cu 第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L273)

<a id="read-e4e2ea04da34b2"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `range_offset_t{0}`。 [catch2_test_device_copy_batched.cu 第 286 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L286)

<a id="read-a7a96d88c199b8"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `std::size_t{0}`。 [catch2_test_device_merge_sort.cu 第 450 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L450)

<a id="read-996fb0fef61934"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `std::size_t{0}`。 [catch2_test_device_merge_sort.cu 第 476 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L476)

<a id="read-dce9cf6d50b58b"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `std::size_t{}`。 [catch2_test_device_merge_sort.cu 第 458 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L458)

<a id="read-50a8c0c62578ec"></a> `cuda::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `std::size_t{}`。 [catch2_test_device_merge_sort.cu 第 486 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L486)

<a id="read-41b7b90923e7c8"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。实际传入 `3`。模板选择 `cuda::thread_scope_system, 3>, a3_r3_a3_r3`。 [semaphore.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/semaphore.pass.cpp#L48)

<a id="read-79380262f1b3ba"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [release.pass.cpp 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L64)

<a id="read-40b35813d3526b"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [timed.pass.cpp 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L73)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
