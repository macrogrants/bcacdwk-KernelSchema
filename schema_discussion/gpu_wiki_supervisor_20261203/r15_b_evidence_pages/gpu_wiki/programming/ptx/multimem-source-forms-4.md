# multimem · 精确指令变体（4）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-multimem-red-relaxed-cta-global-or-b64-9fbd8a1"></a> **`multimem.red.relaxed.cta.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1207)

<a id="form-multimem-red-relaxed-cta-global-xor-b32-a078fce"></a> **`multimem.red.relaxed.cta.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1019)

<a id="form-multimem-red-relaxed-cta-global-xor-b64-1c067a2"></a> **`multimem.red.relaxed.cta.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1301)

<a id="form-multimem-red-relaxed-gpu-global-add-s32-4f9f987"></a> **`multimem.red.relaxed.gpu.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L703)

<a id="form-multimem-red-relaxed-gpu-global-add-u32-f307971"></a> **`multimem.red.relaxed.gpu.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L571)

<a id="form-multimem-red-relaxed-gpu-global-add-u64-256f3bd"></a> **`multimem.red.relaxed.gpu.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L637)

<a id="form-multimem-red-relaxed-gpu-global-and-b32-fdd8556"></a> **`multimem.red.relaxed.gpu.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L845)

<a id="form-multimem-red-relaxed-gpu-global-and-b64-dcfb84c"></a> **`multimem.red.relaxed.gpu.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1127)

<a id="form-multimem-red-relaxed-gpu-global-max-s32-8ef07c6"></a> **`multimem.red.relaxed.gpu.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L439)

<a id="form-multimem-red-relaxed-gpu-global-max-s64-0c8d56b"></a> **`multimem.red.relaxed.gpu.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L505)

<a id="form-multimem-red-relaxed-gpu-global-max-u32-103f0ac"></a> **`multimem.red.relaxed.gpu.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L307)

<a id="form-multimem-red-relaxed-gpu-global-max-u64-4264487"></a> **`multimem.red.relaxed.gpu.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L373)

<a id="form-multimem-red-relaxed-gpu-global-min-s32-587850c"></a> **`multimem.red.relaxed.gpu.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L175)

<a id="form-multimem-red-relaxed-gpu-global-min-s64-e323dc9"></a> **`multimem.red.relaxed.gpu.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L241)

<a id="form-multimem-red-relaxed-gpu-global-min-u32-1247f7c"></a> **`multimem.red.relaxed.gpu.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L43)

<a id="form-multimem-red-relaxed-gpu-global-min-u64-2192d66"></a> **`multimem.red.relaxed.gpu.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L109)

<a id="form-multimem-red-relaxed-gpu-global-or-b32-c47ffc3"></a> **`multimem.red.relaxed.gpu.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L939)

<a id="form-multimem-red-relaxed-gpu-global-or-b64-fcf337b"></a> **`multimem.red.relaxed.gpu.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1221)

<a id="form-multimem-red-relaxed-gpu-global-xor-b32-fce3037"></a> **`multimem.red.relaxed.gpu.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1033)

<a id="form-multimem-red-relaxed-gpu-global-xor-b64-89e08ab"></a> **`multimem.red.relaxed.gpu.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1315)

<a id="form-multimem-red-relaxed-sys-add-u32-0e040cf"></a> **`multimem.red.relaxed.sys.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/lsa_barrier__funcs.h#L72)

<a id="form-multimem-red-relaxed-sys-global-add-s32-ab0501e"></a> **`multimem.red.relaxed.sys.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L707)

<a id="form-multimem-red-relaxed-sys-global-add-u32-442d599"></a> **`multimem.red.relaxed.sys.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L575)

<a id="form-multimem-red-relaxed-sys-global-add-u64-63f7997"></a> **`multimem.red.relaxed.sys.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L641)

<a id="form-multimem-red-relaxed-sys-global-and-b32-8a413ad"></a> **`multimem.red.relaxed.sys.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L852)

<a id="form-multimem-red-relaxed-sys-global-and-b64-62dcdba"></a> **`multimem.red.relaxed.sys.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1134)

<a id="form-multimem-red-relaxed-sys-global-max-s32-f12261d"></a> **`multimem.red.relaxed.sys.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L443)

<a id="form-multimem-red-relaxed-sys-global-max-s64-2c73797"></a> **`multimem.red.relaxed.sys.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L509)

<a id="form-multimem-red-relaxed-sys-global-max-u32-d57213b"></a> **`multimem.red.relaxed.sys.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L311)

<a id="form-multimem-red-relaxed-sys-global-max-u64-a0847f4"></a> **`multimem.red.relaxed.sys.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L377)

<a id="form-multimem-red-relaxed-sys-global-min-s32-06a19d2"></a> **`multimem.red.relaxed.sys.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L179)

<a id="form-multimem-red-relaxed-sys-global-min-s64-f5d3ffb"></a> **`multimem.red.relaxed.sys.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L245)

<a id="form-multimem-red-relaxed-sys-global-min-u32-ac96668"></a> **`multimem.red.relaxed.sys.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L47)

