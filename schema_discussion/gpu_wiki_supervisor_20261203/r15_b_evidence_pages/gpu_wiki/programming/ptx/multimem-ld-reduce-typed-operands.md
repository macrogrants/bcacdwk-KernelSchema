# multimem_ld_reduce · 如何按操作数和 ISA 选择重载

从 multimem 地址对应的多处存储加载并按 op 归约为一个值。 CCCL 固定修订 87686768，按实际 operand 选择重载。标注的 ISA 码来自此版生成头和文档；函数指针测试检查实例化，选择的编译目标另需通过对应 ptxas。

<a id="w-1809b665ebb791a1"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.min.u32`。 编译期标签 `sem_weak`, `op_min`。 数据或立即数 `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L12)

<a id="w-c9a29d83f32695f0"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L26)

<a id="w-48a80ef70a318470"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L41)

<a id="w-7fde3c8f497b853f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L56)

<a id="w-dd476dcb590a63a4"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L71)

<a id="w-5b6a2fb181276e1f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L86)

<a id="w-376e7fb8e82dde73"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L101)

<a id="w-1d5893eeb34e6116"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L116)

<a id="w-8931022a95b4cd97"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L131)

<a id="w-90896b18dcef974c"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.min.u64`。 编译期标签 `sem_weak`, `op_min`。 数据或立即数 `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L145)

<a id="w-09f7ae187eddbe48"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L159)

<a id="w-97b21526965bbd96"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L174)

<a id="w-8bb6675c036acf69"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L189)

<a id="w-4ec4ae17e7562270"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L204)

<a id="w-eaec1afeef3daa13"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L219)

<a id="w-d2a7131d10c745f5"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L234)

<a id="w-c4b6c2d496cac584"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L249)

<a id="w-00456737cd9e0ce3"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L264)

<a id="w-1dbfff664e4d469b"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.min.s32`。 编译期标签 `sem_weak`, `op_min`。 数据或立即数 `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L278)

<a id="w-793f48dfdc243b88"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L292)

<a id="w-8c30a848f2ff54cb"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L307)

<a id="w-e35141f041704b63"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L322)

<a id="w-202d5ee3a0e61a61"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L337)

<a id="w-41c94581eabcbdfa"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L352)

<a id="w-98e0a4987cfa6cf0"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L367)

<a id="w-619252e1dad0c5a4"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L382)

<a id="w-88775c3333f94ee2"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L397)

<a id="w-99f11fcd1e197ab6"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.min.s64`。 编译期标签 `sem_weak`, `op_min`。 数据或立即数 `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L411)

<a id="w-2a22c8291a039e2d"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L425)

<a id="w-f2fa37efb1387f81"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L440)

<a id="w-988d0d2898d94e74"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L455)

<a id="w-0b90291b2d447564"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L470)

<a id="w-6269537dac02e1d2"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L485)

<a id="w-048edfe384a59107"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L500)

<a id="w-f9e60b4ff36a41a5"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L515)

<a id="w-de333730d28ec733"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L530)

<a id="w-78cb5af63cc60a42"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.max.u32`。 编译期标签 `sem_weak`, `op_max`。 数据或立即数 `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L544)

<a id="w-d4b65b342eee34d3"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L558)

<a id="w-2eae050a014ded72"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L573)

<a id="w-f19a5a164c780ae1"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L588)

<a id="w-4310b2b35a7385a8"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L603)

<a id="w-c2a02699253d173e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L618)

<a id="w-335cc7fe42df4244"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L633)

<a id="w-4bed0dc4f045eb6f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L648)

<a id="w-7864765bac1a556c"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L663)

<a id="w-d5f985d1ccc1f78a"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.max.u64`。 编译期标签 `sem_weak`, `op_max`。 数据或立即数 `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L677)

<a id="w-9d52b4d9d160f2d3"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L691)

<a id="w-da40a04caf2fce34"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L706)

<a id="w-42082ac88093c84e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L721)

