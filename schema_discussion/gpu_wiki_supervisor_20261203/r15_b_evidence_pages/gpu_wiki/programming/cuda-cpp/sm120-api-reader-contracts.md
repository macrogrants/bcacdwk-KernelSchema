# SM120 · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-1ec9dd37a7d73f"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `~0U, needRescaleVec[i]`。 [mla_sm120.cu 第 1211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1211)

<a id="read-61039cb2b19a5b"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `q_base[h * DIM + idx % D_NOPE]`。 把 BF16 数值扩展为 FP32。实际传入 `q_base[h * DIM + d]`。 [fp8_quant.cuh 第 93 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/fp8_quant.cuh#L93)

<a id="read-bd80ad7c942702"></a> `__bfloat162float`。把 BF16 数值扩展为 FP32。实际传入 `x`。 [common.cuh 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/arch/common.cuh#L50)

<a id="read-c8f88c25506fc3"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 [fp8_quant.cuh 第 58 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/fp8_quant.cuh#L58)

<a id="read-d00db82a348f19"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[t][0] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[t][1] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[t][2] * il1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[t][3] * il1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[0] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[1] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[2] * il1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[3] * il1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[g][t][0] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[g][t][1] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[g][t][2] * il1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_o[g][t][3] * il1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[g][0] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[g][1] * il0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[g][2] * il1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `acc_rope[g][3] * il1`。 [prefill_kernel.cuh 第 576 行等 16 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L576)

<a id="read-19cf678f76d7e1"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `src(instM, instN)(iM, 0)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `src(instM, instN)(iM, 1)`。 [mla_sm120.cu 第 1015 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1015)

<a id="read-42bf864735955b"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w0`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w2`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w3`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_grp[g][0]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_grp[g][1]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_grp[g][2]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_grp[g][3]`。 [xv_rope_mma.cuh 第 66 行等 8 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/xv_rope_mma.cuh#L66)

<a id="read-dd448df754e922"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][0]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][1]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][2]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][3]`。 [decode_dsv4_kernel.cuh 第 586 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L586)

<a id="read-6d5686f0734a0b"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][0]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][1]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][2]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `w_pre[nt][3]`。 [decode_dsv3_2_kernel.cuh 第 511 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L511)

<a id="read-6cd17645fdaac0"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `x`。 [common.cuh 第 51 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/arch/common.cuh#L51)

<a id="read-c0ce8a961a8196"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `params.scale_softmax_log2`。 [nvfp4_attention_sm120_binding.cu 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L151)

<a id="read-e0178699ddec05"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, var, src_lane`。 [warpgroup.cuh 第 65 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/warpgroup.cuh#L65)

<a id="read-d009a0fe55567d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `~0U, scaleVec[m / 2], 16 * (m % 2) + 8 * i + lane / 4`。 [mla_sm120.cu 第 1224 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1224)

<a id="read-8d74486522e389"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&amax[h * NUM_SCALES + blk]), __float_as_int(fabsf(__bfloat162float(q_base[h * DIM + idx % D_NOPE])))`。 [fp8_quant.cuh 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/fp8_quant.cuh#L92)

<a id="read-7e389a68c358fe"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&sm.w_head_sc()[vc * HPB + gid]), __float_as_int(fmaxf(fabsf(w_pre[nt][0] * vsc0), fabsf(w_pre[nt][1] * vsc1)))`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&sm.w_head_sc()[vc * HPB + gid + 8]), __float_as_int(fmaxf(fabsf(w_pre[nt][2] * vsc0), fabsf(w_pre[nt][3] * vsc1)))`。 [decode_dsv4_kernel.cuh 第 609 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L609)

<a id="read-c85b434970bd14"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&sm.w_head_sc()[vc * HPB + gid]), __float_as_int(fmaxf(fabsf(w_pre[nt][0] * vsc0), fabsf(w_pre[nt][1] * vsc1)))`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&sm.w_head_sc()[vc * HPB + gid + 8]), __float_as_int(fmaxf(fabsf(w_pre[nt][2] * vsc0), fabsf(w_pre[nt][3] * vsc1)))`。 [decode_dsv3_2_kernel.cuh 第 536 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv3_2_kernel.cuh#L536)

<a id="read-3608d9c0531562"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&sm.w_head_sc_all[vc * HPB + gid]), __float_as_int(fmaxf(ws00, ws01))`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&sm.w_head_sc_all[vc * HPB + gid + 8]), __float_as_int(fmaxf(ws10, ws11))`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(&sm.w_head_sc_all()[g * SMG::WSC_GRP_STRIDE + vc * HPB + gid]), __float_as_int(fmaxf(ws00, ws01))`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>( &sm.w_head_sc_all()[g * SMG::WSC_GRP_STRIDE + vc * HPB + gid + 8]), __float_as_int(fmaxf(ws10, ws11))`。 [prefill_kernel.cuh 第 394 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L394)

