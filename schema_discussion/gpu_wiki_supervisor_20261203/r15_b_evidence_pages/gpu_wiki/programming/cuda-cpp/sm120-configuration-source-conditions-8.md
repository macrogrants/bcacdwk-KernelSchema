# SM120 · 内核配置如何取值（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9bf5fc8ec1f43"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L133)

<a id="rule-2f3e1bebc8f7a"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L133)

<a id="rule-474c3d246a3f0"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L133)

<a id="rule-bd48b03f93679"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L134)

<a id="rule-f2734eadbeb5e"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L134)

<a id="rule-eeb4b17ac6eb4"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L134)

<a id="rule-5545ca7076093"></a> `CollectiveMma`。MMA 组织 `TensorAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L173)

<a id="rule-46b6290fa9510"></a> `CollectiveMma`。MMA 组织 `TensorAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L174)

<a id="rule-842d37f8cacc9"></a> `CollectiveMma`。MMA 组织 `TensorAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L174)

<a id="rule-98b17e542b365"></a> `CollectiveMma`。MMA 组织 `TensorAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L174)

<a id="rule-53be323acb8ab"></a> `CollectiveMma`。MMA 组织 `TensorEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L174)

<a id="rule-0599d50da7c3d"></a> `CollectiveMma`。MMA 组织 `TensorEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L175)

<a id="rule-7f6791c5ab236"></a> `CollectiveMma`。MMA 组织 `TensorEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L175)

<a id="rule-4102514b27f9f"></a> `CollectiveMma`。MMA 组织 `TensorEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L175)

<a id="rule-4d86dd1fa8c21"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L152)

<a id="rule-6595150882cd9"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L146)

<a id="rule-0b0b5b1fe395d"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L152)

<a id="rule-e767663e6c2d7"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L152)

<a id="rule-2bb9441012112"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L152)

<a id="rule-6c78d80e80beb"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L146)

<a id="rule-0d0e2c0acce95"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L146)

<a id="rule-579730c10a3d9"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L146)

<a id="rule-8c04e450d4e90"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L153)

<a id="rule-5b7d2bd8da786"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L147)

<a id="rule-f4af040c4cd18"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L153)

<a id="rule-94c8dd48797a0"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L153)

<a id="rule-4b646c8c263ad"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L153)

<a id="rule-6087519c3d421"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L147)

<a id="rule-15babe48f683b"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L147)

<a id="rule-b68889110e003"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L147)

<a id="rule-89b17e27949c3"></a> `CollectiveMma`。流水级数 `StageSizeE` 取 `UseSmemE ? cosize(take<0,2>(SmemLayoutE{})) : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L275)

<a id="rule-3a924ee4951f2"></a> `CollectiveMma`。流水级数 `StageSizeE` 取 `UseSmemE ? cosize(take<0,2>(SmemLayoutE{})) : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L276)

<a id="rule-dc5bb09ea4e3c"></a> `CollectiveMma`。流水级数 `StageSizeE` 取 `UseSmemE ? cosize(take<0,2>(SmemLayoutE{})) : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L276)

<a id="rule-658ad0c3c4dfd"></a> `CollectiveMma`。流水级数 `StageSizeE` 取 `UseSmemE ? cosize(take<0,2>(SmemLayoutE{})) : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L276)

<a id="rule-f7ad8b1ac923f"></a> `CollectiveMma`。流水级数 `StageSizeE` 取 `UseSmemE ? cosize(take<0,2>(SmemLayoutE{})) : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L235)

<a id="rule-af58085fdea74"></a> `CollectiveMma`。流水级数 `StageSizeE` 取 `UseSmemE ? cosize(take<0,2>(SmemLayoutE{})) : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L235)

<a id="rule-f9aab542f14c5"></a> `CollectiveMma`。流水级数 `StageSizeE` 取 `UseSmemE ? cosize(take<0,2>(SmemLayoutE{})) : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L235)

<a id="rule-ce2403580b882"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L174)

<a id="rule-d28ed469ba533"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L169)

<a id="rule-07225c644449a"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L124)

<a id="rule-80f571cb9a52c"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L174)

<a id="rule-aae0bf7073713"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L174)

<a id="rule-6b8e65a97d38c"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L174)

<a id="rule-074faf48e5d1e"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L169)

<a id="rule-b5dff42c55a4b"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L169)

<a id="rule-52bde067c968b"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L169)

<a id="rule-709b9f1d58cf9"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L130)

<a id="rule-aff477aecebad"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L124)

<a id="rule-e60c855fe6a6e"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L124)

<a id="rule-0de89e34c0ca5"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L133)

<a id="rule-ecbc0615460c3"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L127)

<a id="rule-1fe5cd665241a"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L133)

<a id="rule-24ad730a5be98"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L133)

<a id="rule-ad4b3c1c887bf"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L133)

<a id="rule-ba4d67917e508"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L127)

<a id="rule-d40bff89ac3e1"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L127)

<a id="rule-799cfcb1126c8"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L127)

<a id="rule-7e1d3a926c62b"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L166)

<a id="rule-1ddabc292ee62"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L161)

<a id="rule-c1c2d3036291e"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L125)

<a id="rule-1f43ac61680a8"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L116)

<a id="rule-d58f049e388aa"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L119)

<a id="rule-2e94be3839dc1"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L166)

<a id="rule-962238c2c8550"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L166)

<a id="rule-93d62ce12137a"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L166)

<a id="rule-ba94ce3cdb663"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L161)

<a id="rule-8bd1e41f71e9e"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L161)

<a id="rule-491bda5167e51"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L161)

<a id="rule-d065e515a3f7c"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L171)

<a id="rule-89ec71f4722fd"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L172)

<a id="rule-856d795ba58b4"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L172)

<a id="rule-9f52642f36cb9"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L172)

<a id="rule-fe24576137d85"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L123)

<a id="rule-f3c2285d90751"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L125)

<a id="rule-eb64d8218724f"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L125)

<a id="rule-50006a5177b62"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L125)

<a id="rule-27f1422a2e293"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L116)

<a id="rule-789918018e265"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L116)

<a id="rule-87b335d31976d"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L119)

<a id="rule-bd186dda213df"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L119)

<a id="rule-b6d367e983f44"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L119)

<a id="rule-b8623a147f6e7"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L132)

<a id="rule-136882a345020"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L132)

<a id="rule-e60deceef7a04"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L132)

<a id="rule-e3b8dadb716bd"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L137)

<a id="rule-4af56a193f9fc"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L137)

<a id="rule-44c3af39c635a"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L137)

<a id="rule-2ec3847e4d2a9"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L137)

<a id="rule-ed15bfb2d099c"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L131)

<a id="rule-9b277e1c013dd"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L131)

<a id="rule-5d25fd0f08a1a"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L131)

<a id="rule-653b39675c7d4"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L131)

<a id="rule-057a06a3a6f15"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L135)

<a id="rule-2b35d52132028"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L135)

<a id="rule-cc87c1180eb7a"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L135)

<a id="rule-d82bf45ca4f72"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L135)

<a id="rule-23b8b738cabac"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L129)

<a id="rule-c1bfb482e8269"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L129)

<a id="rule-f85eacde9867c"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L129)

<a id="rule-1e32c7088d98e"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L129)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
