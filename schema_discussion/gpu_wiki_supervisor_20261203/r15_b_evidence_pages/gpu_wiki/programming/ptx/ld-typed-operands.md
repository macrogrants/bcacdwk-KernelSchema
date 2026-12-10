# ld · 如何按操作数和 ISA 选择重载

显式 load 的地址空间、缓存与内存序选项随 overload；类型尺寸不同须取对应指针与返回值。 CCCL 固定修订 87686768，按实际 operand 选择重载。标注的 ISA 码来自此版生成头和文档；函数指针测试检查实例化，选择的编译目标另需通过对应 ptxas。

<a id="w-d3e13ecdf11ff503"></a> **`ld`** 选择 `ld.global.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L11)

<a id="w-11c203935741d7a9"></a> **`ld_L2_256B`** 选择 `ld.global.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L22)

<a id="w-31be8ade0ec53c96"></a> **`ld`** 选择 `ld.global.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L33)

<a id="w-c2bb26d5814fa9e7"></a> **`ld_L2_256B`** 选择 `ld.global.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L44)

<a id="w-8738d9ff668d4a70"></a> **`ld`** 选择 `ld.global.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L55)

<a id="w-957abfdd83a666cc"></a> **`ld_L2_256B`** 选择 `ld.global.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L66)

<a id="w-eca11b2c35ce56b6"></a> **`ld`** 选择 `ld.global.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L77)

<a id="w-9652df624a593726"></a> **`ld_L2_256B`** 选择 `ld.global.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L88)

<a id="w-94d250ab7e1e785e"></a> **`ld`** 选择 `ld.global.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L99)

<a id="w-6e529bd6d2d60471"></a> **`ld_L2_256B`** 选择 `ld.global.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L110)

<a id="w-71e3984c1db225ab"></a> **`ld`** 选择 `ld.global.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L121)

<a id="w-72484e63aa56dc28"></a> **`ld_L2_cache_hint`** 选择 `ld.global.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L132)

<a id="w-987ac2f3ef298ea8"></a> **`ld_L2_cache_hint_L2_256B`** 选择 `ld.global.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L144)

<a id="w-579219236941f806"></a> **`ld_L2_cache_hint`** 选择 `ld.global.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L156)

<a id="w-27993c8dd4a47e47"></a> **`ld_L2_cache_hint_L2_256B`** 选择 `ld.global.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L168)

<a id="w-e7dd5c1eddb4816c"></a> **`ld_L2_cache_hint`** 选择 `ld.global.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L180)

<a id="w-32b2ea9da46876d8"></a> **`ld_L2_cache_hint_L2_256B`** 选择 `ld.global.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L192)

<a id="w-8a364a0a4263b906"></a> **`ld_L2_cache_hint`** 选择 `ld.global.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L204)

<a id="w-288288ce409e40ff"></a> **`ld_L2_cache_hint_L2_256B`** 选择 `ld.global.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L216)

<a id="w-e8ed07baac7d0b58"></a> **`ld_L2_cache_hint`** 选择 `ld.global.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L228)

<a id="w-5cf364067705f6e2"></a> **`ld_L2_cache_hint_L2_256B`** 选择 `ld.global.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L240)

<a id="w-536548c805a547a0"></a> **`ld_L2_cache_hint`** 选择 `ld.global.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L252)

<a id="w-83793be0d3943677"></a> **`ld_L1_evict_first`** 选择 `ld.global.L1::evict_first.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L264)

<a id="w-776f3042f6d00d16"></a> **`ld_L1_evict_first_L2_256B`** 选择 `ld.global.L1::evict_first.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L275)

<a id="w-93656c19142aa5d1"></a> **`ld_L1_evict_first`** 选择 `ld.global.L1::evict_first.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L286)

<a id="w-89f34ecf0b3bc7c0"></a> **`ld_L1_evict_first_L2_256B`** 选择 `ld.global.L1::evict_first.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L297)

<a id="w-119ca817d3155214"></a> **`ld_L1_evict_first`** 选择 `ld.global.L1::evict_first.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L308)

<a id="w-88592abb77051195"></a> **`ld_L1_evict_first_L2_256B`** 选择 `ld.global.L1::evict_first.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L319)

<a id="w-125839d829d2a8c4"></a> **`ld_L1_evict_first`** 选择 `ld.global.L1::evict_first.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L330)

<a id="w-e108b5cc8d7cccdf"></a> **`ld_L1_evict_first_L2_256B`** 选择 `ld.global.L1::evict_first.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L341)

