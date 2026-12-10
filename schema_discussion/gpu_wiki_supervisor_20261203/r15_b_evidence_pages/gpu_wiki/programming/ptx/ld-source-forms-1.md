# ld · 精确指令变体（1）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-ld-acquire-cta-b32-8d3be27"></a> **`ld.acquire.cta.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L155)

<a id="form-ld-acquire-cta-s32-47851b7"></a> **`ld.acquire.cta.s32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L145)

<a id="form-ld-acquire-global-sys-v4-b32-8327e9a"></a> **`ld.acquire.global.sys.v4.b32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L45)

<a id="form-ld-acquire-gpu-b32-e65208c"></a> **`ld.acquire.gpu.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L157)

<a id="form-ld-acquire-gpu-global-b32-323ab89"></a> **`ld.acquire.gpu.global.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L171)

<a id="form-ld-acquire-gpu-global-s32-a7ac0cd"></a> **`ld.acquire.gpu.global.s32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L122)

<a id="form-ld-acquire-gpu-global-u64-34318f0"></a> **`ld.acquire.gpu.global.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L242)

<a id="form-ld-acquire-gpu-u32-01d3815"></a> **`ld.acquire.gpu.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L154)

<a id="form-ld-acquire-gpu-v2-u32-f439cf2"></a> **`ld.acquire.gpu.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L144)

<a id="form-ld-acquire-gpu-v2-u64-2c87d52"></a> **`ld.acquire.gpu.v2.u64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L133)

<a id="form-ld-acquire-sys-b32-145d62d"></a> **`ld.acquire.sys.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L159)

<a id="form-ld-acquire-sys-global-b64-a74f712"></a> **`ld.acquire.sys.global.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L177)

<a id="form-ld-acquire-sys-global-s32-1f841f6"></a> **`ld.acquire.sys.global.s32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L230)

<a id="form-ld-acquire-sys-global-u32-ed91677"></a> **`ld.acquire.sys.global.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L236)

<a id="form-ld-acquire-sys-global-u64-b02e54d"></a> **`ld.acquire.sys.global.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L49)

<a id="form-ld-acquire-sys-global-u8-d8ccdf9"></a> **`ld.acquire.sys.global.u8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cooperative_group_system.cuh#L107)

<a id="form-ld-acquire-sys-u32-a1cbec3"></a> **`ld.acquire.sys.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/system_barrier.h#L92)

<a id="form-ld-acquire-sys-v4-u32-1356cfb"></a> **`ld.acquire.sys.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L184)

<a id="form-ld-cg-global-b32-f9eed16"></a> **`ld.cg.global.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L107)

<a id="form-ld-cg-u16-50a6807"></a> **`ld.cg.u16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L106)

<a id="form-ld-cg-u32-3936269"></a> **`ld.cg.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L96)

<a id="form-ld-cg-u64-9ecb7d5"></a> **`ld.cg.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L87)

<a id="form-ld-cg-u8-4b539b4"></a> **`ld.cg.u8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L122)

<a id="form-ld-cg-v2-u32-d59e269"></a> **`ld.cg.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L78)

<a id="form-ld-cg-v2-u64-2171bc8"></a> **`ld.cg.v2.u64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L52)

<a id="form-ld-cg-v4-u16-53a9480"></a> **`ld.cg.v4.u16`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L65)

<a id="form-ld-cg-v4-u32-7af819f"></a> **`ld.cg.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L39)

<a id="form-ld-global-813ac52"></a> **`ld.global`**。从指定地址空间读到寄存器。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L140)

<a id="form-ld-global-l1-evict-first-l2-256b-b128-b8c9f02"></a> **`ld.global.L1::evict_first.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L974)

<a id="form-ld-global-l1-evict-first-l2-256b-b16-013dca7"></a> **`ld.global.L1::evict_first.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L799)

<a id="form-ld-global-l1-evict-first-l2-256b-b32-22e2c06"></a> **`ld.global.L1::evict_first.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L855)

