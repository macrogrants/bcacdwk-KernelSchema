# SM100 · 输入与测试条件（29）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1f798bb2b712e"></a> 测试要求 `gemm.can_implement(arguments) == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L209)

<a id="rule-3a0f7dfd2f0d2"></a> 测试要求 `gemm.initialize(arguments, workspace.get()) == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L210)

<a id="rule-e844d48819188"></a> 测试要求 `gemm.initialize(arguments, workspace.get()) == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L210)

<a id="rule-f97bc6904b064"></a> 测试要求 `gemm.run() == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L211)

<a id="rule-4b7491f2f2b76"></a> 测试要求 `gemm.run() == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L211)

<a id="rule-c50d3e9c1a746"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L699)

<a id="rule-c468e9486e4f3"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L716)

<a id="rule-ccd89ca48edbe"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L701)

<a id="rule-2eea0e5401905"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L716)

<a id="rule-09e3342fb1d00"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L680)

<a id="rule-c1a6ffb242442"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L716)

<a id="rule-43f750d482731"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L694)

<a id="rule-a63ec0f5b9f21"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L716)

<a id="rule-6cf48bd1b46e2"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L615)

<a id="rule-40dec3b95fb4a"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L648)

<a id="rule-4b539e178a17d"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L648)

<a id="rule-8c84b36ea110c"></a> `::store`。测试失败的条件是该谓词不成立：`size(tTR_rAcc) % DispatchPolicy::FragmentSize == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L643)

<a id="rule-5bd84d1014b99"></a> 入口要求 `dk_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L151)

<a id="rule-71c638b1a7e82"></a> 入口要求 `do_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L153)

<a id="rule-3329549eaffe2"></a> 入口要求 `dq_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L150)

<a id="rule-6cd7f663222f8"></a> 入口要求 `dv_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L152)

<a id="rule-314d0126776d1"></a> 入口要求 `k_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L146)

<a id="rule-2295fce7ff53e"></a> 入口要求 `lse_stride0 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L149)

<a id="rule-30a19b71ca009"></a> 入口要求 `o_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L148)

<a id="rule-ba4c9ed59eed2"></a> 入口要求 `q_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L145)

<a id="rule-0c61172e90275"></a> 入口要求 `v_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_bwd_sm100.cuh#L147)

<a id="rule-1f07571178593"></a> `ChunkDeltaRuleFwdH.__call__`。断言要求 `self.BT % vnew_thr_dim1` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L478)

<a id="rule-c8d2ab596a515"></a> `ChunkDeltaRuleFwdH.__init__`。断言要求 （`head_dim_k` 等于 `128`） 且 （`head_dim_v` 等于 `128`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L107)

<a id="rule-d09d26a701736"></a> `ChunkDeltaRuleFwdH._plan_tmem_offsets`。断言要求 `total` 不超过 `SM100_TMEM_CAPACITY_COLS`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L199)

<a id="rule-a4ac493af0094"></a> `ChunkGlaFwdO.__call__`。分支 `cutlass.const_expr(self.is_varlen)`。断言要求 `self.BT % o_thr_dim0` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L595)

<a id="rule-7540121369963"></a> `ChunkGlaFwdO.__init__`。断言要求 （`head_dim_k` 等于 `128`） 且 （`head_dim_v` 等于 `128`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L121)

<a id="rule-b4ba0070aa32f"></a> `ChunkGlaFwdO._plan_tmem_offsets`。断言要求 `total` 不超过 `SM100_TMEM_CAPACITY_COLS`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L252)

<a id="rule-a106b8ae5fcb8"></a> `ChunkKdaBwdWyDqkgFused.__init__`。断言要求 `chunk_size` 等于 `64`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L372)

<a id="rule-21e11bbe859e9"></a> `ChunkKdaBwdWyDqkgFused.__init__`。断言要求 （`head_dim_k` 等于 `128`） 且 （`head_dim_v` 等于 `128`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L373)

<a id="rule-c1999187d6342"></a> `ChunkKdaBwdWyDqkgFused._compute_grid`。断言要求 `total_nt` 对象不同于 `None`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L467)

<a id="rule-4de5258ec0164"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align16_blockwise / 128x128x128_1x1x1_2x2x32_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L268)

