# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-c027da77e822ca"></a> `build_env(backend,roots,gpu_id)`：该函数显式返回 env。 [benchmark_fuse_moe.py，157](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L157)

<a id="source-3586d04d93ce17"></a> `run_nsys_profile(backend,roots,gpu_id,worker_args,report_file,meta_out)`：该函数显式返回 attempt。 [benchmark_fuse_moe.py，239](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L239)

<a id="source-24e740b6a207b8"></a> 入口 `profile_one(backend,roots,gpu_id,model,bs,tp,ep,output_dir,tag,models)` 转调 run_nsys_profile, np.percentile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [benchmark_fuse_moe.py，320](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L320)

<a id="source-4e7298cffe4f90"></a> 在本实现 `dispatch_t`。绑定 cub::DispatchReduce（剩余模板参数见原行）。 [tuning.rst，145](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/tuning.rst#L145)

<a id="source-aa68403035037d"></a> 在本实现 `dispatch_t`。绑定 cub::DispatchReduce（剩余模板参数见原行）。 [tuning.rst，156](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/tuning.rst#L156)

<a id="source-efa12d475e7f2c"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetch（剩余模板参数见原行）。 [README.md，36](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/README.md#L36)

<a id="source-a93169fbe1e825"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetch（剩余模板参数见原行）。 [README.md，36](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/README.md#L36)

<a id="source-62fbc2a3cc3096"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetch（剩余模板参数见原行）。 [README.md，36](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/README.md#L36)

<a id="source-f722fd622ec655"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA（剩余模板参数见原行）。 [README.md，39](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/README.md#L39)

<a id="source-0925e5d66bd163"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA（剩余模板参数见原行）。 [README.md，39](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/README.md#L39)

<a id="source-abb55c3b129451"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA（剩余模板参数见原行）。 [README.md，39](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/README.md#L39)

<a id="source-9d3144b9c0b0c2"></a> `forward(self,input,target,precomputed_lse)`：该函数显式返回 (loss, z_loss), loss。 [cross_entropy.py，47](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/losses/cross_entropy.py#L47)

<a id="source-8796bc846a1783"></a> `moe_comm_prepare_indices(gathered_target_rank_ids,real_rank_token_count_cum_sum,max_token_count_per_rank,expert_count,top_k,ep_ran`：该函数显式返回 (local_gather_indices, send_rank_count_cum_sum, send_rank_local_indices, recv_rank_count_cum_sum, recv_ra。 [trtllm_alltoall.py，38](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_alltoall.py#L38)

<a id="source-f44eb46de9a1ae"></a> `compute_target_rank_id(token_selected_experts,expert_count,ep_size)`：该函数显式返回 token_target_rank_ids。 [trtllm_alltoall.py，475](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_alltoall.py#L475)

<a id="source-2d061beaa5f6bc"></a> 入口 `enumerate_kernels(src_target,gen_dir)` 转调 enumerate_hmma_flash_kernels, enumerate_qmma_flash_kernels。静态转调只能确定调用链，不证明一次指定输入实际运行。 [generate_kernels.py，40](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/generate_kernels.py#L40)

<a id="source-1430e935bb4bb0"></a> 在本实现 `ArchTag`。绑定 arch::Sm90（剩余模板参数见原行）。 [gemm_api_3x.md，284](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api_3x.md#L284)

<a id="source-b0935fb189ca89"></a> 在本实现 `ArchTag`。绑定 arch::Sm90（剩余模板参数见原行）。 [gemm_api_3x.md，284](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L284)

<a id="source-3618b8290a4849"></a> 在本实现 `Schedule`。绑定 KernelSchedule（剩余模板参数见原行）。 [gemm_api_3x.md，285](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api_3x.md#L285)

<a id="source-9d50e0b15f475d"></a> 在本实现 `Schedule`。绑定 KernelSchedule（剩余模板参数见原行）。 [gemm_api_3x.md，285](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L285)

<a id="source-6fee359033e092"></a> 在本实现 `ArchTag`。绑定 cutlass::arch::Sm90（剩余模板参数见原行）。 [quickstart.md，370](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L370)

<a id="source-45d8ef4910562b"></a> 在本实现 `ArchTag`。绑定 cutlass::arch::Sm90（剩余模板参数见原行）。 [quickstart.md，370](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L370)

<a id="source-a0387c9c7b3b27"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::collective::KernelScheduleAuto（剩余模板参数见原行）。 [quickstart.md，375](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L375)

<a id="source-75d701553e7091"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::collective::KernelScheduleAuto（剩余模板参数见原行）。 [quickstart.md，375](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L375)

<a id="source-5d5a0820269138"></a> 在本实现 `EpilogueSchedule`。绑定 cutlass::epilogue::TmaWarpSpecialized1Sm（剩余模板参数见原行）。 [quickstart.md，686](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L686)

<a id="source-1f957e666a104c"></a> 在本实现 `EpilogueSchedule`。绑定 cutlass::epilogue::TmaWarpSpecialized1Sm（剩余模板参数见原行）。 [quickstart.md，686](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L686)

<a id="source-e5a29bac81597b"></a> 在本实现 `MainloopSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecialized1SmSm100（剩余模板参数见原行）。 [quickstart.md，712](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L712)

<a id="source-bcb3e3e944fbd0"></a> 在本实现 `MainloopSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecialized1SmSm100（剩余模板参数见原行）。 [quickstart.md，712](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L712)

<a id="source-1ccc1087e94d45"></a> 在本实现 `ArchTag`。绑定 arch::Sm90（剩余模板参数见原行）。 [gemm_api_3x.md，286](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L286)

<a id="source-5bc12dbc266971"></a> 在本实现 `Schedule`。绑定 KernelSchedule（剩余模板参数见原行）。 [gemm_api_3x.md，287](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L287)

<a id="source-93f7f3a190f1db"></a> 在本实现 `ArchTag`。绑定 cutlass::arch::Sm90（剩余模板参数见原行）。 [quickstart.md，367](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L367)

<a id="source-e67d915049e383"></a> 在本实现 `KernelSchedule`。绑定 cutlass::gemm::collective::KernelScheduleAuto（剩余模板参数见原行）。 [quickstart.md，372](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L372)

<a id="source-a149161c4438fe"></a> 在本实现 `EpilogueSchedule`。绑定 cutlass::epilogue::TmaWarpSpecialized1Sm（剩余模板参数见原行）。 [quickstart.md，683](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L683)

<a id="source-ebccf9c791cc9b"></a> 在本实现 `MainloopSchedule`。绑定 cutlass::gemm::KernelTmaWarpSpecialized1SmSm100（剩余模板参数见原行）。 [quickstart.md，709](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L709)

<a id="source-029ec6bbb2b48e"></a> 入口 `compile_cpp_to_ltoir(source,arch)` 转调 program.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_cpp_compile.py，35](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_cpp_compile.py#L35)

<a id="source-ea252dd7aa26a0"></a> 入口 `schedule(self)` 转调 nx.topological_sort。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_manager.py，143](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_manager.py#L143)

<a id="source-1755a8383ffeed"></a> 入口 `schedule(self)` 转调 nx.topological_sort。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_manager.py，143](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/pass_manager.py#L143)

<a id="source-b786fff9714d68"></a> 入口 `schedule(self)` 转调 nx.topological_sort。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_manager.py，143](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/pass_manager.py#L143)

<a id="source-ee01a88348b308"></a> 接口字段 `inputs/target_probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_speculative_plus_1', 'vocab_size']。这是此接口声明的返回或输入表示。 [chain_speculative_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/chain_speculative_sampling_v32000.json#L1)

[返回接口的参数、形状和实际转调专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)
