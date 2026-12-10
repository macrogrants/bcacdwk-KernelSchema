# BLACKWELL · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7d3a309406808"></a> `dense_gemm_1`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L670)

<a id="rule-689024e371fd6"></a> `dense_gemm_2`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L572)

<a id="rule-e1c75258f4221"></a> `dense_gemm_3`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L664)

<a id="rule-62d825a9e8cbf"></a> `dense_gemm_4`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L735)

<a id="rule-6c128ca674280"></a> `dense_gemm_5`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L840)

<a id="rule-486b93df1fee6"></a> `dense_gemm_6`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L946)

<a id="rule-93932babdcb98"></a> `dense_gemm_7`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L1008)

<a id="rule-94b6c7b4416ee"></a> `minimal_tmem_shape`。抛出 `RuntimeError` 的分支条件为 （`__name__` 等于 `'__main__'`） 且 （（`err` 不等于 `cu_driver.CUresult.CUDA_SUCCESS`） 或 （`device_count` 小于 `1`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L104)

<a id="rule-a1d19b05c510f"></a> `dense_gemm_2sm`。抛出 `既有异常` 的分支条件为 `(__name__ == '__main__') and (非（'no kernel image is available' in str(e)）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L609)

<a id="rule-5867975385a0e"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L291)

<a id="rule-c7e528b093807"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x1_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L302)

<a id="rule-b4e296d719c04"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L313)

<a id="rule-667724f22fc20"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_Stage3`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L324)

<a id="rule-2266da8284edd"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L335)

<a id="rule-097bbac7fddb8"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x1_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L346)

<a id="rule-56235862b1dac"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L357)

<a id="rule-bb5d9a630cad2"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L368)

<a id="rule-41002750d972d"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L379)

<a id="rule-1dae5bbcce3bc"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L296)

<a id="rule-c7248765aaf11"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x1_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L307)

<a id="rule-76b61b93a226b"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L318)

<a id="rule-30cfb03adccc6"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_Stage3`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L329)

<a id="rule-bfaf4aa5a69d5"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L340)

<a id="rule-7b6b76cfcbdd1"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x1_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L351)

<a id="rule-aa331ece57178"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L362)

<a id="rule-97dd15bb652e1"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L373)

<a id="rule-d4200e3cfbb0f"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L384)

<a id="rule-aa1514ebf8bd9"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L296)

<a id="rule-131e54be2e3d0"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x1_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L307)

<a id="rule-b251e984fb2eb"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L318)

<a id="rule-3dcc6c31694ad"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_Stage3`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L329)

<a id="rule-09f3d713cfe13"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L340)

<a id="rule-3ce707065f86f"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x1_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L351)

<a id="rule-8ec1c77506f70"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L362)

<a id="rule-6f1739130c587"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x2_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L373)

<a id="rule-cd113455a5633"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_Stage4`。测试要求 `testbed.verification()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L384)

<a id="rule-e1346273bf068"></a> `ChunkKDAFunction.forward`。断言要求 `q.shape[-2]` 等于 `v.shape[-2]` 等于 `k.shape[-2]`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L71)

<a id="rule-f6f0875ceeb66"></a> `ChunkKDAFunction.forward`。分支 `is_varlen`。断言要求 `B` 等于 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L78)

<a id="rule-15ed74e6b659d"></a> `ChunkKDAFunction.forward`。分支 `use_gate_in_kernel；safe_gate`。断言要求 `lower_bound` 对象不同于 `None`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L90)

<a id="rule-230d4cfae4b35"></a> `DenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L364)

<a id="rule-2a3ba8138bad5"></a> `DenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L361)

<a id="rule-e2b0d98618e4e"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1317)

<a id="rule-da8f4748c0d67"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1276)

<a id="rule-44ccee297f455"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `valid_ab_dtypes`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1294)

<a id="rule-5605a68957140"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `valid_ab_dtypes`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1253)

<a id="rule-d864592bdf4bf"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `c_dtype` 不属于 `acc_c_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1346)

<a id="rule-eee0756a4b558"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `c_dtype` 不属于 `acc_c_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1305)

<a id="rule-04d492bebaa19"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `self.acc_dtype` 不属于 `{cutlass.Float32, cutlass.Float16, cutlass.Int32}`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1297)

