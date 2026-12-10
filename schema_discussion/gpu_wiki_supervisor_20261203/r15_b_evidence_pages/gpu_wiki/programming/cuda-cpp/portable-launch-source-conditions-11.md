# PORTABLE · 实际启动几何（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-bbfaec125a8f5"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/expected.void/no_unique_address.pass.cpp#L55)

<a id="rule-b5075506ba5f8"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/expected.void/no_unique_address.pass.cpp#L63)

<a id="rule-e36f423b11d5e"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/no_unique_address.pass.cpp#L55)

<a id="rule-4422a291546dd"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/no_unique_address.pass.cpp#L63)

<a id="rule-a476ef9d1b481"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/no_unique_address.pass.cpp#L71)

<a id="rule-f1db48f2ba701"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/no_unique_address.pass.cpp#L79)

<a id="rule-0d04621aa5758"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/no_unique_address.pass.cpp#L55)

<a id="rule-c4b7e6055d21e"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/no_unique_address.pass.cpp#L63)

<a id="rule-51151adb1b88e"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/no_unique_address.pass.cpp#L51)

<a id="rule-44b4d8078f1fd"></a> `::test`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/no_unique_address.pass.cpp#L58)

<a id="rule-52e2f31c711de"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_queries.pass.cpp#L95)

<a id="rule-b439c3fff8c5b"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_queries.pass.cpp#L67)

<a id="rule-361fbcb35084b"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_queries.pass.cpp#L139)

<a id="rule-eead31e8d8291"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_queries.pass.cpp#L134)

<a id="rule-334bf34128836"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_queries.pass.cpp#L96)

<a id="rule-3ad1940d22403"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_queries.pass.cpp#L68)

<a id="rule-5e164f4f30a39"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_queries.pass.cpp#L140)

<a id="rule-2970f31776930"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_queries.pass.cpp#L135)

<a id="rule-9857b868be919"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3, 4}, dim3{4, 2, 8}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_queries.pass.cpp#L98)

<a id="rule-c0844fe09e366"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3, 4}, dim3{4, 2, 8}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_queries.pass.cpp#L70)

<a id="rule-d6e26b3211517"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3, 4}, dim3{4, 2, 8}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_queries.pass.cpp#L142)

<a id="rule-9f9e89ea47331"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3, 4}, dim3{4, 2, 8}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_queries.pass.cpp#L137)

<a id="rule-893a56b2da30e"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3}, dim3{4, 2}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_queries.pass.cpp#L97)

<a id="rule-faeba4752f134"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3}, dim3{4, 2}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_queries.pass.cpp#L69)

<a id="rule-cc01183b47f7d"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3}, dim3{4, 2}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_queries.pass.cpp#L141)

<a id="rule-8d0fe88141a84"></a> `::test`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3{2, 3}, dim3{4, 2}`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_queries.pass.cpp#L136)

<a id="rule-bfd646dd5c845"></a> `::test_block_reduce`。启动 `block_reduce_all`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2732)

<a id="rule-cc57cda945415"></a> `::test_cooperative_copy_default`。分支 `条件分支 (MaxVecBits < cute::sizeof_bits_v<value_type>)，前项的 else 分支`。启动 `coop_copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L213)

<a id="rule-de919d3756d11"></a> `::test_cooperative_copy_default`。分支 `条件分支 (MaxVecBits < cute::sizeof_bits_v<value_type>)，前项的 else 分支`。启动 `coop_copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L213)

<a id="rule-9aed442d59511"></a> `::test_cooperative_gemm`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L440)

<a id="rule-f15e1fcf1e1e4"></a> `::test_cooperative_gemm`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L440)

<a id="rule-b1ed6f9d594a7"></a> `::test_cooperative_gemm`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L436)

<a id="rule-c991dd4e0186e"></a> `::test_cooperative_gemm_rmem_c`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L564)

<a id="rule-8ac71dd058188"></a> `::test_cooperative_gemm_rmem_c`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L564)

<a id="rule-862446847ebeb"></a> `::test_cooperative_gemm_rmem_c`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadBlockSize, shared_memory_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L559)

<a id="rule-e233870f2f4b7"></a> `::test_dot`。启动 `dot_vec4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block_v4`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2787)

<a id="rule-97ea95f4ff1d9"></a> `::test_dot`。启动 `dot`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2773)

<a id="rule-925b5d47ba543"></a> `::test_elementwise`。启动 `elementwise_add_vec4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid256, block64`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2877)

<a id="rule-2cb2f9dae0557"></a> `::test_elementwise`。启动 `elementwise_add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid256, block256`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2863)

<a id="rule-93af241124eff"></a> `::test_hasher_on_device`。启动 `test_hasher_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cuco/utility/test_hashers.cu#L216)

<a id="rule-c277876659806"></a> `::test_hgemm_mma`。启动 `hgemm_mma_stages_tn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3498)

<a id="rule-23f4fa8c2bf4e"></a> `::test_histogram`。启动 `histogram`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid256, block256`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2910)

<a id="rule-f39f77bb2fb5e"></a> `::test_host_device_abi_compatiblity`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_host_device_abi_compatiblity_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/parsed_spec_abi.pass.cpp#L108)

<a id="rule-279b6bc34344d"></a> `::test_host_device_abi_compatiblity`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_host_device_abi_compatiblity_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_chrono_abi.pass.cpp#L96)

<a id="rule-0ace64bdd261d"></a> `::test_host_device_abi_compatiblity`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_host_device_abi_compatiblity_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_fields_abi.pass.cpp#L100)

<a id="rule-688e06db6078b"></a> `::test_host_device_abi_compatiblity`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_host_device_abi_compatiblity_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_parser_abi.pass.cpp#L168)

