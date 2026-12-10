# multimem · 精确指令变体（3）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-multimem-ld-reduce-relaxed-sys-global-add-s32-f00a8b0"></a> **`multimem.ld_reduce.relaxed.sys.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1295)

<a id="form-multimem-ld-reduce-relaxed-sys-global-add-u32-20b3c23"></a> **`multimem.ld_reduce.relaxed.sys.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1053)

<a id="form-multimem-ld-reduce-relaxed-sys-global-add-u64-841f540"></a> **`multimem.ld_reduce.relaxed.sys.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1174)

<a id="form-multimem-ld-reduce-relaxed-sys-global-and-b32-58fd5fc"></a> **`multimem.ld_reduce.relaxed.sys.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1539)

<a id="form-multimem-ld-reduce-relaxed-sys-global-and-b64-bd4957e"></a> **`multimem.ld_reduce.relaxed.sys.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1911)

<a id="form-multimem-ld-reduce-relaxed-sys-global-max-38fcb16"></a> **`multimem.ld_reduce.relaxed.sys.global.max.`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L1076)

<a id="form-multimem-ld-reduce-relaxed-sys-global-max-s32-ffde22d"></a> **`multimem.ld_reduce.relaxed.sys.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L811)

<a id="form-multimem-ld-reduce-relaxed-sys-global-max-s64-1ec4647"></a> **`multimem.ld_reduce.relaxed.sys.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L932)

<a id="form-multimem-ld-reduce-relaxed-sys-global-max-u32-bf8bd68"></a> **`multimem.ld_reduce.relaxed.sys.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L569)

<a id="form-multimem-ld-reduce-relaxed-sys-global-max-u64-3049375"></a> **`multimem.ld_reduce.relaxed.sys.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L690)

<a id="form-multimem-ld-reduce-relaxed-sys-global-max-v4-db87608"></a> **`multimem.ld_reduce.relaxed.sys.global.max.v4.`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L1115)

<a id="form-multimem-ld-reduce-relaxed-sys-global-min-6f4ed08"></a> **`multimem.ld_reduce.relaxed.sys.global.min.`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L1072)

<a id="form-multimem-ld-reduce-relaxed-sys-global-min-s32-3b6a1c7"></a> **`multimem.ld_reduce.relaxed.sys.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L327)

<a id="form-multimem-ld-reduce-relaxed-sys-global-min-s64-acf56bf"></a> **`multimem.ld_reduce.relaxed.sys.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L448)

<a id="form-multimem-ld-reduce-relaxed-sys-global-min-u32-22b9cbb"></a> **`multimem.ld_reduce.relaxed.sys.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L85)

<a id="form-multimem-ld-reduce-relaxed-sys-global-min-u64-6bcdf2b"></a> **`multimem.ld_reduce.relaxed.sys.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L206)

<a id="form-multimem-ld-reduce-relaxed-sys-global-min-v4-197187a"></a> **`multimem.ld_reduce.relaxed.sys.global.min.v4.`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。该形式的向量宽或重复数为 4。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L1108)

<a id="form-multimem-ld-reduce-relaxed-sys-global-or-b32-4659959"></a> **`multimem.ld_reduce.relaxed.sys.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1663)

<a id="form-multimem-ld-reduce-relaxed-sys-global-or-b64-9075dad"></a> **`multimem.ld_reduce.relaxed.sys.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2035)

<a id="form-multimem-ld-reduce-relaxed-sys-global-xor-b32-14ff690"></a> **`multimem.ld_reduce.relaxed.sys.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1787)

<a id="form-multimem-ld-reduce-relaxed-sys-global-xor-b64-df481a4"></a> **`multimem.ld_reduce.relaxed.sys.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2159)

<a id="form-multimem-ld-reduce-weak-global-add-s32-1f7534a"></a> **`multimem.ld_reduce.weak.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1236)

<a id="form-multimem-ld-reduce-weak-global-add-u32-85844bd"></a> **`multimem.ld_reduce.weak.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L994)

<a id="form-multimem-ld-reduce-weak-global-add-u64-c36dd80"></a> **`multimem.ld_reduce.weak.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1115)

<a id="form-multimem-ld-reduce-weak-global-and-b32-27769fb"></a> **`multimem.ld_reduce.weak.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1478)

<a id="form-multimem-ld-reduce-weak-global-and-b64-61a92c8"></a> **`multimem.ld_reduce.weak.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1850)

<a id="form-multimem-ld-reduce-weak-global-max-s32-e788f5e"></a> **`multimem.ld_reduce.weak.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L752)

<a id="form-multimem-ld-reduce-weak-global-max-s64-d81d176"></a> **`multimem.ld_reduce.weak.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L873)

<a id="form-multimem-ld-reduce-weak-global-max-u32-3d89129"></a> **`multimem.ld_reduce.weak.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L510)

<a id="form-multimem-ld-reduce-weak-global-max-u64-40185fa"></a> **`multimem.ld_reduce.weak.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L631)

<a id="form-multimem-ld-reduce-weak-global-min-s32-ea35b24"></a> **`multimem.ld_reduce.weak.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L268)

<a id="form-multimem-ld-reduce-weak-global-min-s64-d0d1b0b"></a> **`multimem.ld_reduce.weak.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L389)

<a id="form-multimem-ld-reduce-weak-global-min-u32-31eba6f"></a> **`multimem.ld_reduce.weak.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L26)

