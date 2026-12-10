# tcgen05 · 精确指令变体（5）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-tcgen05-mma-cta-group-2-kind-f16-7defdd0"></a> **`tcgen05.mma.cta_group::2.kind::f16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L576)

<a id="form-tcgen05-mma-cta-group-2-kind-f8f6f4-6e42dd3"></a> **`tcgen05.mma.cta_group::2.kind::f8f6f4`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1361)

<a id="form-tcgen05-mma-cta-group-2-kind-i8-f87b1b5"></a> **`tcgen05.mma.cta_group::2.kind::i8`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1114)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-block32-b2c9563"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1815)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-block32-collector-a-discard-a250ae5"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.block32.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5946)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-block32-collector-a-fill-d6401d6"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.block32.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2886)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-block32-collector-a-lastuse-3d482d9"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.block32.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4926)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-block32-collector-a-use-4bdba61"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.block32.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3906)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-scale-vec-2x-7d86de4"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.scale_vec::2X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1817)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-scale-vec-2x-collector-a-discard-219c30e"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.scale_vec::2X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5632)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-scale-vec-2x-collector-a-fill-30f84c9"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.scale_vec::2X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2572)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-scale-vec-2x-collector-a-lastuse-0e08051"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.scale_vec::2X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4612)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4-block-scale-scale-vec-2x-collector-a-use-308701e"></a> **`tcgen05.mma.cta_group::2.kind::mxf4.block_scale.scale_vec::2X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3592)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block16-6cc3767"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1794)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block16-collector-a-discard-6d0f81e"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block16.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5829)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block16-collector-a-fill-4b3044a"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block16.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2769)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block16-collector-a-lastuse-c231dab"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block16.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4809)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block16-collector-a-use-71113af"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block16.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3789)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block32-e4fbf51"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L2023)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block32-collector-a-discard-c685323"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block32.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5982)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block32-collector-a-fill-444b5ad"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block32.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2922)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block32-collector-a-lastuse-e52e9d7"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block32.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4962)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-block32-collector-a-use-3640d21"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.block32.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3942)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-2x-f06a9b5"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::2X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L2025)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-discard-fcf6e03"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5668)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-fill-9fa4e3b"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2608)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-lastuse-5b9b595"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4648)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-use-a1d53c1"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3628)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-4x-5f104fc"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::4X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1796)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-discard-c4a4abc"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5748)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-fill-254fae3"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2688)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-lastuse-227d8a3"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4728)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-use-d0226b1"></a> **`tcgen05.mma.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3708)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-35cd9ca"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1566)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-block32-9e6981b"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1834)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-block32-collector-a-discard-1dac499"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.block32.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5910)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-block32-collector-a-fill-01491f4"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.block32.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2850)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-block32-collector-a-lastuse-4c03256"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.block32.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4890)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-block32-collector-a-use-4f96e53"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.block32.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3870)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-scale-vec-1x-c95b776"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.scale_vec::1X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1476)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-discard-cc5c855"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5552)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-fill-a19b374"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2492)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-lastuse-be9e46e"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4532)

