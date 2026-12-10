# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-994f60a38e4626"></a> 入口 `allocate(self,size,stream)` 转调 CudaDeviceContext。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory.py，56](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/memory.py#L56)

<a id="source-a72ea6ee7ce793"></a> 入口 `deallocate(self,ptr,size,stream)` 转调 CudaDeviceContext。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory.py，75](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/memory.py#L75)

<a id="source-d2e0a708367782"></a> 入口 `forward(self,q,k_shared,v_shared,unique_kv_cache)` 转调 self._batch_decode_wrapper.forward_return_lse。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cascade.py，750](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L750)

<a id="source-5cff98442da3a3"></a> `mnnvl_moe_alltoallv(x,alltoall_info,workspace,ep_rank,ep_size)`：该函数显式返回 output_tensor。 [trtllm_alltoall.py，611](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_alltoall.py#L611)

<a id="source-daa6c1ea40a05f"></a> 在本实现 `DRegisters`。绑定 float（剩余模板参数见原行）。 [0t_mma_atom.md，118](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L118)

<a id="source-b98fc4594b47fc"></a> 在本实现 `ARegisters`。绑定 uint32_t（剩余模板参数见原行）。 [0t_mma_atom.md，119](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L119)

<a id="source-482f46de7e46f8"></a> 在本实现 `BRegisters`。绑定 uint32_t（剩余模板参数见原行）。 [0t_mma_atom.md，120](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L120)

<a id="source-1ba88a9f992216"></a> 在本实现 `CRegisters`。绑定 float（剩余模板参数见原行）。 [0t_mma_atom.md，121](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L121)

<a id="source-32a763d05a535c"></a> 入口 `device_mem_alloc(size)` 转调 cudart.cudaMalloc。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，101](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/memory_manager.py#L101)

<a id="source-0a7f893caf8d3c"></a> 入口 `device_mem_alloc(size)` 转调 cudart.cudaMalloc。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，102](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/memory_manager.py#L102)

<a id="source-4c0d94298b8901"></a> 入口 `device_mem_alloc(size)` 转调 cudart.cudaMalloc。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，102](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/memory_manager.py#L102)

<a id="source-f3195e3466f82e"></a> 接口字段 `axes/workspace_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-ffb0bd81252766"></a> 接口字段 `inputs/workspace_buffer` 采用的 dtype、形状或元素类型为 int8 | ['workspace_size']。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-784696b17a6513"></a> 接口字段 `axes/workspace_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-720021eb9007ce"></a> 接口字段 `inputs/workspace_buffer` 采用的 dtype、形状或元素类型为 int8 | ['workspace_size']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-bcb3c527a28c66"></a> 接口字段 `axes/workspace_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-785a9b695deb08"></a> 接口字段 `inputs/workspace_buffer` 采用的 dtype、形状或元素类型为 uint8 | ['workspace_size']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-24f719145fba86"></a> 接口字段 `axes/workspace_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_mla_h1_ckv128_kpe1_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_mla_h1_ckv128_kpe1_ps64.json#L1)

<a id="source-c3d3cd57f82249"></a> 接口字段 `inputs/workspace_buffer` 采用的 dtype、形状或元素类型为 uint8 | ['workspace_size']。这是此接口声明的返回或输入表示。 [xqa_mla_h1_ckv128_kpe1_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_mla_h1_ckv128_kpe1_ps64.json#L1)

[返回接口的参数、形状和实际转调专题](launch-and-data-movement.md#resources) · [GPU Wiki 目录](../../README.md)