<a id="w-d21fea65e05f2c83"></a> **`ld_L1_evict_first`** 选择 `ld.global.L1::evict_first.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L352)

<a id="w-3526f294ea4715dc"></a> **`ld_L1_evict_first_L2_256B`** 选择 `ld.global.L1::evict_first.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L363)

<a id="w-c5ac13306b4f2e31"></a> **`ld_L1_evict_first`** 选择 `ld.global.L1::evict_first.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L374)

<a id="w-27fdd6506cc3b3c0"></a> **`ld_L1_evict_first_L2_cache_hint`** 选择 `ld.global.L1::evict_first.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L385)

<a id="w-324a2b905befb581"></a> **`ld_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_first.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L397)

<a id="w-59b13fc2663cdd29"></a> **`ld_L1_evict_first_L2_cache_hint`** 选择 `ld.global.L1::evict_first.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L409)

<a id="w-9e04a2823f07d833"></a> **`ld_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_first.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L421)

<a id="w-56a9c6645ec443d4"></a> **`ld_L1_evict_first_L2_cache_hint`** 选择 `ld.global.L1::evict_first.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L433)

<a id="w-cf39dc8fbbc9c748"></a> **`ld_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_first.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L445)

<a id="w-67edb76e626dc53c"></a> **`ld_L1_evict_first_L2_cache_hint`** 选择 `ld.global.L1::evict_first.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L457)

<a id="w-f358e09dd2038bc7"></a> **`ld_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_first.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L469)

<a id="w-7ddbcafeb6e481e6"></a> **`ld_L1_evict_first_L2_cache_hint`** 选择 `ld.global.L1::evict_first.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L481)

<a id="w-8f14eec69b70ca36"></a> **`ld_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_first.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L493)

<a id="w-455e031327cbbfff"></a> **`ld_L1_evict_first_L2_cache_hint`** 选择 `ld.global.L1::evict_first.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L505)

<a id="w-1f61a96245d8588b"></a> **`ld_L1_evict_last`** 选择 `ld.global.L1::evict_last.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L517)

<a id="w-1bbb567df6280cf0"></a> **`ld_L1_evict_last_L2_256B`** 选择 `ld.global.L1::evict_last.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L528)

<a id="w-243cb801e1e7416b"></a> **`ld_L1_evict_last`** 选择 `ld.global.L1::evict_last.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L539)

<a id="w-2839064eddefa3c8"></a> **`ld_L1_evict_last_L2_256B`** 选择 `ld.global.L1::evict_last.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L550)

<a id="w-0830c19f01476615"></a> **`ld_L1_evict_last`** 选择 `ld.global.L1::evict_last.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L561)

<a id="w-06d2f56f18843a9f"></a> **`ld_L1_evict_last_L2_256B`** 选择 `ld.global.L1::evict_last.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L572)

<a id="w-1d6783464b682e3b"></a> **`ld_L1_evict_last`** 选择 `ld.global.L1::evict_last.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L583)

<a id="w-6f884a5cf3c46a87"></a> **`ld_L1_evict_last_L2_256B`** 选择 `ld.global.L1::evict_last.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L594)

<a id="w-d117b1cc89e8dfce"></a> **`ld_L1_evict_last`** 选择 `ld.global.L1::evict_last.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L605)

<a id="w-4c6508cd97466f8a"></a> **`ld_L1_evict_last_L2_256B`** 选择 `ld.global.L1::evict_last.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L616)

<a id="w-ad5ad0fb07f42a66"></a> **`ld_L1_evict_last`** 选择 `ld.global.L1::evict_last.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L627)

<a id="w-fb5c686c191d864d"></a> **`ld_L1_evict_last_L2_cache_hint`** 选择 `ld.global.L1::evict_last.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L638)

<a id="w-43be42b095ee8ea3"></a> **`ld_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_last.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L650)

<a id="w-b07990b9f5e71cec"></a> **`ld_L1_evict_last_L2_cache_hint`** 选择 `ld.global.L1::evict_last.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L662)

<a id="w-0d61a45de28174d9"></a> **`ld_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_last.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L674)

<a id="w-0d5f0bce9149cc48"></a> **`ld_L1_evict_last_L2_cache_hint`** 选择 `ld.global.L1::evict_last.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L686)

<a id="w-720e2169262dd6ca"></a> **`ld_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_last.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L698)

<a id="w-8937b6205da251fd"></a> **`ld_L1_evict_last_L2_cache_hint`** 选择 `ld.global.L1::evict_last.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L710)

<a id="w-7e95433a54476449"></a> **`ld_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_last.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L722)

<a id="w-85970a1b7793eb90"></a> **`ld_L1_evict_last_L2_cache_hint`** 选择 `ld.global.L1::evict_last.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L734)

