# multimem_red · 如何按操作数和 ISA 选择重载

对 multimem 地址所关联的各位置执行指定 reduction，不返回旧值。 CCCL 固定修订 87686768，按实际 operand 选择重载。标注的 ISA 码来自此版生成头和文档；函数指针测试检查实例化，选择的编译目标另需通过对应 ptxas。

<a id="w-2b8cead556c33853"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L13)

<a id="w-6a107e0f60926b34"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L29)

<a id="w-a278c007504faaa8"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L45)

<a id="w-9c95520a1884fa7a"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L61)

<a id="w-3ae16a7f7c6b4180"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L77)

<a id="w-f022f3bf62112a92"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L93)

<a id="w-6283fb1b570bb596"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L109)

<a id="w-15af6c937c5be511"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.min.u32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L125)

<a id="w-73a5951e2f430432"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L141)

<a id="w-d2a26b2061c2d8ac"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L157)

<a id="w-0cdcdab001d8b175"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L173)

<a id="w-e7eece78aed0dfba"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L189)

<a id="w-25aaec9b775f7e6a"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L205)

<a id="w-da573db2a61cb9cb"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L221)

<a id="w-5355820e9f12d74e"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L237)

<a id="w-2cbcf2d506ef0288"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.min.u64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L253)

<a id="w-176f3868df2650bf"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L269)

<a id="w-76245d7e083c32f2"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L285)

<a id="w-48f817cc99cb0829"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L301)

<a id="w-95849327b2db9bb1"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L317)

<a id="w-955556b113e18a3c"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L333)

<a id="w-f74bef67ac2cddee"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L349)

<a id="w-12c9daeabb94847e"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L365)

<a id="w-bbf709e6b7e4a838"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.min.s32`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L381)

<a id="w-64b69404b1e495b1"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L397)

<a id="w-7245dd5658b390b2"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L413)

<a id="w-e505207680637cb2"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L429)

<a id="w-ebcffc314a03e3ec"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L445)

<a id="w-264f48f4c4013674"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L461)

<a id="w-71dcd6deda038d14"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L477)

<a id="w-6d32029da247939b"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L493)

<a id="w-59e296efad095c13"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.min.s64`。 编译期标签 `op_min`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L509)

<a id="w-2195ffa5be52a3ca"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L525)

<a id="w-5fb4b60b7dd189d0"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L541)

<a id="w-6287e18bd5c3b568"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L557)

<a id="w-6032e879961b5120"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L573)

<a id="w-697696d519a069ec"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L589)

<a id="w-511e00075050db92"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L605)

<a id="w-9d8659d4b7a705b6"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L621)

<a id="w-69be5f7737a227e7"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.max.u32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L637)

<a id="w-9db1448a678c3acf"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L653)

<a id="w-a2cde52633cbab4b"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L669)

<a id="w-4e700ee5410a41a1"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L685)

<a id="w-8096109c9cebf5f4"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L701)

<a id="w-ddd4aeb60cd22d78"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L717)

<a id="w-d48eabdc77b0db34"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L733)

<a id="w-66a9f869d9485425"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L749)

<a id="w-0e58723eceb74cdf"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.max.u64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L765)

<a id="w-52b7a8df7c6406ac"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L781)

<a id="w-c257a273d73da4c6"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L797)

<a id="w-9be4632f936e5efc"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L813)

<a id="w-c4bfee5d47d9d0dd"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L829)

<a id="w-c15cdae4b26b91ad"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L845)

<a id="w-0176ce7e8cc50668"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L861)

<a id="w-6a4db13fd253a019"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L877)

<a id="w-ef823c9d125afc95"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.max.s32`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L893)

<a id="w-c35d119b3559161c"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L909)

<a id="w-d80e08be155f5836"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L925)

<a id="w-8c1573d79ec3ce20"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L941)

<a id="w-b1612b73b855e439"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L957)

<a id="w-a5e383c1fdc003fe"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L973)

<a id="w-b6cdb13ef79e1fab"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L989)

<a id="w-462a3a950f1cf881"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1005)

<a id="w-f4faedd3fb079377"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.max.s64`。 编译期标签 `op_max`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1021)

<a id="w-504b5e1b6053db58"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1037)

<a id="w-e3b04071d5ec346c"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1053)

<a id="w-e60888ee1ddc5333"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1069)

<a id="w-ce99f389509bed23"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1085)

<a id="w-873f060a2a875fa0"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1101)

<a id="w-c68e14530f137209"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1117)

<a id="w-ab401a49e146045d"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1133)

<a id="w-411795117020aec9"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.add.u32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint32_t* addr`, `uint32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1149)

<a id="w-ffb55c6d1ff475e8"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1165)

<a id="w-7614b8bd3c27e766"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1181)

<a id="w-81e0ab01f8f5e4a9"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1197)

<a id="w-bca04d78e2ad1f1d"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1213)

