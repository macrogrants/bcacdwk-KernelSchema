# SM90 · 读具名调用的输入（16）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-42a97be62d3ca7"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1012 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1012)

<a id="read-f1f61bc84c85c0"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 507 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L507)

<a id="read-61c1fc5ed6a6c7"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_bmk_bnk_mn.cuh 第 151 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L151)

<a id="read-dceb712aa2ba38"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 645 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L645)

<a id="read-341999c113f506"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 595 行等 5 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L595)

<a id="read-b8c6b242d6b95c"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_array_tma_gmma_ss_warpspecialized.hpp 第 548 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L548)

<a id="read-f4c384a5d768c2"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 627 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L627)

<a id="read-6919bf4c3196f6"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 477 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L477)

<a id="read-f0c5f6b6a0429f"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized.hpp 第 472 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L472)

<a id="read-d363c6c26ced85"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp 第 557 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L557)

<a id="read-b6d296788dc53d"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [wgmma_sm90.cu 第 271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L271)

<a id="read-61f49d4ffa6040"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_tf32_hc_prenorm_gemm.cuh 第 227 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh#L227)

<a id="read-b894c4b360d283"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [wgmma_tma_sm90.cu 第 230 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L230)

<a id="read-0677abc61bed70"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 884 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L884)

<a id="read-100682ad97b477"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_multistage_gmma_rs_warpspecialized.hpp 第 533 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L533)

<a id="read-816f2c9be4308d"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [util_kernels.cuh 第 252 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L252)

<a id="read-4429385341be3b"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss.hpp 第 441 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L441)

<a id="read-83010e62bdef82"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp 第 801 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L801)

<a id="read-2c4d70f4c72867"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp 第 802 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L802)

<a id="read-e200c964adf52d"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 889 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L889)

<a id="read-2437520a4061bd"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 847 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L847)

<a id="read-64680a4a886a1d"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss.hpp 第 453 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L453)

<a id="read-c299da1f27b923"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 599 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L599)

<a id="read-46d7441c443bc7"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [wgmma_tma_sm90.cu 第 230 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L230)

<a id="read-e0f65af9ec83e6"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [phase1.cuh 第 268 行等 7 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L268)

<a id="read-0a0c982aa2446f"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 1061 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1061)

<a id="read-f7cf9360239a13"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [mma_sm90_gmma.hpp 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L76)

<a id="read-fa1faeb673e195"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_bf16_gemm.cuh 第 269 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L269)

<a id="read-1108bcb4fa35c0"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 926 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L926)

<a id="read-954fc3d1b7d1f2"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 507 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L507)

<a id="read-dddadd2be7c1e4"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [splitkv_mla.cuh 第 106 行等 3 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L106)

<a id="read-c845cb76f35f32"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 615 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L615)

<a id="read-771860f9d87bde"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [helpers.h 第 48 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/helpers.h#L48)

<a id="read-7883c1a0395138"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 600 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L600)

<a id="read-669f4496df48b2"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 615 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L615)

<a id="read-44d51d1ecfed63"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 952 行等 5 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L952)

<a id="read-9a18001cdb0ee4"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_implicit_gemm_gmma_ss_warpspecialized.hpp 第 717 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L717)

<a id="read-458dbb00564b07"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized.hpp 第 501 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L501)

<a id="read-96766dd31c8ae9"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 508 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L508)

<a id="read-76d40f1751eda5"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [wgmma_sm90.cu 第 271 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L271)

<a id="read-24359003a72289"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 697 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L697)

<a id="read-5ab14cf6da0d1c"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_ss_warpspecialized.hpp 第 500 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L500)

<a id="read-7b75370a9b2542"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [wgmma_sm90.cu 第 230 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L230)

<a id="read-e5472d137d980d"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 891 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L891)

<a id="read-caa5934be935a6"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_fp8_paged_mqa_logits.cuh 第 279 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh#L279)

<a id="read-8ae492ad4caaff"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 626 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L626)

<a id="read-03fb0f65a5edd9"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 626 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L626)

<a id="read-69997703b35e73"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 980 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L980)

<a id="read-ad3ed8ded7a4fe"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_multistage_gmma_ss_warpspecialized.hpp 第 425 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L425)

<a id="read-cf1f2f0de5a6b9"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_multistage_gmma_ss_warpspecialized.hpp 第 426 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L426)

<a id="read-71052f13085468"></a> `warpgroup_commit_batch`。异步组发起、提交和等待有各自语义；必须核消费/覆盖 buffer 相对实际 wait 的位置。。本调用没有显式数据实参。 [sm90_mma_multistage_gmma_rs_warpspecialized.hpp 第 534 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L534)

<a id="read-1859653e6a6a70"></a> `warpgroup_wait`。等待此前提交的异步 MMA 组降至模板所给的在飞上限。本调用没有显式数据实参。模板选择 `K_BLOCK_MAX - kNumKIterationsPerWarpBLoad`。 等待此前提交的异步 MMA 组降至模板所给的在飞上限。本调用没有显式数据实参。模板选择 `0`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1039 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1039)

[返回SM90 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
