# SM90 · 内核配置如何取值（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-975eed94a5e56"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L125)

<a id="rule-b120c8acdcba5"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L125)

<a id="rule-bb83d30da1c3f"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L125)

<a id="rule-b89f689354b87"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L125)

<a id="rule-f264645379c0e"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L125)

<a id="rule-3182e691dad9c"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L126)

<a id="rule-dcc8c7450e023"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L127)

<a id="rule-0fe143cb82df1"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L126)

<a id="rule-40ead3893de95"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L126)

<a id="rule-ca33ca0adf4c8"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L126)

<a id="rule-69e02380de810"></a> `CollectiveMma`。MMA 组织 `MMajorSFA` 取 `size<0,1>(InternalLayoutSFA{}.stride()) == 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L156)

<a id="rule-b5fabb16d9a4c"></a> `CollectiveMma`。MMA 组织 `MMajorSFA` 取 `size<0,1>(InternalLayoutSFA{}.stride()) == 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L156)

<a id="rule-46830b3bf560d"></a> `CollectiveMma`。MMA 组织 `MMajorSFA` 取 `size<0,1>(InternalLayoutSFA{}.stride()) == 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L156)

<a id="rule-7468f82a176d9"></a> `CollectiveMma`。MMA 组织 `MMajorSFA` 取 `size<0,1>(InternalLayoutSFA{}.stride()) == 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L156)

<a id="rule-d2d0a6340895c"></a> `CollectiveMma`。MMA 组织 `MMajorSFA` 取 `size<0,1>(LayoutSFA{}.stride()) == 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L139)

<a id="rule-0a1a42a53c693"></a> `CollectiveMma`。MMA 组织 `MMajorSFA` 取 `size<0,1>(LayoutSFA{}.stride()) == 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L137)

<a id="rule-bcd039a90ceb2"></a> `CollectiveMma`。MMA 组织 `MMajorSFA` 取 `size<0,1>(LayoutSFA{}.stride()) == 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L139)

<a id="rule-5f40cd24ef253"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L183)

<a id="rule-f54eaf4adc334"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L183)

<a id="rule-6b808fe8cc9ca"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L183)

<a id="rule-8ec435957b34b"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L183)

<a id="rule-eae1ef1b9db0e"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `IsTmaLoadSFA ? 128 / cutlass::sizeof_bits<ElementBlockScale>::value : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L183)

<a id="rule-e601ecf5755c8"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `IsTmaLoadSFA ? 128 / cutlass::sizeof_bits<ElementBlockScale>::value : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L181)

<a id="rule-8a6400a17df06"></a> `CollectiveMma`。对齐要求 `AlignmentSFA` 取 `IsTmaLoadSFA ? 128 / cutlass::sizeof_bits<ElementBlockScale>::value : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L183)

<a id="rule-6926e87657336"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L184)

<a id="rule-cad67770f2589"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L184)

<a id="rule-3224f582efa15"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L184)

<a id="rule-08a0bfc4aefe2"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L184)

<a id="rule-2cf628cf13ce9"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `IsTmaLoadSFB ? 128 / cutlass::sizeof_bits<ElementBlockScale>::value : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L184)

<a id="rule-6a1d85b921e56"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `IsTmaLoadSFB ? 128 / cutlass::sizeof_bits<ElementBlockScale>::value : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L182)

<a id="rule-5ea1dc2527c45"></a> `CollectiveMma`。对齐要求 `AlignmentSFB` 取 `IsTmaLoadSFB ? 128 / cutlass::sizeof_bits<ElementBlockScale>::value : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L184)

<a id="rule-74c05dd65543a"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L370)

<a id="rule-260794cedecbc"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L263)

<a id="rule-e26f0c4486f72"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L263)

<a id="rule-15c4bc1fa8a1f"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L282)

<a id="rule-598a35d687176"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L282)

<a id="rule-b43b4f5bd3be0"></a> `CollectiveMma`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L287)

<a id="rule-820cf79f3b5da"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `((IsTmaLoadSFA && IsTmaLoadSFB)? 1 : 33)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L146)