<a id="w-8689ed3b69d071a6"></a> **`ld_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::evict_last.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L746)

<a id="w-209be257a032954b"></a> **`ld_L1_evict_last_L2_cache_hint`** 选择 `ld.global.L1::evict_last.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L758)

<a id="w-394ee113d4ca812c"></a> **`ld_L1_no_allocate`** 选择 `ld.global.L1::no_allocate.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L770)

<a id="w-3e2412134c3f6bbb"></a> **`ld_L1_no_allocate_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L781)

<a id="w-b4d70aeffb373583"></a> **`ld_L1_no_allocate`** 选择 `ld.global.L1::no_allocate.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L792)

<a id="w-87f55bdcaa16f65f"></a> **`ld_L1_no_allocate_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L803)

<a id="w-ed8af42985533bbf"></a> **`ld_L1_no_allocate`** 选择 `ld.global.L1::no_allocate.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L814)

<a id="w-ab52861b3ae9a582"></a> **`ld_L1_no_allocate_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L825)

<a id="w-2a168807262a5f50"></a> **`ld_L1_no_allocate`** 选择 `ld.global.L1::no_allocate.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L836)

<a id="w-36af745ef5b286f6"></a> **`ld_L1_no_allocate_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L847)

<a id="w-62422ba61c03c8ab"></a> **`ld_L1_no_allocate`** 选择 `ld.global.L1::no_allocate.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L858)

<a id="w-933240bf19481de5"></a> **`ld_L1_no_allocate_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L869)

<a id="w-a25db5c32a074096"></a> **`ld_L1_no_allocate`** 选择 `ld.global.L1::no_allocate.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L880)

<a id="w-f1cc912f4e38e18e"></a> **`ld_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L891)

<a id="w-df14620a28045774"></a> **`ld_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L903)

<a id="w-2a7486afda0a2589"></a> **`ld_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L915)

<a id="w-927d36ce8d2b5efe"></a> **`ld_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L927)

<a id="w-f2d5f265c2c9ebe7"></a> **`ld_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L939)

<a id="w-661ea156f04a0ba4"></a> **`ld_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L951)

<a id="w-814c2577385e25b8"></a> **`ld_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L963)

<a id="w-0bc6ba440698e16e"></a> **`ld_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L975)

<a id="w-5e09bd5ad8dd3ac0"></a> **`ld_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L987)

<a id="w-318ae22b2dfca8dc"></a> **`ld_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L999)

<a id="w-18ddc0362a704896"></a> **`ld_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.L1::no_allocate.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1011)

<a id="w-9a21d765e8936907"></a> **`ld_nc`** 选择 `ld.global.nc.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1023)

<a id="w-1d20119bcd0e9558"></a> **`ld_nc_L2_256B`** 选择 `ld.global.nc.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1034)

<a id="w-51d9fe9913de76f3"></a> **`ld_nc`** 选择 `ld.global.nc.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1045)

<a id="w-c598ed7f573b4f7f"></a> **`ld_nc_L2_256B`** 选择 `ld.global.nc.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1056)

<a id="w-c6d86dc7f2685848"></a> **`ld_nc`** 选择 `ld.global.nc.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1067)

<a id="w-fd802bc883f381b7"></a> **`ld_nc_L2_256B`** 选择 `ld.global.nc.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1078)

<a id="w-b68bee7a0aa87e03"></a> **`ld_nc`** 选择 `ld.global.nc.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1089)

<a id="w-29479452f8349d80"></a> **`ld_nc_L2_256B`** 选择 `ld.global.nc.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1100)

<a id="w-d26d401e5c6ad557"></a> **`ld_nc`** 选择 `ld.global.nc.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1111)

<a id="w-a7a1fc941c7471df"></a> **`ld_nc_L2_256B`** 选择 `ld.global.nc.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1122)

<a id="w-6f7f03e155f43954"></a> **`ld_nc`** 选择 `ld.global.nc.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1133)

<a id="w-90a622c8f74703ac"></a> **`ld_nc_L2_cache_hint`** 选择 `ld.global.nc.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1144)

<a id="w-0bf2b12405e63552"></a> **`ld_nc_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1156)

<a id="w-f406bfc394529239"></a> **`ld_nc_L2_cache_hint`** 选择 `ld.global.nc.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1168)

<a id="w-657eb42b4b7fb6cd"></a> **`ld_nc_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1180)

<a id="w-a41d27add6acc992"></a> **`ld_nc_L2_cache_hint`** 选择 `ld.global.nc.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1192)

