# PORTABLE · 输入与测试条件（37）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6fbcabb5844d8"></a> `ReductionArguments.__init__`。抛出 `TypeError` 的分支条件为 `(非（is_numpy_tensor(destination)）) and (非（is_torch_tensor(destination)）) and (非（isinstance(destination, cuda.CUdeviceptr)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L106)

<a id="rule-ad397800804be"></a> `ReductionArguments.__init__`。抛出 `TypeError` 的分支条件为 `(非（is_numpy_tensor(destination)）) and (非（is_torch_tensor(destination)）) and (非（isinstance(destination, cuda.CUdeviceptr)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L109)

<a id="rule-9fc9d837de12e"></a> `ReductionArguments.__init__`。抛出 `TypeError` 的分支条件为 `(非（is_numpy_tensor(destination)）) and (非（is_torch_tensor(destination)）) and (非（isinstance(destination, cuda.CUdeviceptr)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L109)

<a id="rule-75ec300b44b81"></a> `ReductionArguments.free`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`cutlass.use_rmm`）） 且 （`hasattr(self, attr)`） 且 （`isinstance(buf, DevicePtrWrapper)`） 且 （`err` 不等于 `cudart.cudaError_t.cudaSuccess`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L207)

<a id="rule-0bf7602fcf850"></a> `ReductionArguments.free`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`cutlass_cppgen.use_rmm`）） 且 （`hasattr(self, attr)`） 且 （`isinstance(buf, DevicePtrWrapper)`） 且 （`err` 不等于 `cudart.cudaError_t.cudaSuccess`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L210)

<a id="rule-9cac9b63a864b"></a> `ReductionArguments.free`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`cutlass_cppgen.use_rmm`）） 且 （`hasattr(self, attr)`） 且 （`isinstance(buf, DevicePtrWrapper)`） 且 （`err` 不等于 `cudart.cudaError_t.cudaSuccess`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L210)

<a id="rule-e40d965c5cf10"></a> `ReductionArguments.get_tensor_ref`。抛出 `ValueError` 的分支条件为 `(非（layout == LayoutType.RowMajor）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L130)

<a id="rule-d7d64480d0919"></a> `ReductionArguments.get_tensor_ref`。抛出 `ValueError` 的分支条件为 `(非（layout == LayoutType.RowMajor）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L133)

<a id="rule-4793b43e397b2"></a> `ReductionArguments.get_tensor_ref`。抛出 `ValueError` 的分支条件为 `(非（layout == LayoutType.RowMajor）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L133)

<a id="rule-dd9b3a5ce6559"></a> `ReductionArguments.sync`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L182)

<a id="rule-0ab49002d099c"></a> `ReductionArguments.sync`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L185)

<a id="rule-19f69f35536ae"></a> `ReductionArguments.sync`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L185)

<a id="rule-b3bb8b3116f94"></a> `ReductionArguments.sync`。抛出 `RuntimeError` 的分支条件为 （`hasattr(self, 'host_D')`） 且 （`err` 不等于 `cuda.CUresult.CUDA_SUCCESS`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L191)

<a id="rule-e69f4b05b1169"></a> `ReductionArguments.sync`。抛出 `RuntimeError` 的分支条件为 （`hasattr(self, 'host_D')`） 且 （`err` 不等于 `cuda.CUresult.CUDA_SUCCESS`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L194)

<a id="rule-7901d7382a149"></a> `ReductionArguments.sync`。抛出 `RuntimeError` 的分支条件为 （`hasattr(self, 'host_D')`） 且 （`err` 不等于 `cuda.CUresult.CUDA_SUCCESS`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L194)

<a id="rule-0f33f1512d23f"></a> `ReductionOperation.run`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L397)

<a id="rule-1771e1c57af85"></a> `ReductionOperation.run`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L400)

<a id="rule-af2e66405a9fe"></a> `ReductionOperation.run`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L400)

<a id="rule-f572307b514cd"></a> `ReductionRT.initialize`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L299)

<a id="rule-bfa4d315ed5f3"></a> `ReductionRT.initialize`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L302)

<a id="rule-65ad5a03f79ed"></a> `ReductionRT.initialize`。抛出 `RuntimeError` 的分支条件为 `err` 不等于 `cuda.CUresult.CUDA_SUCCESS`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L302)

<a id="rule-a323231a532dd"></a> `SM100FP8GemmRuntime.generate`。断言要求 `kwargs['CD_DTYPE_T']` 属于 `(torch.bfloat16, torch.float)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L840)

