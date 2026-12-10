# PORTABLE · 读具名调用的输入（5）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-415241c49aad3d"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `num_levels - 1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `static_cast<float>(num_levels - 1) / (__bfloat162float(max_level) - __bfloat162float(min_level))`。 [kernel_histogram.cuh 第 179 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_histogram.cuh#L179)

<a id="read-e6fc5285f88b65"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `v[i]`。 [utils.cuh 第 78 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L78)

<a id="read-b1fdd9094b319e"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [vllm_custom_all_reduce.cuh 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L113)

<a id="read-07758ed9df2230"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [trtllm_mnnvl_allreduce.cuh 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L140)

<a id="read-2752e6de115bda"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [fp_min_max.pass.cpp 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/c.math/fp_min_max.pass.cpp#L133)

<a id="read-8293713decda12"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [fuse_allreduce_rmsnorm_low_latency.h 第 117 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L117)

<a id="read-c91e0612399efb"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [error_functions.pass.cpp 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/c.math/error_functions.pass.cpp#L148)

<a id="read-9b9f7d01f6c320"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__half2float(val)`。 [trtllm_moe_allreduce_fusion.cuh 第 222 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L222)

<a id="read-937dd1ff52a4d4"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__half2float(val)`。 [trtllm_allreduce_fusion.cuh 第 224 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L224)

<a id="read-40595b134b4d34"></a> `__float2bfloat16`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `value`。 [logarithms.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/c.math/logarithms.pass.cpp#L87)

<a id="read-e0c99e84e38b06"></a> `__float2bfloat16_rn`。把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `a`。 [vec_dtypes.cuh 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L92)

<a id="read-9b182f5cbfa4e8"></a> `__float2bfloat16_rn`。把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `up[i]`。 把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `silu(g)`。 [activation.cu 第 57 行等 4 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L57)

<a id="read-4c5555f3874a9a"></a> `__float2bfloat16_rn`。把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `x.elts()[0]`。 [vector__funcs.h 第 507 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L507)

<a id="read-a1cc434a58c406"></a> `__float2bfloat16_rn`。把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `x.x`。 把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `x.y`。 [ln_utils.cuh 第 289 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L289)

<a id="read-537f849b78e4a7"></a> `__float2bfloat16_rn`。把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `x.x`。 把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `x.y`。 [ln_silu_headers.cuh 第 268 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L268)

<a id="read-ea3f943fb510ac"></a> `__float2bfloat16_rn`。把 FP32 舍入到 BF16 的最近偶数表示。实际传入 `x`。 [dtype_traits.cuh 第 38 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/dtype_traits.cuh#L38)

<a id="read-31ac449ffb7a1e"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `((float)rand() / RAND_MAX) * 2.0f - 1.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1.0f`。 [notes-v2.cu 第 3457 行等 9 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3457)

<a id="read-b00bc6e63abcf2"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `(float)i`。 [mma_simple_swizzle.cu 第 218 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mma_simple_swizzle.cu#L218)

<a id="read-f9d26e9a269953"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [dot_product.cu 第 120 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L120)

<a id="read-3be23f8f2dc096"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [hgemm_async.cu 第 50 行等 6 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/naive/hgemm_async.cu#L50)

<a id="read-e9a7ca08b89829"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [relu.cu 第 46 行等 12 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.cu#L46)

<a id="read-5c8d1f9fb19dbe"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [block_all_reduce.cu 第 120 行等 11 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L120)

<a id="read-2664a2adc4e97a"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [relu.cu 第 45 行等 12 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L45)

<a id="read-ae4a87f3f360d8"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [fp4_kv_quantization.cu 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L163)

<a id="read-c464bf0f4e42fc"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `-1.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `10.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `-10.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `2.71828f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `3.14159f`。 [bit_cast.pass.cpp 第 291 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/bit/bit.cast/bit_cast.pass.cpp#L291)

<a id="read-e0aaf685ba4cad"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1e-5f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `g`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `(value * s_variance) * g`。 [rms_norm.cu 第 138 行等 14 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L138)

<a id="read-f71f80cbbf9bf5"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1e-5f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `g`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `b`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__fmaf_rn(((value - s_mean) * s_variance), g, b)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__fmaf_rn(((__half2float(pack_x[i]) - s_mean) * s_variance), g, b)`。 [layer_norm.cu 第 156 行等 20 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L156)

<a id="read-f61365fed6f7a1"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 [wmma_array.h 第 107 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/wmma_array.h#L107)

<a id="read-afa7fee8a84d88"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 [wmma_array.h 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/wmma_array.h#L107)

<a id="read-cbe70d1ea675a3"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 [wmma_array.h 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/wmma_array.h#L107)

<a id="read-ccbdab094cc101"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [hgemm.cu 第 70 行等 7 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/naive/hgemm.cu#L70)

<a id="read-d6a6fc99819fdb"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `ALPHA`。 [elu.cu 第 41 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L41)

<a id="read-3b88732b1f027d"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1.0f`。 [swish.cu 第 45 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L45)

<a id="read-f976afab788d52"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `11.089866488461016f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `-9.704060527839234f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1.0f`。 [sigmoid.cu 第 21 行等 6 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.cu#L21)

<a id="read-7df3fb6d0fd5f7"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `11.089866488461016f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `-9.704060527839234f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `1.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `2.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.5f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `M_SQRT2`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.044715f`。 [gelu.cu 第 21 行等 7 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L21)

<a id="read-39e9c736da4ae9"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `65536.0f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [utils.h 第 222 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/utils/utils.h#L222)

<a id="read-bbb00bfb1fad43"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::__lerp(__half2float(__a), __half2float(__b), __half2float(__t))`。 [lerp.h 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/lerp.h#L76)

<a id="read-a5a65b7593c062"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::acosf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::asinf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::atanf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::atan2f(__half2float(__x), __half2float(__y))`。 [inverse_trigonometric_functions.h 第 101 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/inverse_trigonometric_functions.h#L101)

<a id="read-447e29831b4b46"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::acoshf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::asinhf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::atanhf(__half2float(__x))`。 [inverse_hyperbolic_functions.h 第 99 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/inverse_hyperbolic_functions.h#L99)

<a id="read-884ff86cc45b6b"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::ceil(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::floor(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::nearbyintf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::nextafterf(__half2float(__x), __half2float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::nexttowardf(__half2float(__x), __y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::rint(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::roundf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::trunc(__half2float(__x))`。 [rounding_functions.h 第 93 行等 8 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/rounding_functions.h#L93)

<a id="read-545afeefa7cf5c"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::coshf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::sinhf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::tanhf(__half2float(__x))`。 [hyperbolic_functions.h 第 99 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/hyperbolic_functions.h#L99)

<a id="read-dc22e5ee6c3732"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::erf(::__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::erfc(::__half2float(__x))`。 [error_functions.h 第 97 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/error_functions.h#L97)

<a id="read-acc01daf0ffcd5"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fdim(::__half2float(__x), ::__half2float(__y))`。 [fdim.h 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/fdim.h#L97)

<a id="read-11a2b9f28a3a91"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fma(::__half2float(__x), ::__half2float(__y), ::__half2float(__z))`。 [fma.h 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/fma.h#L96)

<a id="read-af4de40016e9bd"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fmax(::__half2float(__x), ::__half2float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fmin(::__half2float(__x), ::__half2float(__y))`。 [min_max.h 第 82 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/min_max.h#L82)

<a id="read-b2a0b7e24f0ca0"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::fmod(::__half2float(__x), ::__half2float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.0f`。 [modulo.h 第 101 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/modulo.h#L101)

<a id="read-597dc895b09674"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::frexpf(__half2float(__x), __e)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::ldexpf(__half2float(__x), __e)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::exp2f(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::expm1f(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::scalblnf(__half2float(__x), __y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::scalbnf(__half2float(__x), __y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::powf(__half2float(__x), __half2float(__y))`。 [exponential_functions.h 第 208 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/exponential_functions.h#L208)

<a id="read-3e85f8cb977f08"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::hypotf(__half2float(__x), __half2float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::__hypot(__half2float(__x), __half2float(__y), __half2float(__z))`。 [hypot.h 第 106 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/hypot.h#L106)

<a id="read-639b873fffe38b"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::lgammaf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::tgammaf(__half2float(__x))`。 [gamma.h 第 99 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/gamma.h#L99)

<a id="read-deb220dfc0208e"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::log10f(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::log1pf(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::log2f(__half2float(__x))`。 [logarithms.h 第 211 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/logarithms.h#L211)

<a id="read-560d580b93cbbe"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::remainder(__half2float(__x), __half2float(__y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::remquo(__half2float(__x), __half2float(__y), __quotient)`。 [remainder.h 第 100 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/remainder.h#L100)

<a id="read-1c70fc1383fb3d"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::sqrt(__half2float(__x))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::cbrt(__half2float(__x))`。 [roots.h 第 91 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/roots.h#L91)

<a id="read-811477d051f80f"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `::cuda::std::tanf(__half2float(__x))`。 [trigonometric_functions.h 第 303 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/trigonometric_functions.h#L303)

<a id="read-a59c1fe12df516"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `Base::convert_fp8_to_float(x.storage)`。 [float8.h 第 453 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float8.h#L453)

<a id="read-494126e3032a10"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `Base::convert_fp8_to_float(x.storage)`。 [float8.h 第 446 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float8.h#L446)

<a id="read-165b305279cc1a"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `Base::convert_fp8_to_float(x.storage)`。 [float8.h 第 467 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L467)

<a id="read-429735b5667e8c"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `Base::convert_fp8_to_float(x.storage)`。 [float8.h 第 453 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/float8.h#L453)

<a id="read-d4132e8b0b8352"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `Base::convert_fp8_to_float(x.storage)`。 [float8.h 第 453 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float8.h#L453)

<a id="read-6cc5ac011df7c2"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `Base::convert_fp8_to_float(x.storage)`。 [float8.h 第 435 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/float8.h#L435)

<a id="read-d82665e747e57b"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `LAMBD`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 [hardshrink.cu 第 45 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L45)

<a id="read-4886c71725f155"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `THRESHOLD_A`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `THRESHOLD_B`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `0.f`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `3.f`。 [hardswish.cu 第 45 行等 4 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L45)

<a id="read-ae955f63dff6e5"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(val)`。 [cudaTypeUtils.cuh 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaTypeUtils.cuh#L389)

<a id="read-47c819361037db"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(val)`。 [trtllm_moe_allreduce_fusion.cuh 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L183)

<a id="read-9579e6b8e2e618"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(val)`。 [trtllm_allreduce_fusion.cuh 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L185)

<a id="read-0d8ac544bf4bd2"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__bfloat162float(val)`。 [cudaTypeUtils.cuh 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaTypeUtils.cuh#L389)

<a id="read-bf0d255bbc8884"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__half2float(x) + __half2float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__half2float(x) * __half2float(y)`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `fn.isMinNotMax ? fminf(__half2float(x), __half2float(y)) : fmaxf(__half2float(x), __half2float(y))`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__half2float(fromPack<half>(a)) * fn.scalar`。 [reduce_kernel.h 第 412 行等 5 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L412)

<a id="read-0aa56d1104866f"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__result_float.sin`。 [sincos.h 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/sincos.h#L115)

<a id="read-bf97f94ef8bc04"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__v`。 [cast.h 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__floating_point/cast.h#L55)

<a id="read-8c990a16a5bd0b"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `__value`。 [nvfp16.h 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__complex/nvfp16.h#L106)

<a id="read-3b7e5030c870fb"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][0]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][1]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][2]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][3]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][4]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][5]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][6]`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `d[m_it][g][7]`。 [hgemm_wgmma_fp32acc_stages_tn.cu 第 270 行等 8 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L270)

<a id="read-c5b4122c0140a0"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `float(1.0/comm->nRanks)`。 [symmetric_sched.cc 第 54 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/symmetric_sched.cc#L54)

<a id="read-73f4c8e4431ba6"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `float(1.0/comm->nRanks)`。 [enqueue.cc 第 2432 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L2432)

<a id="read-940e6bc9ea7adf"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `input`。 [conversion.cuh 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L78)

<a id="read-3127936b8197ac"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `num_levels - 1`。 显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `static_cast<float>(num_levels - 1) / (__half2float(max_level) - __half2float(min_level))`。 [kernel_histogram.cuh 第 165 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_histogram.cuh#L165)

<a id="read-738f66f858a9fb"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `src[0]`。 [vec_dtypes.cuh 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L174)

<a id="read-e39f4e511e01ae"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [vllm_custom_all_reduce.cuh 第 97 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L97)

<a id="read-3a24dd9f71a26a"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [trtllm_mnnvl_allreduce.cuh 第 145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L145)

<a id="read-9274e2a94d8122"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [fp_min_max.pass.cpp 第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/c.math/fp_min_max.pass.cpp#L130)

<a id="read-b0a3c78c560a0c"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [fuse_allreduce_rmsnorm_low_latency.h 第 122 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L122)

<a id="read-7ed945d43b5101"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `val`。 [error_functions.pass.cpp 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/c.math/error_functions.pass.cpp#L145)

<a id="read-d7fb72a66abe2f"></a> `__float2half`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。。实际传入 `value`。 [logarithms.pass.cpp 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/numerics/c.math/logarithms.pass.cpp#L84)

<a id="read-bfbd39ba7c9f4d"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `__vf`。 [logarithms.h 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/logarithms.h#L110)

<a id="read-52513c5a0912d2"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `__xf`。 [exponential_functions.h 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/exponential_functions.h#L110)

<a id="read-3561d48c4407e7"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `__xf`。 [trigonometric_functions.h 第 103 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cmath/trigonometric_functions.h#L103)

<a id="read-b2673b401c0985"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `exp_val / exp_sum`。 [softmax.cu 第 260 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L260)

<a id="read-c30302496cf6c3"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `flt`。 [half.h 第 197 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L197)

<a id="read-d6d9191e8a4337"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `flt`。 [half.h 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L197)

<a id="read-619ea04625788d"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `flt`。 [half.h 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L197)

<a id="read-d78f52141234c9"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `flt`。 [half.h 第 207 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L207)

<a id="read-e76bdd5c454345"></a> `__float2half_rn`。把 FP32 舍入到 FP16 的最近偶数表示。实际传入 `flt`。 [half.h 第 197 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L197)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
