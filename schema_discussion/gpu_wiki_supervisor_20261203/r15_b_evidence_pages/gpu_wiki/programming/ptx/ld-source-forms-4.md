# ld · 精确指令变体（4）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-ld-global-nc-l2-cache-hint-b128-e892910"></a> **`ld.global.nc.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3381)

<a id="form-ld-global-nc-l2-cache-hint-b16-53d1d51"></a> **`ld.global.nc.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3182)

<a id="form-ld-global-nc-l2-cache-hint-b32-8a1a244"></a> **`ld.global.nc.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3248)

<a id="form-ld-global-nc-l2-cache-hint-b64-f2438cb"></a> **`ld.global.nc.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3314)

<a id="form-ld-global-nc-l2-cache-hint-b8-05eae4f"></a> **`ld.global.nc.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3116)

<a id="form-ld-global-nc-l2-cache-hint-v4-b64-a7a50a9"></a> **`ld.global.nc.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3452)

<a id="form-ld-global-nc-b128-312c8b2"></a> **`ld.global.nc.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3016)

<a id="form-ld-global-nc-b16-72009ca"></a> **`ld.global.nc.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2847)

<a id="form-ld-global-nc-b32-83414d2"></a> **`ld.global.nc.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2903)

<a id="form-ld-global-nc-b64-fdc50d2"></a> **`ld.global.nc.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2959)

<a id="form-ld-global-nc-b8-1b3e780"></a> **`ld.global.nc.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2791)

<a id="form-ld-global-nc-v4-b64-dab0c52"></a> **`ld.global.nc.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3083)

<a id="form-ld-global-u16-5368789"></a> **`ld.global.u16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L306)

<a id="form-ld-global-u32-9aa3c9c"></a> **`ld.global.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L260)

<a id="form-ld-global-v2-u32-425e607"></a> **`ld.global.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L213)

<a id="form-ld-global-v4-b64-4e49510"></a> **`ld.global.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L315)

<a id="form-ld-global-v4-f32-f6d0050"></a> **`ld.global.v4.f32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L680)

<a id="form-ld-global-v4-u32-ace95ee"></a> **`ld.global.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L101)

<a id="form-ld-global-volatile-b32-e1e8451"></a> **`ld.global.volatile.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L269)

<a id="form-ld-relaxed-cta-b64-d803111"></a> **`ld.relaxed.cta.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L391)

<a id="form-ld-relaxed-gpu-b64-bc7d3d6"></a> **`ld.relaxed.gpu.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L393)

<a id="form-ld-relaxed-gpu-global-l1-no-allocate-b16-3080cc6"></a> **`ld.relaxed.gpu.global.L1::no_allocate.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L233)

<a id="form-ld-relaxed-gpu-global-l1-no-allocate-b32-7fefce1"></a> **`ld.relaxed.gpu.global.L1::no_allocate.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L239)

<a id="form-ld-relaxed-gpu-global-l1-no-allocate-b64-eee0a0c"></a> **`ld.relaxed.gpu.global.L1::no_allocate.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L245)

<a id="form-ld-relaxed-gpu-global-l1-no-allocate-b8-5547d36"></a> **`ld.relaxed.gpu.global.L1::no_allocate.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L227)

<a id="form-ld-relaxed-gpu-global-b64-f052202"></a> **`ld.relaxed.gpu.global.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4150)

<a id="form-ld-relaxed-gpu-global-u64-fbbb4ba"></a> **`ld.relaxed.gpu.global.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L322)

<a id="form-ld-relaxed-gpu-u16-97f0234"></a> **`ld.relaxed.gpu.u16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L105)

<a id="form-ld-relaxed-gpu-u32-7610928"></a> **`ld.relaxed.gpu.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L95)

<a id="form-ld-relaxed-gpu-u64-b77eb65"></a> **`ld.relaxed.gpu.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L86)

<a id="form-ld-relaxed-gpu-u8-b36360f"></a> **`ld.relaxed.gpu.u8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L117)

<a id="form-ld-relaxed-gpu-v2-u32-49aeef1"></a> **`ld.relaxed.gpu.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L77)

<a id="form-ld-relaxed-gpu-v2-u64-2f2436f"></a> **`ld.relaxed.gpu.v2.u64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L51)

<a id="form-ld-relaxed-gpu-v4-u16-1a0a843"></a> **`ld.relaxed.gpu.v4.u16`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L61)

