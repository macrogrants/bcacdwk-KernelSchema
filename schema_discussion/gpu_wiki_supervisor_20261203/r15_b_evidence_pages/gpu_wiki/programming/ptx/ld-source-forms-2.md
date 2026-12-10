# ld · 精确指令变体（2）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-ld-global-l1-evict-last-b8-29c495e"></a> **`ld.global.L1::evict_last.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1407)

<a id="form-ld-global-l1-evict-last-v4-b64-773b417"></a> **`ld.global.L1::evict_last.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1699)

<a id="form-ld-global-l1-no-allocate-l2-256b-b128-b2efb03"></a> **`ld.global.L1::no_allocate.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2358)

<a id="form-ld-global-l1-no-allocate-l2-256b-b16-79e92ec"></a> **`ld.global.L1::no_allocate.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2183)

<a id="form-ld-global-l1-no-allocate-l2-256b-b32-5ed0294"></a> **`ld.global.L1::no_allocate.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2239)

<a id="form-ld-global-l1-no-allocate-l2-256b-b64-7798fcb"></a> **`ld.global.L1::no_allocate.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2295)

<a id="form-ld-global-l1-no-allocate-l2-256b-b8-c0839ba"></a> **`ld.global.L1::no_allocate.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2127)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-l2-256b-b128-f833018"></a> **`ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2725)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-l2-256b-b16-acbb906"></a> **`ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2523)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-l2-256b-b32-9e1ceb9"></a> **`ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2589)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-l2-256b-b64-63b1ace"></a> **`ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2655)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-l2-256b-b8-b9ad8a1"></a> **`ld.global.L1::no_allocate.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2457)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-b128-d27650d"></a> **`ld.global.L1::no_allocate.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2689)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-b16-003d619"></a> **`ld.global.L1::no_allocate.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2490)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-b32-3dccb76"></a> **`ld.global.L1::no_allocate.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2556)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-b64-7a06560"></a> **`ld.global.L1::no_allocate.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2622)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-b8-deaeace"></a> **`ld.global.L1::no_allocate.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2424)

<a id="form-ld-global-l1-no-allocate-l2-cache-hint-v4-b64-abb981e"></a> **`ld.global.L1::no_allocate.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2760)

<a id="form-ld-global-l1-no-allocate-b128-ae3dd93"></a> **`ld.global.L1::no_allocate.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2324)

<a id="form-ld-global-l1-no-allocate-b16-97231ea"></a> **`ld.global.L1::no_allocate.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2155)

<a id="form-ld-global-l1-no-allocate-b32-cc82e1e"></a> **`ld.global.L1::no_allocate.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2211)

<a id="form-ld-global-l1-no-allocate-b64-407a629"></a> **`ld.global.L1::no_allocate.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2267)

<a id="form-ld-global-l1-no-allocate-b8-3fb0705"></a> **`ld.global.L1::no_allocate.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2099)

<a id="form-ld-global-l1-no-allocate-v4-b64-ce74813"></a> **`ld.global.L1::no_allocate.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2391)

<a id="form-ld-global-l1-no-allocate-v8-f32-6958d68"></a> **`ld.global.L1::no_allocate.v8.f32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L61)

<a id="form-ld-global-l2-128b-u16-0000ba0"></a> **`ld.global.L2::128B.u16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L304)

<a id="form-ld-global-l2-128b-u32-f1627aa"></a> **`ld.global.L2::128B.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L258)

<a id="form-ld-global-l2-128b-v2-u32-0357ae9"></a> **`ld.global.L2::128B.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L211)

<a id="form-ld-global-l2-128b-v4-u32-f8b5fbd"></a> **`ld.global.L2::128B.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L98)

<a id="form-ld-global-l2-256b-b128-f65576d"></a> **`ld.global.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L282)

<a id="form-ld-global-l2-256b-b16-65f54bf"></a> **`ld.global.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L107)

<a id="form-ld-global-l2-256b-b32-e09f57d"></a> **`ld.global.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L163)

<a id="form-ld-global-l2-256b-b64-bba1c2c"></a> **`ld.global.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L219)

