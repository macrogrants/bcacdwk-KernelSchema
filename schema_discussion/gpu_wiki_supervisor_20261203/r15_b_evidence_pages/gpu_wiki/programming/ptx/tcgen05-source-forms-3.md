# tcgen05 · 精确指令变体（3）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-f32-min-abs-f3303ce"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4919)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-s32-max-ff5cf5a"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4881)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-s32-min-d51e5d7"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4874)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-u32-max-1d9cd6d"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4837)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-u32-min-16207ba"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4830)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-f32-max-9e452e9"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6627)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-f32-max-abs-f844daf"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6447)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-f32-min-ff2a6b1"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6552)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-f32-min-abs-cdad087"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6372)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-s32-max-47516c1"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6266)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-s32-min-d209ddf"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6191)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-u32-max-eb5f1e9"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6086)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x64-u32-min-74a5c4e"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x64.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6011)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-f32-max-8d6e9c1"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5203)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-f32-max-abs-6c832a6"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5143)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-f32-min-016f12b"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5188)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-f32-min-abs-6ea2308"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5128)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-s32-max-a6b7cf3"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5082)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-s32-min-7800719"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5067)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-u32-max-6b42f6d"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5022)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x8-u32-min-0fab41e"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x8.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5007)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x1-b32-8f8e744"></a> **`tcgen05.ld.sync.aligned.16x128b.x1.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1258)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x1-pack-16b-b32-b150f32"></a> **`tcgen05.ld.sync.aligned.16x128b.x1.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1282)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x16-b32-0609b39"></a> **`tcgen05.ld.sync.aligned.16x128b.x16.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1481)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x16-pack-16b-b32-939468a"></a> **`tcgen05.ld.sync.aligned.16x128b.x16.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1526)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x2-b32-e5eada3"></a> **`tcgen05.ld.sync.aligned.16x128b.x2.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1306)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x2-pack-16b-b32-3a9b5d3"></a> **`tcgen05.ld.sync.aligned.16x128b.x2.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1330)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x32-b32-0fccd07"></a> **`tcgen05.ld.sync.aligned.16x128b.x32.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1579)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x32-pack-16b-b32-3468cf5"></a> **`tcgen05.ld.sync.aligned.16x128b.x32.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1648)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x4-b32-95f164b"></a> **`tcgen05.ld.sync.aligned.16x128b.x4.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1355)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x4-pack-16b-b32-28f00b9"></a> **`tcgen05.ld.sync.aligned.16x128b.x4.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1382)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x64-b32-2016bde"></a> **`tcgen05.ld.sync.aligned.16x128b.x64.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1733)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x64-pack-16b-b32-d086c35"></a> **`tcgen05.ld.sync.aligned.16x128b.x64.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1850)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x8-b32-ac85a47"></a> **`tcgen05.ld.sync.aligned.16x128b.x8.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1411)

<a id="form-tcgen05-ld-sync-aligned-16x128b-x8-pack-16b-b32-ef9942c"></a> **`tcgen05.ld.sync.aligned.16x128b.x8.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1444)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x1-b32-7966d1a"></a> **`tcgen05.ld.sync.aligned.16x256b.x1.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L628)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x1-pack-16b-b32-bc3fd51"></a> **`tcgen05.ld.sync.aligned.16x256b.x1.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L652)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x16-b32-5bdf031"></a> **`tcgen05.ld.sync.aligned.16x256b.x16.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L901)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x16-pack-16b-b32-3535365"></a> **`tcgen05.ld.sync.aligned.16x256b.x16.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L970)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x2-b32-b3fc470"></a> **`tcgen05.ld.sync.aligned.16x256b.x2.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L677)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x2-pack-16b-b32-a948d4e"></a> **`tcgen05.ld.sync.aligned.16x256b.x2.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L704)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x32-b32-945f56e"></a> **`tcgen05.ld.sync.aligned.16x256b.x32.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1055)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x32-pack-16b-b32-65b23be"></a> **`tcgen05.ld.sync.aligned.16x256b.x32.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1172)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x4-b32-8f4526a"></a> **`tcgen05.ld.sync.aligned.16x256b.x4.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L733)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x4-pack-16b-b32-fd44dfa"></a> **`tcgen05.ld.sync.aligned.16x256b.x4.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L766)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x8-b32-ef62f1e"></a> **`tcgen05.ld.sync.aligned.16x256b.x8.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L803)

<a id="form-tcgen05-ld-sync-aligned-16x256b-x8-pack-16b-b32-77650f5"></a> **`tcgen05.ld.sync.aligned.16x256b.x8.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L848)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x1-b32-fadc108"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x1.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2662)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x1-pack-16b-b32-2dfcc0c"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x1.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2686)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x128-b32-3164e6e"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x128.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3185)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x128-pack-16b-b32-b84f361"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x128.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3302)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x16-b32-2e80bd1"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x16.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2863)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x16-pack-16b-b32-be4b8fb"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x16.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2896)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x2-b32-1108738"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x2.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2710)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x2-pack-16b-b32-550d255"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x2.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2734)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x32-b32-60c4ea5"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x32.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2933)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x32-pack-16b-b32-603f071"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x32.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 32；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2978)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x4-b32-96f84b7"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x4.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2758)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x4-pack-16b-b32-8148b6f"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x4.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2782)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x64-b32-e16e3ed"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x64.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3031)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x64-pack-16b-b32-dbaa04a"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x64.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 64；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3100)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x8-b32-c641c31"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x8.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2807)

<a id="form-tcgen05-ld-sync-aligned-16x32bx2-x8-pack-16b-b32-cf78b1f"></a> **`tcgen05.ld.sync.aligned.16x32bx2.x8.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2834)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x1-b32-7b78e93"></a> **`tcgen05.ld.sync.aligned.16x64b.x1.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1936)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x1-pack-16b-b32-d01ea52"></a> **`tcgen05.ld.sync.aligned.16x64b.x1.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1960)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x128-b32-8a59395"></a> **`tcgen05.ld.sync.aligned.16x64b.x128.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2459)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x128-pack-16b-b32-a46d0e8"></a> **`tcgen05.ld.sync.aligned.16x64b.x128.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 128；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2576)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x16-b32-3809e5e"></a> **`tcgen05.ld.sync.aligned.16x64b.x16.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2137)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x16-pack-16b-b32-6a724d4"></a> **`tcgen05.ld.sync.aligned.16x64b.x16.pack::16b.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。寄存器按两个 16 位块打包；该形式的向量宽或重复数为 16；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2170)

<a id="form-tcgen05-ld-sync-aligned-16x64b-x2-b32-e7eed8c"></a> **`tcgen05.ld.sync.aligned.16x64b.x2.b32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1984)

[返回tcgen05 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
