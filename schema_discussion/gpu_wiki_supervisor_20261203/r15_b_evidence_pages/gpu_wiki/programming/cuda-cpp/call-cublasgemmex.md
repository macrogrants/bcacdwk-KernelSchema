# cublasGemmEx · 调用时的参数与作用域

分别绑定 A/B 元素、转置、C 的表示与计算精度；beta 决定是否需要读旧 C。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-841ae4542dee02"></a> handle为 `g_handle`，transA为 `CUBLAS_OP_N`，transB为 `CUBLAS_OP_N`，M为 `N`，N为 `M`，K为 `K`，alpha为 `&alpha`，A为 `B`，A 类型为 `CUDA_R_16F`，lda为 `N`，B为 `A`，B 类型为 `CUDA_R_16F`，ldb为 `K`，beta为 `&beta`，C为 `C`，C 类型为 `CUDA_R_16F`，ldc为 `N`，compute type为 `CUBLAS_COMPUTE_16F`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [hgemm_cublas.cu 第 50 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L50)

<a id="args-81fdcbbd1d7a43"></a> handle为 `g_handle`，transA为 `CUBLAS_OP_T`，transB为 `CUBLAS_OP_N`，M为 `N`，N为 `M`，K为 `K`，alpha为 `&alpha`，A为 `B`，A 类型为 `CUDA_R_16F`，lda为 `K`，B为 `A`，B 类型为 `CUDA_R_16F`，ldb为 `K`，beta为 `&beta`，C为 `C`，C 类型为 `CUDA_R_16F`，ldc为 `N`，compute type为 `CUBLAS_COMPUTE_16F`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [hgemm_cublas.cu 第 65 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L65)

<a id="args-dd17a970568141"></a> handle为 `handle`，transA为 `CUBLAS_OP_N`，transB为 `CUBLAS_OP_N`，M为 `N`，N为 `M`，K为 `K`，alpha为 `&alpha`，A为 `(half *)d_b`，A 类型为 `CUDA_R_16F`，lda为 `N`，B为 `(half *)d_a`，B 类型为 `CUDA_R_16F`，ldb为 `K`，beta为 `&beta`，C为 `(half *)d_c_ref`，C 类型为 `CUDA_R_16F`，ldc为 `N`，compute type为 `CUBLAS_COMPUTE_16F`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [utils.h 第 251 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L251)

<a id="args-0cf0a3884a17cb"></a> handle为 `handle`，transA为 `CUBLAS_OP_N`，transB为 `CUBLAS_OP_N`，M为 `N`，N为 `M`，K为 `K`，alpha为 `&alpha`，A为 `B`，A 类型为 `CUDA_R_32F`，lda为 `N`，B为 `A`，B 类型为 `CUDA_R_32F`，ldb为 `K`，beta为 `&beta`，C为 `C`，C 类型为 `CUDA_R_32F`，ldc为 `N`，compute type为 `CUBLAS_COMPUTE_32F`，算法为 `CUBLAS_GEMM_DEFAULT`。 [sgemm_cublas.cu 第 33 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_cublas.cu#L33)

<a id="args-c9a051e4a5312f"></a> handle为 `handle`，transA为 `CUBLAS_OP_N`，transB为 `CUBLAS_OP_N`，M为 `N`，N为 `M`，K为 `K`，alpha为 `&alpha`，A为 `B`，A 类型为 `CUDA_R_32F`，lda为 `N`，B为 `A`，B 类型为 `CUDA_R_32F`，ldb为 `K`，beta为 `&beta`，C为 `C`，C 类型为 `CUDA_R_32F`，ldc为 `N`，compute type为 `CUBLAS_COMPUTE_32F`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [sgemm_cublas.cu 第 49 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_cublas.cu#L49)

<a id="args-1763792ff73a0e"></a> handle为 `handle`，transA为 `transA`，transB为 `transB`，M为 `m`，N为 `n`，K为 `k`，alpha为 `alpha`，A为 `A`，A 类型为 `CUDA_R_8I`，lda为 `ldA`，B为 `B`，B 类型为 `CUDA_R_8I`，ldb为 `ldB`，beta为 `beta`，C为 `C`，C 类型为 `CUDA_R_32I`，ldc为 `ldC`，compute type为 `CUDA_R_32I`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [cublas_wrappers.hpp 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/cublas_wrappers.hpp#L174)

<a id="args-999cd1f5be6eec"></a> handle为 `handle`，transA为 `transA`，transB为 `transB`，M为 `m`，N为 `n`，K为 `k`，alpha为 `alpha`，A为 `reinterpret_cast<const __half*>(A)`，A 类型为 `CUDA_R_16F`，lda为 `ldA`，B为 `reinterpret_cast<const __half*>(B)`，B 类型为 `CUDA_R_16F`，ldb为 `ldB`，beta为 `beta`，C为 `C`，C 类型为 `CUDA_R_32F`，ldc为 `ldC`，compute type为 `CUDA_R_32F`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [cublas_wrappers.hpp 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/cublas_wrappers.hpp#L151)

<a id="args-31ac7d2d39041d"></a> handle为 `handle`，transA为 `transA`，transB为 `transB`，M为 `m`，N为 `n`，K为 `k`，alpha为 `reinterpret_cast<const __half*>(alpha)`，A为 `reinterpret_cast<const __half*>(A)`，A 类型为 `CUDA_R_16F`，lda为 `ldA`，B为 `reinterpret_cast<const __half*>(B)`，B 类型为 `CUDA_R_16F`，ldb为 `ldB`，beta为 `reinterpret_cast<const __half*>(beta)`，C为 `reinterpret_cast<      __half*>(C)`，C 类型为 `CUDA_R_16F`，ldc为 `ldC`，compute type为 `CUDA_R_16F`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [cublas_wrappers.hpp 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/cublas_wrappers.hpp#L128)

<a id="args-355847a3ab5eee"></a> `__align__`：handle为 `handle`，transA为 `CUBLAS_OP_N`，transB为 `CUBLAS_OP_N`，M为 `N`，N为 `M`，K为 `K`，alpha为 `&alpha_h`，A为 `d_b`，A 类型为 `CUDA_R_16F`，lda为 `N`，B为 `d_a`，B 类型为 `CUDA_R_16F`，ldb为 `K`，beta为 `&beta_h`，C为 `d_c`，C 类型为 `CUDA_R_16F`，ldc为 `N`，compute type为 `CUBLAS_COMPUTE_16F`，算法为 `CUBLAS_GEMM_DEFAULT`。 [notes-v2.cu 第 3483 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3483)

<a id="args-42d855b51620e8"></a> `ifndef NO_CUBLAS_HGEMM_BIN`：handle为 `handle`，transA为 `CUBLAS_OP_T`，transB为 `CUBLAS_OP_N`，M为 `N`，N为 `M`，K为 `K`，alpha为 `&alpha`，A为 `B`，A 类型为 `CUDA_R_16F`，lda为 `K`，B为 `A`，B 类型为 `CUDA_R_16F`，ldb为 `K`，beta为 `&beta`，C为 `C`，C 类型为 `CUDA_R_16F`，ldc为 `N`，compute type为 `CUBLAS_COMPUTE_16F`，算法为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。 [hgemm_cublas.cu 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L79)

[返回cublasGemmEx 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
