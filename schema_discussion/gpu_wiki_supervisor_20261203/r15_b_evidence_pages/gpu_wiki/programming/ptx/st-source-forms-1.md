# st · 精确指令变体（1）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-st-l1-no-allocate-relaxed-sys-global-u64-7ef120a"></a> **`st.L1::no_allocate.relaxed.sys.global.u64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L182)

<a id="form-st-async-mmio-release-sys-global-b64-ee7e55c"></a> **`st.async.mmio.release.sys.global.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L199)

<a id="form-st-async-release-sys-global-b32-9dcc2fb"></a> **`st.async.release.sys.global.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L194)

<a id="form-st-async-shared-cluster-mbarrier-complete-tx-bytes-f32-feeac8e"></a> **`st.async.shared::cluster.mbarrier::complete_tx::bytes.f32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/common.cuh#L61)

<a id="form-st-async-shared-cluster-mbarrier-complete-tx-bytes-u32-784c3f7"></a> **`st.async.shared::cluster.mbarrier::complete_tx::bytes.u32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/cluster_sm90.hpp#L241)

<a id="form-st-async-shared-cluster-mbarrier-complete-tx-bytes-v4-b32-1d9112d"></a> **`st.async.shared::cluster.mbarrier::complete_tx::bytes.v4.b32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L762)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-b32-322ad84"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.b32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L733)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-b64-d8e533e"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.b64`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L742)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-u32-9e865ab"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.u32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L284)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-v2-b32-062b2a1"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v2.b32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L752)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-v2-b64-e524798"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v2.b64`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st_async.h#L77)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-v2-s64-1b263d7"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v2.s64`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；该形式的向量宽或重复数为 2；格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/helpers.h#L84)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-v2-u32-20cf795"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v2.u32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L290)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-v4-b32-5ef7c9b"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v4.b32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st_async.h#L107)

<a id="form-st-async-weak-shared-cluster-mbarrier-complete-tx-bytes-v4-u32-0fda78d"></a> **`st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v4.u32`**。从源寄存器写入指定地址空间。按完成字节数记入 mbarrier；该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L296)

<a id="form-st-bulk-weak-7c4bea2"></a> **`st.bulk.weak`**。从源寄存器写入指定地址空间。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L459)

<a id="form-st-bulk-weak-shared-cta-9ff8e42"></a> **`st.bulk.weak.shared::cta`**。从源寄存器写入指定地址空间。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L158)

<a id="form-st-cg-u16-c471fbd"></a> **`st.cg.u16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L88)

<a id="form-st-cg-u32-0c3334b"></a> **`st.cg.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L81)

<a id="form-st-cg-u64-1acbae9"></a> **`st.cg.u64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L74)

<a id="form-st-cg-u8-c804bb0"></a> **`st.cg.u8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L104)

<a id="form-st-cg-v2-u32-4db10d3"></a> **`st.cg.v2.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L67)

<a id="form-st-cg-v2-u64-ac0a9b0"></a> **`st.cg.v2.u64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L47)

<a id="form-st-cg-v4-u16-f1adc0e"></a> **`st.cg.v4.u16`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L60)

<a id="form-st-cg-v4-u32-f48c9d5"></a> **`st.cg.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L40)

<a id="form-st-global-680cd9b"></a> **`st.global`**。从源寄存器写入指定地址空间。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L240)

<a id="form-st-global-l1-ac41a9c"></a> **`st.global.L1::`**。从源寄存器写入指定地址空间。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L205)

<a id="form-st-global-l1-evict-first-l2-cache-hint-b128-cf109bc"></a> **`st.global.L1::evict_first.L2::cache_hint.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L698)

<a id="form-st-global-l1-evict-first-l2-cache-hint-b16-2ba0c9a"></a> **`st.global.L1::evict_first.L2::cache_hint.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L600)

<a id="form-st-global-l1-evict-first-l2-cache-hint-b32-b8ff826"></a> **`st.global.L1::evict_first.L2::cache_hint.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L632)

<a id="form-st-global-l1-evict-first-l2-cache-hint-b64-2216189"></a> **`st.global.L1::evict_first.L2::cache_hint.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L664)

<a id="form-st-global-l1-evict-first-l2-cache-hint-b8-d594135"></a> **`st.global.L1::evict_first.L2::cache_hint.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L570)

<a id="form-st-global-l1-evict-first-l2-cache-hint-v4-b64-ae91ca7"></a> **`st.global.L1::evict_first.L2::cache_hint.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L732)

<a id="form-st-global-l1-evict-first-b128-8881312"></a> **`st.global.L1::evict_first.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L505)

<a id="form-st-global-l1-evict-first-b16-4e749b4"></a> **`st.global.L1::evict_first.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L419)

<a id="form-st-global-l1-evict-first-b32-5655699"></a> **`st.global.L1::evict_first.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L447)

<a id="form-st-global-l1-evict-first-b64-d89a592"></a> **`st.global.L1::evict_first.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L475)

