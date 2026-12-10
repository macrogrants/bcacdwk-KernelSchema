# multimem · 精确指令变体（5）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-multimem-red-release-cta-global-xor-b32-486fedc"></a> **`multimem.red.release.cta.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1047)

<a id="form-multimem-red-release-cta-global-xor-b64-30f4a75"></a> **`multimem.red.release.cta.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1329)

<a id="form-multimem-red-release-gpu-global-add-s32-9dc751b"></a> **`multimem.red.release.gpu.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L719)

<a id="form-multimem-red-release-gpu-global-add-u32-57b1118"></a> **`multimem.red.release.gpu.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L587)

<a id="form-multimem-red-release-gpu-global-add-u64-81aa9bb"></a> **`multimem.red.release.gpu.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L653)

<a id="form-multimem-red-release-gpu-global-and-b32-62423ee"></a> **`multimem.red.release.gpu.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L873)

<a id="form-multimem-red-release-gpu-global-and-b64-930f863"></a> **`multimem.red.release.gpu.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1155)

<a id="form-multimem-red-release-gpu-global-max-s32-7f9c76f"></a> **`multimem.red.release.gpu.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L455)

<a id="form-multimem-red-release-gpu-global-max-s64-9253a1c"></a> **`multimem.red.release.gpu.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L521)

<a id="form-multimem-red-release-gpu-global-max-u32-68d0635"></a> **`multimem.red.release.gpu.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L323)

<a id="form-multimem-red-release-gpu-global-max-u64-d385438"></a> **`multimem.red.release.gpu.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L389)

<a id="form-multimem-red-release-gpu-global-min-s32-52d070a"></a> **`multimem.red.release.gpu.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L191)

<a id="form-multimem-red-release-gpu-global-min-s64-7245043"></a> **`multimem.red.release.gpu.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L257)

<a id="form-multimem-red-release-gpu-global-min-u32-52818b3"></a> **`multimem.red.release.gpu.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L59)

<a id="form-multimem-red-release-gpu-global-min-u64-c2568fb"></a> **`multimem.red.release.gpu.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L125)

<a id="form-multimem-red-release-gpu-global-or-b32-5f51037"></a> **`multimem.red.release.gpu.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L967)

<a id="form-multimem-red-release-gpu-global-or-b64-ce5bd1c"></a> **`multimem.red.release.gpu.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1249)

<a id="form-multimem-red-release-gpu-global-xor-b32-b3bd314"></a> **`multimem.red.release.gpu.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1061)

<a id="form-multimem-red-release-gpu-global-xor-b64-d27e6d7"></a> **`multimem.red.release.gpu.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1343)

<a id="form-multimem-red-release-sys-add-u32-f62d899"></a> **`multimem.red.release.sys.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/lsa_barrier__funcs.h#L70)

<a id="form-multimem-red-release-sys-global-add-s32-cd6b685"></a> **`multimem.red.release.sys.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L723)

<a id="form-multimem-red-release-sys-global-add-u32-e31db0b"></a> **`multimem.red.release.sys.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L40)

<a id="form-multimem-red-release-sys-global-add-u64-78fc809"></a> **`multimem.red.release.sys.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L657)

<a id="form-multimem-red-release-sys-global-and-b32-72a2f9c"></a> **`multimem.red.release.sys.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L880)

<a id="form-multimem-red-release-sys-global-and-b64-e3250b1"></a> **`multimem.red.release.sys.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1162)

<a id="form-multimem-red-release-sys-global-max-s32-dd8afb2"></a> **`multimem.red.release.sys.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L459)

<a id="form-multimem-red-release-sys-global-max-s64-c3dbc31"></a> **`multimem.red.release.sys.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L525)

<a id="form-multimem-red-release-sys-global-max-u32-17fe59e"></a> **`multimem.red.release.sys.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L327)

<a id="form-multimem-red-release-sys-global-max-u64-946521a"></a> **`multimem.red.release.sys.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L393)

<a id="form-multimem-red-release-sys-global-min-s32-b6764bf"></a> **`multimem.red.release.sys.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L195)

<a id="form-multimem-red-release-sys-global-min-s64-81b2861"></a> **`multimem.red.release.sys.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L261)

