# red · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-add-s32-e21f722"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.add.s32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L275)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-add-u32-6cec94a"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.add.u32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L170)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-add-u64-725ccbb"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.add.u64`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L415)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-and-b32-6c07095"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.and.b32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L308)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-dec-u32-111c4c4"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.dec.u32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L65)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-inc-u32-85c7cd8"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.inc.u32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L30)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-max-s32-949e356"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.max.s32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L240)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-max-u32-be5aee9"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.max.u32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L135)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-min-s32-dd45841"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.min.s32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L205)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-min-u32-a88789e"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.min.u32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L100)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-or-b32-07ead65"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.or.b32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L343)

<a id="form-red-async-relaxed-cluster-shared-cluster-mbarrier-complete-tx-bytes-xor-b32-a8c1245"></a> **`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.xor.b32`**。在目的地址执行归约，此种接口不返回操作前的值。按完成字节数记入 mbarrier；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L378)

<a id="form-red-async-release-global-gpu-add-u32-f363bdd"></a> **`red.async.release.global.gpu.add.u32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L334)

<a id="form-red-global-add-noftz-bf16-c4c873e"></a> **`red.global.add.noftz.bf16`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 bf16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L212)

<a id="form-red-global-add-noftz-bf16x2-b644cf6"></a> **`red.global.add.noftz.bf16x2`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L243)

<a id="form-red-global-add-noftz-f16-1df76d2"></a> **`red.global.add.noftz.f16`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 f16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L87)

<a id="form-red-global-add-noftz-f16x2-2c2182a"></a> **`red.global.add.noftz.f16x2`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L116)

<a id="form-red-global-add-noftz-v2-bf16x2-acac9aa"></a> **`red.global.add.noftz.v2.bf16x2`**。在目的地址执行归约，此种接口不返回操作前的值。该形式的向量宽或重复数为 2；格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L275)

<a id="form-red-global-add-noftz-v2-f16x2-c7e809c"></a> **`red.global.add.noftz.v2.f16x2`**。在目的地址执行归约，此种接口不返回操作前的值。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L146)

<a id="form-red-global-add-noftz-v4-bf16x2-f568941"></a> **`red.global.add.noftz.v4.bf16x2`**。在目的地址执行归约，此种接口不返回操作前的值。该形式的向量宽或重复数为 4；格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L309)

<a id="form-red-global-add-noftz-v4-f16x2-18b6b78"></a> **`red.global.add.noftz.v4.f16x2`**。在目的地址执行归约，此种接口不返回操作前的值。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L178)

<a id="form-red-global-bf16-2501c09"></a> **`red.global.bf16`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 bf16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L215)

<a id="form-red-global-f16-c6ec731"></a> **`red.global.f16`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 f16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L90)

<a id="form-red-global-vx-6a7982d"></a> **`red.global.vX`**。在目的地址执行归约，此种接口不返回操作前的值。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L150)

<a id="form-red-gpu-global-add-noftz-f16x2-48fe8fa"></a> **`red.gpu.global.add.noftz.f16x2`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L984)

<a id="form-red-gpu-global-add-s32-40e96ef"></a> **`red.gpu.global.add.s32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L205)

<a id="form-red-gpu-global-add-u32-3d9a323"></a> **`red.gpu.global.add.u32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L209)

<a id="form-red-relaxed-gpu-global-add-l2-cache-hint-f32-fa7b859"></a> **`red.relaxed.gpu.global.add.L2::cache_hint.f32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L104)

<a id="form-red-relaxed-gpu-global-add-l2-cache-hint-v4-f32-8d9d787"></a> **`red.relaxed.gpu.global.add.L2::cache_hint.v4.f32`**。在目的地址执行归约，此种接口不返回操作前的值。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm90/intrinsics.cuh#L86)

<a id="form-red-relaxed-gpu-global-add-s32-7108baf"></a> **`red.relaxed.gpu.global.add.s32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L124)

<a id="form-red-relaxed-shared-add-s32-0265b49"></a> **`red.relaxed.shared.add.s32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/reduce_scatter_gin.cuh#L142)

<a id="form-red-relaxed-sys-global-add-u32-d539225"></a> **`red.relaxed.sys.global.add.u32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3725)

<a id="form-red-release-global-gpu-add-u32-8aa3f28"></a> **`red.release.global.gpu.add.u32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L260)

<a id="form-red-release-gpu-global-add-s32-a04b387"></a> **`red.release.gpu.global.add.s32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L621)

<a id="form-red-release-gpu-global-add-u32-11df009"></a> **`red.release.gpu.global.add.u32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L221)

<a id="form-red-release-gpu-global-or-b64-eed9249"></a> **`red.release.gpu.global.or.b64`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L217)

<a id="form-red-release-sys-global-add-s32-adaaf6f"></a> **`red.release.sys.global.add.s32`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L225)

<a id="form-red-release-sys-global-or-b64-82369cc"></a> **`red.release.sys.global.or.b64`**。在目的地址执行归约，此种接口不返回操作前的值。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L213)

[返回red 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
