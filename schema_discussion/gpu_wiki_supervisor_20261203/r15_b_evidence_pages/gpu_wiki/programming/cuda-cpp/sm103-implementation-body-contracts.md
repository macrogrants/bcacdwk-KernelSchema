# SM103 · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-d7e309ff91907e"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(cutlass.Uint8, a_smem_layout_stage_one) + cute.size_in_bytes(cutlass.Uint8, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2100)

<a id="body-047b28741566fa"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, sf_full.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1225)

<a id="body-0d18734ce95c8c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, sf_full.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1302)

<a id="body-24e01eb1260e1e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, sf_full.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1376)

<a id="body-a3fd5fb4b6adca"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, sf_full.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1448)

[返回SM103 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
