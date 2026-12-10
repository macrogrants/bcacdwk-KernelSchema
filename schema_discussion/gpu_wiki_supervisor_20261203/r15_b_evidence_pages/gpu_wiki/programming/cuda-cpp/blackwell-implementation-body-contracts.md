# BLACKWELL · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-a2a7652a070d87"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L83)

<a id="body-6e5c189e77431b"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L85)

<a id="body-b0956cd6d3d9a4"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L86)

<a id="body-86e73bfeaf27c0"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L90)

<a id="body-26e56ff3f2ceff"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L86)

<a id="body-9eb2516beb4248"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L85)

<a id="body-18ebee64247801"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L97)

<a id="body-19085cc4b04d1d"></a> 该输入/中间配置 `acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L90)

<a id="body-3653eee3a89c05"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(a_dtype, a_smem_layout_stage_one) + cute.size_in_bytes(b_dtype, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1189)

<a id="body-a998624a78ffe5"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(a_dtype, a_smem_layout_stage_one) + cute.size_in_bytes(b_dtype, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1148)

<a id="body-5063c585b69334"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `c_bytes_per_stage` 从 `cute.size_in_bytes(c_dtype, c_smem_layout_staged_one) if use_tma_store else 0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1193)

<a id="body-b3eb59e98259d5"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `c_bytes_per_stage` 从 `cute.size_in_bytes(c_dtype, c_smem_layout_staged_one) if use_tma_store else 0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1152)

<a id="body-ce38473a6c24ec"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, ab_consumer_state.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1679)

<a id="body-9a7ad0c759dce9"></a> `_compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(a_dtype, a_smem_layout_stage_one) + cute.size_in_bytes(b_dtype, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L163)

<a id="body-9d2ca0d028a55b"></a> `_compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(a_dtype, a_smem_layout_stage_one) + cute.size_in_bytes(b_dtype, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L197)

<a id="body-d10d29a044f2b9"></a> `sm100_4x4x1_kernel_builder`。该输入/中间配置 `EPILOGUE_STAGE_DEPTH` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L119)

<a id="body-b8c2f2f104e4d6"></a> `sm100_4x4x1_kernel_builder`。该输入/中间配置 `MAINLOOP_STAGE_DEPTH` 从 `4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L117)

[返回BLACKWELL 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