<a id="w-46663af1d22752d6"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L736)

<a id="w-f27d87a91a1398a2"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L751)

<a id="w-b4a2b1a08c3db233"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L766)

<a id="w-b4ec75ec2f637b4f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L781)

<a id="w-37092c5f52a573dc"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L796)

<a id="w-201828d8829af2dd"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.max.s32`。 编译期标签 `sem_weak`, `op_max`。 数据或立即数 `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L810)

<a id="w-036aee1a7c12190d"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L824)

<a id="w-912154667e95c2c3"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L839)

<a id="w-cbf9c20cd34cf148"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L854)

<a id="w-aad0638931031df1"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L869)

<a id="w-a5569e3c56bf087e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L884)

<a id="w-9ff689a505c3060b"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L899)

<a id="w-616b85a9646ce46c"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L914)

<a id="w-97856fea52511e80"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L929)

<a id="w-df1365d3f0d555b6"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.max.s64`。 编译期标签 `sem_weak`, `op_max`。 数据或立即数 `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L943)

<a id="w-2aedcddb43c47eb0"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L957)

<a id="w-e49b82924dafac4a"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L972)

<a id="w-0c42ad658b994d1f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L987)

<a id="w-49d9d03626fb4f88"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1002)

<a id="w-bbb6a6154aa72dcf"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1017)

<a id="w-662ebc027398583f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1032)

<a id="w-e268ea492080493a"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1047)

<a id="w-1f0f71d553ffbe75"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1062)

<a id="w-54aad7f7c5242be8"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.add.u32`。 编译期标签 `sem_weak`, `op_add`。 数据或立即数 `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1076)

<a id="w-684e812d47e32d28"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1090)

<a id="w-f3cc0922c14c8053"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1105)

<a id="w-c047c1b612ae94aa"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1120)

<a id="w-d66bd537263f107b"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1135)

<a id="w-229498e5fa0a2cbd"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1150)

<a id="w-3c78c23f7b483ba1"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1165)

<a id="w-d3e2f4aaff959c08"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1180)

<a id="w-bffb8a50ae24f8a9"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1195)

<a id="w-e25e2415ddab4c35"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.add.u64`。 编译期标签 `sem_weak`, `op_add`。 数据或立即数 `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1209)

<a id="w-42757ad30b40c428"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1223)

<a id="w-add019a6c4fd5e53"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1238)

<a id="w-f5c42b4af67afabc"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1253)

<a id="w-69df78d2e8386c96"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1268)

<a id="w-b4d183e3e225b22d"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1283)

<a id="w-be438f7d4a791ebe"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1298)

<a id="w-4ca5622127cd47f2"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1313)

<a id="w-5253bb50c9655197"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const uint64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1328)

<a id="w-3ce42a878105f1ba"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.add.s32`。 编译期标签 `sem_weak`, `op_add`。 数据或立即数 `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1342)

<a id="w-f3a368aa34a12787"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1356)

<a id="w-c983e2fd032d640b"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1371)

<a id="w-295d82aa671e9af8"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1386)

<a id="w-9b36b3df4dc82e0e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1401)

<a id="w-46ce9e3466448af3"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1416)

<a id="w-cd8487cb44899586"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1431)

<a id="w-683f99b0484aee4d"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1446)

<a id="w-b5d678ee74c72e49"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int32_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1461)

<a id="w-ac5101202adbfba6"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.add.u64`。 编译期标签 `sem_weak`, `op_add`。 数据或立即数 `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1475)

<a id="w-550d771a00b978ea"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1489)

<a id="w-bd58308e7c1bf2d0"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1504)

<a id="w-1d6e7e356eb1b032"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1519)

<a id="w-2f8f475410ad41d0"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1534)

<a id="w-ad69b6ff78951398"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1549)

<a id="w-a433319431ae6527"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1564)

<a id="w-bcdb19376f55297d"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1579)

<a id="w-42ef6f1bd574b1a3"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const int64_t* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1594)

