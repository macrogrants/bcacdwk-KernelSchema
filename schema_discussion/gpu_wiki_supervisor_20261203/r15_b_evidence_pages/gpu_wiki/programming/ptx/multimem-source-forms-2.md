# multimem · 精确指令变体（2）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-multimem-ld-reduce-global-add-acc-f16-e5m2x4-288e528"></a> **`multimem.ld_reduce.global.add.acc::f16.e5m2x4`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 e5m2x4。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L409)

<a id="form-multimem-ld-reduce-global-add-acc-f16-v4-e4m3x4-5af0b89"></a> **`multimem.ld_reduce.global.add.acc::f16.v4.e4m3x4`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 e4m3x4。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L376)

<a id="form-multimem-ld-reduce-global-add-acc-f16-v4-e5m2x4-58b85df"></a> **`multimem.ld_reduce.global.add.acc::f16.v4.e5m2x4`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 e5m2x4。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L496)

<a id="form-multimem-ld-reduce-global-add-acc-f32-bf16x2-4e8071a"></a> **`multimem.ld_reduce.global.add.acc::f32.bf16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L207)

<a id="form-multimem-ld-reduce-global-add-acc-f32-f16x2-4b5cb7f"></a> **`multimem.ld_reduce.global.add.acc::f32.f16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L141)

<a id="form-multimem-ld-reduce-global-add-acc-f32-v4-bf16x2-9bb4cbd"></a> **`multimem.ld_reduce.global.add.acc::f32.v4.bf16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L252)

<a id="form-multimem-ld-reduce-global-add-acc-f32-v4-f16x2-f03102e"></a> **`multimem.ld_reduce.global.add.acc::f32.v4.f16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L185)

<a id="form-multimem-ld-reduce-global-add-f32-d06d33d"></a> **`multimem.ld_reduce.global.add.f32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L97)

<a id="form-multimem-ld-reduce-global-add-f64-0aec91f"></a> **`multimem.ld_reduce.global.add.f64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 f64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L65)

<a id="form-multimem-ld-reduce-global-add-s32-631b712"></a> **`multimem.ld_reduce.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L520)

<a id="form-multimem-ld-reduce-global-add-u32-4ed4096"></a> **`multimem.ld_reduce.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L552)

<a id="form-multimem-ld-reduce-global-add-u64-cdaaf59"></a> **`multimem.ld_reduce.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L585)

<a id="form-multimem-ld-reduce-global-add-v2-f32-e5a8a92"></a> **`multimem.ld_reduce.global.add.v2.f32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L110)

<a id="form-multimem-ld-reduce-global-add-v4-bf16x2-6054d40"></a> **`multimem.ld_reduce.global.add.v4.bf16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L83)

<a id="form-multimem-ld-reduce-global-add-v4-f16x2-28748fc"></a> **`multimem.ld_reduce.global.add.v4.f16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L42)

<a id="form-multimem-ld-reduce-global-add-v4-f32-04c9534"></a> **`multimem.ld_reduce.global.add.v4.f32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L124)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-add-s32-c32d315"></a> **`multimem.ld_reduce.relaxed.cluster.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1281)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-add-u32-ab5fb17"></a> **`multimem.ld_reduce.relaxed.cluster.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1039)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-add-u64-1493b9b"></a> **`multimem.ld_reduce.relaxed.cluster.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1160)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-and-b32-e990d34"></a> **`multimem.ld_reduce.relaxed.cluster.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1525)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-and-b64-44f44b5"></a> **`multimem.ld_reduce.relaxed.cluster.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1897)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-max-s32-44245d8"></a> **`multimem.ld_reduce.relaxed.cluster.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L797)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-max-s64-b44962e"></a> **`multimem.ld_reduce.relaxed.cluster.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L918)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-max-u32-8a05bd9"></a> **`multimem.ld_reduce.relaxed.cluster.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L555)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-max-u64-ae1c8db"></a> **`multimem.ld_reduce.relaxed.cluster.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L676)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-min-s32-5cdc878"></a> **`multimem.ld_reduce.relaxed.cluster.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L313)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-min-s64-39631b4"></a> **`multimem.ld_reduce.relaxed.cluster.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L434)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-min-u32-12ea9d0"></a> **`multimem.ld_reduce.relaxed.cluster.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L71)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-min-u64-d54e369"></a> **`multimem.ld_reduce.relaxed.cluster.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L192)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-or-b32-50205b7"></a> **`multimem.ld_reduce.relaxed.cluster.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1649)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-or-b64-f255f43"></a> **`multimem.ld_reduce.relaxed.cluster.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2021)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-xor-b32-9aaa4c8"></a> **`multimem.ld_reduce.relaxed.cluster.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1773)

<a id="form-multimem-ld-reduce-relaxed-cluster-global-xor-b64-7e8090d"></a> **`multimem.ld_reduce.relaxed.cluster.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2145)

<a id="form-multimem-ld-reduce-relaxed-cta-global-add-s32-4451fff"></a> **`multimem.ld_reduce.relaxed.cta.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1274)