<a id="form-multimem-ld-reduce-weak-global-min-u64-27e17dc"></a> **`multimem.ld_reduce.weak.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L147)

<a id="form-multimem-ld-reduce-weak-global-or-b32-9deb65e"></a> **`multimem.ld_reduce.weak.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1602)

<a id="form-multimem-ld-reduce-weak-global-or-b64-fcf349b"></a> **`multimem.ld_reduce.weak.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1974)

<a id="form-multimem-ld-reduce-weak-global-xor-b32-a6361d7"></a> **`multimem.ld_reduce.weak.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1726)

<a id="form-multimem-ld-reduce-weak-global-xor-b64-ba083db"></a> **`multimem.ld_reduce.weak.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2098)

<a id="form-multimem-red-87b2bb4"></a> **`multimem.red`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/system_barrier.h#L75)

<a id="form-multimem-red-relaxed-cluster-global-add-s32-e26fe59"></a> **`multimem.red.relaxed.cluster.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L699)

<a id="form-multimem-red-relaxed-cluster-global-add-u32-bef0518"></a> **`multimem.red.relaxed.cluster.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L567)

<a id="form-multimem-red-relaxed-cluster-global-add-u64-46d1700"></a> **`multimem.red.relaxed.cluster.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L633)

<a id="form-multimem-red-relaxed-cluster-global-and-b32-1a96d1f"></a> **`multimem.red.relaxed.cluster.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L838)

<a id="form-multimem-red-relaxed-cluster-global-and-b64-ee8e008"></a> **`multimem.red.relaxed.cluster.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1120)

<a id="form-multimem-red-relaxed-cluster-global-max-s32-5884220"></a> **`multimem.red.relaxed.cluster.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L435)

<a id="form-multimem-red-relaxed-cluster-global-max-s64-a21786a"></a> **`multimem.red.relaxed.cluster.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L501)

<a id="form-multimem-red-relaxed-cluster-global-max-u32-2149bc4"></a> **`multimem.red.relaxed.cluster.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L303)

<a id="form-multimem-red-relaxed-cluster-global-max-u64-ab4e361"></a> **`multimem.red.relaxed.cluster.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L369)

<a id="form-multimem-red-relaxed-cluster-global-min-s32-2b8041c"></a> **`multimem.red.relaxed.cluster.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L171)

<a id="form-multimem-red-relaxed-cluster-global-min-s64-0f43cc8"></a> **`multimem.red.relaxed.cluster.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L237)

<a id="form-multimem-red-relaxed-cluster-global-min-u32-83193a9"></a> **`multimem.red.relaxed.cluster.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L39)

<a id="form-multimem-red-relaxed-cluster-global-min-u64-e15ed45"></a> **`multimem.red.relaxed.cluster.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L105)

<a id="form-multimem-red-relaxed-cluster-global-or-b32-8266100"></a> **`multimem.red.relaxed.cluster.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L932)

<a id="form-multimem-red-relaxed-cluster-global-or-b64-bf616dc"></a> **`multimem.red.relaxed.cluster.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1214)

<a id="form-multimem-red-relaxed-cluster-global-xor-b32-3b32b8d"></a> **`multimem.red.relaxed.cluster.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1026)

<a id="form-multimem-red-relaxed-cluster-global-xor-b64-6a4d07d"></a> **`multimem.red.relaxed.cluster.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1308)

<a id="form-multimem-red-relaxed-cta-global-add-s32-b4e6927"></a> **`multimem.red.relaxed.cta.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L695)

<a id="form-multimem-red-relaxed-cta-global-add-u32-20a2fbb"></a> **`multimem.red.relaxed.cta.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L563)

<a id="form-multimem-red-relaxed-cta-global-add-u64-7051499"></a> **`multimem.red.relaxed.cta.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L629)

<a id="form-multimem-red-relaxed-cta-global-and-b32-9c67cf2"></a> **`multimem.red.relaxed.cta.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L831)

<a id="form-multimem-red-relaxed-cta-global-and-b64-ade2154"></a> **`multimem.red.relaxed.cta.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1113)

<a id="form-multimem-red-relaxed-cta-global-max-s32-95ed84c"></a> **`multimem.red.relaxed.cta.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L431)

<a id="form-multimem-red-relaxed-cta-global-max-s64-72efa9e"></a> **`multimem.red.relaxed.cta.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L497)

<a id="form-multimem-red-relaxed-cta-global-max-u32-2d85db6"></a> **`multimem.red.relaxed.cta.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L299)

<a id="form-multimem-red-relaxed-cta-global-max-u64-5b14ca5"></a> **`multimem.red.relaxed.cta.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L365)

<a id="form-multimem-red-relaxed-cta-global-min-s32-3c46cc8"></a> **`multimem.red.relaxed.cta.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L167)

<a id="form-multimem-red-relaxed-cta-global-min-s64-47d26d3"></a> **`multimem.red.relaxed.cta.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L233)

<a id="form-multimem-red-relaxed-cta-global-min-u32-c5eafd9"></a> **`multimem.red.relaxed.cta.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L35)

<a id="form-multimem-red-relaxed-cta-global-min-u64-c3831f6"></a> **`multimem.red.relaxed.cta.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L101)

<a id="form-multimem-red-relaxed-cta-global-or-b32-889088f"></a> **`multimem.red.relaxed.cta.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L925)

[返回multimem 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
