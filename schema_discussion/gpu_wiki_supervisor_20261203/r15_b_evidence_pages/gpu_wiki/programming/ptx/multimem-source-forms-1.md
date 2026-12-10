# multimem · 精确指令变体（1）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-multimem-cp-async-bulk-global-shared-cta-bulk-group-c422865"></a> **`multimem.cp.async.bulk.global.shared::cta.bulk_group`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。发起线程通过 bulk group 提交/等待跟踪完成。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/tma_ptx.cuh#L57)

<a id="form-multimem-ld-reduce-acquire-cluster-global-add-s32-aac290b"></a> **`multimem.ld_reduce.acquire.cluster.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1309)

<a id="form-multimem-ld-reduce-acquire-cluster-global-add-u32-ab7ef2a"></a> **`multimem.ld_reduce.acquire.cluster.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1067)

<a id="form-multimem-ld-reduce-acquire-cluster-global-add-u64-6061ed8"></a> **`multimem.ld_reduce.acquire.cluster.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1188)

<a id="form-multimem-ld-reduce-acquire-cluster-global-and-b32-5a7ac5f"></a> **`multimem.ld_reduce.acquire.cluster.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1553)

<a id="form-multimem-ld-reduce-acquire-cluster-global-and-b64-7d28200"></a> **`multimem.ld_reduce.acquire.cluster.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1925)

<a id="form-multimem-ld-reduce-acquire-cluster-global-max-s32-9d9ffb2"></a> **`multimem.ld_reduce.acquire.cluster.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L825)

<a id="form-multimem-ld-reduce-acquire-cluster-global-max-s64-71f4bc1"></a> **`multimem.ld_reduce.acquire.cluster.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L946)

<a id="form-multimem-ld-reduce-acquire-cluster-global-max-u32-ae3a6c8"></a> **`multimem.ld_reduce.acquire.cluster.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L583)

<a id="form-multimem-ld-reduce-acquire-cluster-global-max-u64-b758c73"></a> **`multimem.ld_reduce.acquire.cluster.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L704)

<a id="form-multimem-ld-reduce-acquire-cluster-global-min-s32-1c1fe2d"></a> **`multimem.ld_reduce.acquire.cluster.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L341)

<a id="form-multimem-ld-reduce-acquire-cluster-global-min-s64-d9f21ec"></a> **`multimem.ld_reduce.acquire.cluster.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L462)

<a id="form-multimem-ld-reduce-acquire-cluster-global-min-u32-90a7856"></a> **`multimem.ld_reduce.acquire.cluster.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L99)

<a id="form-multimem-ld-reduce-acquire-cluster-global-min-u64-1e656b8"></a> **`multimem.ld_reduce.acquire.cluster.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L220)

<a id="form-multimem-ld-reduce-acquire-cluster-global-or-b32-b49ddae"></a> **`multimem.ld_reduce.acquire.cluster.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1677)

<a id="form-multimem-ld-reduce-acquire-cluster-global-or-b64-d30a001"></a> **`multimem.ld_reduce.acquire.cluster.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2049)

<a id="form-multimem-ld-reduce-acquire-cluster-global-xor-b32-c6549fe"></a> **`multimem.ld_reduce.acquire.cluster.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1801)

<a id="form-multimem-ld-reduce-acquire-cluster-global-xor-b64-a271e63"></a> **`multimem.ld_reduce.acquire.cluster.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2173)

<a id="form-multimem-ld-reduce-acquire-cta-global-add-s32-ba12bb3"></a> **`multimem.ld_reduce.acquire.cta.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1302)

<a id="form-multimem-ld-reduce-acquire-cta-global-add-u32-1f45a04"></a> **`multimem.ld_reduce.acquire.cta.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1060)

<a id="form-multimem-ld-reduce-acquire-cta-global-add-u64-46974bc"></a> **`multimem.ld_reduce.acquire.cta.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1181)

