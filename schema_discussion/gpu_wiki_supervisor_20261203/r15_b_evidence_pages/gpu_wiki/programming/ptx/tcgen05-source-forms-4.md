# tcgen05 · 精确指令变体（4）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-tcgen05-ld-sync-aligned-16x64b-x2-pack-16b-b32-56e8e31"></a> **`tcgen05.ld.sync.aligned.16x64b.x2.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2008)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x32-b32-9f95181"></a> **`tcgen05.ld.sync.aligned.16x64b.x32.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2207)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x32-pack-16b-b32-49c635d"></a> **`tcgen05.ld.sync.aligned.16x64b.x32.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2252)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x4-b32-f32cbd9"></a> **`tcgen05.ld.sync.aligned.16x64b.x4.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2032)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x4-pack-16b-b32-4c43a3d"></a> **`tcgen05.ld.sync.aligned.16x64b.x4.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2056)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x64-b32-af06892"></a> **`tcgen05.ld.sync.aligned.16x64b.x64.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2305)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x64-pack-16b-b32-dd49c8e"></a> **`tcgen05.ld.sync.aligned.16x64b.x64.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2374)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x8-b32-9ac490c"></a> **`tcgen05.ld.sync.aligned.16x64b.x8.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2081)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x8-pack-16b-b32-9a52980"></a> **`tcgen05.ld.sync.aligned.16x64b.x8.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2108)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x1-b32-b4b0cb9"></a> **`tcgen05.ld.sync.aligned.32x32b.x1.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3388)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x1-pack-16b-b32-8063282"></a> **`tcgen05.ld.sync.aligned.32x32b.x1.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3412)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x128-b32-f7723fd"></a> **`tcgen05.ld.sync.aligned.32x32b.x128.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3911)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x128-pack-16b-b32-8aef657"></a> **`tcgen05.ld.sync.aligned.32x32b.x128.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4028)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x16-b32-7d09d9e"></a> **`tcgen05.ld.sync.aligned.32x32b.x16.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3589)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x16-pack-16b-b32-2379dc4"></a> **`tcgen05.ld.sync.aligned.32x32b.x16.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3622)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x2-b32-41937c0"></a> **`tcgen05.ld.sync.aligned.32x32b.x2.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3436)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x2-pack-16b-b32-f80c75f"></a> **`tcgen05.ld.sync.aligned.32x32b.x2.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3460)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x32-b32-8f05802"></a> **`tcgen05.ld.sync.aligned.32x32b.x32.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3659)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x32-pack-16b-b32-f8c0f52"></a> **`tcgen05.ld.sync.aligned.32x32b.x32.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3704)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x4-b32-a43e663"></a> **`tcgen05.ld.sync.aligned.32x32b.x4.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3484)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x4-pack-16b-b32-1b807c6"></a> **`tcgen05.ld.sync.aligned.32x32b.x4.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3508)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x64-b32-8e74eb8"></a> **`tcgen05.ld.sync.aligned.32x32b.x64.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3757)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x64-pack-16b-b32-1c661ac"></a> **`tcgen05.ld.sync.aligned.32x32b.x64.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3826)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x8-b32-4e29cf9"></a> **`tcgen05.ld.sync.aligned.32x32b.x8.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3533)

<a id="form-tcgen05-ld-sync-aligned-32x32b-x8-pack-16b-b32-10cb4e8"></a> **`tcgen05.ld.sync.aligned.32x32b.x8.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3560)

<a id="form-tcgen05-mma-cta-group-1-kind-f16-bdc5ca4"></a> **`tcgen05.mma.cta_group::1.kind::f16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L111)

<a id="form-tcgen05-mma-cta-group-1-kind-f8f6f4-f736a0e"></a> **`tcgen05.mma.cta_group::1.kind::f8f6f4`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1235)

<a id="form-tcgen05-mma-cta-group-1-kind-i8-cb061fa"></a> **`tcgen05.mma.cta_group::1.kind::i8`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L993)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-block32-899cea5"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1673)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-block32-collector-a-discard-53c3939"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.block32.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5928)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-block32-collector-a-fill-992f5f9"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.block32.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2868)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-block32-collector-a-lastuse-8247dda"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.block32.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4908)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-block32-collector-a-use-f22d3b5"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.block32.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3888)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-scale-vec-2x-1a63c38"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.scale_vec::2X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1675)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-scale-vec-2x-collector-a-discard-217841d"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.scale_vec::2X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5614)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-scale-vec-2x-collector-a-fill-33fe5f4"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.scale_vec::2X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2554)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-scale-vec-2x-collector-a-lastuse-3e628e8"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.scale_vec::2X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4594)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4-block-scale-scale-vec-2x-collector-a-use-0acf432"></a> **`tcgen05.mma.cta_group::1.kind::mxf4.block_scale.scale_vec::2X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3574)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block16-75d999c"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1652)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block16-collector-a-discard-ce2c08a"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5811)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block16-collector-a-fill-d57a666"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2751)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block16-collector-a-lastuse-b97e0cd"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4791)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block16-collector-a-use-8db4dd8"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 16 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3771)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block32-c7b2dd3"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1954)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block32-collector-a-discard-fb53759"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block32.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5964)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block32-collector-a-fill-04e8c3a"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block32.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2904)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block32-collector-a-lastuse-3d6b968"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block32.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4944)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-block32-collector-a-use-39d3f7c"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block32.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3924)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-2x-ac5a891"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::2X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1956)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-discard-a635e16"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5650)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-fill-768d3c0"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2590)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-lastuse-cc30f83"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4630)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-2x-collector-a-use-ee92fd4"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::2X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3610)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-4x-e0c743a"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::4X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1654)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-discard-fa10ef5"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5730)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-fill-4fe6f10"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2670)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-lastuse-efb5f00"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4710)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf4nvf4-block-scale-scale-vec-4x-collector-a-use-e04dc11"></a> **`tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.scale_vec::4X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3690)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-92ea277"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1277)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-block32-64b0ef0"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.block32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1816)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-block32-collector-a-discard-bfd8d8e"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.block32.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5892)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-block32-collector-a-fill-0862073"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.block32.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2832)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-block32-collector-a-lastuse-b40194f"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.block32.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4872)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-block32-collector-a-use-d0a9d4e"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.block32.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA；每个 scale 对应 32 个沿 K 的元素。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3852)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-scale-vec-1x-a141bc5"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.scale_vec::1X`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1458)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-discard-9d028e1"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::discard`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5534)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-fill-233af42"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::fill`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2474)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-lastuse-3b9552d"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::lastuse`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4514)

<a id="form-tcgen05-mma-cta-group-1-kind-mxf8f6f4-block-scale-scale-vec-1x-collector-a-use-b2e6015"></a> **`tcgen05.mma.cta_group::1.kind::mxf8f6f4.block_scale.scale_vec::1X.collector::a::use`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3494)

<a id="form-tcgen05-mma-cta-group-1-kind-tf32-a5777c9"></a> **`tcgen05.mma.cta_group::1.kind::tf32`**。用 MMA descriptor、A/B 源与 TMEM accumulator 发起矩阵乘加。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L71)

[返回tcgen05 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
