# PORTABLE · 内核配置如何取值（110）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-25a4fa239aa6a"></a> `gen_device.update_b2b_args`。流水级数 `stages_temp` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L165)

<a id="rule-b466ba8e65013"></a> `gen_device.update_b2b_args`。流水级数 `stages_temp` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L165)

<a id="rule-d97ecb3d378a0"></a> `gen_device.update_b2b_args`。流水级数 `stages_temp` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L165)

<a id="rule-51a4053b6ada9"></a> `gen_device.update_b2b_args`。线程布局 `ThreadBlockShape_str` 取 `'ThreadblockShape' + cnt_str`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L240)

<a id="rule-b231a239a8d2f"></a> `gen_device.update_b2b_args`。线程布局 `ThreadBlockShape_str` 取 `'ThreadblockShape' + cnt_str`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L240)

<a id="rule-ea9394140ad91"></a> `gen_device.update_b2b_args`。线程布局 `ThreadBlockShape_str` 取 `'ThreadblockShape' + cnt_str`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L240)

<a id="rule-eaa2c02789149"></a> `gen_device.update_b2b_args`。分支 `Max_Ntile >= 256`。warp 配置 `warp_M_tile` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L163)

<a id="rule-007a5d0d6e01c"></a> `gen_device.update_b2b_args`。分支 `Max_Ntile >= 256`。warp 配置 `warp_M_tile` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L163)

<a id="rule-ac2fa3d86dca6"></a> `gen_device.update_b2b_args`。分支 `Max_Ntile >= 256`。warp 配置 `warp_M_tile` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L163)

<a id="rule-02f0b350e70a6"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；mnk[1] > 512`。tile 配置 `tile_mnk[1]` 取 `1024`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L192)

<a id="rule-cb21a0d6b93b5"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；mnk[1] > 512`。tile 配置 `tile_mnk[1]` 取 `1024`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L192)

<a id="rule-30199f14db8cc"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；mnk[1] > 512`。tile 配置 `tile_mnk[1]` 取 `1024`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L192)

<a id="rule-7147879853c48"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；mnk[1] > 256`。tile 配置 `tile_mnk[1]` 取 `512`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L194)

<a id="rule-578bc40196cdf"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；mnk[1] > 256`。tile 配置 `tile_mnk[1]` 取 `512`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L194)

<a id="rule-e7e4f85f3c375"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；mnk[1] > 256`。tile 配置 `tile_mnk[1]` 取 `512`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L194)

<a id="rule-ece0f9746cd2c"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；mnk[1] > 128`。tile 配置 `tile_mnk[1]` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L196)

<a id="rule-b229ee9df8e3e"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；mnk[1] > 128`。tile 配置 `tile_mnk[1]` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L196)

<a id="rule-d33fac6406272"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；mnk[1] > 128`。tile 配置 `tile_mnk[1]` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L196)

<a id="rule-f180c9aa6768d"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；mnk[1] > 64`。tile 配置 `tile_mnk[1]` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L198)

<a id="rule-8400379a3dd3c"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；mnk[1] > 64`。tile 配置 `tile_mnk[1]` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L198)

<a id="rule-7703970f572c1"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；mnk[1] > 64`。tile 配置 `tile_mnk[1]` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L198)

<a id="rule-6443e5b03d86f"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；非（mnk[1] > 64）；mnk[1] > 32`。tile 配置 `tile_mnk[1]` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L200)

<a id="rule-2f7e8eb946d66"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；非（mnk[1] > 64）；mnk[1] > 32`。tile 配置 `tile_mnk[1]` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L200)

<a id="rule-9cecce6538133"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；非（mnk[1] > 64）；mnk[1] > 32`。tile 配置 `tile_mnk[1]` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L200)

<a id="rule-0ab06e59b1149"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；非（mnk[1] > 64）；非（mnk[1] > 32）`。tile 配置 `tile_mnk[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L202)

<a id="rule-c52516e06a737"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；非（mnk[1] > 64）；非（mnk[1] > 32）`。tile 配置 `tile_mnk[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L202)

<a id="rule-1452c0f99643e"></a> `gen_device.update_b2b_args`。分支 `非（mnk[1] > 1024）；非（mnk[1] > 512）；非（mnk[1] > 256）；非（mnk[1] > 128）；非（mnk[1] > 64）；非（mnk[1] > 32）`。tile 配置 `tile_mnk[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L202)

