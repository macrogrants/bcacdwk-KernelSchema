# PORTABLE · 实际启动几何（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-45ab43e620ef4"></a> `jacobi`。启动 `finalError`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, sharedMemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L329)

<a id="rule-772db7f8aa8b8"></a> `jacobi`。启动 `finalError`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, sharedMemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L333)

<a id="rule-09a7a11458ba5"></a> `jacobi`。启动 `finalError`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, sharedMemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L414)

<a id="rule-6fd9102a53555"></a> `jacobi`。启动 `finalError`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, sharedMemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L418)

<a id="rule-fbe0bb595f319"></a> `jacobi`。启动 `finalError`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, sharedMemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L474)

<a id="rule-2f83fa5b23407"></a> `jacobi`。启动 `finalError`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, sharedMemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L478)

<a id="rule-6818de5092c04"></a> `jacobi_cudastf`。启动 `finalError`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, sharedMemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L275)

<a id="rule-d98185fae6b64"></a> `flash_bwd_launch_template`。启动 `flash_bwd_dot_do_o_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_m, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L85)

<a id="rule-d9b4a95213641"></a> `flash_bwd_launch_template`。启动 `flash_bwd_dot_do_o_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_m, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L87)

<a id="rule-47c35acae5d7b"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L144)

<a id="rule-3b574d669773c"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L146)

<a id="rule-d58f3f6133e57"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L148)

<a id="rule-978eaa968b647"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L150)

<a id="rule-667e8bad98bad"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L152)

<a id="rule-d4a66392d502e"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L154)

<a id="rule-040f2cdf99536"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L156)

<a id="rule-8a7c7d517e2cf"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L144)

<a id="rule-95ae24549971e"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L146)

<a id="rule-6d8114fda7522"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L148)

<a id="rule-397d4509c0f85"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L150)

<a id="rule-b174d8f09c8f4"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L152)

<a id="rule-04e793ae7c63a"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L154)

<a id="rule-1e0076ddfabe5"></a> `flash_fwd_launch_template`。启动 `flash_fwd_splitkv_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_combine, Kernel_traits::kNThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L156)

<a id="rule-3680e7bc89ede"></a> `1f1b`。启动 `forward`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `occ_f.min_grid_size, occ_f.block_size, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/1f1b.cu#L95)

<a id="rule-211e08a307556"></a> `get_decoding_sched_meta`。启动 `get_mla_metadata_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32, smem_size, params.stream`；省略后两项时采用默认设置。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/get_decoding_sched_meta/get_decoding_sched_meta.cu#L112)

<a id="rule-c6357519d2d2a"></a> `test`。启动 `gpu_hashtable_insert_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridsize, threadblocksize, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hashtable/test.cu#L34)

<a id="rule-6d5a8d897abd3"></a> `fusion`。启动 `gpu_merge_hashtable`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `32, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hashtable/fusion.cu#L52)

<a id="rule-6c09295a7b8ec"></a> `device_groupnorm`。启动 `groupnorm_twopass_multiple_load`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L365)

<a id="rule-33230597cd778"></a> `device_groupnorm`。启动 `groupnorm_twopass_multiple_load`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L375)

<a id="rule-319e565426c35"></a> `device_groupnorm`。启动 `groupnorm_twopass_multiple_load`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L395)

<a id="rule-c88d9f51b709e"></a> `device_groupnorm`。启动 `groupnorm_twopass_multiple_load`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L365)

<a id="rule-9a9e830765b86"></a> `device_groupnorm`。启动 `groupnorm_twopass_multiple_load`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L375)

<a id="rule-9d666fd012d79"></a> `device_groupnorm`。启动 `groupnorm_twopass_multiple_load`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L395)

<a id="rule-c385bfe2916cd"></a> `device_groupnorm`。启动 `groupnorm_twopass_store_locally`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L361)

<a id="rule-ba3f11bfd6b97"></a> `device_groupnorm`。启动 `groupnorm_twopass_store_locally`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L371)

<a id="rule-b8185a4e1694e"></a> `device_groupnorm`。启动 `groupnorm_twopass_store_locally`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_groupnorm.h#L391)

<a id="rule-866c29c7ac9b3"></a> `device_groupnorm`。启动 `groupnorm_twopass_store_locally`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L361)

