# SM120 · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-da7573d1862b79"></a> `DenseGemmKernel.__init__`。该输入/中间配置 `self.ab_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L264)

<a id="body-b861702a5c35c2"></a> `DenseGemmKernel.__init__`。该输入/中间配置 `self.epi_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L265)

<a id="body-00d3e188684da8"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size(a_shape) * a_dtype.width // 8 + cute.size(b_shape) * b_dtype.width // 8` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2190)

<a id="body-d8d77f10e08f80"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `c_bytes_per_stage` 从 `cute.size(epi_tile) * c_dtype.width // 8` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2185)

<a id="body-916bc48f757a79"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `epi_stage_max` 从 `tile_shape_mnk[1] // epi_tile[1] * (tile_shape_mnk[0] // epi_tile[0])` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2181)

<a id="body-3d575e1e5cc158"></a> `DenseGemmKernel._compute_stages`。该输入/中间配置 `raw_ab_stage` 从 `((smem_capacity - occupancy * 1024) // occupancy - mbar_helpers_bytes - epi_bytes) // (ab_bytes_per_stage + sf_bytes_per_stage)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2200)

<a id="body-a46040c35c1e4a"></a> `_FullyFusedDeltaRuleSm120.__init__`。该输入/中间配置 `self.alpha_beta_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L133)

<a id="body-26e4052f3d1c99"></a> `_FullyFusedDeltaRuleSm120.__init__`。该输入/中间配置 `self.k_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L130)

<a id="body-25d6b922f78288"></a> `_FullyFusedDeltaRuleSm120.__init__`。该输入/中间配置 `self.o_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L132)

<a id="body-dcb1af5b8a3c63"></a> `_FullyFusedDeltaRuleSm120.__init__`。该输入/中间配置 `self.q_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L129)

<a id="body-fe6f1d6a65b825"></a> `_FullyFusedDeltaRuleSm120.__init__`。该输入/中间配置 `self.v_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L131)

<a id="body-1db59062ef05a8"></a> `align`。返回 `align` 中的 `ceil_div(x, alignment) * alignment`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/math.cuh#L22)

<a id="body-b01695c7f785d9"></a> `compute_padded_offset`。返回 `compute_padded_offset` 中的 `(offset + problem_idx * (alignment - 1)) / alignment * alignment`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/math.cuh#L27)

<a id="body-479389770ab8b2"></a> `fp32_to_ue8m0`。返回 `fp32_to_ue8m0` 中的 `static_cast<uint8_t>((detail::float_as_uint(v) >> 23) & 0xFF)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/scale_convert.cuh#L65)

<a id="body-27d1f6c4d12469"></a> `fp32x2_to_ue8m0x2`。返回 `fp32x2_to_ue8m0x2` 中的 `static_cast<uint16_t>(ea) &#124; (static_cast<uint16_t>(eb) << 8)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/scale_convert.cuh#L77)

[返回SM120 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