<a id="rule-5fef5f7239438"></a> `gen_fmha_v2_module`。数据类型 `dtype_map` 取 `{torch.float16: 'fp16', torch.bfloat16: 'bf16', torch.float8_e4m3fn: 'e4m3'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1999)

<a id="rule-a6f6187a094c6"></a> `gen_fmha_v2_module`。数据类型 `output_dtype_str` 取 `dtype_map[output_dtype] if output_dtype is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L2005)

<a id="rule-461d58a0980c5"></a> `gen_gemm_sm100_module`。MMA 的 SM 参与数 `mma_sm_list` 取 `[1, 2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L468)

<a id="rule-c1865e114d4c5"></a> `gen_gemm_sm100_module`。MMA 的 SM 参与数 `mma_sm_list` 取 `[1, 2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L491)

<a id="rule-513bf1dd097a1"></a> `gen_gemm_sm100_module`。数据类型 `dtype_a_list` 取 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L489)

<a id="rule-aa7fcf1569332"></a> `gen_gemm_sm100_module`。数据类型 `dtype_d_list` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L490)

<a id="rule-869fd36042f92"></a> `gen_gemm_sm100_module`。数据类型 `dtype_in_list` 取 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L465)

<a id="rule-e6e8e68fd1401"></a> `gen_gemm_sm100_module`。数据类型 `dtype_out_list` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L466)

<a id="rule-1e68d81bb36c5"></a> `gen_gemm_sm100_module`。缩放项 `scale_major_k_list` 取 `['true', 'false']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L467)

<a id="rule-58e8c25c881b7"></a> `gen_gemm_sm100_module_cutlass_bf16`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L316)

<a id="rule-543eb57af4fd9"></a> `gen_gemm_sm100_module_cutlass_fp4`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L94)

<a id="rule-85dcd99d3c51e"></a> `gen_gemm_sm100_module_cutlass_fp8`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L265)

<a id="rule-aea266ebd2ee2"></a> `gen_gemm_sm100_module_cutlass_mxfp8`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L366)

<a id="rule-709d34d12e980"></a> `gen_gemm_sm103_module_cutlass_fp4`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L143)

<a id="rule-467d93a693735"></a> `gen_gemm_sm103_module_cutlass_fp4`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L162)

<a id="rule-6453f518aa2aa"></a> `gen_gemm_sm120_module`。数据类型 `dtype_a_list` 取 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L601)

<a id="rule-0415837eb3841"></a> `gen_gemm_sm120_module`。数据类型 `dtype_d_list` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L602)

<a id="rule-babc79a87c454"></a> `gen_gemm_sm120_module`。数据类型 `dtype_d_list` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L621)

<a id="rule-93d23800b0415"></a> `gen_gemm_sm120_module`。数据类型 `dtype_in_list` 取 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L545)

<a id="rule-aac0ea8a90f49"></a> `gen_gemm_sm120_module`。数据类型 `dtype_out_list` 取 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L546)

<a id="rule-54216d9bab1af"></a> `gen_gemm_sm120_module`。缩放项 `scale_major_k_list` 取 `['true', 'false']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L547)

<a id="rule-67faf82fda0e0"></a> `gen_gemm_sm120_module_cutlass_fp4`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L211)

<a id="rule-b4532895228b8"></a> `gen_gemm_sm120_module_cutlass_mxfp8`。数据类型 `dtype_list` 取 `['__nv_bfloat16', 'half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L414)

<a id="rule-e586d51b22648"></a> `gen_mixed_comm_module`。数据类型 `dtype_list` 取 `['nv_half', 'nv_bfloat16']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/comm.py#L116)

<a id="rule-469f0c89da4f3"></a> `gen_pod_module`。数据类型 `additional_scalar_dtypes` 取 `['float', 'float', 'float', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L621)

<a id="rule-f47be7d88187e"></a> `gen_pod_module`。数据类型 `additional_tensor_dtypes` 取 `['uint8_t', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L614)

<a id="rule-2bfb3d030f15c"></a> `gen_single_prefill_module`。分支 `backend == 'fa2'`。数据类型 `additional_scalar_dtypes` 取 `['double', 'double', 'double', 'double']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L535)

<a id="rule-bb457c4f4b219"></a> `gen_single_prefill_module`。分支 `backend == 'fa2'`。数据类型 `additional_tensor_dtypes` 取 `['uint8_t', 'float', 'uint8_t', 'uint8_t']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L528)