<a id="read-b27fa72a690caa"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&devMaxShmem, cudaDevAttrMaxSharedMemoryPerBlockOptin, dev`。 [mla_sm120.cu 第 1865 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1865)

<a id="read-916aa0320b933d"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, device_id`。 [launcher.h 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L113)

<a id="read-b171d6ea0214a8"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, device`。 [launch.cuh 第 29 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/launch.cuh#L29)

<a id="read-8df5b720f6f18f"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device`。 [sparse_mla_sm120_decode_dsv4.cu 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv4.cu#L84)

<a id="read-370b7268ad5c51"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device`。 [sparse_mla_sm120_decode_dsv3_2.cu 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L83)

<a id="read-8cbb88f45e7bd7"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [sparse_mla_sm120_decode_dsv4.cu 第 16 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv4.cu#L16)

<a id="read-8392cf7526e4f0"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [sparse_mla_sm120_decode_dsv3_2.cu 第 28 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L28)

<a id="read-19cef87db38bbe"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [common.cuh 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/arch/common.cuh#L92)

<a id="read-2975affec7c20f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [nvfp4_attention_sm120_binding.cu 第 233 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L233)

<a id="read-7fa2102c40c6d8"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [launch.cuh 第 74 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/launch.cuh#L74)

<a id="read-4cc94af2751dfe"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [launcher.h 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L124)

<a id="read-10e1966ef95c2f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sparse_mla_sm120_decode_dsv4.cu 第 115 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv4.cu#L115)

<a id="read-d92ddbbe13281c"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sparse_mla_sm120_decode_dsv3_2.cu 第 111 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L111)

<a id="read-130988878fde5e"></a> `cudaLaunchKernelExC`。扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&config, (const void*)kernel, args`。 [sparse_mla_sm120_prefill.cu 第 97 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_prefill.cu#L97)

<a id="read-afad32a3a56edb"></a> `cute::Int`。将整数编码为 CuTe 的编译期常量。实际传入 `\ D, A, B, input_sf, weight_sf, global_sf, m, n, k, batch_count, gemmConfig, workspace, \ workspaceBytes, stream, occupancy`。模板选择 `CTA_K>, SWAP_AB, USE_STREAMK`。 [fp4_gemm_cutlass_template_sm120.h 第 93 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L93)

<a id="read-5fef848313ddf8"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_sparse_mla_sm120.py 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L188)

<a id="read-56c418fdafc700"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_sparse_mla_sm120.py 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L295)

<a id="read-1c0688df87c0f3"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_sparse_mla_sm120.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sparse_mla_sm120.py#L367)

<a id="read-7aef7daae12979"></a> `torch.testing.assert_close`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `output, ref_out, atol=0.05, rtol=0.05`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `out_lse, ref_lse, atol=0.05, rtol=0.05`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `out.squeeze(1), ref_out, atol=0.05, rtol=0.05`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `output.squeeze(1), ref_out, atol=0.05, rtol=0.05`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `out_3d, out_2d, atol=0, rtol=0`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `lse_3d, lse_2d, atol=0, rtol=0`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `output, torch.zeros_like(output)`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `out_lse, torch.full_like(out_lse, -1e+30)`。 [test_sparse_mla_sm120.py 第 367 行等 30 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sparse_mla_sm120.py#L367)

[返回SM120 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