<a id="form-multimem-ld-reduce-acquire-cta-global-and-b32-b0cfb5c"></a> **`multimem.ld_reduce.acquire.cta.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1546)

<a id="form-multimem-ld-reduce-acquire-cta-global-and-b64-218b3b5"></a> **`multimem.ld_reduce.acquire.cta.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1918)

<a id="form-multimem-ld-reduce-acquire-cta-global-max-s32-ee983c9"></a> **`multimem.ld_reduce.acquire.cta.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L818)

<a id="form-multimem-ld-reduce-acquire-cta-global-max-s64-d6f41a6"></a> **`multimem.ld_reduce.acquire.cta.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L939)

<a id="form-multimem-ld-reduce-acquire-cta-global-max-u32-ecacf60"></a> **`multimem.ld_reduce.acquire.cta.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L576)

<a id="form-multimem-ld-reduce-acquire-cta-global-max-u64-d846d7d"></a> **`multimem.ld_reduce.acquire.cta.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L697)

<a id="form-multimem-ld-reduce-acquire-cta-global-min-s32-21eae6b"></a> **`multimem.ld_reduce.acquire.cta.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L334)

<a id="form-multimem-ld-reduce-acquire-cta-global-min-s64-7d02b2b"></a> **`multimem.ld_reduce.acquire.cta.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L455)

<a id="form-multimem-ld-reduce-acquire-cta-global-min-u32-d555c69"></a> **`multimem.ld_reduce.acquire.cta.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L92)

<a id="form-multimem-ld-reduce-acquire-cta-global-min-u64-ee9760d"></a> **`multimem.ld_reduce.acquire.cta.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L213)

<a id="form-multimem-ld-reduce-acquire-cta-global-or-b32-cb0c2b3"></a> **`multimem.ld_reduce.acquire.cta.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1670)

<a id="form-multimem-ld-reduce-acquire-cta-global-or-b64-0ceefee"></a> **`multimem.ld_reduce.acquire.cta.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2042)

<a id="form-multimem-ld-reduce-acquire-cta-global-xor-b32-74c57b6"></a> **`multimem.ld_reduce.acquire.cta.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1794)

<a id="form-multimem-ld-reduce-acquire-cta-global-xor-b64-9122f38"></a> **`multimem.ld_reduce.acquire.cta.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2166)

<a id="form-multimem-ld-reduce-acquire-gpu-global-add-s32-4c08d1e"></a> **`multimem.ld_reduce.acquire.gpu.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1316)

<a id="form-multimem-ld-reduce-acquire-gpu-global-add-u32-6b45158"></a> **`multimem.ld_reduce.acquire.gpu.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1074)

<a id="form-multimem-ld-reduce-acquire-gpu-global-add-u64-b28dbc7"></a> **`multimem.ld_reduce.acquire.gpu.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1195)

<a id="form-multimem-ld-reduce-acquire-gpu-global-and-b32-31bcc92"></a> **`multimem.ld_reduce.acquire.gpu.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1560)

<a id="form-multimem-ld-reduce-acquire-gpu-global-and-b64-605b606"></a> **`multimem.ld_reduce.acquire.gpu.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1932)

<a id="form-multimem-ld-reduce-acquire-gpu-global-max-s32-17d7108"></a> **`multimem.ld_reduce.acquire.gpu.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L832)

<a id="form-multimem-ld-reduce-acquire-gpu-global-max-s64-6022e3e"></a> **`multimem.ld_reduce.acquire.gpu.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L953)

<a id="form-multimem-ld-reduce-acquire-gpu-global-max-u32-e3acbe0"></a> **`multimem.ld_reduce.acquire.gpu.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L590)

<a id="form-multimem-ld-reduce-acquire-gpu-global-max-u64-c1d696d"></a> **`multimem.ld_reduce.acquire.gpu.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L711)

<a id="form-multimem-ld-reduce-acquire-gpu-global-min-s32-b0b3823"></a> **`multimem.ld_reduce.acquire.gpu.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L348)

<a id="form-multimem-ld-reduce-acquire-gpu-global-min-s64-21e5e8e"></a> **`multimem.ld_reduce.acquire.gpu.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L469)

<a id="form-multimem-ld-reduce-acquire-gpu-global-min-u32-dc5b0c8"></a> **`multimem.ld_reduce.acquire.gpu.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L106)