<a id="rule-a5a1dd426ada6"></a> `gen_single_prefill_module`。分支 `非（backend == 'fa2'）；not fp8_enabled`。数据类型 `additional_scalar_dtypes` 取 `['double', 'double', 'double']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L543)

<a id="rule-c0101d8ec05f6"></a> `gen_single_prefill_module`。分支 `非（backend == 'fa2'）；not fp8_enabled`。数据类型 `additional_tensor_dtypes` 取 `['float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L541)

<a id="rule-eac5deaa5a5e8"></a> `gen_single_prefill_module`。分支 `非（backend == 'fa2'）；非（not fp8_enabled）`。数据类型 `additional_scalar_dtypes` 取 `['double', 'double', 'double', 'double']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L559)

<a id="rule-2a294679d6c71"></a> `gen_single_prefill_module`。分支 `非（backend == 'fa2'）；非（not fp8_enabled）`。数据类型 `additional_tensor_dtypes` 取 `['float', 'float', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L552)

<a id="rule-932c18dc584a8"></a> `gen_tgv_gemm_sm10x_module`。数据类型 `dtype_str` 取 `'bf16' if dtype == torch.bfloat16 else 'fp16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L742)

<a id="rule-e8ee27e05c504"></a> `gen_varlen_data`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L114)

<a id="rule-9fd7b95b8ff3f"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。warp 配置 `warp_tile[0]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L188)

<a id="rule-4a3a1182bb87d"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。warp 配置 `warp_tile[0]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L188)

<a id="rule-a006baeba3e3a"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。块配置 `block_tile[0]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L166)

<a id="rule-74a916efc9000"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。块配置 `block_tile[0]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L166)

<a id="rule-b6cf0e36e5d97"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。块配置 `block_tile[2]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L163)

<a id="rule-6f089e522e860"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。块配置 `block_tile[2]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L163)

<a id="rule-146503967b707"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `block_tile[1] == 256`。warp 配置 `warp_tile[1]` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L180)

<a id="rule-eeb3e6978cedc"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `block_tile[1] == 256`。warp 配置 `warp_tile[1]` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L180)

<a id="rule-af59ac0223220"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `mnk[1] > 128`。块配置 `block_tile[1]` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L170)

<a id="rule-d05ab5b27ad9a"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `mnk[1] > 128`。块配置 `block_tile[1]` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L170)

<a id="rule-c1afb2b6ddcc6"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（block_tile[1] == 256）；block_tile[1] == 128`。warp 配置 `warp_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L182)

<a id="rule-e30aeb7133e5d"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（block_tile[1] == 256）；block_tile[1] == 128`。warp 配置 `warp_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L182)

<a id="rule-19cf9725b77ef"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（block_tile[1] == 256）；非（block_tile[1] == 128）；block_tile[1] == 64`。warp 配置 `warp_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L184)

<a id="rule-298fed13dae41"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（block_tile[1] == 256）；非（block_tile[1] == 128）；block_tile[1] == 64`。warp 配置 `warp_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L184)

<a id="rule-6027f557c12d2"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（block_tile[1] == 256）；非（block_tile[1] == 128）；非（block_tile[1] == 64）`。warp 配置 `warp_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L186)

<a id="rule-d4f194bd43f33"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（block_tile[1] == 256）；非（block_tile[1] == 128）；非（block_tile[1] == 64）`。warp 配置 `warp_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L186)

<a id="rule-3ef0294024972"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（mnk[1] > 128）；mnk[1] > 64`。块配置 `block_tile[1]` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L172)

<a id="rule-c32be9bf61a43"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（mnk[1] > 128）；mnk[1] > 64`。块配置 `block_tile[1]` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L172)

<a id="rule-c0ccb5fb61505"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（mnk[1] > 128）；非（mnk[1] > 64）；mnk[1] > 32`。块配置 `block_tile[1]` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L174)

<a id="rule-2a58e6dabfd76"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（mnk[1] > 128）；非（mnk[1] > 64）；mnk[1] > 32`。块配置 `block_tile[1]` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L174)

<a id="rule-03a5050f0aae4"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（mnk[1] > 128）；非（mnk[1] > 64）；非（mnk[1] > 32）`。块配置 `block_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L176)

<a id="rule-1b0d020d0fcdd"></a> `gen_volta_turing_fuse_act_impl.perf_tiling`。分支 `非（mnk[1] > 128）；非（mnk[1] > 64）；非（mnk[1] > 32）`。块配置 `block_tile[1]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_turing_and_volta.py#L176)