<a id="rule-5053c042e6d3a"></a> `SSDCombined.__init__`。抛出 `ValueError` 的分支条件为 `major` 不属于 `(10, 11)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L293)

<a id="rule-31cdea9dc3803"></a> `SSDCombined.__init__`。断言要求 `io_dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L311)

<a id="rule-7fb6fe90562ac"></a> `SSDCombined.__init__`。断言要求 `state_dtype` 属于 `_state_dtype_map`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L318)

<a id="rule-0e22449f9ff1f"></a> `SSDCombined.run`。抛出 `ValueError` 的分支条件为 （（`seq_idx` 对象不同于 `None`） 且 （`chunk_indices` 对象不同于 `None`） 且 （`chunk_offsets` 对象不同于 `None`）） 且 （`initial_states` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L663)

<a id="rule-68ef16e4432ab"></a> `SSDCombined.run`。断言要求 `A.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L503)

<a id="rule-137c816b59b96"></a> `SSDCombined.run`。断言要求 `B.dtype` 等于 `io_torch_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L599)

<a id="rule-6a33578867257"></a> `SSDCombined.run`。断言要求 `C.dtype` 等于 `io_torch_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L606)

<a id="rule-e372676759f2f"></a> `SSDCombined.run`。断言要求 `dA_cumsum.dtype` 等于 `cutlass_torch.dtype(self._cumsum_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L591)

<a id="rule-ed7a82d19ed6b"></a> `SSDCombined.run`。断言要求 `out.dtype` 等于 `io_torch_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L643)

<a id="rule-bdb4aeeb2feef"></a> `SSDCombined.run`。断言要求 `seqlen % chunk_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L498)

<a id="rule-37c9063d16329"></a> `SSDCombined.run`。断言要求 `x.dtype` 等于 `io_torch_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L573)

<a id="rule-f43cfc24a1448"></a> `SSDCombined.run`。分支 `chunk_indices is not None`。断言要求 `chunk_indices.dim()` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L515)

<a id="rule-8d4c41b5f19a9"></a> `SSDCombined.run`。分支 `chunk_indices is not None`。断言要求 `chunk_indices.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L518)

<a id="rule-2e22fb6af8107"></a> `SSDCombined.run`。分支 `chunk_indices is not None and chunk_offsets is not None`。断言要求 `chunk_indices.shape` 等于 `chunk_offsets.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L529)

<a id="rule-48ce06666b027"></a> `SSDCombined.run`。分支 `chunk_offsets is not None`。断言要求 `chunk_offsets.dim()` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L522)

<a id="rule-933188436b6ae"></a> `SSDCombined.run`。分支 `chunk_offsets is not None`。断言要求 `chunk_offsets.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L525)

<a id="rule-1a727ef48ab3a"></a> `SSDCombined.run`。分支 `out is not None`。断言要求 `out.dtype` 等于 `x.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L539)

<a id="rule-3c8cbdd438143"></a> `SSDCombined.run`。分支 `out is not None`。断言要求 `out.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L542)

<a id="rule-3c3fb7a83f6f6"></a> `SSDCombined.run`。分支 `out is not None`。断言要求 `out.shape` 等于 `(batch, nheads, headdim, nchunks, chunk_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L535)

<a id="rule-889d48930b063"></a> `SSDCombined.run`。分支 `self._has_d and D is not None`。断言要求 `D.dtype` 等于 `io_torch_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L614)

