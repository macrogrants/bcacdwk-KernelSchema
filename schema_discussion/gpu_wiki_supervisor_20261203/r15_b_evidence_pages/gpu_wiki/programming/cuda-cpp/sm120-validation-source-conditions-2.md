# SM120 · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8cb8062aded04"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 `c_dtype` 不属于 `(cutlass.Float16, cutlass.BFloat16, cutlass.Float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2412)

<a id="rule-858766ae8d67e"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 `cluster_shape_mn` 不等于 `(1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2380)

<a id="rule-ad954bfca2b15"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 `k % 32` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2419)

<a id="rule-a251d2b593ed1"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 `load_path` 不属于 `_DENSE_LOAD_PATHS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2382)

<a id="rule-4547b1eb7ce91"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 （`a_major` 不等于 `'k'`） 或 （`b_major` 不等于 `'k'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2415)

<a id="rule-2897c952c256c"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 （`load_path` 等于 `'cpasync'`） 且 （（`sf_vec_size` 不等于 `16`） 或 （`l` 不等于 `1`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2392)

<a id="rule-ee2364c91d320"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 （`mma_tiler_mn[0] % 64` 不等于 `0`） 或 （`mma_tiler_mn[1] % 16` 不等于 `0`） 或 （`mma_tiler_mn[1]` 大于 `128`） 或 （（`mma_tiler_mn[1]` 小于 `64`） 且 （以下条件不成立（`swap_ab`）））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2402)

<a id="rule-2272c5300e4a6"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 （`sf_vec_size` 等于 `16`） 且 （`sf_dtype` 不等于 `cutlass.Float8E4M3FN`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2407)

<a id="rule-8880fb9924c4b"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 （`sf_vec_size` 等于 `32`） 且 （`sf_dtype` 不等于 `cutlass.Float8E8M0FNU`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2409)

<a id="rule-2536e96d63475"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 （`swap_ab`） 且 （`l` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2388)

<a id="rule-277de46772839"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 （`swap_ab`） 且 （`sf_vec_size` 不等于 `16`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2390)

<a id="rule-e8fe64f6b21c2"></a> `DenseGemmKernel.wrapper`。抛出 `TypeError` 的分支条件为 `(非（cutlass.const_expr(mA.element_type == cutlass.Uint8 and mB.element_type == cutlass.Uint8)）) and (cutlass.const_expr(mA.element_type != mB.element_type))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2452)

<a id="rule-db1c2289bdbd4"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1806)

<a id="rule-c08137261d2a4"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1806)

<a id="rule-d2e90c51acb3d"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1806)

<a id="rule-b76c1f0f7519a"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1912)

<a id="rule-52597aff0e531"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1912)

<a id="rule-81ee7798a0361"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1912)

<a id="rule-e412bdbc94702"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1859)

<a id="rule-5d2fc6f5c77b5"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1859)

<a id="rule-b1aa35a58c46e"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1859)

<a id="rule-446d1f760e911"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L1965)

<a id="rule-2d5e671d305cb"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1965)

<a id="rule-a198677a8080c"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L1965)

<a id="rule-b436461674a71"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2018)

<a id="rule-6d2da9423b187"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2018)

<a id="rule-fa929dd15caaf"></a> `SM120_16x8x32_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2018)

<a id="rule-ff52edce589b8"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2336)

<a id="rule-f97064bb6a074"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2336)

<a id="rule-c03f7c5deb5af"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2336)

<a id="rule-32e6b65665ae7"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2442)

<a id="rule-71f01cdaddd94"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2442)

<a id="rule-f5c698b41454d"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2442)

<a id="rule-ff071cdae0330"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2389)

<a id="rule-1590f6abe58a8"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2389)

<a id="rule-d9a5c33fc2301"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2389)

<a id="rule-03763729a175b"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2495)

<a id="rule-3573686333f9f"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2495)

<a id="rule-9c33007e4c4c0"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2495)

<a id="rule-9878de134eb04"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2548)

<a id="rule-eaa16440513c0"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2548)

<a id="rule-88007e135006a"></a> `SM120_16x8x32_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2548)

