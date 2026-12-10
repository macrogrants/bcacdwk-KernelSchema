# st · 精确指令变体（3）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-st-volatile-global-u64-16fae5d"></a> **`st.volatile.global.u64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L339)

<a id="form-st-volatile-global-v2-u64-65d8a8a"></a> **`st.volatile.global.v2.u64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L259)

<a id="form-st-volatile-global-v4-b32-e373794"></a> **`st.volatile.global.v4.b32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L52)

<a id="form-st-volatile-global-v4-u32-f455ec1"></a> **`st.volatile.global.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L133)

<a id="form-st-volatile-shared-v2-u64-b08be4c"></a> **`st.volatile.shared.v2.u64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L35)

<a id="form-st-volatile-shared-v4-f32-d231509"></a> **`st.volatile.shared.v4.f32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L268)

<a id="form-st-volatile-v4-u32-ef1c294"></a> **`st.volatile.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L60)

<a id="form-st-weak-cs-v2-b64-b93390b"></a> **`st.weak.cs.v2.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_qp.cuh#L46)

<a id="form-st-weak-global-cs-v4-f32-c24c936"></a> **`st.weak.global.cs.v4.f32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L13)

<a id="form-st-weak-shared-cta-b128-40831d1"></a> **`st.weak.shared::cta.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L772)

[返回st 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
