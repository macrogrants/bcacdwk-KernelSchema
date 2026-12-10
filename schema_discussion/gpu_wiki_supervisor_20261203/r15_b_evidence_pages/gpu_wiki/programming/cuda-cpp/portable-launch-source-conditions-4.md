# PORTABLE · 实际启动几何（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2128af828542b"></a> `warp_spec_with_kvcache_fp8_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L91)

<a id="rule-af4872cd15dee"></a> `warp_spec_with_kvcache_fp8_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L187)

<a id="rule-f2c4167bbd53d"></a> `group_gemm_blockwise_fp8`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L329)

<a id="rule-d74d774e18130"></a> `group_gemm_blockwise_fp8`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L344)

<a id="rule-459684f9176e4"></a> `group_gemm_blockwise_fp8`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L359)

<a id="rule-517d943a56ed1"></a> `group_gemm_pertensor_fp8`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L192)

<a id="rule-e3d399a4b1799"></a> `group_gemm_pertensor_fp8`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L204)

<a id="rule-580169377cfb1"></a> `group_gemm_pertensor_fp8`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L216)

<a id="rule-2a032129cc6fb"></a> `stem_oam_gemm_dim128`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L114)

<a id="rule-fe18521a178bd"></a> `flash_bwd_launch_template`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_n, Kernel_traits::kNThreads, smem_size_dq_dk_dv, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L111)

<a id="rule-f62c5252aa787"></a> `activation`。启动 `kernels::act_mul_and_blockwise_quant_fusemoe_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L751)

<a id="rule-f3c11775ba21c"></a> `activation`。启动 `kernels::act_mul_and_blockwise_quant_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L684)

<a id="rule-eed89a0954630"></a> `assign_task`。启动 `kernels::assign_attention_decode_task_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/assign_task.cu#L314)

<a id="rule-4ab88eaa150a8"></a> `count_and_gather_for_blockwise`。启动 `kernels::blockwise_count_tokens_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L523)

<a id="rule-4e5d4cc046da0"></a> `activation`。启动 `kernels::masked_act_mul_and_blockwise_quant_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L776)

<a id="rule-ca028a7463f17"></a> `activation`。启动 `kernels::masked_act_mul_and_quant_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L644)

<a id="rule-b248b5779ce1d"></a> `activation`。启动 `kernels::scaled_fp8_quant_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L788)

<a id="rule-d4a58a6229f12"></a> `stem_tpd`。启动 `kernels::stem_tpd_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_tpd.cu#L36)

<a id="rule-bd81320a9fa24"></a> `stem_oam_prep_paged_kv_dim128`。启动 `kernels::vbias_reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_prep_paged_kv_dim128.cu#L48)

<a id="rule-7ae64630644a6"></a> `stem_oam_prep_paged_kv_dim128`。启动 `kernels::vbias_reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_prep_paged_kv_dim128.cu#L117)

<a id="rule-28e528cf14683"></a> `moe_bgmv_impl`。启动 `kfn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `g, dim3(cfg_tx, cfg_ty), shmem, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L345)

<a id="rule-47c5dd88da597"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L633)

<a id="rule-719fbed22786b"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L633)

<a id="rule-859c2d733619c"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L570)

<a id="rule-e6bb4dd007415"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L579)

<a id="rule-94677e41faeaa"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L570)

<a id="rule-5d94a60cfdeb1"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L579)

<a id="rule-03fbdb552c489"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L591)

<a id="rule-dd1f25ef96ad2"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L601)

<a id="rule-9eaa3682133ca"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L611)

<a id="rule-29de34dccdc69"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L621)

<a id="rule-c1662551a02a8"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L591)

<a id="rule-4d2832714aba0"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L601)

<a id="rule-e8b408c3a3837"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L611)

<a id="rule-8ba800cffc43d"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L621)

<a id="rule-7e1e3c00c6c30"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L485)

<a id="rule-374b96b87deb1"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L494)

<a id="rule-b6711cf4112ea"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L506)

<a id="rule-8794935cd3a59"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L515)

<a id="rule-34f4b02e7a806"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L527)

<a id="rule-b2c382a77f966"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L536)

<a id="rule-a4af3d3cb6bbb"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L548)

<a id="rule-21e2e39702d04"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L557)

<a id="rule-3f325c0f905d2"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L485)

<a id="rule-9d6a6ea5f6db1"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L494)

<a id="rule-d45626babd1e6"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L506)

<a id="rule-cbcec1bdf4b26"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L515)

<a id="rule-a2296c95a607c"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L527)

<a id="rule-140b9194fb515"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L536)

<a id="rule-1f005296863ac"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L548)

<a id="rule-a05f9fc2fdde2"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L557)

<a id="rule-ed976b2d54890"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L463)

<a id="rule-09ca5c6e1e315"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_layernorm.h#L472)

<a id="rule-c6304c8aedffe"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L463)

<a id="rule-ccb5a1f3a683a"></a> `device_layernorm`。启动 `layernorm_twoPassAlgo_stored_locally_e4`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_layernorm.h#L472)

<a id="rule-9c988286229f2"></a> `rmsnorm_silu`。启动 `ln_fwd_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rmsnorm_silu.cu#L114)