<a id="form-multimem-ld-reduce-relaxed-cta-global-add-u32-4644c9d"></a> **`multimem.ld_reduce.relaxed.cta.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1032)

<a id="form-multimem-ld-reduce-relaxed-cta-global-add-u64-2ad7267"></a> **`multimem.ld_reduce.relaxed.cta.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1153)

<a id="form-multimem-ld-reduce-relaxed-cta-global-and-b32-6b81b6a"></a> **`multimem.ld_reduce.relaxed.cta.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1518)

<a id="form-multimem-ld-reduce-relaxed-cta-global-and-b64-b6b184c"></a> **`multimem.ld_reduce.relaxed.cta.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1890)

<a id="form-multimem-ld-reduce-relaxed-cta-global-max-s32-a5693a7"></a> **`multimem.ld_reduce.relaxed.cta.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L790)

<a id="form-multimem-ld-reduce-relaxed-cta-global-max-s64-d8f8d86"></a> **`multimem.ld_reduce.relaxed.cta.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L911)

<a id="form-multimem-ld-reduce-relaxed-cta-global-max-u32-c65e75e"></a> **`multimem.ld_reduce.relaxed.cta.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L548)

<a id="form-multimem-ld-reduce-relaxed-cta-global-max-u64-dded52d"></a> **`multimem.ld_reduce.relaxed.cta.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L669)

<a id="form-multimem-ld-reduce-relaxed-cta-global-min-s32-11cdc57"></a> **`multimem.ld_reduce.relaxed.cta.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L306)

<a id="form-multimem-ld-reduce-relaxed-cta-global-min-s64-beb34e2"></a> **`multimem.ld_reduce.relaxed.cta.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L427)

<a id="form-multimem-ld-reduce-relaxed-cta-global-min-u32-cb14dc2"></a> **`multimem.ld_reduce.relaxed.cta.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L64)

<a id="form-multimem-ld-reduce-relaxed-cta-global-min-u64-414245e"></a> **`multimem.ld_reduce.relaxed.cta.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L185)

<a id="form-multimem-ld-reduce-relaxed-cta-global-or-b32-ee31e84"></a> **`multimem.ld_reduce.relaxed.cta.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1642)

<a id="form-multimem-ld-reduce-relaxed-cta-global-or-b64-2b1238d"></a> **`multimem.ld_reduce.relaxed.cta.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2014)

<a id="form-multimem-ld-reduce-relaxed-cta-global-xor-b32-1cfc2ae"></a> **`multimem.ld_reduce.relaxed.cta.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1766)

<a id="form-multimem-ld-reduce-relaxed-cta-global-xor-b64-87817fd"></a> **`multimem.ld_reduce.relaxed.cta.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2138)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-add-s32-e14b107"></a> **`multimem.ld_reduce.relaxed.gpu.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1288)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-add-u32-5aa3c9c"></a> **`multimem.ld_reduce.relaxed.gpu.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1046)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-add-u64-04e59c9"></a> **`multimem.ld_reduce.relaxed.gpu.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1167)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-and-b32-d4202ca"></a> **`multimem.ld_reduce.relaxed.gpu.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1532)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-and-b64-a6e4e4d"></a> **`multimem.ld_reduce.relaxed.gpu.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1904)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-max-s32-118fdbb"></a> **`multimem.ld_reduce.relaxed.gpu.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L804)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-max-s64-9c2f1b8"></a> **`multimem.ld_reduce.relaxed.gpu.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L925)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-max-u32-8de0017"></a> **`multimem.ld_reduce.relaxed.gpu.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L562)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-max-u64-0da8b14"></a> **`multimem.ld_reduce.relaxed.gpu.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L683)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-min-s32-2aad3ac"></a> **`multimem.ld_reduce.relaxed.gpu.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L320)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-min-s64-8598960"></a> **`multimem.ld_reduce.relaxed.gpu.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L441)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-min-u32-507212e"></a> **`multimem.ld_reduce.relaxed.gpu.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L78)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-min-u64-2a4c3e9"></a> **`multimem.ld_reduce.relaxed.gpu.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L199)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-or-b32-71bb3cc"></a> **`multimem.ld_reduce.relaxed.gpu.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1656)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-or-b64-c8789d1"></a> **`multimem.ld_reduce.relaxed.gpu.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2028)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-xor-b32-b6cffd4"></a> **`multimem.ld_reduce.relaxed.gpu.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1780)

<a id="form-multimem-ld-reduce-relaxed-gpu-global-xor-b64-c78bc1d"></a> **`multimem.ld_reduce.relaxed.gpu.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2152)

<a id="form-multimem-ld-reduce-relaxed-sys-global-add-df99309"></a> **`multimem.ld_reduce.relaxed.sys.global.add`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L1058)

<a id="form-multimem-ld-reduce-relaxed-sys-global-add-acc-f32-v4-bf16x2-2344f86"></a> **`multimem.ld_reduce.relaxed.sys.global.add.acc::f32.v4.bf16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L255)

<a id="form-multimem-ld-reduce-relaxed-sys-global-add-acc-f32-v4-f16x2-c0696d7"></a> **`multimem.ld_reduce.relaxed.sys.global.add.acc::f32.v4.f16x2`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f16x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L57)

[返回multimem 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