<a id="rule-dbe93929ff426"></a> `DenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `self.acc_dtype` 不属于 `{cutlass.Float32, cutlass.Float16, cutlass.Int32}`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1256)

<a id="rule-3f1b1943c51fa"></a> `DenseGemmKernel.kernel`。分支 `cutlass.const_expr(self.use_tma_store)`。断言要求 （`tma_atom_c` 对象不同于 `None`） 且 （`sC` 对象不同于 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L814)

<a id="rule-506d6d1efcdb4"></a> `DenseGemmKernel.kernel`。分支 `cutlass.const_expr(self.use_tma_store)`。断言要求 （`tma_atom_c` 对象不同于 `None`） 且 （`sC` 对象不同于 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L777)

<a id="rule-ad22a7204edc2"></a> `GatedDeltaNetChunkedKernel.can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `acc_dtype` 不等于 `cutlass.Float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L354)

<a id="rule-d5287a00bf8eb"></a> `GatedDeltaNetChunkedKernel.can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `io_dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L350)

<a id="rule-edfff0b4cc4c3"></a> `GatedDeltaNetChunkedKernel.can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `mma_tiler_kv` 不等于 `(128, 128, 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L370)

<a id="rule-3698bf4c31bcc"></a> `GatedDeltaNetChunkedKernel.can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `mma_tiler_qk` 不等于 `(64, 64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L358)

<a id="rule-40ccc60db331c"></a> `GatedDeltaNetChunkedKernel.can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `mma_tiler_qkv` 不等于 `(128, 64, 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L366)

<a id="rule-ecb330e9d3fa4"></a> `GatedDeltaNetChunkedKernel.can_implement`。抛出 `testing.CantImplementError` 的分支条件为 `mma_tiler_qs` 不等于 `(128, 64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L362)

<a id="rule-54426b23304ae"></a> `GatedDeltaNetChunkedKernel.kernel`。分支 `cutlass.const_expr(self.store_final_state)`。断言要求 `mS_out` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L917)

<a id="rule-b6f5f77e33532"></a> `GatedDeltaNetChunkedKernel.kernel`。分支 `cutlass.const_expr(self.use_initial_state)`。断言要求 `mS_init` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L911)

<a id="rule-4da6002e2d6a6"></a> `GatedDeltaNetChunkedKernel.kernel`。分支 `非（cutlass.const_expr(self.store_final_state)）`。断言要求 `mS_out` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L921)

<a id="rule-b875522e44e48"></a> `GatedDeltaNetChunkedKernel.kernel`。分支 `非（cutlass.const_expr(self.use_initial_state)）`。断言要求 `mS_init` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L915)

<a id="rule-8514ab960716f"></a> `MaskedBatchedMatmulCuteDSL.__init__`。抛出 `TypeError` 的分支条件为 以下条件不成立（`Sm100BlockScaledPersistentDenseGemmKernel.can_implement(ab_dtype, sf_dtype, sf_vec_size, c_dtype, mma_tiler_mn, cluster_shape_mn, m, n, k, l, a_major, b_major, c_major)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2969)

<a id="rule-5eaf431cca3d5"></a> `MaskedScheduler.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L216)

<a id="rule-d6dc4ad3f8364"></a> `MaskedSchedulerParams.__init__`。抛出 `ValueError` 的分支条件为 `cluster_shape_mnk[2]` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L119)

<a id="rule-9ba76ee65112e"></a> `PersistentDenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L451)

<a id="rule-4975e630f2afd"></a> `PersistentDenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L500)

<a id="rule-10523f1ab112a"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_dtypes(ab_dtype, c_dtype)`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1729)

<a id="rule-55262d179faff"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_epilog_store_option(m, n)`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1744)

<a id="rule-1c25a5d69f5f6"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_mma_tiler_and_cluster_shape()`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1733)

<a id="rule-53ac13de66b4a"></a> `PersistentDenseGemmKernel.can_implement`。返回 `False` 的分支条件为 以下条件不成立（`self.is_valid_tensor_alignment(m, n, k, l, ab_dtype, c_dtype, a_major, b_major, c_major)`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1741)

<a id="rule-bf262eb144253"></a> `PersistentDenseGemmKernel.check_epilog_store_option`。抛出 `testing.CantImplementError` 的分支条件为 （以下条件不成立（`self.use_tma_store`）） 且 （以下条件不成立（（`m % cta_tile_shape_mn[0]` 等于 `0`） 且 （`n % cta_tile_shape_mn[1]` 等于 `0`）））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1317)

<a id="rule-c24390680237a"></a> `PersistentDenseGemmKernel.check_mma_tiler_and_cluster_shape`。抛出 `testing.CantImplementError` 的分支条件为 `self.cluster_shape_mn[0] % (2 if self.use_2cta_instrs else 1)` 不等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1227)

<a id="rule-e812a7d065271"></a> `PersistentDenseGemmKernel.check_mma_tiler_and_cluster_shape`。抛出 `testing.CantImplementError` 的分支条件为 `self.mma_tiler_mn[1]` 不属于 `range(32, 257, 32)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1222)

<a id="rule-959c3a9651a58"></a> `PersistentDenseGemmKernel.check_mma_tiler_and_cluster_shape`。抛出 `testing.CantImplementError` 的分支条件为 以下条件不成立（（（以下条件不成立（`self.use_2cta_instrs`）） 且 （`self.mma_tiler_mn[0]` 属于 `[64, 128]`）） 或 （（`self.use_2cta_instrs`） 且 （`self.mma_tiler_mn[0]` 属于 `[128, 256]`）））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1218)

