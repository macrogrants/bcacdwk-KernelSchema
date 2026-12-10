# ld · 精确指令变体（3）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-l2-256b-b64-8930b57"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4039)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-l2-256b-b8-02d6e80"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3841)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-b128-de88f27"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4073)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-b16-c5437b6"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3874)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-b32-0842e51"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3940)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-b64-22d9104"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4006)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-b8-89d9bb1"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3808)

<a id="form-ld-global-nc-l1-evict-first-l2-cache-hint-v4-b64-d676a1a"></a> **`ld.global.nc.L1::evict_first.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4144)

<a id="form-ld-global-nc-l1-evict-first-b128-bfa8002"></a> **`ld.global.nc.L1::evict_first.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3708)

<a id="form-ld-global-nc-l1-evict-first-b16-389d628"></a> **`ld.global.nc.L1::evict_first.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3539)

<a id="form-ld-global-nc-l1-evict-first-b32-e7864c0"></a> **`ld.global.nc.L1::evict_first.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3595)

<a id="form-ld-global-nc-l1-evict-first-b64-e30cc02"></a> **`ld.global.nc.L1::evict_first.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3651)

<a id="form-ld-global-nc-l1-evict-first-b8-4597115"></a> **`ld.global.nc.L1::evict_first.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3483)

<a id="form-ld-global-nc-l1-evict-first-v4-b64-7ae5564"></a> **`ld.global.nc.L1::evict_first.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3775)

<a id="form-ld-global-nc-l1-evict-last-l2-256b-b128-4de8f14"></a> **`ld.global.nc.L1::evict_last.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4434)

<a id="form-ld-global-nc-l1-evict-last-l2-256b-b16-2bc71fe"></a> **`ld.global.nc.L1::evict_last.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4259)

<a id="form-ld-global-nc-l1-evict-last-l2-256b-b32-aa0fb38"></a> **`ld.global.nc.L1::evict_last.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4315)

<a id="form-ld-global-nc-l1-evict-last-l2-256b-b64-e7c0620"></a> **`ld.global.nc.L1::evict_last.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4371)

<a id="form-ld-global-nc-l1-evict-last-l2-256b-b8-ecd9dfc"></a> **`ld.global.nc.L1::evict_last.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4203)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-l2-256b-b128-5db7742"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4801)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-l2-256b-b16-042afa5"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4599)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-l2-256b-b32-73fff94"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L266)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-l2-256b-b64-e5dc4db"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4731)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-l2-256b-b8-fb7c77f"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4533)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-b128-d198389"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4765)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-b16-3b16add"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4566)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-b32-be7b1b6"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4632)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-b64-3ae3777"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4698)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-b8-4e9e9a3"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4500)

<a id="form-ld-global-nc-l1-evict-last-l2-cache-hint-v4-b64-5dbbd94"></a> **`ld.global.nc.L1::evict_last.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4836)

<a id="form-ld-global-nc-l1-evict-last-b128-1f8fa7c"></a> **`ld.global.nc.L1::evict_last.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4400)

<a id="form-ld-global-nc-l1-evict-last-b16-cd01cb9"></a> **`ld.global.nc.L1::evict_last.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4231)

<a id="form-ld-global-nc-l1-evict-last-b32-3c53262"></a> **`ld.global.nc.L1::evict_last.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4287)

<a id="form-ld-global-nc-l1-evict-last-b64-a22398b"></a> **`ld.global.nc.L1::evict_last.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4343)

<a id="form-ld-global-nc-l1-evict-last-b8-0c69711"></a> **`ld.global.nc.L1::evict_last.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4175)

<a id="form-ld-global-nc-l1-evict-last-v4-b64-f438ec6"></a> **`ld.global.nc.L1::evict_last.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4467)

<a id="form-ld-global-nc-l1-evict-normal-l2-evict-normal-l2-256b-v8-s32-2fb7ea7"></a> **`ld.global.nc.L1::evict_normal.L2::evict_normal.L2::256B.v8.s32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L23)