<a id="rule-6bd832eb12f7c"></a> `device_groupnorm`。启动 `groupnorm_twopass_store_locally`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L371)

<a id="rule-e6ac211b0190c"></a> `device_groupnorm`。启动 `groupnorm_twopass_store_locally`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_groupnorm.h#L391)

<a id="rule-36efd3389985a"></a> `hgemm`。启动 `hgemm_naive_f16_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/naive/hgemm.cu#L824)

<a id="rule-136b0f3493bc8"></a> `hgemv`。启动 `hgemv_k128_f16x4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L171)

<a id="rule-b5ce1d4933e77"></a> `hgemv`。启动 `hgemv_k32_f16_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L151)

<a id="rule-accd2f2e6dc5e"></a> `test_vec_t`。启动 `hpc::reshape2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_vec_t.cu#L79)

<a id="rule-0f0ca6f401fa5"></a> `test_tma`。启动 `hpc::set_value`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_tma.cu#L102)

<a id="rule-35648ecc6ffd4"></a> `test_tma`。启动 `hpc::update_tma_desc`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_tma.cu#L103)

<a id="rule-c269678290c80"></a> `ctx_hash`。启动 `inc_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 10, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hash/ctx_hash.cu#L42)

<a id="rule-340494bfc5bd8"></a> `ctx_hash`。启动 `inc_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 10, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hash/ctx_hash.cu#L52)

<a id="rule-49fd9516cf304"></a> `logical_data`。启动 `inc_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 10, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hash/logical_data.cu#L36)

<a id="rule-199c0964aaefd"></a> `legacy_to_stf`。启动 `initA`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L77)

<a id="rule-093bc1296778b"></a> `legacy_to_stf`。启动 `initA`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L103)

<a id="rule-09612f0d90d50"></a> `legacy_to_stf`。启动 `initA`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L130)

<a id="rule-796e3823faf3a"></a> `legacy_to_stf`。启动 `initA`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L155)

<a id="rule-eb39275c96f7b"></a> `legacy_to_stf`。启动 `initA`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L65)

<a id="rule-1e86b84d09c53"></a> `legacy_to_stf`。启动 `initB`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L81)

<a id="rule-10970f98f9a41"></a> `legacy_to_stf`。启动 `initB`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L107)

<a id="rule-9d59bbc836e8f"></a> `legacy_to_stf`。启动 `initB`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L134)

<a id="rule-ddc26519f61e7"></a> `legacy_to_stf`。启动 `initB`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L159)

<a id="rule-e9eff0681bbc2"></a> `legacy_to_stf`。启动 `initB`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L66)

<a id="rule-07bf276247a6e"></a> `data_place_alloc`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_alloc.cu#L100)

<a id="rule-6cb3da1df8f57"></a> `data_place_vmm`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L116)

<a id="rule-512a3c1aa8788"></a> `data_place_vmm`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L265)

<a id="rule-c012b9745aa36"></a> `example_device_decoupled_look_back`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks_in_init_grid, threads_in_init_block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L91)

<a id="rule-3b265f809e0b6"></a> `catch2_test_device_decoupled_look_back`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks_in_init_grid, threads_in_init_block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L129)

<a id="rule-069f8c190918e"></a> `nixl_gpunetio_stream_test`。启动 `initiator_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `TRANSFER_NUM_BUFFER, CUDA_THREADS, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/nixl_gpunetio_stream_test.cu#L138)

<a id="rule-8b411dab79fdb"></a> `moe_gemm_mixed_utils`。启动 `interleave_fp4_weights_for_sm90_mixed_gemm_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1024, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_mixed_utils.cu#L100)