<a id="rule-b7486cb6ce35a"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `((IsTmaLoadSFA && IsTmaLoadSFB)? 1 : 33)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L144)

<a id="rule-59f25a2dc26c3"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `((IsTmaLoadSFA && IsTmaLoadSFB)? 1 : 33)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L146)

<a id="rule-02f57c000b320"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L119)

<a id="rule-60a9550e49244"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L201)

<a id="rule-1e746834459e3"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L201)

<a id="rule-604190cbcc39d"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L119)

<a id="rule-6bd604b90b973"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L119)

<a id="rule-ab188f9695012"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L121)

<a id="rule-08eac799f0776"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L121)

<a id="rule-af8fa7caa307b"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L121)

<a id="rule-7524c4719d32f"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L146)

<a id="rule-bc7a4986efffb"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L145)

<a id="rule-e33e0802d906e"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L145)

<a id="rule-9af193f9d18f8"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L215)

<a id="rule-cf3531a5681dc"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L215)

<a id="rule-2aea01856e46b"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L220)

<a id="rule-65adaa01546f5"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L117)

<a id="rule-1355b20585a09"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L118)

<a id="rule-18bd350b4117c"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L117)

<a id="rule-34f046ff6dffb"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L119)

<a id="rule-e47d0422333d5"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L119)

<a id="rule-7e0dd668566a2"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L119)

<a id="rule-219a28a281c55"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L120)

<a id="rule-98ebcc66a6646"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L153)

<a id="rule-26674748b458c"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L153)

<a id="rule-07c88c29f0126"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L154)

<a id="rule-9541e1016e51c"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L155)

<a id="rule-be175d5ff547c"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L154)

<a id="rule-0b95c169fb0c3"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L154)

<a id="rule-bea543a5ea28b"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L154)

<a id="rule-e22e6199d9df6"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L126)

<a id="rule-4dd6337099a78"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L126)

<a id="rule-277da7d182cb1"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L126)

<a id="rule-6dc468b5714d7"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L126)

<a id="rule-0eaa153e7f6a5"></a> `CollectiveMma`。线程布局 `NumProducerThreadEvents` 取 `33`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L122)

<a id="rule-61df10b7ce1e0"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `CUTE_STATIC_V(size(TiledMma{}))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L114)

<a id="rule-61c18f1003540"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `CUTE_STATIC_V(size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L115)

<a id="rule-8ca89e18231f7"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `CUTE_STATIC_V(size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L116)

<a id="rule-aa267371994bc"></a> `CollectiveMma`。线程布局 `ThreadCount` 取 `CUTE_STATIC_V(size(TiledMma{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L115)

<a id="rule-7a6277c547c9e"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L130)

<a id="rule-b8c835cf520b0"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L130)

<a id="rule-50290384d821b"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L130)

<a id="rule-9950eb159b33c"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L130)

<a id="rule-d551551b331d8"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L125)

<a id="rule-57d9c867db93d"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L123)

<a id="rule-e6232ecf397cd"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L125)

<a id="rule-1416cc75b83ca"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `ScaleGranularityM_ == 0 ? size<0>(TileShape{}) : ScaleGranularityM_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L124)

<a id="rule-5a64de8add257"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L128)

<a id="rule-82aeda831949d"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L128)

<a id="rule-57f3853c6de94"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L128)

<a id="rule-1d0432c81bd9a"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L128)

<a id="rule-c8889dc59e7e7"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L123)

<a id="rule-ee5ce57b8c695"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L121)

<a id="rule-68826d5a95119"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L123)

<a id="rule-57d885c1a83ae"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `ScaleGranularityN_ == 0 ? size<1>(TileShape{}) : ScaleGranularityN_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L125)

<a id="rule-927b765991dcf"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L129)

<a id="rule-a1b83d9b8352b"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L129)

<a id="rule-2b5dc6d4dff49"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L129)

<a id="rule-c7d0be6254dbc"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L129)

<a id="rule-46b6f7aaed51b"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L124)

<a id="rule-6598f3f6adea0"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L122)

<a id="rule-93fe266cdeb9a"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L124)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