<a id="rule-97d3dd2d71051"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align16_blockwise / 128x128x128_1x1x1_2x2x32_scale_direct_store`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L281)

<a id="rule-996c582bccc15"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_2sm_f32_align16_blockwise / 256x128x128_2x1x1_64x4x32_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L295)

<a id="rule-bccf15963f832"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align16_blockwise / 128x128x128_1x1x1_1x128x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L309)

<a id="rule-bc69932c53853"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_2sm_f32_align16_blockwise / 256x128x128_2x1x1_1x128x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L323)

<a id="rule-33b8d113cb58d"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_2sm_f32_align16_blockwise / 256x128x128_2x1x1_64x64x64_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L338)

<a id="rule-6bbc2b1b1acb6"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align16_blockwise / 128x128x128_1x1x1_2x2x32_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L268)

<a id="rule-69d07df9e926a"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align16_blockwise / 128x128x128_1x1x1_2x2x32_scale_direct_store`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L281)

<a id="rule-1fe8e480edf68"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_2sm_f32_align16_blockwise / 256x128x128_2x1x1_64x4x32_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L295)

<a id="rule-7adbbbb3840be"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align16_blockwise / 128x128x128_1x1x1_1x128x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L309)

<a id="rule-8599ea2da1ff5"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_2sm_f32_align16_blockwise / 256x128x128_2x1x1_1x128x128_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L323)

<a id="rule-1fe2d6e6b68d8"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_2sm_f32_align16_blockwise / 256x128x128_2x1x1_64x64x64_scale`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L338)

<a id="rule-1921d5c8ec555"></a> 入口要求 `k_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L248)

<a id="rule-4d8a140dba103"></a> 入口要求 `lse_stride0 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L251)

<a id="rule-929509ee2a768"></a> 入口要求 `o_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L250)

<a id="rule-e722a6eb08ea1"></a> 入口要求 `q_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L247)

<a id="rule-4c513023b3a1d"></a> 入口要求 `v_stride2 == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L249)

<a id="rule-4c8e888fc8d2a"></a> `KDAChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L488)

<a id="rule-a2a3155870288"></a> `KDAChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode == self.k_major_mode_kv)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L492)

<a id="rule-758d7c32f22d2"></a> `KDAChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.o_layout != utils.LayoutEnum.COL_MAJOR)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L490)

<a id="rule-e9f212db5f2ef"></a> `KDAChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.q_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L486)

<a id="rule-df6c5afd3a6e8"></a> `KDAChunkwise.__init__`。断言要求 `self.NK_SC` 等于 `2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L193)

<a id="rule-14dacfe644f9d"></a> `KDAChunkwise._plan_tmem_offsets`。断言要求 `num_tmem_cols_total` 不超过 `SM100_TMEM_CAPACITY_COLS`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L310)

<a id="rule-86fadef274a06"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`。断言要求 `epitile[0]` 等于 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4599)

<a id="rule-2986fcc24d68d"></a> `KDAChunkwise.local_tile_partition_for_mma_operand`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(operand_mode == 'A')）) and (非（cutlass.const_expr(operand_mode == 'B')）) and (非（cutlass.const_expr(operand_mode == 'C')）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5541)

<a id="rule-1e26d808dc4a1"></a> `KDAChunkwise.local_tile_partition_for_mma_operand`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(operand_mode == 'B')）) and (非（cutlass.const_expr(operand_mode == 'C')）) and (非（cutlass.const_expr(operand_mode == 'A')）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5524)

<a id="rule-897aa09fef162"></a> `KDAChunkwise.scale_M_inverse_with_beta`。断言要求 `sM.element_type` 等于 `cutlass.BFloat16`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4881)

<a id="rule-ff3c7f8e4a10b"></a> `LinearAttentionChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L360)

<a id="rule-8b24dc33889a2"></a> `LinearAttentionChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode == self.k_major_mode_kv)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L364)

<a id="rule-e4d22fc719c5d"></a> `LinearAttentionChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.o_layout != utils.LayoutEnum.COL_MAJOR)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L362)

<a id="rule-725a7580d3c32"></a> `LinearAttentionChunkwise.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.q_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L358)

<a id="rule-b672a600a34d9"></a> `LinearAttentionChunkwise._plan_tmem_offsets`。断言要求 `num_tmem_cols_total` 不超过 `SM100_TMEM_CAPACITY_COLS`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L227)

<a id="rule-401df9480683a"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`。断言要求 `epitile[0]` 等于 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1791)

<a id="rule-6a08516f69269"></a> `LinearAttentionChunkwise.local_tile_partition_for_mma_operand`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(operand_mode == 'A')）) and (非（cutlass.const_expr(operand_mode == 'B')）) and (非（cutlass.const_expr(operand_mode == 'C')）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L2001)

<a id="rule-d9a50fc509642"></a> `LinearAttentionChunkwise.local_tile_partition_for_mma_operand`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(operand_mode == 'B')）) and (非（cutlass.const_expr(operand_mode == 'C')）) and (非（cutlass.const_expr(operand_mode == 'A')）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1984)

<a id="rule-f5ec9fd1e4af3"></a> `LinearAttentionChunkwiseDecay.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L445)