<a id="form-ld-relaxed-gpu-v4-u32-e7c7c34"></a> **`ld.relaxed.gpu.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L35)

<a id="form-ld-relaxed-sys-global-l1-no-allocate-b32-74633d2"></a> **`ld.relaxed.sys.global.L1::no_allocate.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L374)

<a id="form-ld-relaxed-sys-global-l1-no-allocate-b64-3d1daab"></a> **`ld.relaxed.sys.global.L1::no_allocate.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L381)

<a id="form-ld-relaxed-sys-global-l1-no-allocate-b8-5988160"></a> **`ld.relaxed.sys.global.L1::no_allocate.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L367)

<a id="form-ld-relaxed-sys-global-u32-deeca83"></a> **`ld.relaxed.sys.global.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3735)

<a id="form-ld-relaxed-sys-global-u64-8131ec5"></a> **`ld.relaxed.sys.global.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L313)

<a id="form-ld-relaxed-sys-u32-3f11e6a"></a> **`ld.relaxed.sys.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L459)

<a id="form-ld-relaxed-sys-v4-u32-93098b8"></a> **`ld.relaxed.sys.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L192)

<a id="form-ld-shared-b128-e17aadc"></a> **`ld.shared.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L420)

<a id="form-ld-shared-b32-b6d1d3b"></a> **`ld.shared.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L52)

<a id="form-ld-shared-b64-233b598"></a> **`ld.shared.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L65)

<a id="form-ld-shared-f32-1e050af"></a> **`ld.shared.f32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L127)

<a id="form-ld-shared-u16-8110ac7"></a> **`ld.shared.u16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L494)

<a id="form-ld-shared-u32-58e78a6"></a> **`ld.shared.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L503)

<a id="form-ld-shared-v2-b32-125c58f"></a> **`ld.shared.v2.b32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm75.h#L260)

<a id="form-ld-shared-v2-f32-60eb6e8"></a> **`ld.shared.v2.f32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L109)

<a id="form-ld-shared-v2-u32-dbe8455"></a> **`ld.shared.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L513)

<a id="form-ld-shared-v4-b32-b4c57dc"></a> **`ld.shared.v4.b32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm75.h#L244)

<a id="form-ld-shared-v4-f32-ba5af43"></a> **`ld.shared.v4.f32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L115)

<a id="form-ld-shared-v4-s32-4c0e967"></a> **`ld.shared.v4.s32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/mma_utils.cuh#L838)

<a id="form-ld-shared-v4-u32-d522c1d"></a> **`ld.shared.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L525)

<a id="form-ld-shared-cta-b64-3632161"></a> **`ld.shared::cta.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L384)

<a id="form-ld-v2-u64-f9e8c45"></a> **`ld.v2.u64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common.h#L128)

<a id="form-ld-volatile-afe72f0"></a> **`ld.volatile.`**。从指定地址空间读到寄存器。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L221)

<a id="form-ld-volatile-global-901bf90"></a> **`ld.volatile.global`**。从指定地址空间读到寄存器。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L182)

<a id="form-ld-volatile-global-b16-26339b1"></a> **`ld.volatile.global.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L149)

<a id="form-ld-volatile-global-b32-7947539"></a> **`ld.volatile.global.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L151)

<a id="form-ld-volatile-global-b64-366f4f5"></a> **`ld.volatile.global.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L165)

<a id="form-ld-volatile-global-b8-2fa6937"></a> **`ld.volatile.global.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L147)

<a id="form-ld-volatile-global-f32-167451a"></a> **`ld.volatile.global.f32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L163)

<a id="form-ld-volatile-global-s32-0ee6c23"></a> **`ld.volatile.global.s32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L597)

<a id="form-ld-volatile-global-s64-4ac2f6d"></a> **`ld.volatile.global.s64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L169)

<a id="form-ld-volatile-global-u32-66b87ce"></a> **`ld.volatile.global.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L171)

<a id="form-ld-volatile-global-u64-8b36f8a"></a> **`ld.volatile.global.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L307)

<a id="form-ld-volatile-global-v2-f32-ed7d34f"></a> **`ld.volatile.global.v2.f32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L357)

<a id="form-ld-volatile-global-v2-u32-8e2b055"></a> **`ld.volatile.global.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L427)

[返回ld 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