<a id="form-multimem-red-relaxed-sys-global-min-u64-565bd5a"></a> **`multimem.red.relaxed.sys.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L113)

<a id="form-multimem-red-relaxed-sys-global-or-b32-337db85"></a> **`multimem.red.relaxed.sys.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L946)

<a id="form-multimem-red-relaxed-sys-global-or-b64-668de62"></a> **`multimem.red.relaxed.sys.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1228)

<a id="form-multimem-red-relaxed-sys-global-xor-b32-d65da07"></a> **`multimem.red.relaxed.sys.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1040)

<a id="form-multimem-red-relaxed-sys-global-xor-b64-7432c78"></a> **`multimem.red.relaxed.sys.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1322)

<a id="form-multimem-red-release-cluster-global-add-s32-1082997"></a> **`multimem.red.release.cluster.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L715)

<a id="form-multimem-red-release-cluster-global-add-u32-ff9d3c4"></a> **`multimem.red.release.cluster.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L583)

<a id="form-multimem-red-release-cluster-global-add-u64-e6e282c"></a> **`multimem.red.release.cluster.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L649)

<a id="form-multimem-red-release-cluster-global-and-b32-4fb51bd"></a> **`multimem.red.release.cluster.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L866)

<a id="form-multimem-red-release-cluster-global-and-b64-4818270"></a> **`multimem.red.release.cluster.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1148)

<a id="form-multimem-red-release-cluster-global-max-s32-c12e08e"></a> **`multimem.red.release.cluster.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L451)

<a id="form-multimem-red-release-cluster-global-max-s64-39a63b5"></a> **`multimem.red.release.cluster.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L517)

<a id="form-multimem-red-release-cluster-global-max-u32-ae2896d"></a> **`multimem.red.release.cluster.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L319)

<a id="form-multimem-red-release-cluster-global-max-u64-ccb8f2f"></a> **`multimem.red.release.cluster.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L385)

<a id="form-multimem-red-release-cluster-global-min-s32-82b3dd3"></a> **`multimem.red.release.cluster.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L187)

<a id="form-multimem-red-release-cluster-global-min-s64-42cacfc"></a> **`multimem.red.release.cluster.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L253)

<a id="form-multimem-red-release-cluster-global-min-u32-7ee1a85"></a> **`multimem.red.release.cluster.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L55)

<a id="form-multimem-red-release-cluster-global-min-u64-e2f9396"></a> **`multimem.red.release.cluster.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L121)

<a id="form-multimem-red-release-cluster-global-or-b32-f524fca"></a> **`multimem.red.release.cluster.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L960)

<a id="form-multimem-red-release-cluster-global-or-b64-c027709"></a> **`multimem.red.release.cluster.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1242)

<a id="form-multimem-red-release-cluster-global-xor-b32-98cd395"></a> **`multimem.red.release.cluster.global.xor.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1054)

<a id="form-multimem-red-release-cluster-global-xor-b64-4d39bb6"></a> **`multimem.red.release.cluster.global.xor.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1336)

<a id="form-multimem-red-release-cta-global-add-s32-2013b12"></a> **`multimem.red.release.cta.global.add.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L711)

<a id="form-multimem-red-release-cta-global-add-u32-62f4f73"></a> **`multimem.red.release.cta.global.add.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L579)

<a id="form-multimem-red-release-cta-global-add-u64-65207ef"></a> **`multimem.red.release.cta.global.add.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L645)

<a id="form-multimem-red-release-cta-global-and-b32-4072595"></a> **`multimem.red.release.cta.global.and.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L859)

<a id="form-multimem-red-release-cta-global-and-b64-88a9858"></a> **`multimem.red.release.cta.global.and.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1141)

<a id="form-multimem-red-release-cta-global-max-s32-532b30c"></a> **`multimem.red.release.cta.global.max.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L447)

<a id="form-multimem-red-release-cta-global-max-s64-4e98ff4"></a> **`multimem.red.release.cta.global.max.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L513)

<a id="form-multimem-red-release-cta-global-max-u32-87e03a0"></a> **`multimem.red.release.cta.global.max.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L315)

<a id="form-multimem-red-release-cta-global-max-u64-447374c"></a> **`multimem.red.release.cta.global.max.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L381)

<a id="form-multimem-red-release-cta-global-min-s32-5ef9cac"></a> **`multimem.red.release.cta.global.min.s32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L183)

<a id="form-multimem-red-release-cta-global-min-s64-f94a0d5"></a> **`multimem.red.release.cta.global.min.s64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L249)

<a id="form-multimem-red-release-cta-global-min-u32-e4d061e"></a> **`multimem.red.release.cta.global.min.u32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L51)

<a id="form-multimem-red-release-cta-global-min-u64-8226497"></a> **`multimem.red.release.cta.global.min.u64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L117)

<a id="form-multimem-red-release-cta-global-or-b32-c3017b1"></a> **`multimem.red.release.cta.global.or.b32`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L953)

<a id="form-multimem-red-release-cta-global-or-b64-1331a65"></a> **`multimem.red.release.cta.global.or.b64`**。操作 multimem 地址背后的多个物理位置；检查操作类型与可用目标。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1235)

[返回multimem 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