<a id="rule-a26adbb34fbfc"></a> `SSDCombined.run`。分支 `self._has_init_states and initial_states is not None`。断言要求 `initial_states.dtype` 等于 `self._state_torch_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L636)

<a id="rule-f6bfb9802aee9"></a> `SSDCombined.run`。分支 `seq_idx is not None`。断言要求 `seq_idx.dtype` 属于 `(torch.int32, torch.int64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L511)

<a id="rule-4d318b9397b52"></a> `SSDCombined.run`。分支 `seq_idx is not None`。断言要求 `seq_idx.shape` 等于 `(batch, seqlen)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L507)

<a id="rule-a7d6d4721ef2a"></a> `SSDCombined.run`。分支 `z is not None`。断言要求 `z.dtype` 等于 `io_torch_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L582)

<a id="rule-0438e8ed691ed"></a> `SSDKernel.__call__`。抛出 `ValueError` 的分支条件为 `cutlass.const_expr(self.shared_storage.size_in_bytes() > self.smem_capacity)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L662)

<a id="rule-3b8f3e810fa02"></a> `SSDKernel.__init__`。断言要求 `acc_dtype` 属于 `{cutlass.Float32}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L89)

<a id="rule-7466f3349cc2e"></a> `SSDKernel.__init__`。断言要求 `cumsum_delta_dtype` 属于 `{cutlass.Float32}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L90)

<a id="rule-ecc3a4a9e0e89"></a> `SSDKernel.__init__`。断言要求 `io_dtype` 属于 `{cutlass.Float16, cutlass.BFloat16}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L85)

<a id="rule-4e4a33be78210"></a> `SSDKernel.__init__`。断言要求 以下条件不成立（（以下条件不成立（`has_d`）） 且 （`d_has_hdim`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L93)

<a id="rule-5c6b2f903935e"></a> `SSDKernel._plan_tmem_offsets`。断言要求 `num_tmem_cols_total` 不超过 `SM100_TMEM_CAPACITY_COLUMNS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3342)

<a id="rule-1665c7c8419f2"></a> `SSDKernel._plan_tmem_offsets`。断言要求 `tile_shape_mnk_inter1[1] * acc_stages` 等于 `num_inter1_acc_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3321)

<a id="rule-66fadf1973a61"></a> `SSDKernel._plan_tmem_offsets`。断言要求 `tile_shape_mnk_inter2[1] * acc_stages` 等于 `num_inter2_acc_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3330)

<a id="rule-4a48b62907025"></a> `SSDKernel._plan_tmem_offsets`。断言要求 `tile_shape_mnk_intra1[1] * intra1_acc_stages` 等于 `num_intra1_acc_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3294)

<a id="rule-9000b23df41a5"></a> `SSDKernel._plan_tmem_offsets`。断言要求 `tile_shape_mnk_intra2[1] * acc_stages` 等于 `num_intra2_acc_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3312)

<a id="rule-c86f27fde17ef"></a> `SSDKernel._plan_tmem_offsets`。断言要求 `tile_shape_mnk_intra2[2] * internal_stages * a_dtype.width // BITS_PER_TMEM_COL` 等于 `num_intra2_a_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3298)

<a id="rule-88d14f1662314"></a> `SegmentGEMMWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（backend == 'sm90'）) and (非（backend == 'sm80'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2080)

<a id="rule-9a318fbeb4059"></a> `SegmentGEMMWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.shape != (cumulative_batch_size, d_out))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2004)

<a id="rule-ca67c1a1e1b94"></a> `SegmentGEMMWrapper.run`。抛出 `ValueError` 的分支条件为 （`seg_lens` 对象是 `None`） 且 （`seg_indptr` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1986)

<a id="rule-e24355f76b7ff"></a> `SharedMemoryConfig.__init__`。断言要求 `self.swizzle_a_mode` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L345)