<a id="form-multimem-ld-reduce-acquire-gpu-global-min-u64-2e60350"></a> **`multimem.ld_reduce.acquire.gpu.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L227)

<a id="form-multimem-ld-reduce-acquire-gpu-global-or-b32-3d58821"></a> **`multimem.ld_reduce.acquire.gpu.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1684)

<a id="form-multimem-ld-reduce-acquire-gpu-global-or-b64-f31e2ba"></a> **`multimem.ld_reduce.acquire.gpu.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2056)

<a id="form-multimem-ld-reduce-acquire-gpu-global-xor-b32-02504bf"></a> **`multimem.ld_reduce.acquire.gpu.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1808)

<a id="form-multimem-ld-reduce-acquire-gpu-global-xor-b64-e31b8a3"></a> **`multimem.ld_reduce.acquire.gpu.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2180)

<a id="form-multimem-ld-reduce-acquire-sys-global-add-s32-10e38c9"></a> **`multimem.ld_reduce.acquire.sys.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1323)

<a id="form-multimem-ld-reduce-acquire-sys-global-add-u32-d2ad69f"></a> **`multimem.ld_reduce.acquire.sys.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1081)

<a id="form-multimem-ld-reduce-acquire-sys-global-add-u64-762063a"></a> **`multimem.ld_reduce.acquire.sys.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1202)

<a id="form-multimem-ld-reduce-acquire-sys-global-and-b32-d11116b"></a> **`multimem.ld_reduce.acquire.sys.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1567)

<a id="form-multimem-ld-reduce-acquire-sys-global-and-b64-18b766d"></a> **`multimem.ld_reduce.acquire.sys.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1939)

<a id="form-multimem-ld-reduce-acquire-sys-global-max-s32-e0b1b40"></a> **`multimem.ld_reduce.acquire.sys.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L839)

<a id="form-multimem-ld-reduce-acquire-sys-global-max-s64-d276980"></a> **`multimem.ld_reduce.acquire.sys.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L960)

<a id="form-multimem-ld-reduce-acquire-sys-global-max-u32-f955924"></a> **`multimem.ld_reduce.acquire.sys.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L597)

<a id="form-multimem-ld-reduce-acquire-sys-global-max-u64-e5901ac"></a> **`multimem.ld_reduce.acquire.sys.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L718)

<a id="form-multimem-ld-reduce-acquire-sys-global-min-s32-afd2073"></a> **`multimem.ld_reduce.acquire.sys.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L355)

<a id="form-multimem-ld-reduce-acquire-sys-global-min-s64-bd1e5e5"></a> **`multimem.ld_reduce.acquire.sys.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L476)

<a id="form-multimem-ld-reduce-acquire-sys-global-min-u32-40a9434"></a> **`multimem.ld_reduce.acquire.sys.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L113)

<a id="form-multimem-ld-reduce-acquire-sys-global-min-u64-b8b37a6"></a> **`multimem.ld_reduce.acquire.sys.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_simple.h#L100)

<a id="form-multimem-ld-reduce-acquire-sys-global-or-b32-1971aa9"></a> **`multimem.ld_reduce.acquire.sys.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1691)

<a id="form-multimem-ld-reduce-acquire-sys-global-or-b64-53be61e"></a> **`multimem.ld_reduce.acquire.sys.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2063)

<a id="form-multimem-ld-reduce-acquire-sys-global-xor-b32-0f6ae60"></a> **`multimem.ld_reduce.acquire.sys.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1815)

<a id="form-multimem-ld-reduce-acquire-sys-global-xor-b64-42574db"></a> **`multimem.ld_reduce.acquire.sys.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2187)

<a id="form-multimem-ld-reduce-global-add-acc-f16-e4m3x4-a8ffc41"></a> **`multimem.ld_reduce.global.add.acc::f16.e4m3x4`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 e4m3x4。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L288)

[返回multimem 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