<a id="w-04fcc89193851c23"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.and.b32`。 编译期标签 `sem_weak`, `op_and_op`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1608)

<a id="w-3056cb99430711d5"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1622)

<a id="w-df1a429a5fab8761"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1637)

<a id="w-bfe4ebf198839344"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1652)

<a id="w-359b50819c28a5ab"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1667)

<a id="w-b9da3dc61e3ac0e1"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1682)

<a id="w-922d58b1676e5e40"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1697)

<a id="w-c2048741714f8ef8"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1712)

<a id="w-3a6c359351be5bb8"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1727)

<a id="w-f10490b95d304bec"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.or.b32`。 编译期标签 `sem_weak`, `op_or_op`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1741)

<a id="w-b4975d0d0fdbb421"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1755)

<a id="w-4032dabece3baf87"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1770)

<a id="w-4b1dc3b5b0e96390"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1785)

<a id="w-27d69003d54b334b"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1800)

<a id="w-ba11e8580f03887a"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1815)

<a id="w-9cf9f2752ac6bf80"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1830)

<a id="w-853bf642d1cc4616"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1845)

<a id="w-1c249d6ce3094acf"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1860)

<a id="w-87f9fe857e39ca2e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.xor.b32`。 编译期标签 `sem_weak`, `op_xor_op`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1874)

<a id="w-0c40fad3a478ac1c"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1888)

<a id="w-98b85d1d4856bc4e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1903)

<a id="w-7c4d8d5de37804be"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1918)

<a id="w-4efa490ade3737c9"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1933)

<a id="w-4e62b59e6d04fecf"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1948)

<a id="w-6ba5e5d4f24d95bd"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1963)

<a id="w-c3ed4d9607e18fdc"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1978)

<a id="w-d0d6c91e61356eed"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B32* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L1993)

<a id="w-4c9f1cda6f8919ac"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.and.b64`。 编译期标签 `sem_weak`, `op_and_op`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2007)

<a id="w-48b9b337e9379993"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2021)

<a id="w-9257051f16103c8f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2036)

<a id="w-749de3a57ae19a48"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2051)

<a id="w-8eeeb0fc6ae04fda"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2066)

<a id="w-84bb6f2090421026"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2081)

<a id="w-342dd2eb294ea77d"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2096)

<a id="w-1571cc99ab416b10"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2111)

<a id="w-96bc56a659d3a12f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2126)

<a id="w-60545397b7d432e2"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.or.b64`。 编译期标签 `sem_weak`, `op_or_op`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2140)

<a id="w-3a523c07f913874e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2154)

<a id="w-28b38545f60afb3b"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2169)

<a id="w-0d1b4abe37383eee"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2184)

<a id="w-def112cb1ddeac3c"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2199)

<a id="w-b05957954bd31885"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2214)

<a id="w-90df00d0bdda9ed8"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2229)

<a id="w-371ebaafc5119556"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2244)

<a id="w-79e76162a62da46e"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2259)

<a id="w-40737b56a3cc23f3"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.weak.global.xor.b64`。 编译期标签 `sem_weak`, `op_xor_op`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2273)

<a id="w-84af9db1fab53071"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cta.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2287)

<a id="w-a0fefd903c852ec0"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.cluster.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2302)

<a id="w-ea302c3a6698a415"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.gpu.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2317)

<a id="w-d29fe266bd683e87"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.relaxed.sys.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2332)

<a id="w-261ef5dcbba9a054"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cta.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2347)

<a id="w-78d753a7d377c831"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.cluster.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2362)

<a id="w-ccf47c3ea4d5297f"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.gpu.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2377)

<a id="w-6683f713cb18a0db"></a> **`multimem_ld_reduce`** 选择 `multimem.ld_reduce.acquire.sys.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `const B64* addr`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst#L2392)

[返回multimem_ld_reduce 专题](instruction-wrappers.md#multimem-ld-reduce) · [GPU Wiki 目录](../../README.md)