<a id="form-ld-global-nc-l1-no-allocate-l2-256b-f95c044"></a> **`ld.global.nc.L1::no_allocate.L2::256B`**。从指定地址空间读到寄存器。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L180)

<a id="form-ld-global-nc-l1-no-allocate-l2-256b-b128-ecf3277"></a> **`ld.global.nc.L1::no_allocate.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5126)

<a id="form-ld-global-nc-l1-no-allocate-l2-256b-b16-4885957"></a> **`ld.global.nc.L1::no_allocate.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4951)

<a id="form-ld-global-nc-l1-no-allocate-l2-256b-b32-e324761"></a> **`ld.global.nc.L1::no_allocate.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5007)

<a id="form-ld-global-nc-l1-no-allocate-l2-256b-b64-effbdd5"></a> **`ld.global.nc.L1::no_allocate.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5063)

<a id="form-ld-global-nc-l1-no-allocate-l2-256b-b8-f05498f"></a> **`ld.global.nc.L1::no_allocate.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4895)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-l2-256b-b128-65958c1"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5493)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-l2-256b-b16-a19642e"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5291)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-l2-256b-b32-c85a9b9"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5357)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-l2-256b-b64-b613df9"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5423)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-l2-256b-b8-ae70197"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5225)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-b128-4116d5a"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5457)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-b16-32fbee7"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5258)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-b32-6b492bb"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5324)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-b64-f01230e"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5390)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-b8-27b368f"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5192)

<a id="form-ld-global-nc-l1-no-allocate-l2-cache-hint-v4-b64-8ced7c1"></a> **`ld.global.nc.L1::no_allocate.L2::cache_hint.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5528)

<a id="form-ld-global-nc-l1-no-allocate-b128-49bd796"></a> **`ld.global.nc.L1::no_allocate.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5092)

<a id="form-ld-global-nc-l1-no-allocate-b16-f9e4120"></a> **`ld.global.nc.L1::no_allocate.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4923)

<a id="form-ld-global-nc-l1-no-allocate-b32-7db149f"></a> **`ld.global.nc.L1::no_allocate.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4979)

<a id="form-ld-global-nc-l1-no-allocate-b64-ad7162c"></a> **`ld.global.nc.L1::no_allocate.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5035)

<a id="form-ld-global-nc-l1-no-allocate-b8-5eb98f5"></a> **`ld.global.nc.L1::no_allocate.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4867)

<a id="form-ld-global-nc-l1-no-allocate-v4-b64-85087a7"></a> **`ld.global.nc.L1::no_allocate.v4.b64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5159)

<a id="form-ld-global-nc-l2-256b-b128-0a39f8a"></a> **`ld.global.nc.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3050)

<a id="form-ld-global-nc-l2-256b-b16-49e58e4"></a> **`ld.global.nc.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2875)

<a id="form-ld-global-nc-l2-256b-b32-644345c"></a> **`ld.global.nc.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2931)

<a id="form-ld-global-nc-l2-256b-b64-9dd4992"></a> **`ld.global.nc.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2987)

<a id="form-ld-global-nc-l2-256b-b8-f473ed1"></a> **`ld.global.nc.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2819)

<a id="form-ld-global-nc-l2-cache-hint-l2-256b-b128-1a34172"></a> **`ld.global.nc.L2::cache_hint.L2::256B.b128`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3417)

<a id="form-ld-global-nc-l2-cache-hint-l2-256b-b16-a51fbc7"></a> **`ld.global.nc.L2::cache_hint.L2::256B.b16`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3215)

<a id="form-ld-global-nc-l2-cache-hint-l2-256b-b32-23c763f"></a> **`ld.global.nc.L2::cache_hint.L2::256B.b32`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3281)

<a id="form-ld-global-nc-l2-cache-hint-l2-256b-b64-ff6afde"></a> **`ld.global.nc.L2::cache_hint.L2::256B.b64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3347)

<a id="form-ld-global-nc-l2-cache-hint-l2-256b-b8-04b2fb9"></a> **`ld.global.nc.L2::cache_hint.L2::256B.b8`**。从指定地址空间读到寄存器。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3149)

[返回ld 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