<a id="rule-de697eee08ab7"></a> `moe_gemm_mixed_utils`。启动 `interleave_int4_weights_for_sm90_mixed_gemm_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1024, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_mixed_utils.cu#L108)

<a id="rule-bb1e470daec29"></a> `tu_a`。启动 `k`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_a.cu#L22)

<a id="rule-6287463eead00"></a> `tu_b`。启动 `k`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_b.cu#L21)

<a id="rule-b804b7c51bc13"></a> `tensor_compare`。启动 `kernel::BlockCompareEqual`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L150)

<a id="rule-ad1e37e5ec92f"></a> `tensor_compare`。启动 `kernel::BlockCompareEqual`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L150)

<a id="rule-5f5428ffb80ef"></a> `tensor_compare`。启动 `kernel::BlockCompareEqual`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L149)

<a id="rule-8168307aec69d"></a> `tensor_compare`。启动 `kernel::BlockCompareRelativelyEqual`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L219)

<a id="rule-8b00436c98a4c"></a> `tensor_compare`。启动 `kernel::BlockCompareRelativelyEqual`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L219)

<a id="rule-3eb3147113794"></a> `tensor_compare`。启动 `kernel::BlockCompareRelativelyEqual`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L215)

<a id="rule-dfca9b994c5aa"></a> `flash_bwd_launch_template`。启动 `kernel_dq`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_m, Kernel_traits::kNThreads, Kernel_traits::kSmemdQSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L124)

<a id="rule-74a94330322d1"></a> `ln_bwd_kernels`。启动 `kernel_f`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `Kernel_traits_f::CTAS, Kernel_traits_f::THREADS_PER_CTA, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L529)

<a id="rule-bae6c7e7aa38b"></a> `ln_parallel_residual_bwd_kernels`。启动 `kernel_f`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `Kernel_traits_f::CTAS, Kernel_traits_f::THREADS_PER_CTA, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L535)

<a id="rule-fa1695dab36ef"></a> `graph_2`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/graph_2.cu#L53)

<a id="rule-8417bf04857e3"></a> `tu_a`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_a.cu#L87)

<a id="rule-d401a530f191c"></a> `tu_b`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_b.cu#L86)

<a id="rule-60ab5d430cd5c"></a> `kernel`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/different_architectures/kernel.cuh#L23)

<a id="rule-0745f6084e75f"></a> `tu_a`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_a.cu#L23)

<a id="rule-c86e7fb872ae9"></a> `tu_b`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_b.cu#L23)

<a id="rule-11cea149aad7d"></a> `catch2_test_block_load`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadsInBlock`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L81)

<a id="rule-666b79f873865"></a> `vectorization_auto`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1,1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/vectorization_auto.cu#L82)

<a id="rule-f30dbf7cfce1e"></a> `vectorization_auto`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1,1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/vectorization_auto.cu#L82)

<a id="rule-1490e96b2c9e6"></a> `ln_bwd_kernels`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `ctas_per_col, Kernel_traits::THREADS_PER_CTA, Kernel_traits::SMEM_BYTES, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L509)

<a id="rule-aaf06c88b6da1"></a> `ln_parallel_residual_bwd_kernels`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `ctas_per_col, Kernel_traits::THREADS_PER_CTA, Kernel_traits::SMEM_BYTES, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L513)

<a id="rule-2a01a1e16b4a5"></a> `ln_fwd_kernels`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `ctas_per_col, Kernel_traits::THREADS_PER_CTA, Kernel_traits::SMEM_BYTES_FWD, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_fwd_kernels.cuh#L261)

<a id="rule-1ec937c63a0fa"></a> `ln_parallel_residual_fwd_kernels`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `ctas_per_col, Kernel_traits::THREADS_PER_CTA, Kernel_traits::SMEM_BYTES_FWD, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_fwd_kernels.cuh#L271)

<a id="rule-cf7ca6e73a6b5"></a> `flash_fwd_launch_template`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, Kernel_traits::kNThreads, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L91)

<a id="rule-f5ed9f4b463af"></a> `flash_fwd_launch_template`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, Kernel_traits::kNThreads, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L127)

<a id="rule-9e0fbf6189d74"></a> `flash_fwd_launch_template`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, Kernel_traits::kNThreads, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L91)

<a id="rule-20a641e86aa38"></a> `flash_fwd_launch_template`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, Kernel_traits::kNThreads, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L127)

<a id="rule-bcbb67c927241"></a> `multi_stage_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_dim128.cu#L84)

<a id="rule-24df3b4c60c2f"></a> `multi_stage_with_kvcache_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_with_kvcache_dim128.cu#L82)

<a id="rule-a65682b8e505b"></a> `warp_spec_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_dim128.cu#L84)

<a id="rule-099564ca6e712"></a> `warp_spec_with_kvcache_blocksparse_fp8_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L95)

<a id="rule-c6d2b4c1c07a8"></a> `warp_spec_with_kvcache_blocksparse_fp8_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L195)

<a id="rule-f7ce8f34e713b"></a> `warp_spec_with_kvcache_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_dim128.cu#L84)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