<a id="rule-62323b66f16dd"></a> `mat_trans_swizzle`。启动 `mat_trans_smem_naive_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mat_trans_swizzle.cu#L98)

<a id="rule-7b3af9b575722"></a> `mat_trans_swizzle`。启动 `mat_trans_smem_padding_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mat_trans_swizzle.cu#L101)

<a id="rule-ed08a59265ea0"></a> `mat_trans_swizzle`。启动 `mat_trans_smem_swizzle_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mat_trans_swizzle.cu#L104)

<a id="rule-9348f26700526"></a> `test_backend`。启动 `matrix_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L130)

<a id="rule-572ad6dc1fcaf"></a> `moeAlltoAllKernels`。启动 `moeA2ADispatchKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, kBlockSize, shared_bytes, params.stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L540)

<a id="rule-0550b9de6c2f7"></a> `moeAlltoAllKernels`。启动 `moeA2APrepareCombineKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size_block, kBlockSize, 0, params.stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L987)

<a id="rule-2ae9d098afbb9"></a> `moeAlltoAllKernels`。启动 `moeA2APrepareDispatchKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, params.ep_size, 0, params.stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L484)

<a id="rule-bb9ca8e830b68"></a> `moeAlltoAllKernels`。启动 `moeA2ASanitizeExpertIdsKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, kBlockSize, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L1077)

<a id="rule-1d11fb13bc9b9"></a> `freeze_rw`。启动 `mult`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `8, 4, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/freeze/freeze_rw.cu#L63)

<a id="rule-7de049ba06d72"></a> `freeze_untyped_rw`。启动 `mult`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `8, 4, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/freeze/freeze_untyped_rw.cu#L61)

<a id="rule-5f548ef69a57b"></a> `concurrency_test`。启动 `nano_sleep`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/concurrency_test.cu#L59)

<a id="rule-2e9dc2280d4fe"></a> `concurrency_test`。启动 `nano_sleep`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/concurrency_test.cu#L67)

<a id="rule-1a473959577f3"></a> `concurrency_test`。启动 `nano_sleep`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/concurrency_test.cu#L72)

<a id="rule-d4a2765da6ae8"></a> `device_nchw_to_nhwc`。启动 `nchw_to_nhwc_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nchw_to_nhwc.h#L137)

<a id="rule-df616ce976641"></a> `device_nchw_to_nhwc`。启动 `nchw_to_nhwc_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nchw_to_nhwc.h#L137)

<a id="rule-0e1db7c79520b"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_padding.h#L197)

<a id="rule-44291c15e1cc9"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_padding.h#L226)

<a id="rule-67bb09b28a26f"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_padding.h#L197)

<a id="rule-be6ade52c51fd"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_padding.h#L226)

<a id="rule-6f693576b6093"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_padding.h#L207)

<a id="rule-fb98fe9faff93"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_padding.h#L236)

<a id="rule-1eccbd6b89993"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_padding.h#L207)

<a id="rule-8397dfff19809"></a> `device_nhwc_padding`。启动 `nhwc_padding_channel_3To8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_padding.h#L236)

<a id="rule-3eb9df01d125e"></a> `device_nhwc_padding`。启动 `nhwc_padding_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_padding.h#L256)

<a id="rule-18fd8489f0bbb"></a> `device_nhwc_padding`。启动 `nhwc_padding_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_padding.h#L261)

<a id="rule-91d5900cd8bc6"></a> `device_nhwc_padding`。启动 `nhwc_padding_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_padding.h#L271)

<a id="rule-d8c33e58ab3bb"></a> `device_nhwc_padding`。启动 `nhwc_padding_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_padding.h#L256)

<a id="rule-bed01559a1e43"></a> `device_nhwc_padding`。启动 `nhwc_padding_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_padding.h#L261)

<a id="rule-567fb7642a5b1"></a> `device_nhwc_padding`。启动 `nhwc_padding_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_padding.h#L271)

<a id="rule-8ff70d83a9a28"></a> `device_nhwc_to_nchw`。启动 `nhwc_to_nchw_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_to_nchw.h#L139)

<a id="rule-d2aa6f6d08aec"></a> `device_nhwc_to_nchw`。启动 `nhwc_to_nchw_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_to_nchw.h#L139)

<a id="rule-e982dc68a7109"></a> `nms`。启动 `nms_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.cu#L86)

<a id="rule-cd4b25797878c"></a> `test_backend`。启动 `one_range_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L126)

<a id="rule-59065cdc2e06e"></a> `quantization`。启动 `perTokenQuantization`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L273)

<a id="rule-e5e005bc35845"></a> `quantization`。启动 `perTokenQuantization`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, dynamicSmemSz, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L270)

<a id="rule-5fc5b3d98044e"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L412)

<a id="rule-30505bb04011d"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L429)

<a id="rule-9764cd37d416e"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L412)

<a id="rule-e44f94a2989e3"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L429)

<a id="rule-dc0497624f7b2"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L499)

<a id="rule-9ae3a6094eb6b"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L516)

<a id="rule-13c872c33b173"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L535)

<a id="rule-85033631c9703"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L552)

<a id="rule-4a7f932ed998a"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L499)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