<a id="rule-98433f2e526ea"></a> `gen_xqa_module`。分支 `input_dtype == torch.float16`。数据类型 `flag_input_dtype` 取 `['-DINPUT_FP16=1', '-DDTYPE=__half']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L45)

<a id="rule-ee7c2e114ff23"></a> `gen_xqa_module`。分支 `kv_cache_dtype == torch.float8_e4m3fn`。数据类型 `flag_kv_cache_dtype` 取 `['-DCACHE_ELEM_ENUM=2']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L54)

<a id="rule-62ad56f8023a8"></a> `gen_xqa_module`。分支 `非（input_dtype == torch.float16）；input_dtype == torch.bfloat16`。数据类型 `flag_input_dtype` 取 `['-DINPUT_FP16=0', '-DDTYPE=__nv_bfloat16']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L47)

<a id="rule-819cffbedd5d0"></a> `gen_xqa_module`。分支 `非（kv_cache_dtype == torch.float8_e4m3fn）；kv_cache_dtype == torch.int8`。数据类型 `flag_kv_cache_dtype` 取 `['-DCACHE_ELEM_ENUM=1']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L56)

<a id="rule-c025886a11f44"></a> `gen_xqa_module`。分支 `非（kv_cache_dtype == torch.float8_e4m3fn）；非（kv_cache_dtype == torch.int8）；kv_cache_dtype == torch.uint8`。数据类型 `flag_kv_cache_dtype` 取 `['-DCACHE_ELEM_ENUM=3']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L58)

<a id="rule-e47ed029e0d7f"></a> `gen_xqa_module`。分支 `非（kv_cache_dtype == torch.float8_e4m3fn）；非（kv_cache_dtype == torch.int8）；非（kv_cache_dtype == torch.uint8）`。数据类型 `flag_kv_cache_dtype` 取 `['-DCACHE_ELEM_ENUM=0']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L60)

<a id="rule-bae771a30f6f1"></a> `gen_xqa_module_mla`。分支 `input_dtype == torch.float8_e4m3fn`。数据类型 `flag_kv_cache_dtype` 取 `['-DCACHE_ELEM_ENUM=2']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L161)

<a id="rule-2ab2255fc8f83"></a> `gen_xqa_module_mla`。分支 `非（input_dtype == torch.float8_e4m3fn）`。数据类型 `flag_kv_cache_dtype` 取 `['-DCACHE_ELEM_ENUM=0', '-DMLA_BF16=1']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/xqa.py#L163)

<a id="rule-60d4febf40995"></a> `generate_jit_sources`。warp 数 `head_size_qk_warpspec_values` 取 `[32, 40, 48, 64, 80, 96, 104, 128, 160, 192, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L1253)

<a id="rule-0a509adeabe41"></a> `generate_jit_sources`。坐标布局 `input_layout_values` 取 `[map_input_layout[input_layout.lower()]]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L1265)

<a id="rule-396eca4ceb9ba"></a> `generate_jit_sources`。数据类型 `dtype_values` 取 `[input_dtype]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L1266)

<a id="rule-b14e1a12820b6"></a> `generate_jit_sources`。数据类型 `output_dtype_values` 取 `[output_dtype] if output_dtype is not None else [None]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L1267)

<a id="rule-a362cb7e8b080"></a> `generate_kernel_spec`。数据类型 `effective_output_dtype` 取 `output_dtype if output_dtype is not None else dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L243)

<a id="rule-2b2c06278952b"></a> `generate_kernel_spec`。分支 `warp_specialization`。MMA 组织 `spec['sm_mma']` 取 `90`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L247)

<a id="rule-c2d35280dbbb1"></a> `generate_kernel_spec`。分支 `warp_specialization`。warp 配置 `spec['warp_specialization']` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L246)

<a id="rule-6b651157b9209"></a> `generate_kernel_spec`。分支 `warp_specialization`。缓冲区 `spec['kv_tile_buffers']` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L251)

<a id="rule-c3bf3125ef7ef"></a> `generate_kernel_spec`。分支 `warp_specialization；dtype in ['fp16', 'bf16']；head_size <= 64`。缓冲区 `spec['kv_tile_buffers']` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L257)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
