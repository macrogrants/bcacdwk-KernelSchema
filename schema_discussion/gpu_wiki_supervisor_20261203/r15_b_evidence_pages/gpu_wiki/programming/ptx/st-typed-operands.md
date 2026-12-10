# st · 如何按操作数和 ISA 选择重载

显式 store 按地址空间、策略、大小写入；cache hint 不提供额外正确性同步。 CCCL 固定修订 87686768，按实际 operand 选择重载。标注的 ISA 码来自此版生成头和文档；函数指针测试检查实例化，选择的编译目标另需通过对应 ptxas。

<a id="w-335be23a5da9eab3"></a> **`st`** 选择 `st.global.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L11)

<a id="w-63ab50eb694dc01f"></a> **`st`** 选择 `st.global.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L23)

<a id="w-ee48e5b6d6d85d1f"></a> **`st`** 选择 `st.global.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L35)

<a id="w-0ea9e2bef4d6a705"></a> **`st`** 选择 `st.global.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L47)

<a id="w-e6bf6056206929fe"></a> **`st`** 选择 `st.global.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L59)

<a id="w-e43ad2a832a9df57"></a> **`st`** 选择 `st.global.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L71)

<a id="w-02f9c1bb32435620"></a> **`st_L2_cache_hint`** 选择 `st.global.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L83)

<a id="w-33290f4e39b4880d"></a> **`st_L2_cache_hint`** 选择 `st.global.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L96)

<a id="w-50544a7228ae9ccb"></a> **`st_L2_cache_hint`** 选择 `st.global.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L109)

<a id="w-9388ac33c41af9bb"></a> **`st_L2_cache_hint`** 选择 `st.global.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L122)

<a id="w-391c988bdce62f8d"></a> **`st_L2_cache_hint`** 选择 `st.global.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L135)

<a id="w-79e2983e67d0d461"></a> **`st_L2_cache_hint`** 选择 `st.global.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L148)

<a id="w-bdf7c05f361d4b91"></a> **`st_L1_evict_first`** 选择 `st.global.L1::evict_first.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L161)

<a id="w-f295d57585f700bf"></a> **`st_L1_evict_first`** 选择 `st.global.L1::evict_first.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L173)

<a id="w-f3a4ed29cf6332d3"></a> **`st_L1_evict_first`** 选择 `st.global.L1::evict_first.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L185)

<a id="w-26cb86341090e9e3"></a> **`st_L1_evict_first`** 选择 `st.global.L1::evict_first.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L197)

<a id="w-9bef2007c322d779"></a> **`st_L1_evict_first`** 选择 `st.global.L1::evict_first.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L209)

<a id="w-a87fc7c48edea04e"></a> **`st_L1_evict_first`** 选择 `st.global.L1::evict_first.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L221)

<a id="w-039904af48c531d0"></a> **`st_L1_evict_first_L2_cache_hint`** 选择 `st.global.L1::evict_first.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L233)

<a id="w-adca9172c1382d53"></a> **`st_L1_evict_first_L2_cache_hint`** 选择 `st.global.L1::evict_first.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L246)

<a id="w-6f435c2c20c49bd5"></a> **`st_L1_evict_first_L2_cache_hint`** 选择 `st.global.L1::evict_first.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L259)

<a id="w-32d9a05cb99a0a28"></a> **`st_L1_evict_first_L2_cache_hint`** 选择 `st.global.L1::evict_first.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L272)

<a id="w-4a2571bb83c90afd"></a> **`st_L1_evict_first_L2_cache_hint`** 选择 `st.global.L1::evict_first.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L285)

<a id="w-af77623709cfd65a"></a> **`st_L1_evict_first_L2_cache_hint`** 选择 `st.global.L1::evict_first.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L298)

<a id="w-66c1745ee1dbe14d"></a> **`st_L1_evict_last`** 选择 `st.global.L1::evict_last.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L311)

<a id="w-b773523df173acc0"></a> **`st_L1_evict_last`** 选择 `st.global.L1::evict_last.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L323)

<a id="w-23d0306a2c4798fa"></a> **`st_L1_evict_last`** 选择 `st.global.L1::evict_last.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L335)

<a id="w-8581260b436fabd1"></a> **`st_L1_evict_last`** 选择 `st.global.L1::evict_last.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L347)

