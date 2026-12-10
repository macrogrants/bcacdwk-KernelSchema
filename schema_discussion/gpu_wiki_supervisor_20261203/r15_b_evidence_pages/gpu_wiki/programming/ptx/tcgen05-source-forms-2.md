# tcgen05 · 精确指令变体（2）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-u32-min-cbc17b9"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L7996)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-f32-max-0533b0c"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9373)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-f32-max-abs-f228fdf"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9256)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-f32-min-9365837"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9332)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-f32-min-abs-481d9f1"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9215)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-s32-max-6b14701"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9139)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-s32-min-41158f0"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9098)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-u32-max-f04b01e"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9022)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x32-u32-min-09d3709"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x32.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8981)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-f32-max-6750ba6"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8346)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-f32-max-abs-9d490c1"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8297)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-f32-min-0cfb28e"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8339)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-f32-min-abs-82ff522"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8290)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-s32-max-2d04275"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8248)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-s32-min-6bc43e6"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8241)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-u32-max-95c55a8"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8199)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x4-u32-min-dcc4aee"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x4.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8192)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-f32-max-c74320e"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10079)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-f32-max-abs-651fc65"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9894)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-f32-min-1ae9d73"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10004)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-f32-min-abs-f6b48ee"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9819)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-s32-max-31516ea"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9709)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-s32-min-78e7349"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9634)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-u32-max-b5e64bd"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9524)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x64-u32-min-8cb78d8"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x64.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 64；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9449)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-f32-max-312d8eb"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8598)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-f32-max-abs-65cb568"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8533)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-f32-min-c0b1b94"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8583)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-f32-min-abs-60b3064"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8518)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-s32-max-ea06251"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8468)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-s32-min-9a10915"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8453)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-u32-max-3f6411f"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8403)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x8-u32-min-3bdcea5"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x8.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 8；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8388)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-f32-max-e8cf5b2"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L7820)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-f32-max-abs-208e879"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L7505)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-f32-min-39617c3"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L7678)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-f32-min-abs-2166c33"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L7363)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-max-f32-3201daa"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.max.f32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7708)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-s32-max-7749a98"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L7190)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-s32-min-d172bce"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L7048)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-u32-max-2806f42"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6875)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x128-u32-min-d1ddfa9"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x128.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L6733)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-f32-max-91b5d6c"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5507)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-f32-max-abs-d49d27f"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5429)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-f32-min-ac81014"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5483)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-f32-min-abs-27f1b21"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5405)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-s32-max-cec0f22"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5350)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-s32-min-dfe87b2"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5326)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-u32-max-2c12c1e"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5272)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x16-u32-min-1a93e26"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x16.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5248)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-f32-max-a03d8e6"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4793)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-f32-max-abs-8d966f4"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4749)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-f32-min-0f01fd8"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4786)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-f32-min-abs-bcaa662"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4742)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-s32-max-df59fc9"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4704)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-s32-min-8ed5afe"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4697)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-u32-max-36b72a1"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4660)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x2-u32-min-cbc917a"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x2.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4653)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-f32-max-07cc9fc"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5940)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-f32-max-abs-da66329"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5828)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-f32-min-4eb2170"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5899)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-f32-min-abs-6966e3d"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5787)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-max-f32-42ecd0a"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.max.f32`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7638)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-s32-max-e533c7a"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5715)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-s32-min-e998308"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5674)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-u32-max-51ca307"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5603)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x32-u32-min-1cd23af"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x32.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 32；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L5562)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-f32-max-aaa0c89"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4970)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-f32-max-abs-61bccc6"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4926)

<a id="form-tcgen05-ld-red-sync-aligned-32x32b-x4-f32-min-e7de27f"></a> **`tcgen05.ld.red.sync.aligned.32x32b.x4.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L4963)

[返回tcgen05 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
