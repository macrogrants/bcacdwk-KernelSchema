# 归档 CUTLASS 生成头 · 指令形式

固定仓中 Doxygen 的内嵌源片段自带行号。以下结论取自这个旧版页面；当前同名头或新版本的二进制需独立核对。

<a id="old-240a2b3287723"></a> `if CUDA_LDMATRIX_ACTIVATED`。归档源例使用 `ldmatrix.sync.aligned.x1.m8n8.shared.b16`。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [memory__sm75_8h_source.html l00106](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/memory__sm75_8h_source.html#l00106)

<a id="old-179906daf6b63"></a> `if CUDA_LDMATRIX_ACTIVATED`。归档源例使用 `ldmatrix.sync.aligned.x2.m8n8.shared.b16`。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [memory__sm75_8h_source.html l00128](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/memory__sm75_8h_source.html#l00128)

<a id="old-edc48cb91d66a"></a> `if CUDA_LDMATRIX_ACTIVATED`。归档源例使用 `ldmatrix.sync.aligned.x4.m8n8.shared.b16`。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [memory__sm75_8h_source.html l00150](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/memory__sm75_8h_source.html#l00150)

<a id="old-f10050f566652"></a> `if CUDA_LDMATRIX_ACTIVATED`。归档源例使用 `ldmatrix.sync.aligned.x1.trans.m8n8.shared.b16`。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [memory__sm75_8h_source.html l00175](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/memory__sm75_8h_source.html#l00175)

<a id="old-f83fb88db513a"></a> `if CUDA_LDMATRIX_ACTIVATED`。归档源例使用 `ldmatrix.sync.aligned.x2.trans.m8n8.shared.b16`。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [memory__sm75_8h_source.html l00197](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/memory__sm75_8h_source.html#l00197)

<a id="old-3612104f7007d"></a> `if CUDA_LDMATRIX_ACTIVATED`。归档源例使用 `ldmatrix.sync.aligned.x4.trans.m8n8.shared.b16`。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [memory__sm75_8h_source.html l00219](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/memory__sm75_8h_source.html#l00219)

<a id="old-d04e31e58598d"></a> ``。归档源例使用 `mma.h`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。 [mma__sm70_8h_source.html l00032](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00032)

<a id="old-77047759b4a8f"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.col.col.f16.f16.f16.f16`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [mma__sm70_8h_source.html l00103](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00103)

<a id="old-15e2f2ab81951"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.col.row.f16.f16.f16.f16`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [mma__sm70_8h_source.html l00158](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00158)

<a id="old-433f2f60c476a"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.row.col.f16.f16.f16.f16`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [mma__sm70_8h_source.html l00213](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00213)

<a id="old-8e4b1e2af33b7"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.row.row.f16.f16.f16.f16`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f16, f16, f16, f16。 [mma__sm70_8h_source.html l00268](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00268)

<a id="old-6b3d496796d48"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.col.col.f32.f16.f16.f32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [mma__sm70_8h_source.html l00330](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00330)

<a id="old-db4b5f4d4183d"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.col.row.f32.f16.f16.f32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [mma__sm70_8h_source.html l00405](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00405)

<a id="old-4a9fa022fa738"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.row.col.f32.f16.f16.f32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [mma__sm70_8h_source.html l00480](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00480)

<a id="old-aedb40c024084"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM70_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k4.row.row.f32.f16.f16.f32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×4；格式字段按拼写次序为 f32, f16, f16, f32。 [mma__sm70_8h_source.html l00555](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00555)

<a id="old-37bb5ebe6883e"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m16n8k8.row.col.f16.f16.f16.f16`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f16, f16, f16, f16。 [mma__sm75_8h_source.html l00113](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00113)

<a id="old-ce5b6a7ba9ee9"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m16n8k8.row.col.f32.f16.f16.f32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 16×8×8；格式字段按拼写次序为 f32, f16, f16, f32。 [mma__sm75_8h_source.html l00170](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00170)

<a id="old-c0782bfa98cb3"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.s32.s8.s8.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, s8, s8, s32。 [mma__sm75_8h_source.html l00236](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00236)

<a id="old-a5a996131deb3"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.s32.u8.s8.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, u8, s8, s32。 [mma__sm75_8h_source.html l00292](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00292)

<a id="old-86417de0eb1cf"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.s8.u8`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s8, u8。 [mma__sm75_8h_source.html l00348](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00348)

<a id="old-2b8d7169fad00"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.s32.u8.u8.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；格式字段按拼写次序为 s32, u8, u8, s32。 [mma__sm75_8h_source.html l00405](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00405)

<a id="old-21aae0f23e695"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.satfinite.s32.s8.s8.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8, s32。 [mma__sm75_8h_source.html l00467](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00467)

<a id="old-b9588b9c32265"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.satfinite.s32.u8.s8.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8, s32。 [mma__sm75_8h_source.html l00523](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00523)

<a id="old-589417631a3b9"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.satfinite.s32.s8.u8.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8, s32。 [mma__sm75_8h_source.html l00579](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00579)

<a id="old-8d3081f7bd8cb"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k16.row.col.satfinite.s32.u8.u8.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×16；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8, s32。 [mma__sm75_8h_source.html l00635](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00635)

<a id="old-3dba2ab840f06"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k32.row.col.s32.s4.s4.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；格式字段按拼写次序为 s32, s4, s4, s32。 [mma__sm75_8h_source.html l00697](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00697)

<a id="old-a3ac595a90b82"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k32.row.col.s32.u4.s4.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；格式字段按拼写次序为 s32, u4, s4, s32。 [mma__sm75_8h_source.html l00753](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00753)

<a id="old-7c6ccb645c56e"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k32.row.col.s32.u4.u4.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；格式字段按拼写次序为 s32, u4, u4, s32。 [mma__sm75_8h_source.html l00865](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00865)

<a id="old-6fe01c29644ba"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k32.row.col.satfinite.s32.s4.s4.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, s4, s32。 [mma__sm75_8h_source.html l00927](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00927)

<a id="old-f89616b1c5d9b"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k32.row.col.satfinite.s32.u4.s4.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, s4, s32。 [mma__sm75_8h_source.html l00983](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00983)

<a id="old-ff4bbb9ce0a80"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k32.row.col.satfinite.s32.s4.u4.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s4, u4, s32。 [mma__sm75_8h_source.html l01039](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l01039)

<a id="old-a6b017d62a9d7"></a> `Mma / if defined(CUTLASS_ARCH_MMA_SM75_ENABLED)`。归档源例使用 `mma.sync.aligned.m8n8k32.row.col.satfinite.s32.u4.u4.s32`。参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。单条矩阵形状 M×N×K 为 8×8×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u4, u4, s32。 [mma__sm75_8h_source.html l01095](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l01095)

<a id="old-335a7b6c88ed8"></a> `NumericArrayConverter / if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 720) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDACC_VER_MINOR__ >= 2)`。归档源例使用 `cvt.pack.sat.s8.s32.b32`。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s8, s32, b32。 [numeric__conversion_8h_source.html l00513](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00513)

<a id="old-085aa29a68d48"></a> `NumericArrayConverter / if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 720) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDACC_VER_MINOR__ >= 2)`。归档源例使用 `cvt.pack.sat.s8.s32.b32`。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s8, s32, b32。 [numeric__conversion_8h_source.html l00543](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00543)

<a id="old-eabbb27e92c21"></a> `NumericArrayConverter / if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 720) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDACC_VER_MINOR__ >= 2)`。归档源例使用 `cvt.pack.sat.s8.s32.b32`。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s8, s32, b32。 [numeric__conversion_8h_source.html l00544](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00544)

<a id="old-ded40638f1e94"></a> `NumericArrayConverter / if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 750) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDACC_VER_MINOR__ >= 2)`。归档源例使用 `cvt.pack.sat.s4.s32.b32`。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s4, s32, b32。 [numeric__conversion_8h_source.html l00616](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00616)

<a id="old-59219c7534517"></a> `NumericArrayConverter / if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 750) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDACC_VER_MINOR__ >= 2)`。归档源例使用 `cvt.pack.sat.s4.s32.b32`。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s4, s32, b32。 [numeric__conversion_8h_source.html l00617](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00617)

<a id="old-2acf1bb51fbbb"></a> `NumericArrayConverter / if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 750) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDACC_VER_MINOR__ >= 2)`。归档源例使用 `cvt.pack.sat.s4.s32.b32`。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s4, s32, b32。 [numeric__conversion_8h_source.html l00618](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00618)

<a id="old-202842233255f"></a> `NumericArrayConverter / if defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 750) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDACC_VER_MINOR__ >= 2)`。归档源例使用 `cvt.pack.sat.s4.s32.b32`。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s4, s32, b32。 [numeric__conversion_8h_source.html l00619](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00619)

<a id="old-db2a0e331b0b0"></a> `Semaphore`。归档源例使用 `ld.global.cg.s32`。从指定地址空间读到寄存器。格式字段按拼写次序为 s32。 [semaphore_8h_source.html l00070](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/semaphore_8h_source.html#l00070)

<a id="old-f8a22b56bd31f"></a> `Semaphore`。归档源例使用 `st.global.cg.s32`。从源寄存器写入指定地址空间。格式字段按拼写次序为 s32。 [semaphore_8h_source.html l00103](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/semaphore_8h_source.html#l00103)

<a id="old-27f96bb331003"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00073](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00073)

<a id="old-5100faae41fbd"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00074](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00074)

<a id="old-d423d4ddd768f"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00075](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00075)

<a id="old-b268b46418a5c"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00077](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00077)

<a id="old-b955537fda307"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00078](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00078)

<a id="old-a4e758d696949"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00079](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00079)

<a id="old-cce677f2cbfd9"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00081](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00081)

<a id="old-7bfa0aef805ca"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00082](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00082)

<a id="old-b9469fe6477c0"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00083](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00083)

<a id="old-10a535829b706"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00085](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00085)

<a id="old-8bd7c78d637d2"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00086](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00086)

<a id="old-518dd556ccf2b"></a> `Transpose`。归档源例使用 `prmt.b32`。按选择器重排寄存器字节。格式字段按拼写次序为 b32。 [transpose_8h_source.html l00087](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00087)

[返回归档 CUTLASS 生成头 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)
