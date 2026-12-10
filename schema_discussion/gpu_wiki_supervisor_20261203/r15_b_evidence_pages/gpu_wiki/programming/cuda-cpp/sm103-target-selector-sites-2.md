# 架构 sm103 · 编译与分发条件（2）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-132f973fbd654"></a> 构建把 `90_sm103_fp4_ultra_grouped_gemm.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/CMakeLists.txt#L51)

<a id="target-6073d5d51c3eb"></a> 构建把 `90_sm103_fp4_ultra_grouped_gemm.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/CMakeLists.txt#L51)

<a id="target-aa3cfb78a1edf"></a> 此处分支对 `sm103` 使用 `if has_sm100 or has_sm103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L547)

<a id="target-b2751f5bbb4e0"></a> 此处分支对 `sm103` 使用 `if has_sm103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L549)

<a id="target-6fbe6409103df"></a> 此处分支对 `sm103` 使用 `if has_sm100 or has_sm103 or has_sm110 or has_sm120 or has_sm121` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L713)

<a id="target-f5bf8b68ee8fd"></a> 此处分支对 `sm_103,sm_103f` 使用 `elif cutlass.const_expr(arch >= Arch.sm_103 and arch <= Arch.sm_103f)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2720)

<a id="target-d0f53f0aa687b"></a> 此处分支对 `sm_103,sm_103f` 使用 `or (arch >= Arch.sm_103 and arch <= Arch.sm_103f)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3069)

<a id="target-031fe00c1aef2"></a> 此处分支对 `sm_103,sm_103f` 使用 `elif cutlass.const_expr(arch >= Arch.sm_103 and arch <= Arch.sm_103f)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L272)

<a id="target-9b59f86928b85"></a> 此处分支对 `sm103` 使用 `return get_gemm_sm103_module_cutlass_fp4()` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1462)

<a id="target-6f0a6c5300c10"></a> 此处分支对 `SM103` 使用 `raise ValueError("TGV GEMM requires SM100, SM103 architecture")` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1564)

<a id="target-a124d2f4c504a"></a> 此处分支对 `sm_version == 103,Sm103` 使用 `if sm_version == 103 and Sm103Kernel is not None` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5663)

<a id="target-08c27e2069c23"></a> 此处分支对 `Sm103` 使用 `if not Sm103Kernel.can_implement(` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5691)

<a id="target-6957307c3317f"></a> 此处分支对 `sm103,Sm103` 使用 `if kernel_type == "sm103" and Sm103Kernel is not None` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5785)

<a id="target-8f7a3a1f0effd"></a> 此处分支对 `sm103` 使用 `if is_sm103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6095)

<a id="target-72a8ed4f7c217"></a> 此处分支对 `SM103` 使用 `:return: A tiled MMA atom configured for SM103 blockscaled operations` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1721)

<a id="target-3ed11dd6b20a7"></a> 此处分支对 `Sm103` 使用 `if not Sm103BlockScaledPersistentDenseGemmKernel.is_valid_dtypes_and_scale_factor_vec_size(` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2416)

<a id="target-40f6e37814f8d"></a> 此处分支对 `Sm103` 使用 `if not Sm103BlockScaledPersistentDenseGemmKernel.is_valid_layouts(` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2421)

<a id="target-270961e571778"></a> 此处分支对 `Sm103` 使用 `if not Sm103BlockScaledPersistentDenseGemmKernel.is_valid_mma_tiler_and_cluster_shape(` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2426)

<a id="target-bd1e43abc0b63"></a> 此处分支对 `Sm103` 使用 `if not Sm103BlockScaledPersistentDenseGemmKernel.is_valid_tensor_alignment(` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2431)

<a id="target-7101a0d55a950"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `sm103a,compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/core.py#L131)

<a id="target-1280ffd794012"></a> 此处分支对 `sm103a` 使用 `return gen_fp4_quantization_module(sm103a_nvcc_flags, "103")` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/fp4_quantization.py#L69)

<a id="target-140c576cdbc67"></a> 构建把 `fp4_gemm_cutlass_sm103.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L138)

<a id="target-d19fd2e271472"></a> 此处分支对 `sm103a` 使用 `return gen_fp4_quantization_module(sm103a_nvcc_flags, "103")` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L168)

<a id="target-a189095fc4d45"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L57)

<a id="target-213fc9a2859bb"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L65)

<a id="target-e4d68d1d74098"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L73)

<a id="target-df3d36d9537fa"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED, CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L78)

<a id="target-44f3670b190b2"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L89)

<a id="target-19eb119de033b"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L129)

<a id="target-09dbd9c08c44f"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TMEM_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L136)

<a id="target-0e2c9a08f2cfd"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM100_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L141)

<a id="target-8d3bed1f280b7"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L172)

<a id="target-86c1e7d85e99a"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L208)

<a id="target-7537cd0a7ac65"></a> 预处理判断 `#if (defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L212)

<a id="target-80ec1385ac05e"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L57)

<a id="target-5f954e907852f"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L65)

<a id="target-bb33f1f5227f2"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L73)

<a id="target-12c389a69e6f2"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED, CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L78)