<a id="form-st-global-l1-evict-first-b8-109fb0b"></a> **`st.global.L1::evict_first.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L394)

<a id="form-st-global-l1-evict-first-v4-b64-37ccce2"></a> **`st.global.L1::evict_first.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L536)

<a id="form-st-global-l1-evict-last-l2-cache-hint-b128-8b3a3d2"></a> **`st.global.L1::evict_last.L2::cache_hint.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1069)

<a id="form-st-global-l1-evict-last-l2-cache-hint-b16-3eaa04c"></a> **`st.global.L1::evict_last.L2::cache_hint.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L971)

<a id="form-st-global-l1-evict-last-l2-cache-hint-b32-20c4648"></a> **`st.global.L1::evict_last.L2::cache_hint.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1003)

<a id="form-st-global-l1-evict-last-l2-cache-hint-b64-ea87b9b"></a> **`st.global.L1::evict_last.L2::cache_hint.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1035)

<a id="form-st-global-l1-evict-last-l2-cache-hint-b8-d3c5e74"></a> **`st.global.L1::evict_last.L2::cache_hint.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L941)

<a id="form-st-global-l1-evict-last-l2-cache-hint-v4-b64-b3fd04e"></a> **`st.global.L1::evict_last.L2::cache_hint.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1103)

<a id="form-st-global-l1-evict-last-b128-10dac12"></a> **`st.global.L1::evict_last.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L876)

<a id="form-st-global-l1-evict-last-b16-6834a98"></a> **`st.global.L1::evict_last.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L790)

<a id="form-st-global-l1-evict-last-b32-84fb5c0"></a> **`st.global.L1::evict_last.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L818)

<a id="form-st-global-l1-evict-last-b64-ef6613f"></a> **`st.global.L1::evict_last.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L846)

<a id="form-st-global-l1-evict-last-b8-baa4811"></a> **`st.global.L1::evict_last.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L765)

<a id="form-st-global-l1-evict-last-v4-b64-f9abfc1"></a> **`st.global.L1::evict_last.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L907)

<a id="form-st-global-l1-no-allocate-83188b3"></a> **`st.global.L1::no_allocate`**。从源寄存器写入指定地址空间。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L238)

<a id="form-st-global-l1-no-allocate-l2-cache-hint-b128-5725807"></a> **`st.global.L1::no_allocate.L2::cache_hint.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1440)

<a id="form-st-global-l1-no-allocate-l2-cache-hint-b16-8a0e0fc"></a> **`st.global.L1::no_allocate.L2::cache_hint.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1342)

<a id="form-st-global-l1-no-allocate-l2-cache-hint-b32-4e868b9"></a> **`st.global.L1::no_allocate.L2::cache_hint.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1374)

<a id="form-st-global-l1-no-allocate-l2-cache-hint-b64-b5537e4"></a> **`st.global.L1::no_allocate.L2::cache_hint.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1406)

<a id="form-st-global-l1-no-allocate-l2-cache-hint-b8-5544576"></a> **`st.global.L1::no_allocate.L2::cache_hint.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1312)

<a id="form-st-global-l1-no-allocate-l2-cache-hint-v4-b64-5a16ff1"></a> **`st.global.L1::no_allocate.L2::cache_hint.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1474)

<a id="form-st-global-l1-no-allocate-b128-9a549e6"></a> **`st.global.L1::no_allocate.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1247)

<a id="form-st-global-l1-no-allocate-b16-7713487"></a> **`st.global.L1::no_allocate.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1161)

<a id="form-st-global-l1-no-allocate-b32-23d10ad"></a> **`st.global.L1::no_allocate.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1189)

<a id="form-st-global-l1-no-allocate-b64-4d35d8f"></a> **`st.global.L1::no_allocate.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1217)

<a id="form-st-global-l1-no-allocate-b8-3e68fdb"></a> **`st.global.L1::no_allocate.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1136)

<a id="form-st-global-l1-no-allocate-v4-b64-6b2e8ad"></a> **`st.global.L1::no_allocate.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1278)

<a id="form-st-global-l1-no-allocate-v8-f32-f16224b"></a> **`st.global.L1::no_allocate.v8.f32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L81)

<a id="form-st-global-l2-cache-hint-b128-2f63089"></a> **`st.global.L2::cache_hint.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L327)

<a id="form-st-global-l2-cache-hint-b16-9150d85"></a> **`st.global.L2::cache_hint.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L229)

<a id="form-st-global-l2-cache-hint-b32-3245495"></a> **`st.global.L2::cache_hint.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L261)

<a id="form-st-global-l2-cache-hint-b64-4d5db67"></a> **`st.global.L2::cache_hint.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L293)

<a id="form-st-global-l2-cache-hint-b8-7ec7fb6"></a> **`st.global.L2::cache_hint.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L199)

[返回st 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