<a id="form-ld-global-l2-256b-b8-090a6fb"></a> **`ld.global.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L51)

<a id="form-ld-global-l2-256b-v4-s64-90aa353"></a> **`ld.global.L2::256B.v4.s64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 s64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L253)

<a id="form-ld-global-l2-cache-hint-l2-256b-b128-3577a88"></a> **`ld.global.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L649)

<a id="form-ld-global-l2-cache-hint-l2-256b-b16-acf29c8"></a> **`ld.global.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L447)

<a id="form-ld-global-l2-cache-hint-l2-256b-b32-663ac7e"></a> **`ld.global.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L513)

<a id="form-ld-global-l2-cache-hint-l2-256b-b64-16f5da4"></a> **`ld.global.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L579)

<a id="form-ld-global-l2-cache-hint-l2-256b-b8-c8c3c59"></a> **`ld.global.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L381)

<a id="form-ld-global-l2-cache-hint-b128-a0843b8"></a> **`ld.global.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L613)

<a id="form-ld-global-l2-cache-hint-b16-7e7c10d"></a> **`ld.global.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L414)

<a id="form-ld-global-l2-cache-hint-b32-d6f4634"></a> **`ld.global.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L480)

<a id="form-ld-global-l2-cache-hint-b64-cad332e"></a> **`ld.global.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L546)

<a id="form-ld-global-l2-cache-hint-b8-d301488"></a> **`ld.global.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L348)

<a id="form-ld-global-l2-cache-hint-v4-b64-ec29970"></a> **`ld.global.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L684)

<a id="form-ld-global-acquire-gpu-b32-3c44c25"></a> **`ld.global.acquire.gpu.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L104)

<a id="form-ld-global-acquire-sys-b32-b15aff4"></a> **`ld.global.acquire.sys.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L267)

<a id="form-ld-global-b128-7e92b9f"></a> **`ld.global.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L248)

<a id="form-ld-global-b16-512e53c"></a> **`ld.global.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L79)

<a id="form-ld-global-b32-1cdf5f0"></a> **`ld.global.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L135)

<a id="form-ld-global-b64-1dc6334"></a> **`ld.global.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L191)

<a id="form-ld-global-b8-f830a97"></a> **`ld.global.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L23)

<a id="form-ld-global-cg-b32-f9c5dfa"></a> **`ld.global.cg.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/semaphore.h#L78)

<a id="form-ld-global-cs-b16-891e502"></a> **`ld.global.cs.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L465)

<a id="form-ld-global-cs-b32-28a8077"></a> **`ld.global.cs.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L481)

<a id="form-ld-global-cs-v2-b32-38b523e"></a> **`ld.global.cs.v2.b32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L490)

<a id="form-ld-global-lu-u16-3adfd9b"></a> **`ld.global.lu.u16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L328)

<a id="form-ld-global-lu-u32-4793377"></a> **`ld.global.lu.u32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L282)

<a id="form-ld-global-lu-v2-u32-94350a1"></a> **`ld.global.lu.v2.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L236)

<a id="form-ld-global-lu-v4-u32-5825b1a"></a> **`ld.global.lu.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L134)

<a id="form-ld-global-nc-l1-d591351"></a> **`ld.global.nc.L1::`**。从指定地址空间读到寄存器。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/dequant.h#L60)

<a id="form-ld-global-nc-l1-evict-first-l2-256b-b128-7bb954d"></a> **`ld.global.nc.L1::evict_first.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3742)

<a id="form-ld-global-nc-l1-evict-first-l2-256b-b16-8c55acd"></a> **`ld.global.nc.L1::evict_first.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3567)

<a id="form-ld-global-nc-l1-evict-first-l2-256b-b32-21791a5"></a> **`ld.global.nc.L1::evict_first.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3623)

<a id="form-ld-global-nc-l1-evict-first-l2-256b-b64-2b768d1"></a> **`ld.global.nc.L1::evict_first.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3679)

<a id="form-ld-global-nc-l1-evict-first-l2-256b-b8-c1b758a"></a> **`ld.global.nc.L1::evict_first.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3511)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-l2-256b-b128-2f18204"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4109)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-l2-256b-b16-a7984a6"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3907)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-l2-256b-b32-4e20e4c"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3973)

[返回ld 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