<a id="w-9ffd20f81db6d251"></a> **`ld_nc_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1204)

<a id="w-2d8c68597add7184"></a> **`ld_nc_L2_cache_hint`** 选择 `ld.global.nc.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1216)

<a id="w-7957b78f3b687ab0"></a> **`ld_nc_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1228)

<a id="w-98c2678c66706de8"></a> **`ld_nc_L2_cache_hint`** 选择 `ld.global.nc.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1240)

<a id="w-d99460896a6d3b88"></a> **`ld_nc_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1252)

<a id="w-c2d7e9f80e17337c"></a> **`ld_nc_L2_cache_hint`** 选择 `ld.global.nc.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1264)

<a id="w-76f93bf5fa6d6f9b"></a> **`ld_nc_L1_evict_first`** 选择 `ld.global.nc.L1::evict_first.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1276)

<a id="w-d6d7250d3dc957da"></a> **`ld_nc_L1_evict_first_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1287)

<a id="w-30ae4aed7dc9db33"></a> **`ld_nc_L1_evict_first`** 选择 `ld.global.nc.L1::evict_first.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1298)

<a id="w-e78dcb019862f39c"></a> **`ld_nc_L1_evict_first_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1309)

<a id="w-657f9c222e4c5d78"></a> **`ld_nc_L1_evict_first`** 选择 `ld.global.nc.L1::evict_first.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1320)

<a id="w-faba20537c43c996"></a> **`ld_nc_L1_evict_first_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1331)

<a id="w-0d86ecc53ac5b040"></a> **`ld_nc_L1_evict_first`** 选择 `ld.global.nc.L1::evict_first.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1342)

<a id="w-94ed41d923085a0f"></a> **`ld_nc_L1_evict_first_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1353)

<a id="w-a9bf016b83b52774"></a> **`ld_nc_L1_evict_first`** 选择 `ld.global.nc.L1::evict_first.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1364)

<a id="w-03305e9f347a9c98"></a> **`ld_nc_L1_evict_first_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1375)

<a id="w-435119f4d5d8172b"></a> **`ld_nc_L1_evict_first`** 选择 `ld.global.nc.L1::evict_first.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1386)

<a id="w-4a060eacae49f5cd"></a> **`ld_nc_L1_evict_first_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1397)

<a id="w-dd77eea06019ddbb"></a> **`ld_nc_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1409)

<a id="w-aa12be7d3a325730"></a> **`ld_nc_L1_evict_first_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1421)

<a id="w-1b48c962d6e1488d"></a> **`ld_nc_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1433)

<a id="w-73f695fcd9f3cea0"></a> **`ld_nc_L1_evict_first_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1445)

<a id="w-c39476fee9a76b87"></a> **`ld_nc_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1457)

<a id="w-0d198ce79cd7196f"></a> **`ld_nc_L1_evict_first_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1469)

<a id="w-6cb5ae7a16e3ff21"></a> **`ld_nc_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1481)

<a id="w-0f4e1e3b5ce70485"></a> **`ld_nc_L1_evict_first_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1493)

<a id="w-4364fa3c10ce2a24"></a> **`ld_nc_L1_evict_first_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1505)

<a id="w-56ed7e371b93aeb3"></a> **`ld_nc_L1_evict_first_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_first.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1517)

<a id="w-09e40f2b3cabda0d"></a> **`ld_nc_L1_evict_last`** 选择 `ld.global.nc.L1::evict_last.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1529)

<a id="w-f5b32e3b5ab3ee8b"></a> **`ld_nc_L1_evict_last_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1540)

<a id="w-6b56cb4748aa0123"></a> **`ld_nc_L1_evict_last`** 选择 `ld.global.nc.L1::evict_last.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1551)

<a id="w-977a93a101f47914"></a> **`ld_nc_L1_evict_last_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1562)

<a id="w-7c9e4f94d4972c36"></a> **`ld_nc_L1_evict_last`** 选择 `ld.global.nc.L1::evict_last.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1573)

<a id="w-045f419ed05e7159"></a> **`ld_nc_L1_evict_last_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1584)

<a id="w-e383bfa4d8c3e343"></a> **`ld_nc_L1_evict_last`** 选择 `ld.global.nc.L1::evict_last.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1595)

<a id="w-9151efdee8d5cc31"></a> **`ld_nc_L1_evict_last_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1606)

<a id="w-c1495bf60b27a005"></a> **`ld_nc_L1_evict_last`** 选择 `ld.global.nc.L1::evict_last.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1617)

<a id="w-b4753bb30add6b34"></a> **`ld_nc_L1_evict_last_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1628)