<a id="rule-ac7b92d50c92e"></a> `::test_host_device_abi_compatiblity`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_host_device_abi_compatiblity_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_std_abi.pass.cpp#L88)

<a id="rule-91ff65419c533"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_queries.pass.cpp#L141)

<a id="rule-f8096ed8e7fbb"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_queries.pass.cpp#L149)

<a id="rule-ee95c6a4e6392"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_queries.pass.cpp#L157)

<a id="rule-cf5a34d8156e6"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_queries.pass.cpp#L165)

<a id="rule-de6d0f440dab6"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_queries.pass.cpp#L91)

<a id="rule-9f14da1e7743f"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_queries.pass.cpp#L99)

<a id="rule-fe22c798fc849"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_queries.pass.cpp#L107)

<a id="rule-9ff95894e9c7e"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_queries.pass.cpp#L115)

<a id="rule-7ffb1cbcff012"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_queries.pass.cpp#L186)

<a id="rule-c612befa3d11d"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_queries.pass.cpp#L194)

<a id="rule-813afb09085a1"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_queries.pass.cpp#L202)

<a id="rule-a456228ff3984"></a> `::test_launch`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_queries.pass.cpp#L210)

<a id="rule-2e91be0213081"></a> `::test_layer_norm`。启动 `layer_norm_vec4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block_lv4`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3106)

<a id="rule-8d85d43cd5be4"></a> `::test_layer_norm`。启动 `layer_norm`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3090)

<a id="rule-fc7a6ad431d41"></a> `::test_mat_transpose`。启动 `mat_transpose`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3202)

<a id="rule-11dd83dab3f7c"></a> `::test_mat_transpose_padded`。启动 `mat_transpose_padded`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3248)

<a id="rule-2fdca2cf17861"></a> `::test_relu`。启动 `relu_vec4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid256, block64`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2828)

<a id="rule-f4b71864a16b9"></a> `::test_relu`。启动 `relu`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid256, block256`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2815)

<a id="rule-9f448ac48bc08"></a> `::test_rms_norm`。启动 `rms_norm_vec4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block_rv4`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3042)

<a id="rule-e519ee8d0c726"></a> `::test_rms_norm`。启动 `rms_norm`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3026)

<a id="rule-3ba492a4229d8"></a> `::test_rope`。启动 `rope`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3156)

<a id="rule-c11eb39365ba3"></a> `::test_sgemm`。启动 `sgemm_vec4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_vec4, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3425)

<a id="rule-0f3af85527020"></a> `::test_sgemm`。启动 `sgemm`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3406)

<a id="rule-6eece3c9377ee"></a> `::test_sgemv`。启动 `sgemv_k128`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3296)

<a id="rule-07ed97946bdf2"></a> `::test_sgemv`。启动 `sgemv_k16`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_k16, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3350)

<a id="rule-924cb3cf963dd"></a> `::test_sgemv`。启动 `sgemv_k32`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3312)

<a id="rule-af9f22408664f"></a> `::test_softmax`。启动 `online_safe_softmax_per_token`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2957)

<a id="rule-7b0f8d34bc31b"></a> `::test_softmax`。启动 `safe_softmax_per_token`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2972)

<a id="rule-637bf192cf840"></a> `::test_softmax`。启动 `softmax_per_token`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2984)

<a id="rule-9d860d418f5f8"></a> `::test_tiled_cp_async`。启动 `test_tiled_cp_async_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async_testbed.hpp#L120)

<a id="rule-e6b344bcdc0b0"></a> `::test_tiled_cp_async`。启动 `test_tiled_cp_async_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/tiled_cp_async_testbed.hpp#L120)

<a id="rule-130419b7b3829"></a> `::test_universal_vector_access`。分支 `编译分支 defined(THRUST_TEST_DEVICE_SIDE)`。启动 `universal_vector_device_access_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/device_side_universal_vector.cu#L29)

<a id="rule-2243f30d54712"></a> `::warp_reduce`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, block_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/warp_reduce_base.cuh#L37)

<a id="rule-4d4d6a9a116dc"></a> `::warp_reduce`。启动 `warp_reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, LOGICAL_WARP_THREADS * TOTAL_WARPS`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L111)

<a id="rule-2e8b15b9304aa"></a> `::warp_reduce_launch`。启动 `warp_reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, total_warps * warp_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L138)

<a id="rule-f2b25ca115e3b"></a> `::warp_reduce_multiple_items_launch`。启动 `warp_reduce_multiple_items_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, total_warps * warp_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L148)

<a id="rule-9b9028142306a"></a> `::ws_hgemm_naive_cute`。启动 `ws_hgemm_naive_cute_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L481)

<a id="rule-0b5febfb0541e"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L375)

<a id="rule-ededda3276379"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L376)

<a id="rule-9954c5410ca53"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_splitk_parallel.h#L376)

<a id="rule-cb6b8a41dc708"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_splitk_parallel.h#L376)

<a id="rule-ad7d2d6eeb55f"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_splitk_parallel.h#L376)

<a id="rule-4969d66e4e8df"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L360)

<a id="rule-4834d0ef01376"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L361)

<a id="rule-d4c49ca75986e"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_splitk_parallel.h#L361)

<a id="rule-87897fd7f5b6f"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_splitk_parallel.h#L361)

<a id="rule-4c0b4d4cf792a"></a> `Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_splitk_parallel.h#L361)

<a id="rule-ba5b316f5ad69"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L520)

<a id="rule-cf4da081c33ba"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L521)

<a id="rule-52ff0a13f1dbf"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L495)

<a id="rule-aba63782257ef"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L494)

<a id="rule-c28f91abb9c5b"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L449)

<a id="rule-5557c756dfdad"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L450)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