<a id="rule-f7da2b8c7bbde"></a> `LinearAttentionChunkwiseDecay.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode == self.k_major_mode_kv)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L449)

<a id="rule-1897a1a6164d0"></a> `LinearAttentionChunkwiseDecay.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.o_layout != utils.LayoutEnum.COL_MAJOR)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L447)

<a id="rule-39f2ffab233a3"></a> `LinearAttentionChunkwiseDecay.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.q_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L443)

<a id="rule-a70f99daee107"></a> `LinearAttentionChunkwiseDecay.__init__`。断言要求 （`K` 等于 `128`） 且 （`V` 等于 `128`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L131)

<a id="rule-ce058dc790f5f"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`。断言要求 `num_tmem_cols_total` 不超过 `SM100_TMEM_CAPACITY_COLS`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L270)

<a id="rule-cf8758e1712fb"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`。断言要求 `epitile[0]` 等于 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2482)

<a id="rule-2e00d606c8376"></a> `LinearAttentionChunkwiseDecay.local_tile_partition_for_mma_operand`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(operand_mode == 'A')）) and (非（cutlass.const_expr(operand_mode == 'B')）) and (非（cutlass.const_expr(operand_mode == 'C')）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2759)

<a id="rule-8725250b66d2d"></a> `LinearAttentionChunkwiseDecay.local_tile_partition_for_mma_operand`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(operand_mode == 'B')）) and (非（cutlass.const_expr(operand_mode == 'C')）) and (非（cutlass.const_expr(operand_mode == 'A')）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2738)

<a id="rule-ab54487691813"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L358)

<a id="rule-510c01f0e03d8"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`。抛出 `TypeError` 的分支条件为 `(非（cutlass.const_expr(mA.element_type == cutlass.Uint8 and mB.element_type == cutlass.Uint8)）) and (cutlass.const_expr(mA.element_type != mB.element_type))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2156)

<a id="rule-fe3039a4c245b"></a> `_skip_if_not_sm100`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L22)

<a id="rule-a39e7ffa978c0"></a> `check_determinism`。断言要求 `torch.equal(dA_out, ref_dA)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L162)

<a id="rule-d5006989aa6e0"></a> `check_determinism`。断言要求 `torch.equal(db_out, ref_db)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L163)

<a id="rule-eaa5f6e80128b"></a> `check_determinism`。断言要求 `torch.equal(dg_out, ref_dg)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L161)

<a id="rule-01dba751f0fdf"></a> `check_determinism`。断言要求 `torch.equal(dk_out, ref_dk)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L159)

<a id="rule-b940ab6498ae0"></a> `check_determinism`。断言要求 `torch.equal(dq_out, ref_dq)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L158)

<a id="rule-39acd0f3338a4"></a> `check_determinism`。断言要求 `torch.equal(dv_out, ref_dv)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L160)

<a id="rule-afc7495e557ce"></a> `check_determinism`。断言要求 `torch.isfinite(dA_out).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L157)

<a id="rule-4b11abca80b61"></a> `check_determinism`。断言要求 `torch.isfinite(db_out).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L155)

<a id="rule-81bdd55f71841"></a> `check_determinism`。断言要求 `torch.isfinite(dg_out).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L156)

<a id="rule-986296ed44098"></a> `check_determinism`。断言要求 `torch.isfinite(dk_out).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L153)

<a id="rule-9f1037b74462a"></a> `check_determinism`。断言要求 `torch.isfinite(dq_out).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L152)

<a id="rule-0db48ad6d5c0a"></a> `check_determinism`。断言要求 `torch.isfinite(dv_out).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L154)

<a id="rule-19f49f6606ad4"></a> `check_determinism`。断言要求 `torch.isnan(dA_out).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L151)

<a id="rule-9f2d53038903a"></a> `check_determinism`。断言要求 `torch.isnan(db_out).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L149)

<a id="rule-c270eb609721e"></a> `check_determinism`。断言要求 `torch.isnan(dg_out).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L150)

<a id="rule-93b41c7e0f0c3"></a> `check_determinism`。断言要求 `torch.isnan(dk_out).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L147)

<a id="rule-5510ad44ccbfe"></a> `check_determinism`。断言要求 `torch.isnan(dq_out).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L146)

<a id="rule-87d31072e1b7b"></a> `check_determinism`。断言要求 `torch.isnan(dv_out).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L148)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