<a id="form-multimem-red-release-sys-global-min-u32-680800b"></a> **`multimem.red.release.sys.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L63)

<a id="form-multimem-red-release-sys-global-min-u64-8521ec2"></a> **`multimem.red.release.sys.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L129)

<a id="form-multimem-red-release-sys-global-or-b32-a3a080b"></a> **`multimem.red.release.sys.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L974)

<a id="form-multimem-red-release-sys-global-or-b64-ccebda8"></a> **`multimem.red.release.sys.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1256)

<a id="form-multimem-red-release-sys-global-xor-b32-1de61c5"></a> **`multimem.red.release.sys.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1068)

<a id="form-multimem-red-release-sys-global-xor-b64-1eab37c"></a> **`multimem.red.release.sys.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1350)

<a id="form-multimem-st-global-b32-21273af"></a> **`multimem.st.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L392)

<a id="form-multimem-st-global-b64-2c14ee8"></a> **`multimem.st.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L396)

<a id="form-multimem-st-global-v4-bf16x2-760c6f7"></a> **`multimem.st.global.v4.bf16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L103)

<a id="form-multimem-st-global-v4-f16x2-dec50ea"></a> **`multimem.st.global.v4.f16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L62)

<a id="form-multimem-st-global-v4-f32-e9c036d"></a> **`multimem.st.global.v4.f32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L400)

<a id="form-multimem-st-relaxed-cluster-global-b32-84809df"></a> **`multimem.st.relaxed.cluster.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L67)

<a id="form-multimem-st-relaxed-cluster-global-b64-52a4feb"></a> **`multimem.st.relaxed.cluster.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L182)

<a id="form-multimem-st-relaxed-cta-global-b32-a4241ac"></a> **`multimem.st.relaxed.cta.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L60)

<a id="form-multimem-st-relaxed-cta-global-b64-e88d8f4"></a> **`multimem.st.relaxed.cta.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L175)

<a id="form-multimem-st-relaxed-gpu-global-b32-ae4733b"></a> **`multimem.st.relaxed.gpu.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L74)

<a id="form-multimem-st-relaxed-gpu-global-b64-e3e02aa"></a> **`multimem.st.relaxed.gpu.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L189)

<a id="form-multimem-st-relaxed-sys-global-b32-eadadff"></a> **`multimem.st.relaxed.sys.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L81)

<a id="form-multimem-st-relaxed-sys-global-b64-f451503"></a> **`multimem.st.relaxed.sys.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L196)

<a id="form-multimem-st-relaxed-sys-global-v2-f32-de2c471"></a> **`multimem.st.relaxed.sys.global.v2.f32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L271)

<a id="form-multimem-st-relaxed-sys-global-v4-f32-669dc59"></a> **`multimem.st.relaxed.sys.global.v4.f32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L277)

<a id="form-multimem-st-release-cluster-global-b32-83b7fae"></a> **`multimem.st.release.cluster.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L95)

<a id="form-multimem-st-release-cluster-global-b64-b03e1a9"></a> **`multimem.st.release.cluster.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L210)

<a id="form-multimem-st-release-cta-global-b32-fc06aa7"></a> **`multimem.st.release.cta.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L88)

<a id="form-multimem-st-release-cta-global-b64-86f43b7"></a> **`multimem.st.release.cta.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L203)

<a id="form-multimem-st-release-gpu-global-b32-29cbf77"></a> **`multimem.st.release.gpu.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L102)

<a id="form-multimem-st-release-gpu-global-b64-3818793"></a> **`multimem.st.release.gpu.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L217)

<a id="form-multimem-st-release-sys-global-b32-19dd02a"></a> **`multimem.st.release.sys.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L109)

<a id="form-multimem-st-release-sys-global-b64-83ea62e"></a> **`multimem.st.release.sys.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L224)

<a id="form-multimem-st-weak-global-b32-c1c42e4"></a> **`multimem.st.weak.global.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L23)

<a id="form-multimem-st-weak-global-b64-a9387a8"></a> **`multimem.st.weak.global.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L138)

[返回multimem 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
