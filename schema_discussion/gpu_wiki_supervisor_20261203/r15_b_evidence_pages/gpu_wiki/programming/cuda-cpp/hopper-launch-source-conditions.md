# HOPPER · 实际启动几何

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ff04b82c771cc"></a> `gather_kernel`。启动 `gather_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, 1024`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_kernel.cuh#L79)

<a id="rule-11a3d943a30f5"></a> `gather_kernel`。启动 `gather_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, 1024`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_kernel.cuh#L79)

<a id="rule-60288a59d5efb"></a> `permute_kernel`。启动 `permute_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, 1024`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_kernel.cuh#L85)

<a id="rule-8f787aaf78b30"></a> `permute_kernel`。启动 `permute_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, 1024`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_kernel.cuh#L85)

<a id="rule-9647c26fb448c"></a> `reference_abs_error`。启动 `reference_abs_diff_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, grid`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L106)

<a id="rule-1bef5bd6579f0"></a> `reference_abs_error`。启动 `reference_abs_diff_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, grid`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L106)

<a id="rule-e2cccaefda7bf"></a> `gather_kernel`。启动 `scatter_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, 1024`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_kernel.cuh#L128)

<a id="rule-e400dded50a74"></a> `gather_kernel`。启动 `scatter_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, 1024`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_kernel.cuh#L128)

<a id="rule-e4034121717b1"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L191)

<a id="rule-8cba3ab4264d7"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L213)

<a id="rule-0e19ddf9af2ca"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L235)

<a id="rule-3b91c5995b17b"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L257)

<a id="rule-ca59366936561"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L279)

<a id="rule-ac5905deb4065"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L301)

<a id="rule-7c4ba69f89c1e"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L323)

<a id="rule-343b8bf1681f1"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L345)

<a id="rule-3c08d5c83cfbc"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L367)

<a id="rule-44f097d96971f"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L389)

<a id="rule-bcf8d365b3843"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L411)

<a id="rule-ec71cd5db0e46"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L191)

<a id="rule-332b659a9bdd2"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L213)

<a id="rule-66b7f7722a275"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L235)

<a id="rule-c87bbbf8c6759"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L257)

<a id="rule-b94cd8ff9aa98"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L279)

<a id="rule-8661379e0491c"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L301)

<a id="rule-7ee03ea893e6e"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L323)

<a id="rule-5626e247fdc24"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L345)

<a id="rule-8ec4d3f4eb95b"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L367)

<a id="rule-9397bab37566e"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L389)

<a id="rule-5364de1cea1d4"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L411)

<a id="rule-60d9d5bd0e4f0"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L133)

<a id="rule-6883b9d5c002d"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L150)

<a id="rule-960242d5a5b8f"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/stsm.cu#L167)

<a id="rule-d95aa99d6ef09"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L133)

<a id="rule-8b731e81ee2ff"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L150)

<a id="rule-7f0711698925f"></a> `SM90_CuTe_Hopper / Stsm`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `stsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L167)

<a id="rule-03de2e877f596"></a> `::do_activation`。启动 `activation_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/activation_kernel.cuh#L210)

<a id="rule-e6c11ec9f4425"></a> `::fmha_bwd_reference_dK`。启动 `fmha_bwd_reference_dK_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L293)

<a id="rule-655c070b69f01"></a> `::fmha_bwd_reference_dK`。启动 `fmha_bwd_reference_dK_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L293)

<a id="rule-44b5f6e86db4a"></a> `::fmha_bwd_reference_dQ`。启动 `fmha_bwd_reference_dQ_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L253)

<a id="rule-d9e1ff7d0cb1f"></a> `::fmha_bwd_reference_dQ`。启动 `fmha_bwd_reference_dQ_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L253)

<a id="rule-79499ed2d0dc9"></a> `::fmha_bwd_reference_dV`。启动 `fmha_bwd_reference_dV_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L333)

<a id="rule-7b0fb762a3690"></a> `::fmha_bwd_reference_dV`。启动 `fmha_bwd_reference_dV_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L333)

<a id="rule-7ddc7fce319f5"></a> `::fmha_reference`。启动 `fmha_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_reference.hpp#L153)

<a id="rule-d4a301452c81f"></a> `::fmha_reference`。启动 `fmha_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_reference.hpp#L153)

<a id="rule-7bec0dd034a3c"></a> `::prepare_varlen_num_blocks`。启动 `flash::prepare_varlen_num_blocks_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `num_ctas /*grid*/, 32 * NumWarps /*block*/, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L232)

<a id="rule-3542a78ab179f"></a> `::run_and_validate`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `bulk_copy_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_load.cu#L135)

<a id="rule-29a0051860a9a"></a> `::run_and_validate`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `bulk_copy_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_load.cu#L135)

<a id="rule-935c1dfed06cb"></a> `::run_and_validate`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `bulk_copy_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_store.cu#L117)

<a id="rule-57b8d06ce3d04"></a> `::run_and_validate`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `bulk_copy_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_store.cu#L117)

<a id="rule-f3a2d7e00de5a"></a> `::test_tma_load`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `tma_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load_testbed.hpp#L192)

<a id="rule-fde21511bf2c3"></a> `::test_tma_load`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `tma_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L192)

<a id="rule-e4e662c332192"></a> `::test_tma_load`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `tma_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/tma_load_testbed.hpp#L192)

<a id="rule-f1563fbf878cf"></a> `::test_tma_store`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `tma_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store_testbed.hpp#L178)

<a id="rule-73e256231411f"></a> `::test_tma_store`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。启动 `tma_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128, smem_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L178)

<a id="rule-ba22e03903ab7"></a> `SSD::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/device/ssd.hpp#L223)

<a id="rule-db494c0beaadc"></a> `Universal::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/device_universal.hpp#L228)

<a id="rule-48a0f7dc00b7a"></a> `Universal::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/device/device_universal.hpp#L228)

[返回HOPPER 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-c81fd6164)