<a id="target-36d51ef00e62d"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L89)

<a id="target-9659d81721fee"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L129)

<a id="target-dae7202a8840b"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TMEM_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L136)

<a id="target-2bd4cedf75be1"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM100_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L141)

<a id="target-939bfc1c987ee"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L169)

<a id="target-3c12cfc33959c"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L205)

<a id="target-18900e14c95db"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L57)

<a id="target-8ba0a8aa52b28"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L65)

<a id="target-c809f2bfa1d62"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L73)

<a id="target-6c48eaaebe8d0"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED, CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L78)

<a id="target-fc1a60a587198"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L89)

<a id="target-0197c48a22a19"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L129)

<a id="target-b1e2801b51c65"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TMEM_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L136)

<a id="target-924cce32adca4"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM100_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L141)

<a id="target-5926024e3c477"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L177)

<a id="target-24119b89814dd"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L213)

<a id="target-a06c24450f9cc"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L57)

<a id="target-21ef3b821d8c2"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L65)

<a id="target-c618b4be3a769"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L73)

<a id="target-7253ed6626a18"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED, CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L78)

<a id="target-b3d7e135ef926"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L89)

<a id="target-a97aed95fcebe"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L129)

<a id="target-3e50a0292bab7"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TMEM_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L136)

<a id="target-bd076444be816"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM100_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L141)

<a id="target-f99f700259b0e"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L169)

<a id="target-48877c2b93b38"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L205)

<a id="target-1e8d9aa6ff2b0"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L57)

<a id="target-a064976900142"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L65)

<a id="target-ca1675e2f3e2d"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L73)

<a id="target-3a3e8742ed6c9"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED, CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L78)

<a id="target-963e50f06393b"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L89)

<a id="target-af6dbd88f48f7"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L129)

<a id="target-bf49aff6323b5"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TMEM_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L136)

<a id="target-7efb08ef5a1f3"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM100_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L141)

<a id="target-382a28cd2106f"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L172)

<a id="target-67f9bd32807c8"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/arch/config.hpp#L208)

<a id="target-37d66a1845597"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L51)

<a id="target-4b25c7dcaa14f"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L56)

<a id="target-0c4e900a6a2de"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/arch/barrier.h#L50)

<a id="target-516c741029364"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/arch/barrier.h#L55)

<a id="target-2ab2046def847"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/barrier.h#L50)

<a id="target-3387ea3e1a743"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/barrier.h#L55)

<a id="target-939f06b5ffd56"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/barrier.h#L50)

<a id="target-0c38188186e71"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/barrier.h#L55)

<a id="target-bcff187796c1b"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103_ENABLED) && defined(__CUDA_ARCH__) && __CUDA_ARCH__ == 1030)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L178)

<a id="target-99f50eb2ef178"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) && defined(__CUDA_ARCH_FEAT_SM103_ALL))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L181)

<a id="target-2054e7f9709fe"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) && CUDA_ARCH_FAMILY(1030))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L190)

<a id="target-ab07f6dc832c5"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124;` 的编译分支启用 CUTLASS_ARCH_CLC_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L221)

<a id="target-eaaa8b8beeb88"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103_ENABLED) && defined(__CUDA_ARCH__) && __CUDA_ARCH__ == 1030)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L178)

<a id="target-393726be87c09"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) && defined(__CUDA_ARCH_FEAT_SM103_ALL))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L181)

<a id="target-f679ffd60b36c"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) && CUDA_ARCH_FAMILY(1030))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L190)

<a id="target-503380185bb37"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124;` 的编译分支启用 CUTLASS_ARCH_CLC_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L221)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