<a id="rule-ea1aaf3dd2cbf"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2071)

<a id="rule-26845d56fac3e"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2071)

<a id="rule-4f4aa73f66f98"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2071)

<a id="rule-76b1d464c7285"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2177)

<a id="rule-99134a0c1a826"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2177)

<a id="rule-2d179b232cb8b"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2177)

<a id="rule-5abf037fe4ef5"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2124)

<a id="rule-bfda02b9424a1"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2124)

<a id="rule-0473e7301ca74"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2124)

<a id="rule-515aadd01b92f"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2230)

<a id="rule-cbe394f963a1c"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2230)

<a id="rule-6bc7e8244e95f"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2230)

<a id="rule-58b443dde2c05"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2283)

<a id="rule-d7da7c8e637f0"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2283)

<a id="rule-eb655f3c9fe08"></a> `SM120_16x8x32_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2283)

<a id="rule-70229cfe8d28c"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2601)

<a id="rule-523a970b9c13e"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2601)

<a id="rule-4ba87db82ebce"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2601)

<a id="rule-d29e63bdbecb2"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2707)

<a id="rule-e5efa7a289ad8"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2707)

<a id="rule-ec3ed228c0fb9"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2707)

<a id="rule-c3aad09c62383"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2654)

<a id="rule-966757d3cce7f"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2654)

<a id="rule-52f3226fdd91d"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2654)

<a id="rule-398b4ee724cda"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2760)

<a id="rule-ff7ab50f55d49"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2760)

<a id="rule-99cfb05a3d2f3"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2760)

<a id="rule-61544229e2091"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2813)

<a id="rule-dfae8a1991aa0"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2813)

<a id="rule-54fa368fb42ed"></a> `SM120_16x8x32_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2813)

<a id="rule-d518a09c42fb7"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2866)

<a id="rule-bf0eb6ca3aa98"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2866)

<a id="rule-f8209f0e80709"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2866)

<a id="rule-39aed167ebd7b"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2972)

<a id="rule-9629bb5b7929c"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2972)

<a id="rule-24bf8850d9bc3"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2972)

<a id="rule-6a985e833e25a"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L2919)

<a id="rule-4e5b8ffc5e6d6"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2919)

<a id="rule-599a2e1e7b854"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L2919)

<a id="rule-3a00de3a18868"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3025)

<a id="rule-c294553d3360b"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3025)

<a id="rule-9c88b788db811"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3025)

<a id="rule-4d05dd98c4e87"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3078)

<a id="rule-854dc80e429d5"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3078)

<a id="rule-7573308bc8ea7"></a> `SM120_16x8x32_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3078)

<a id="rule-ec8e52ee4527f"></a> `SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 16 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3189)

<a id="rule-cc3c852b956e6"></a> `SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 16 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3189)

<a id="rule-c72d54a4c2e2a"></a> `SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 16 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3213)

<a id="rule-da432528f4053"></a> `SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 16 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120.hpp#L3132)

<a id="rule-b3d0c89a77c73"></a> `SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 16 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3132)

<a id="rule-38a5d7711d7e9"></a> `SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 16 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120.hpp#L3132)

<a id="rule-25d39920b746f"></a> `SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF4NVF4_4X_UE4M3_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3380)

<a id="rule-e8b60695db107"></a> `SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF4NVF4_4X_UE4M3_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3380)

<a id="rule-01ead5833d34b"></a> `SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF4NVF4_4X_UE4M3_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3403)

<a id="rule-1a63c57b98351"></a> `SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 64 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L3326)

<a id="rule-bd5ed82dee09b"></a> `SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 64 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3326)

<a id="rule-d4c9c8671ce2f"></a> `SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。测试失败的条件是该谓词不成立：`VS == 64 &#124;&#124; VS == 32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm120_sparse.hpp#L3326)

<a id="rule-500d156978992"></a> `SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>::fma`。分支 `编译分支 defined(CUTE_ARCH_MXF8F6F4_MMA_ENABLED)`。测试失败的条件是该谓词不成立：`VS == 64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm120_sparse.hpp#L1998)

[返回SM120 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-261ba1053)
