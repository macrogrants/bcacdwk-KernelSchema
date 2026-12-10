# PORTABLE · 内核配置如何取值（18）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e79ecbd27da64"></a> `hgemv_cute`。线程布局 `NumElemPerThread` 取 `sizeof(LoadType) / sizeof(half)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L366)

<a id="rule-41d4dc7124206"></a> `hgemv_cute`。线程布局 `NumThreadPerBlock` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L325)

<a id="rule-279836b2c53a3"></a> `hgemv_cute`。线程布局 `NumThreadPerBlock` 取 `128`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L361)

<a id="rule-7ac2f51af4ff6"></a> `hgemv_cute`。线程布局 `NumThreadPerRow` 取 `32`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L324)

<a id="rule-8b194975e1f0d"></a> `hgemv_cute`。线程布局 `NumThreadPerRow` 取 `32`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L360)

<a id="rule-4d5dd1a1a94e2"></a> `fp4_kv_dequantization`。线程布局 `PACKED_PER_THREAD` 取 `ELTS_PER_THREAD / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L79)

<a id="rule-3aa36cfb4cf3d"></a> `block_store`。线程布局 `VECTORS_PER_THREAD` 取 `ItemsPerThread / VEC_SIZE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_store.cuh#L168)

<a id="rule-a8d501108442f"></a> `test_complex`。线程布局 `_SMEM_ELEMS_PER_THREAD` 取 `4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L110)

<a id="rule-57be0d57ce6eb"></a> `atomic_ref_small.pass`。线程布局 `histogramEntriesPerThread` 取 `4 / sizeof(T)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_ref_small.pass.cpp#L46)

<a id="rule-0a468e49f3b49"></a> `catch2_test_nvrtc`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L106)

<a id="rule-721ebca84e104"></a> `catch2_test_nvrtc`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L310)

<a id="rule-c879a8f309dc3"></a> `ffpa_attn_fwd`。线程布局 `kColsPerThread` 取 `kElemsPerThread`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L816)

<a id="rule-e63585e2fe64d"></a> `ffpa_attn_fwd`。线程布局 `kElemsPerThread` 取 `8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L805)

<a id="rule-90c9b705a4e73"></a> `catch2_test_block_scan_api`。线程布局 `num_items_per_thread` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan_api.cu#L14)

<a id="rule-0001b4df4f32c"></a> `catch2_test_warp_reduce`。线程布局 `num_items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L33)

<a id="rule-0a6e65b2a3d7e"></a> `atomic_ref_small.pass`。线程布局 `threadCount` 取 `1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_ref_small.pass.cpp#L44)

<a id="rule-d6fea24068540"></a> `nms`。线程布局 `threadId` 取 `threadIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.cu#L18)

<a id="rule-d9c64bb5293db"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L43)

<a id="rule-1b2d6505843e5"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L57)

<a id="rule-8e1d9173320cd"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L71)

<a id="rule-dbd87a33a11d9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L99)

<a id="rule-59efaaab41a60"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L162)

<a id="rule-bf14a61db4ed6"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L214)

<a id="rule-44864cd2d816c"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L231)

<a id="rule-b0cc234fbec45"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L248)

<a id="rule-b18fc1fca9cc0"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L359)

<a id="rule-401dea2b8fb5d"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L464)

<a id="rule-a343cbe816ead"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L476)

<a id="rule-11402061a7df2"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L490)

<a id="rule-e923b13829d2e"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L505)

<a id="rule-0466c91be928d"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L545)

<a id="rule-836a70642f8ed"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L563)

<a id="rule-4985fa971f65f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L581)

<a id="rule-abfb216ca4aa7"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L599)

<a id="rule-60b55c9c920b6"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L619)

<a id="rule-6cd07c0cd486f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L637)

<a id="rule-bf11e712e927c"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L655)

<a id="rule-5625cac586ece"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_gemm.cu#L673)

<a id="rule-5ea0bf92ed663"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L43)

<a id="rule-29220c891a47f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L57)

<a id="rule-16bd0a187e0c9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L71)

<a id="rule-544a35166cb3a"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L99)

<a id="rule-a1b6fce96a3d1"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L162)

<a id="rule-ad53a5e6396a1"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L214)

<a id="rule-71dcb76b240f8"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L231)

<a id="rule-a545575bdc793"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L248)

<a id="rule-8b1163b3e4d07"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L359)

<a id="rule-fc65bf71f8217"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L464)

<a id="rule-f84376e2da394"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L476)

<a id="rule-6cf35b174976c"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L490)

<a id="rule-d9a934a3a1aed"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L505)

<a id="rule-d6790bb6977c8"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L547)

<a id="rule-0df169b54fa59"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L565)

<a id="rule-f4557daf675b9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L583)

<a id="rule-49463f1c310fb"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L601)

<a id="rule-12806a0080cad"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L619)

<a id="rule-24d61fcd8cd71"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L637)

<a id="rule-21e01d36b2a61"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L655)

<a id="rule-20f25d73d91ff"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L673)

<a id="rule-c9ec5db1481fb"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L43)

<a id="rule-ffc08bfcc10e8"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L57)

<a id="rule-2a574846a115f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L71)

<a id="rule-e4e5af82a45ca"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L99)

<a id="rule-95a8f30f507e8"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L162)

<a id="rule-c9e76c51d52cc"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L214)

<a id="rule-0c6861865de21"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L231)

<a id="rule-4b3f26db6d631"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L248)

<a id="rule-759b19aa66066"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L359)

<a id="rule-72dbb7a351363"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L464)

<a id="rule-8fb0a5ec4957d"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L476)

<a id="rule-ce53b186afef0"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/ampere/cooperative_gemm.cu#L490)

<a id="rule-614a025a3424a"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L43)

<a id="rule-154b9ac931dd2"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L57)

<a id="rule-d37d614ab445f"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L71)

<a id="rule-48b12fe02c806"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L99)

<a id="rule-bbfab18c07b28"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L162)

<a id="rule-1a25cf431f97b"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L214)

<a id="rule-86feaf1b0a809"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L231)

<a id="rule-3c0396bacbfc1"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L248)

<a id="rule-3629dc8e96ba5"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L359)

<a id="rule-eac30a93ba871"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L464)

<a id="rule-442b24fbcfc91"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L476)

<a id="rule-8f52f670df5fd"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L490)

<a id="rule-05ca632727ad6"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L505)

<a id="rule-d524a7ff2b605"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L547)

<a id="rule-616e951e11f91"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L565)

<a id="rule-0b497f5bee96b"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L583)

<a id="rule-a2e5d50f2afd9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L601)

<a id="rule-7d961eaacc126"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L619)

<a id="rule-3872c0cbd780d"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L637)

<a id="rule-3143149d47117"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L655)

<a id="rule-90806715d69da"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/ampere/cooperative_gemm.cu#L673)

<a id="rule-04ae1f7b687f9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/cooperative_gemm.cu#L42)

<a id="rule-54650ef4bbbb9"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/turing/cooperative_gemm.cu#L42)

<a id="rule-42aad11baf965"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L44)

<a id="rule-3e3c840d3d121"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L59)

<a id="rule-29695aa1ad4db"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L74)

<a id="rule-820e10296c135"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L88)

<a id="rule-9f2b0d7b80cd8"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L102)

<a id="rule-9ea9d76d78233"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L143)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