<a id="form-tcgen05-mma-cta-group-2-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-use-abf25eb"></a> **`tcgen05.mma.cta_group::2.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3512)

<a id="form-tcgen05-mma-cta-group-2-kind-tf32-cba4116"></a> **`tcgen05.mma.cta_group::2.kind::tf32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L536)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-f16-8b0f754"></a> **`tcgen05.mma.sp.cta_group::1.kind::f16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L497)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-f8f6f4-70dc693"></a> **`tcgen05.mma.sp.cta_group::1.kind::f8f6f4`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1405)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-i8-ed62088"></a> **`tcgen05.mma.sp.cta_group::1.kind::i8`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1075)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-mxf4-block-scale-block32-c45ebba"></a> **`tcgen05.mma.sp.cta_group::1.kind::mxf4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1745)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-mxf4-block-scale-scale-vec-2x-b5334b5"></a> **`tcgen05.mma.sp.cta_group::1.kind::mxf4.block_scale.scale_vec::2X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1747)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-mxf4nvf4-block-scale-block16-ecc35c3"></a> **`tcgen05.mma.sp.cta_group::1.kind::mxf4nvf4.block_scale.block16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 16 个沿 K 的元素；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1723)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-4x-ae4051d"></a> **`tcgen05.mma.sp.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::4X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1725)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-mxf8f6f4-block-scale-91310cc"></a> **`tcgen05.mma.sp.cta_group::1.kind::mxf8f6f4.block_scale`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1448)

<a id="form-tcgen05-mma-sp-cta-group-1-kind-tf32-01d6f5d"></a> **`tcgen05.mma.sp.cta_group::1.kind::tf32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L456)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-f16-b94f217"></a> **`tcgen05.mma.sp.cta_group::2.kind::f16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L952)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-f8f6f4-c2dfe07"></a> **`tcgen05.mma.sp.cta_group::2.kind::f8f6f4`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1606)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-i8-3094192"></a> **`tcgen05.mma.sp.cta_group::2.kind::i8`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1197)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-mxf4-block-scale-block32-637681a"></a> **`tcgen05.mma.sp.cta_group::2.kind::mxf4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 32 个沿 K 的元素；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1886)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-mxf4-block-scale-scale-vec-2x-6074aeb"></a> **`tcgen05.mma.sp.cta_group::2.kind::mxf4.block_scale.scale_vec::2X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1888)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-mxf4nvf4-block-scale-block16-97729f5"></a> **`tcgen05.mma.sp.cta_group::2.kind::mxf4nvf4.block_scale.block16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；每个 scale 对应 16 个沿 K 的元素；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1864)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-mxf4nvf4-block-scale-scale-vec-4x-49be93e"></a> **`tcgen05.mma.sp.cta_group::2.kind::mxf4nvf4.block_scale.scale_vec::4X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1866)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-mxf8f6f4-block-scale-6abe6d1"></a> **`tcgen05.mma.sp.cta_group::2.kind::mxf8f6f4.block_scale`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1526)

<a id="form-tcgen05-mma-sp-cta-group-2-kind-tf32-ca6a01d"></a> **`tcgen05.mma.sp.cta_group::2.kind::tf32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 2 个 CTA；稀疏矩阵变体需配套元数据。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L911)

<a id="form-tcgen05-mma-ws-cta-group-1-kind-f16-f710c0a"></a> **`tcgen05.mma.ws.cta_group::1.kind::f16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/tcgen05.cuh#L153)

<a id="form-tcgen05-mma-ws-cta-group-1-kind-f16-collector-b0-discard-6fbabe3"></a> **`tcgen05.mma.ws.cta_group::1.kind::f16.collector::b0::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1306)

<a id="form-tcgen05-mma-ws-cta-group-1-kind-f16-collector-b0-fill-886b500"></a> **`tcgen05.mma.ws.cta_group::1.kind::f16.collector::b0::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L46)

<a id="form-tcgen05-mma-ws-cta-group-1-kind-f16-collector-b0-lastuse-6813577"></a> **`tcgen05.mma.ws.cta_group::1.kind::f16.collector::b0::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L886)

<a id="form-tcgen05-mma-ws-cta-group-1-kind-f16-collector-b0-use-f8ad596"></a> **`tcgen05.mma.ws.cta_group::1.kind::f16.collector::b0::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L466)

<a id="form-tcgen05-mma-ws-cta-group-1-kind-f16-collector-b1-discard-611a7b6"></a> **`tcgen05.mma.ws.cta_group::1.kind::f16.collector::b1::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2986)

<a id="form-tcgen05-mma-ws-cta-group-1-kind-f16-collector-b1-fill-5c2f926"></a> **`tcgen05.mma.ws.cta_group::1.kind::f16.collector::b1::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1726)

[返回tcgen05 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