<a id="form-ld-global-l1-evict-first-l2-256b-b64-325dda5"></a> **`ld.global.L1::evict_first.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L911)

<a id="form-ld-global-l1-evict-first-l2-256b-b8-4fa60e6"></a> **`ld.global.L1::evict_first.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L743)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-l2-256b-b128-96849d2"></a> **`ld.global.L1::evict_first.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1341)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-l2-256b-b16-bd826ed"></a> **`ld.global.L1::evict_first.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1139)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-l2-256b-b32-ec11434"></a> **`ld.global.L1::evict_first.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1205)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-l2-256b-b64-590469c"></a> **`ld.global.L1::evict_first.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1271)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-l2-256b-b8-9cfd876"></a> **`ld.global.L1::evict_first.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1073)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-b128-f7fe1b3"></a> **`ld.global.L1::evict_first.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1305)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-b16-a48ea73"></a> **`ld.global.L1::evict_first.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1106)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-b32-4a70eb2"></a> **`ld.global.L1::evict_first.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1172)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-b64-714c930"></a> **`ld.global.L1::evict_first.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1238)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-b8-b9676b1"></a> **`ld.global.L1::evict_first.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1040)

<a id="form-ld-global-l1-evict-first-l2-cache-hint-v4-b64-7ad7f4b"></a> **`ld.global.L1::evict_first.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1376)

<a id="form-ld-global-l1-evict-first-b128-858d60f"></a> **`ld.global.L1::evict_first.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L940)

<a id="form-ld-global-l1-evict-first-b16-4c52222"></a> **`ld.global.L1::evict_first.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L771)

<a id="form-ld-global-l1-evict-first-b32-5a82076"></a> **`ld.global.L1::evict_first.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L827)

<a id="form-ld-global-l1-evict-first-b64-8e250b6"></a> **`ld.global.L1::evict_first.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L883)

<a id="form-ld-global-l1-evict-first-b8-79338a2"></a> **`ld.global.L1::evict_first.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L715)

<a id="form-ld-global-l1-evict-first-v4-b64-0e488c1"></a> **`ld.global.L1::evict_first.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1007)

<a id="form-ld-global-l1-evict-last-l2-256b-b128-f293953"></a> **`ld.global.L1::evict_last.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1666)

<a id="form-ld-global-l1-evict-last-l2-256b-b16-9f937ba"></a> **`ld.global.L1::evict_last.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1491)

<a id="form-ld-global-l1-evict-last-l2-256b-b32-da844e2"></a> **`ld.global.L1::evict_last.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1547)

<a id="form-ld-global-l1-evict-last-l2-256b-b64-4ea8ef4"></a> **`ld.global.L1::evict_last.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1603)

<a id="form-ld-global-l1-evict-last-l2-256b-b8-d41d391"></a> **`ld.global.L1::evict_last.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1435)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-l2-256b-b128-87625b0"></a> **`ld.global.L1::evict_last.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2033)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-l2-256b-b16-c386cb5"></a> **`ld.global.L1::evict_last.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1831)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-l2-256b-b32-43f7ed8"></a> **`ld.global.L1::evict_last.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1897)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-l2-256b-b64-b6c7eee"></a> **`ld.global.L1::evict_last.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1963)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-l2-256b-b8-1a0c9ba"></a> **`ld.global.L1::evict_last.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1765)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-b128-5e59aab"></a> **`ld.global.L1::evict_last.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1997)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-b16-573b38a"></a> **`ld.global.L1::evict_last.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1798)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-b32-17662a4"></a> **`ld.global.L1::evict_last.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1864)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-b64-776a509"></a> **`ld.global.L1::evict_last.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1930)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-b8-e97fff4"></a> **`ld.global.L1::evict_last.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1732)

<a id="form-ld-global-l1-evict-last-l2-cache-hint-v4-b64-0235ed8"></a> **`ld.global.L1::evict_last.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2068)

<a id="form-ld-global-l1-evict-last-b128-920c6f7"></a> **`ld.global.L1::evict_last.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1632)

<a id="form-ld-global-l1-evict-last-b16-818b3b9"></a> **`ld.global.L1::evict_last.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1463)

<a id="form-ld-global-l1-evict-last-b32-7b29e88"></a> **`ld.global.L1::evict_last.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1519)

<a id="form-ld-global-l1-evict-last-b64-7b52017"></a> **`ld.global.L1::evict_last.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1575)

[返回ld 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