<a id="w-88117b4870e9fd13"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1229)

<a id="w-c8f1a2636ee79d7a"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1245)

<a id="w-1f3557582b3b6125"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1261)

<a id="w-a917e1bc3180d6bf"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `uint64_t* addr`, `uint64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1277)

<a id="w-0a6eda9361784cfb"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1293)

<a id="w-27da3e4d3113b414"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1309)

<a id="w-492746f5eb4bbd40"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1325)

<a id="w-bba78772ce9df6b0"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1341)

<a id="w-6b85f24835892cec"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1357)

<a id="w-74ad8ded81b35ce8"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1373)

<a id="w-55994ad59784aef4"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1389)

<a id="w-0aab9652e13db505"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.add.s32`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int32_t* addr`, `int32_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1405)

<a id="w-1c40be137468240c"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1421)

<a id="w-47db175ad3331d88"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1437)

<a id="w-26d628d190642eb1"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1453)

<a id="w-15bdd97bc336a9da"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1469)

<a id="w-bc62916d857818a9"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1485)

<a id="w-846b8eb574100a78"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1501)

<a id="w-7ecee4d56374e5b4"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1517)

<a id="w-067127f460a946fe"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.add.u64`。 编译期标签 `op_add`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `int64_t* addr`, `int64_t val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1533)

<a id="w-0b6ece263851d4e6"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1549)

<a id="w-13003e0829e5f384"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1565)

<a id="w-98b7521c51b9cded"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1581)

<a id="w-dea3ee1b3d5a12b9"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1597)

<a id="w-545febd72ea1530a"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1613)

<a id="w-b5e16f3f4c802e88"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1629)

<a id="w-79e5813e302d2fba"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1645)

<a id="w-40f452b53209bce3"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1661)

<a id="w-795a3c8bf20f1ae4"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1677)

<a id="w-ce3f3156ab346e85"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1693)

<a id="w-14141951d2c314ea"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1709)

<a id="w-d2aade1b19631421"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1725)

<a id="w-5fbcd4eb46e864c0"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1741)

<a id="w-f764b171b302462a"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1757)

<a id="w-6f43ee1210e9380c"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1773)

<a id="w-02742358da421f5f"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1789)

<a id="w-93b47a622eea4a8a"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1805)

<a id="w-6fc53feddc582317"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1821)

<a id="w-7e69f6659f26fb50"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1837)

<a id="w-eeb401650a7e230b"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1853)

<a id="w-df7df16db2ac91d4"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1869)

<a id="w-95885090033618b7"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1885)

<a id="w-cabec2127df6c01e"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1901)

<a id="w-7bcc84a88e96bc75"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1917)

<a id="w-585818aa4279b32a"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1933)

<a id="w-201f983477953898"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1949)

<a id="w-9c2f054b433bf958"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1965)

<a id="w-3a9ca06b0802f2fe"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1981)

<a id="w-a1c32fa533d140b4"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L1997)

<a id="w-65d93ca5ab4f1fa2"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2013)

<a id="w-f955cc8497702797"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2029)

<a id="w-c6e04782f54e28f6"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.and.b64`。 编译期标签 `op_and_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2045)

<a id="w-c1897f88071a1c03"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2061)

<a id="w-d406826a3ab14574"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2077)

<a id="w-abbe306414767627"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2093)

<a id="w-2bc6c8afd6f63abe"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2109)

<a id="w-c164d7ac710524fd"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2125)

<a id="w-bb7028dd5c002cad"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2141)

<a id="w-32e0bbcb06fad03f"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2157)

<a id="w-89d061a1a893643d"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.or.b64`。 编译期标签 `op_or_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2173)

<a id="w-6bc73a6f3ad3d11e"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cta.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2189)

<a id="w-dcd83b64c540938f"></a> **`multimem_red`** 选择 `multimem.red.relaxed.cluster.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2205)

<a id="w-e11323f94884ec41"></a> **`multimem_red`** 选择 `multimem.red.relaxed.gpu.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2221)

<a id="w-76841e88bfdb7cdb"></a> **`multimem_red`** 选择 `multimem.red.relaxed.sys.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2237)

<a id="w-3dfe3eeac44e9ead"></a> **`multimem_red`** 选择 `multimem.red.release.cta.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2253)

<a id="w-eea329014ca01fd6"></a> **`multimem_red`** 选择 `multimem.red.release.cluster.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2269)

<a id="w-27c809abfb9b3ddc"></a> **`multimem_red`** 选择 `multimem.red.release.gpu.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2285)

<a id="w-edad066cdad8cf47"></a> **`multimem_red`** 选择 `multimem.red.release.sys.global.xor.b64`。 编译期标签 `op_xor_op`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_red.rst#L2301)

[返回multimem_red 专题](instruction-wrappers.md#multimem-red) · [GPU Wiki 目录](../../README.md)