<a id="w-98132588dde30015"></a> **`ld_nc_L1_evict_last`** 选择 `ld.global.nc.L1::evict_last.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1639)

<a id="w-f85ef2a88b000376"></a> **`ld_nc_L1_evict_last_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1650)

<a id="w-43130c03bd0d7e5e"></a> **`ld_nc_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1662)

<a id="w-52b9c4193e9ac859"></a> **`ld_nc_L1_evict_last_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1674)

<a id="w-32b1a3ff0b13826d"></a> **`ld_nc_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1686)

<a id="w-b07c7a45e0b205dd"></a> **`ld_nc_L1_evict_last_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1698)

<a id="w-3defd2038032d29a"></a> **`ld_nc_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1710)

<a id="w-2a03f7db1a6e5767"></a> **`ld_nc_L1_evict_last_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1722)

<a id="w-f6047f80c3b9303c"></a> **`ld_nc_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1734)

<a id="w-572ab271c342c75f"></a> **`ld_nc_L1_evict_last_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1746)

<a id="w-8d69ca4378297b7b"></a> **`ld_nc_L1_evict_last_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1758)

<a id="w-526ed756ee3fda9e"></a> **`ld_nc_L1_evict_last_L2_cache_hint`** 选择 `ld.global.nc.L1::evict_last.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1770)

<a id="w-9133282b26ad94d1"></a> **`ld_nc_L1_no_allocate`** 选择 `ld.global.nc.L1::no_allocate.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1782)

<a id="w-14d267e85a2fa676"></a> **`ld_nc_L1_no_allocate_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1793)

<a id="w-a4fae33bcde14c4a"></a> **`ld_nc_L1_no_allocate`** 选择 `ld.global.nc.L1::no_allocate.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1804)

<a id="w-7fc2c598f626a762"></a> **`ld_nc_L1_no_allocate_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1815)

<a id="w-a0db99773dae3287"></a> **`ld_nc_L1_no_allocate`** 选择 `ld.global.nc.L1::no_allocate.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1826)

<a id="w-ee76d6fd785e1b11"></a> **`ld_nc_L1_no_allocate_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1837)

<a id="w-a52966c4dab4b7f3"></a> **`ld_nc_L1_no_allocate`** 选择 `ld.global.nc.L1::no_allocate.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1848)

<a id="w-d4d1daa5e42ff56e"></a> **`ld_nc_L1_no_allocate_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1859)

<a id="w-85064daf24b90d6e"></a> **`ld_nc_L1_no_allocate`** 选择 `ld.global.nc.L1::no_allocate.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1870)

<a id="w-9d3ae32f4d1e87ef"></a> **`ld_nc_L1_no_allocate_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1881)

<a id="w-035acfa5ad43aa8c"></a> **`ld_nc_L1_no_allocate`** 选择 `ld.global.nc.L1::no_allocate.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1892)

<a id="w-c1246b3c2d035bfa"></a> **`ld_nc_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1903)

<a id="w-418830f3ee95c6a9"></a> **`ld_nc_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b8`。 编译期标签 `space_global`。 数据或立即数 `const B8* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1915)

<a id="w-8ba7e3ace15ac415"></a> **`ld_nc_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1927)

<a id="w-39f769f9f52a33aa"></a> **`ld_nc_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b16`。 编译期标签 `space_global`。 数据或立即数 `const B16* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1939)

<a id="w-3aa9c2744ebd36d4"></a> **`ld_nc_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1951)

<a id="w-74492389467066fb"></a> **`ld_nc_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b32`。 编译期标签 `space_global`。 数据或立即数 `const B32* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1963)

<a id="w-a9d3035624c3f39d"></a> **`ld_nc_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1975)

<a id="w-0279b789b0f53681"></a> **`ld_nc_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b64`。 编译期标签 `space_global`。 数据或立即数 `const B64* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1987)

<a id="w-68133840b9806d9f"></a> **`ld_nc_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L1999)

<a id="w-169659a1d6b2af7a"></a> **`ld_nc_L1_no_allocate_L2_cache_hint_L2_256B`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b128`。 编译期标签 `space_global`。 数据或立即数 `const B128* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L2011)

<a id="w-f6fdd5ad4ddc2a90"></a> **`ld_nc_L1_no_allocate_L2_cache_hint`** 选择 `ld.global.nc.L1::no_allocate.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `const B256* addr`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/ld.rst#L2023)

[返回ld 专题](instruction-wrappers.md#ld) · [GPU Wiki 目录](../../README.md)