<a id="rule-de57b0802d90e"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 `c_dtype` 不属于 `acc_c_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1204)

<a id="rule-aaaedb8709c07"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 `self.acc_dtype` 不属于 `{cutlass.Float32, cutlass.Float16, cutlass.Int32}`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1148)

<a id="rule-6ec6b94bdcc23"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 （`a_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`） 或 （`b_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1173)

<a id="rule-5897e9167e9cd"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 （`a_dtype` 不属于 `valid_ab_dtypes`） 或 （`b_dtype` 不属于 `valid_ab_dtypes`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1143)

<a id="rule-da945450913a8"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1558)

<a id="rule-54c5960a3dd4c"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `ab_dtype` 不属于 `valid_ab_dtypes`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1535)

<a id="rule-123ce76b9dd66"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `c_dtype` 不属于 `acc_c_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1587)

<a id="rule-bc0e4000270ad"></a> `PersistentDenseGemmKernel.is_valid_dtypes`。返回 `False` 的分支条件为 `self.acc_dtype` 不属于 `{cutlass.Float32, cutlass.Float16, cutlass.Int32}`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1538)

<a id="rule-a6a87a29f876c"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.use_tma_store)`。断言要求 （`tma_atom_c` 对象不同于 `None`） 且 （`sC` 对象不同于 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L984)

<a id="rule-638a28f050c75"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.use_tma_store)`。断言要求 （`tma_atom_c` 对象不同于 `None`） 且 （`sC` 对象不同于 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1066)

<a id="rule-732932c223d37"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L906)

<a id="rule-fd89a7ee47fa4"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。断言要求 `sm_version` 属于 `supported_sm_versions`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L657)

<a id="rule-bfa454dbf7171"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(tile_sched_params.dst_signals is not None)`。断言要求 `num_experts` 不超过 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1851)

<a id="rule-a329580280bd6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(tile_sched_params.dst_signals is not None)`。断言要求 `self.num_c_stage` 小于 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1849)

<a id="rule-ea5e7c4106ada"></a> `_cutlass_io_dtype`。抛出 `ValueError` 的分支条件为 `(非（torch_dtype == torch.bfloat16）) and (非（torch_dtype == torch.float16）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gdn_prefill.py#L71)

<a id="rule-a55fe8e9b26f2"></a> `_cutlass_state_dtype`。抛出 `ValueError` 的分支条件为 `(非（torch_dtype == torch.float32）) and (非（torch_dtype == torch.bfloat16）) and (非（torch_dtype == torch.float16）) and (非（torch_dtype == torch.float8_e4m3fn）) and (非（torch_dtype == torch.float8_e5m2）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gdn_prefill.py#L88)

<a id="rule-c66cdf48656b3"></a> `compile_bmm`。抛出 `testing.CantImplementError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1513)

<a id="rule-7aa55dd942fc9"></a> `create_tensors`。抛出 `ValueError` 的分支条件为 `(非（init_mode == 'randint'）) and (非（init_mode == 'gaussian'）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1532)

<a id="rule-d751d91580342"></a> `flash_kda_prefill`。抛出 `ValueError` 的分支条件为 （`cu_seqlens` 对象不同于 `None`） 且 （`q.shape[0]` 不等于 `1`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L278)

<a id="rule-e65d8463c6ee5"></a> `flash_kda_prefill`。抛出 `ValueError` 的分支条件为 （`cu_seqlens` 对象不同于 `None`） 且 （（`initial_state` 对象不同于 `None`） 且 （`initial_state.shape[0]` 不等于 `len(cu_seqlens) - 1`））。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L283)

<a id="rule-c9cd2276a6ec7"></a> `flash_kda_prefill`。抛出 `ValueError` 的分支条件为 （`use_gate_in_kernel`） 且 （`safe_gate`） 且 （`lower_bound` 对象是 `None`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L296)

<a id="rule-267fcbd43031c"></a> `flash_kda_prefill`。抛出 `ValueError` 的分支条件为 （`use_gate_in_kernel`） 且 （`safe_gate`） 且 （以下条件不成立（`-5` 不超过 `lower_bound` 小于 `0`））。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L298)

<a id="rule-0b0640f2d404c"></a> `flash_kda_prefill`。断言要求 `HV % H` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L306)

<a id="rule-0449909a8a689"></a> `flash_kda_prefill`。断言要求 `beta.shape` 等于 `(B, T, HV)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L310)

<a id="rule-f5ab46a887da2"></a> `flash_kda_prefill`。断言要求 `g.shape` 等于 `(B, T, HV, K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L309)

<a id="rule-2af86610bd50f"></a> `flash_kda_prefill`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L303)

[返回BLACKWELL 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2797aa103)
