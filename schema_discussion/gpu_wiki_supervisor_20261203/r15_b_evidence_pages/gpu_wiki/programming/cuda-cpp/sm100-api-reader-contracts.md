# SM100 · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-3a6474bdf7815b"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, remaining[i] > 0`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, stored_topk_slot_idx >= 0`。 [sm100_fp8_fp4_mega_moe.cuh 第 495 行等 2 处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L495)

<a id="read-8d522761acaba4"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, remaining[i] > 0`。 将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, stored_topk_slot_idx >= 0`。 [sm100_bf16_mega_moe.cuh 第 452 行等 2 处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L452)

<a id="read-05a507197da20b"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, a, 0`。 [fmha_common.hpp 第 68 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/fmha_common.hpp#L68)

<a id="read-77760106613ad0"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, a_desc_lo, stage_idx`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, b_desc_lo, stage_idx`。 [sm100_bmk_bnk_mn.cuh 第 165 行等 2 处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L165)

<a id="read-892c0ca8960a11"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, a_desc_lo, static_cast<int>(stage_idx)`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, b_desc_lo, static_cast<int>(stage_idx)`。 [sm100_bf16_gemm.cuh 第 322 行等 2 处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L322)

<a id="read-c564774938239b"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, blockIdx.x, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, b_desc_lo, static_cast<int>(stage_idx)`。 [sm100_tf32_hc_prenorm_gemm.cuh 第 129 行等 2 处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L129)

<a id="read-8ff5b179506c40"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, cached_kv_page_coord, src_lane`。 [sm100_mqa_logits.cuh 第 200 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L200)

<a id="read-c3aef18f4ee3a4"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, lse_max, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, sum_lse, 0`。 [sm100_fmha_mla_reduction.hpp 第 138 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_reduction.hpp#L138)

<a id="read-341c6fe98e3b9f"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, lse_max, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, sum_lse, 0`。 [sm100_fmha_mla_reduction.hpp 第 148 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L148)

<a id="read-91a5b1fbce273f"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, scanned, 31`。 [sm100_paged_mqa_logits.cuh 第 133 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/scheduler/sm100_paged_mqa_logits.cuh#L133)

<a id="read-a596d690c07b3a"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_buff(threadIdx.x)), expf(lse - global_lse_max)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1955 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1955)

<a id="read-85bd5216765a9e"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_buff(threadIdx.x)), expf(lse - global_lse_max)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1954 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1954)

<a id="read-4ab34efef88995"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_buff(threadIdx.x)), expf(lse - global_lse_max)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1954 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1954)

<a id="read-5978fe48a31044"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_buff(threadIdx.x)), expf(lse - global_lse_max)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1951 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1951)

<a id="read-d867d15efe4d6c"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, count, count`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1956 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1956)

<a id="read-9e167566a472eb"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, count, count`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1955 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1955)

<a id="read-24492b56c3d169"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, count, count`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1955 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1955)

<a id="read-7d7bc8d206781a"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, count, count`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1952 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1952)

<a id="read-3c69b37870bb90"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_max_buff(threadIdx.x)), __float2int_rn(lse)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1969 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1969)

<a id="read-6af1a1cf2c6a30"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_max_buff(threadIdx.x)), __float2int_rn(lse)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1968 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1968)

<a id="read-ed2fcc839eda46"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_max_buff(threadIdx.x)), __float2int_rn(lse)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1968 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1968)

<a id="read-3ad6692ac66d77"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(gLSE_max_buff(threadIdx.x)), __float2int_rn(lse)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1965 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1965)

<a id="read-c51966bffbc8b5"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L212)

<a id="read-a6bf74172ed01a"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L212)

<a id="read-c4cea5273f8677"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 [fmha_cutlass_sm100.cuh 第 142 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L142)

<a id="read-1fdd0f329afcfd"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [helper.h 第 57 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/helper.h#L57)

<a id="read-7bc2ae0e96e947"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 454 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L454)

<a id="read-2929aa90191890"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 454 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L454)

<a id="read-c10775ce11b842"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [fmha.hpp 第 128 行等 3 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/device/fmha.hpp#L128)

<a id="read-56fde542ac7508"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [sm100_mla.hpp 第 176 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L176)

<a id="read-13891ff4d8a079"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [sm100_mla.hpp 第 161 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L161)

<a id="read-c1f8b7f07c238e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 454 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L454)

<a id="read-6bf23f856b5376"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 454 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L454)

<a id="read-48bbea8b321659"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [fmha_cutlass_sm100.cu 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmha_cutlass_sm100.cu#L138)

<a id="read-59c26568bc3881"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [gemm_groupwise_sm100.cu 第 143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/gemm_groupwise_sm100.cu#L143)

<a id="read-eea0b1a6cd88fd"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L451)

<a id="read-2af0dff2d17699"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 451 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L451)

<a id="read-215f09bdbce1a0"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fmha.hpp 第 125 行等 4 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/device/fmha.hpp#L125)

<a id="read-279629da68a695"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm100_mla.hpp 第 173 行等 7 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L173)

<a id="read-8086b443cb3da6"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm100_mla.hpp 第 159 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L159)

<a id="read-764d1161641c42"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 451 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L451)

<a id="read-c3a84ad6ee3b60"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fmha_cutlass_sm100.cuh 第 142 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L142)

<a id="read-fffc58df01e59f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 451 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L451)