<a id="w-943c476fece53e27"></a> **`st_L1_evict_last`** 选择 `st.global.L1::evict_last.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L359)

<a id="w-fc130397d09293eb"></a> **`st_L1_evict_last`** 选择 `st.global.L1::evict_last.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L371)

<a id="w-e083d1973a9d9a87"></a> **`st_L1_evict_last_L2_cache_hint`** 选择 `st.global.L1::evict_last.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L383)

<a id="w-4dfd07a6632d2d27"></a> **`st_L1_evict_last_L2_cache_hint`** 选择 `st.global.L1::evict_last.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L396)

<a id="w-d8abc5d7c79e520d"></a> **`st_L1_evict_last_L2_cache_hint`** 选择 `st.global.L1::evict_last.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L409)

<a id="w-6044927a5aeb3775"></a> **`st_L1_evict_last_L2_cache_hint`** 选择 `st.global.L1::evict_last.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L422)

<a id="w-48a5e6882051e696"></a> **`st_L1_evict_last_L2_cache_hint`** 选择 `st.global.L1::evict_last.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L435)

<a id="w-e26eac11f0055c83"></a> **`st_L1_evict_last_L2_cache_hint`** 选择 `st.global.L1::evict_last.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L448)

<a id="w-21851e4ef5063aad"></a> **`st_L1_no_allocate`** 选择 `st.global.L1::no_allocate.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L461)

<a id="w-ad3c06d0e710976f"></a> **`st_L1_no_allocate`** 选择 `st.global.L1::no_allocate.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L473)

<a id="w-e54298e11735b055"></a> **`st_L1_no_allocate`** 选择 `st.global.L1::no_allocate.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L485)

<a id="w-41ca1dc67c7bbfd4"></a> **`st_L1_no_allocate`** 选择 `st.global.L1::no_allocate.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L497)

<a id="w-055a035f1a227f56"></a> **`st_L1_no_allocate`** 选择 `st.global.L1::no_allocate.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L509)

<a id="w-4eb0c1a0aa7d3020"></a> **`st_L1_no_allocate`** 选择 `st.global.L1::no_allocate.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L521)

<a id="w-47b0259b8cb5a949"></a> **`st_L1_no_allocate_L2_cache_hint`** 选择 `st.global.L1::no_allocate.L2::cache_hint.b8`。 编译期标签 `space_global`。 数据或立即数 `B8* addr`, `B8 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L533)

<a id="w-a578a838dddddc2a"></a> **`st_L1_no_allocate_L2_cache_hint`** 选择 `st.global.L1::no_allocate.L2::cache_hint.b16`。 编译期标签 `space_global`。 数据或立即数 `B16* addr`, `B16 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L546)

<a id="w-8b0ee1819e519d78"></a> **`st_L1_no_allocate_L2_cache_hint`** 选择 `st.global.L1::no_allocate.L2::cache_hint.b32`。 编译期标签 `space_global`。 数据或立即数 `B32* addr`, `B32 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L559)

<a id="w-d9b8b80e8807aa2f"></a> **`st_L1_no_allocate_L2_cache_hint`** 选择 `st.global.L1::no_allocate.L2::cache_hint.b64`。 编译期标签 `space_global`。 数据或立即数 `B64* addr`, `B64 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 7.4，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L572)

<a id="w-c132eeb97f70bbd4"></a> **`st_L1_no_allocate_L2_cache_hint`** 选择 `st.global.L1::no_allocate.L2::cache_hint.b128`。 编译期标签 `space_global`。 数据或立即数 `B128* addr`, `B128 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L585)

<a id="w-8c7c74a60df816ad"></a> **`st_L1_no_allocate_L2_cache_hint`** 选择 `st.global.L1::no_allocate.L2::cache_hint.v4.b64`。 编译期标签 `space_global`。 数据或立即数 `B256* addr`, `B256 src`, `uint64_t cache_policy`。 该版生成文档给出 PTX ISA 8.8，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st.rst#L598)

[返回st 专题](instruction-wrappers.md#st) · [GPU Wiki 目录](../../README.md)