<a id="rule-42d7ab909bfc2"></a> `SharedMemoryConfig.__init__`。断言要求 `self.swizzle_b_mode` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L346)

<a id="rule-12801ee68bcf4"></a> `SharedMemoryConfig.__init__`。断言要求 `self.swizzle_cd_mode` 大于 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L347)

<a id="rule-b2343383cb60b"></a> `SharedMemoryConfig.__init__`。断言要求 `self.swizzle_sf_mode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L348)

<a id="rule-dd92b9d1594bb"></a> 测试要求 `remote_agent_name` 等于 `getAgentName(i)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L250)

<a id="rule-ad0e961811880"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L236)

<a id="rule-ca75664da57b5"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L236)

<a id="rule-0f2b58b52b180"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L236)

<a id="rule-6e08e8ac6362a"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L181)

<a id="rule-79ae0135eb0b4"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L181)

<a id="rule-55965279d2eab"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L181)

<a id="rule-0b6f3d86f9e50"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L182)

<a id="rule-6e5bd8d2ffdc6"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L182)

<a id="rule-3524b78a8bc07"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L182)

<a id="rule-15621139f459e"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L183)

<a id="rule-1d8dbdc0fd262"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L183)

<a id="rule-5e33fef9c7362"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L183)

<a id="rule-1757f04691b4d"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L194)

<a id="rule-f82d58114125e"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L194)

<a id="rule-0e1b3fa27f8ae"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L194)

<a id="rule-b793fdd5833c3"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L409)

<a id="rule-82c3f34ce00af"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L409)

<a id="rule-c6f47cf93e3eb"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L1517)

<a id="rule-f2b2bbb35ec1d"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1517)

<a id="rule-8f7dd8194203c"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L396)

<a id="rule-aeaeb1a6e7e01"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L396)

<a id="rule-53c02aed4ad3d"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L396)

<a id="rule-263c94e401a43"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L389)

<a id="rule-d604aec9929f8"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L389)

<a id="rule-232da7aeb69a6"></a> `TestAPILogging.test_class_method_logging`。断言要求 `'TestWrapper.run'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L313)

<a id="rule-c479d4917e581"></a> `TestAPILogging.test_class_method_logging`。断言要求 `result` 等于 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L306)

<a id="rule-7ec6145c52a1a"></a> `TestAPILogging.test_crash_safety_inputs_logged_before_execution`。断言要求 `'42'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L341)

<a id="rule-b40bb38c7f181"></a> `TestAPILogging.test_crash_safety_inputs_logged_before_execution`。断言要求 `'99'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L343)

<a id="rule-4a99687e55078"></a> `TestAPILogging.test_crash_safety_inputs_logged_before_execution`。断言要求 `'FlashInfer API Call: crashing_function'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L338)

<a id="rule-5196cc9f5d1fd"></a> `TestAPILogging.test_crash_safety_inputs_logged_before_execution`。断言要求 `'Output value:'` 不属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L346)

<a id="rule-c38d501f6fc5e"></a> `TestAPILogging.test_crash_safety_inputs_logged_before_execution`。断言要求 `'Positional input arguments'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L339)

<a id="rule-69d72486fba54"></a> `TestAPILogging.test_crash_safety_inputs_logged_before_execution`。断言要求 `'arg[0]'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L340)

<a id="rule-b5c953143f621"></a> `TestAPILogging.test_crash_safety_inputs_logged_before_execution`。断言要求 `'arg[1]'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L342)

<a id="rule-895b1fddbbd29"></a> `TestAPILogging.test_cuda_graph_compatibility`。断言要求 `_get_api_log_stats_kernel()` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L553)

<a id="rule-fbb8e45948226"></a> `TestAPILogging.test_cuda_graph_compatibility`。分支 `hasattr(torch.cuda, 'CUDAGraph')`。断言要求 `'[statistics skipped: CUDA graph capture in progress]'` 不属于 `log_capture`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L597)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