<a id="read-c3dd5cabfc0d97"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `AccumulatorPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L103)

<a id="read-f17d45e1bd93bb"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `AccumulatorPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L103)

<a id="read-fa8ff6d2a492ec"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `AccumulatorPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 96 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L96)

<a id="read-fabea2e308ddaf"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `AccumulatorPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L94)

<a id="read-66fe0505d27043"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L102)

<a id="read-a336e8bd65619d"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L102)

<a id="read-76859524f8874b"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 95 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L95)

<a id="read-9abfa6e08e9e3b"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCPipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L93)

<a id="read-ff3afd74871157"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCQueryResponseStorage, 16`。 [sm100_pipeline_carveout.inl 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L115)

<a id="read-da231da9f35919"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCQueryResponseStorage, 16`。 [sm100_pipeline_carveout.inl 第 115 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L115)

<a id="read-8fcbf5fd99b860"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCQueryResponseStorage, 16`。 [sm100_pipeline_carveout.inl 第 109 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L109)

<a id="read-21a4c6d3eda252"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCQueryResponseStorage, 16`。 [sm100_pipeline_carveout.inl 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L106)

<a id="read-f7a35ccbad0895"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCThrottlePipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L104)

<a id="read-8318cc504183b9"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCThrottlePipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 104 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L104)

<a id="read-79f0355f84b5c6"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCThrottlePipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 97 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L97)

<a id="read-bd610fe64980da"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `CLCThrottlePipelineStorage, 16`。 [sm100_pipeline_carveout.inl 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L95)

<a id="read-9a4b9de463dd37"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `EpilogueThrottleStorage, 8`。 [sm100_pipeline_carveout.inl 第 99 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L99)

<a id="read-1097890a0b6da7"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `LoadOrderBarrierStorage, 16`。 [sm100_pipeline_carveout.inl 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L101)

<a id="read-6f481482fe5b8a"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `LoadOrderBarrierStorage, 16`。 [sm100_pipeline_carveout.inl 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L101)

<a id="read-c2117a287d392c"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `LoadOrderBarrierStorage, 16`。 [sm100_pipeline_carveout.inl 第 94 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L94)

<a id="read-7d89317036be6a"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `LoadOrderBarrierStorage, 16`。 [sm100_pipeline_carveout.inl 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L92)

<a id="read-aaa50db7adc1c6"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemBasePtrsStorage, 16`。 [sm100_pipeline_carveout.inl 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L116)

<a id="read-ae2a02223ed1c4"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemBasePtrsStorage, 16`。 [sm100_pipeline_carveout.inl 第 116 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L116)

<a id="read-9005c8c7402fc8"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemBasePtrsStorage, 16`。 [sm100_pipeline_carveout.inl 第 110 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L110)

<a id="read-b67b50cc056724"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemBasePtrsStorage, 16`。 [sm100_pipeline_carveout.inl 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L107)

<a id="read-d2a888b8e04bda"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemDeallocStorage, 16`。 [sm100_pipeline_carveout.inl 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L105)

<a id="read-b68918fb0bc659"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemDeallocStorage, 16`。 [sm100_pipeline_carveout.inl 第 105 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L105)

<a id="read-ac7570bc7ed960"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemDeallocStorage, 16`。 [sm100_pipeline_carveout.inl 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L96)

<a id="read-58db195ed3b2cd"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `TmemDeallocStorage, 8`。 [sm100_pipeline_carveout.inl 第 98 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L98)

<a id="read-03b0f65cc3007b"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `cutlass::round_up(CLCQueryResponseStorage, 16) + cutlass::round_up(TmemBasePtrsStorage, 16), 16`。 [sm100_pipeline_carveout.inl 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L114)

<a id="read-3f433534781fa6"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `cutlass::round_up(CLCQueryResponseStorage, 16) + cutlass::round_up(TmemBasePtrsStorage, 16), 16`。 [sm100_pipeline_carveout.inl 第 114 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L114)

<a id="read-a8858cc5edc4cb"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `cutlass::round_up(CLCQueryResponseStorage, 16) + cutlass::round_up(TmemBasePtrsStorage, 16), 16`。 [sm100_pipeline_carveout.inl 第 108 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L108)

<a id="read-c0cbc1891b5cf5"></a> `cutlass::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `cutlass::round_up(CLCQueryResponseStorage, 16) + cutlass::round_up(TmemBasePtrsStorage, 16), 16`。 [sm100_pipeline_carveout.inl 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L105)

<a id="read-3110cd5f95d2b7"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gemm_sm100_blockscaled.py 第 67 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L67)

<a id="read-546b162befa707"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gemm_sm100_blockscaled.py 第 535 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L535)

<a id="read-73a4cabc7acf1c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gemm_sm100_blockscaled.py 第 686 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L686)

<a id="read-341257690afc9f"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gemm_sm100_blockscaled.py 第 750 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L750)

<a id="read-194ede53f5e09c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gemm_sm100_blockscaled.py 第 800 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L800)

<a id="read-b5aa0b6e0c28a0"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gemm_sm100_blockscaled.py 第 882 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L882)

<a id="read-9b396eeabeeef4"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_tgv_gemm_sm100_reference_correctness.py 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_tgv_gemm_sm100_reference_correctness.py#L41)

<a id="read-16812b2fe857e9"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_tgv_gemm_sm100_reference_correctness.py 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_tgv_gemm_sm100_reference_correctness.py#L50)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
