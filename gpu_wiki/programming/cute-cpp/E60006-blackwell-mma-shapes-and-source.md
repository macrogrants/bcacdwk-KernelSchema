# E60006　Blackwell MMA 的 tile 和数据来源

在 CUTLASS 的 SM100 F16/BF16 atom，M128、N24、单 CTA 的 SS 几何允许 N 为 8 的倍数；把 A 改作 TMEM 的 TS 后同一 M 要求 N 为 16 的倍数，N24 被拒而 N32 可继续检查。K、major、dtype、稀疏元数据和 CTA 对共同约束可选特化。

适用条件为 CuTe C++，各架构的特化与 atom/collective 门禁分列；完整形状和类型。

<a id="contract"></a>

## 输入和验证

SM103 narrow precision 的指令宽度与 collective K tile 各有门槛。测试要同时记录输入 A/B 来自 shared 或 TMEM、scale 粒度以及 cluster 几何；设备名含 Blackwell 不足以确定选择的 atom。

<a id="detail-2"></a>

## 常规 MMA：输入与对齐

| 实际出现的 A × B 类型组合 | 稠密性 | A/B 布局 | A / B 元素对齐 | kind |
| --- | --- | --- | --- | --- |
| {int8_t} × {int8_t}；{uint8_t} × {uint8_t} | Dense | TN, NN, NT, TT | 16 / 16 | `i8` |
| {tfloat32_t} × {tfloat32_t} | Dense | TN, NN, NT, TT | 4 / 4 | `tf32` |
| {bfloat16_t} × {bfloat16_t}；{half_t} × {half_t} | Dense | TN, NN, NT, TT | 8 / 8 | `f16` |
| {int8_t} × {int8_t}；{uint8_t} × {uint8_t} | Sparse | TN, NN, NT, TT | 16 (N) / 32 (T) / 16 | `i8` |
| {tfloat32_t} × {tfloat32_t} | Sparse | TN, NN, NT, TT | 4  (N) / 8 (T) / 4 | `tf32` |
| {bfloat16_t} × {bfloat16_t}；{half_t} × {half_t} | Sparse | TN, NN, NT, TT | 8  (N) / 16 (T) / 8 | `f16` |

<a id="detail-3"></a>

## 不带 block scale 的窄精度 MMA：输入与对齐

| 实际出现的 A × B 类型组合 | 稠密性 | A/B 布局 | A / B 元素对齐 | kind |
| --- | --- | --- | --- | --- |
| {float4_t, float6_t} × {float4_t, float6_t} | Dense | TN, NN, NT, TT | 128 / 128 | `f8f6f4` |
| {float4_t, float6_t} × {float8_t} | Dense | TN, NN, NT, TT | 128 / 16 | `f8f6f4` |
| {float8_t} × {float4_t, float6_t} | Dense | TN, NN, NT, TT | 16 / 128 | `f8f6f4` |
| {float8_t} × {float8_t} | Dense | TN, NN, NT, TT | 16 / 16 | `f8f6f4` |
| {float4_t, float6_t} × {float4_t, float6_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 128 | `f8f6f4` |
| {float4_t, float6_t} × {float8_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 16 | `f8f6f4` |
| {float8_t} × {float4_t, float6_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 128 | `f8f6f4` |
| {float8_t} × {float8_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 16 | `f8f6f4` |

<a id="detail-4"></a>

## 带 block scale 的窄精度 MMA：输入与对齐

| 实际出现的 A × B 类型组合 | 稠密性 | A/B 布局 | A / B 元素对齐 | kind |
| --- | --- | --- | --- | --- |
| {mx_float4_t} × {mx_float4_t} | Dense | TN | 32 / 32 | `mxf4, mxf4nvf4` |
| {nv_float4_t} × {nv_float4_t} | Dense | TN | 32 / 32 | `mxf4nvf4` |
| {mx_float4_t, mx_float6_t} × {mx_float4_t, mx_float6_t} | Dense | TN, NN, NT, TT | 128 / 128 | `mxf8f6f4` |
| {mx_float4_t, mx_float6_t} × {mx_float8_t} | Dense | TN, NN, NT, TT | 128 / 16 | `mxf8f6f4` |
| {mx_float8_t} × {mx_float4_t, mx_float6_t} | Dense | TN, NN, NT, TT | 16 / 128 | `mxf8f6f4` |
| {mx_float8_t} × {mx_float8_t} | Dense | TN, NN, NT, TT | 16 / 16 | `mxf8f6f4` |
| {mx_float4_t} × {mx_float4_t} | Sparse | TN | 32  (N) / 64  (T) / 32 | `mxf4, mxf4nvf4` |
| {nv_float4_t} × {nv_float4_t} | Sparse | TN | 32  (N) / 64  (T) / 32 | `mxf4nvf4` |
| {mx_float4_t, mx_float6_t} × {mx_float4_t, mx_float6_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 128 | `mxf8f6f4` |
| {mx_float4_t, mx_float6_t} × {mx_float8_t} | Sparse | TN, NN, NT, TT | 128 (N) / 256 (T) / 16 | `mxf8f6f4` |
| {mx_float8_t} × {mx_float4_t, mx_float6_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 128 | `mxf8f6f4` |
| {mx_float8_t} × {mx_float8_t} | Sparse | TN, NN, NT, TT | 16  (N) / 32  (T) / 16 | `mxf8f6f4` |

<a id="detail-5"></a>

## 选 payload 时先数逻辑位宽

| 类型 | 指数位 | 尾数位 | 有符号 | 总位数 |
| --- | --- | --- | --- | --- |
| `float_e4m3_t` | 4 | 3 | Yes | 8 |
| `float_e5m2_t` | 5 | 2 | Yes | 8 |
| `float_e2m3_t` | 2 | 3 | Yes | 6 |
| `float_e3m2_t` | 3 | 2 | Yes | 6 |
| `float_e2m1_t` | 2 | 1 | Yes | 4 |
| `float_ue8m0_t[^1]` | 8 | 0 | No | 8 |
| `float_ue4m3_t[^1]` | 4 | 3 | No | 8 |
| `mx_float8_t\<Any F8type\>` | — | — | — | — |
| `mx_float6_t\<Any F6Type\>` | — | — | — | — |
| `mx_float4_t` | — | — | — | — |
| `nv_float4_t` | — | — | — | — |

<a id="format-nv-float4-t"></a>

## Blackwell SM100 GEMMs 的相对 Tensor Core 口径

<a id="detail-8"></a>

倍率保留原比较对象及累加精度；不能把 Hopper、Ada 或另一种格式的分母移作本机 kernel 的 wall-time 速度比。

<a id="detail-7"></a>

| 指令族 | 原相对基线 | 该行输入或布局 |
| --- | --- | --- |
| `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::tf32` | `2x Hopper Tf32 Tensor Core` | A={tf32}, B={tf32}, TN, NT, TT, NN |
| `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::f16` | `2x Hopper Fp16 Tensor Core` | A={f16}, B={f16}, A={bf16}, B={bf16}, TN, NT, TT, NN |
| `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::i8` | `2x Hopper I8 Tensor Core` | A={i8}, B={i8}, A={u8}, B={u8}, TN, NT, TT, NN |
| `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::f8f6f4` | `2x Hopper Fp8 Tensor Core` | A={f4,f6,f8}, B={f4,f6,f8}, TN, NT, TT, NN |
| `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf8f6f4.block_scale` | `2x Hopper Fp8 Tensor Core` | TN, NT, TT, NN |
| `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf4.block_scale` | `4x Hopper Fp8 Tensor Core` | A={mxf4}, B={mxf4}, TN |
| `tcgen05.mma(.sp).cta_group::[1&#124;2].kind::mxf4nvf4.block_scale.scale_vec_size::[2X&#124;4X]` | `4x Hopper Fp8 Tensor Core` | A={mxf4}, B={mxf4}, A={nvf4}, B={nvf4}, TN |

<a id="detail-9"></a>

| 指令族 | 原相对基线 | 该行输入或布局 |
| --- | --- | --- |
| `mma.sync.aligned.kind::f8f6f4` | `1x Ada Fp8 Tensor Core(2x for FP32 accumulator)` | A={f4,f6,f8}, B={f4,f6,f8}, TN |
| `mma.sync.aligned.kind::mxf8f6f4.block_scale` | `1x Ada Fp8 Tensor Core(2x for FP32 accumulator)` | A={mxf4,mxf6,mxf8}, B={mxf4,mxf6,mxf8}, TN |
| `mma.sync.aligned.kind::mxf4.block_scale` | `2x Ada Fp8 Tensor Core(4x for FP32 accumulator)` | A={mxf4}, B={mxf4}, TN |
| `mma.sync.aligned.kind::mxf4nvf4.block_scale.scale_vec::[2X&#124;4X]` | `2x Ada Fp8 Tensor Core(4x for FP32 accumulator)` | A={mxf4}, B={mxf4}, A={nvf4}, B={nvf4}, TN |

<a id="detail-10"></a>

## 从 254 到 1476 TFLOP/s，哪个阶段真的改变了什么

同一旧 B200 教程记录起点约 254、swizzle 后 695、流水 940、warp specialization 1209、双 CTA 1302、持久 1476，对照 cuBLAS 约 1507 TFLOP/s。后两项比值 1476/1507≈97.94%；各步改变不同的资源与依赖。host tensor map、transaction bytes、core-matrix 的 base/LBO/SBO、swizzle、K 环、producer/consumer 与 grid 遍历要逐步核。只有作者记载和构建示例，未见同次 NCU 原采样，不能将整段增益归给最后一个开关。其旧 v1 254/1507≈16.86%，v2 695/1507≈46.12%，v3/v4/v5 分别约 62.38%、80.23%、86.40%。这四个比值都沿 1507 TFLOP/s 的同一作者参照。

<a id="detail-11"></a>

## 第一次 MMA 和最后一次 TMEM 读出要分别做什么

按 tile 与地址空间构建 TiledMMA 的 A/B descriptor、绑定累加器 TMEM 基址。第一块将 accumulate 设为覆盖，随后的 K-block 合入同一累加器。最后等待 MMA 后用与 accumulator layout 匹配的 TMEM→RMEM atom；读出完成后才能应用缩放和写回。每 lane 的结果分布与提交 MMA 的 elected 线程不同。

<a id="detail-12"></a>

## Grouped、block scale 与 im2col 在 builder 中分别改哪个槽

3.x 的 mainloop 可分别选择 Sm100TmaUmmaWarpSpecialized、其 block-scaled 版本、支持指针数组的 grouped 版本或二者组合。卷积 im2col 另有算子和 stride 映射；fast emulated FP32 与原生 FP32 不是同一种计算。epilogue builder 要与存储/scale/fusion 类型、shared carveout 相容。GemmUniversal 组装 mainloop/epilogue/scheduler，device adapter 的 Arguments 传实际指针、layout、workspace。由 schedule tag 成功组装不能推出实机已运行。

<a id="detail-13"></a>

## float8_t x float8_t (Row 9,18 of Table 2)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=64,128、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 2SM | M=128,256、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` |
| Sparse / 1SM | M=128、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 2SM | M=256、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |

<a id="detail-14"></a>

## float8_t x {float4_t, float6_t}

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=64,128、N=64,192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 1SM | M=64,128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 2SM | M=128,256、N=64,128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmSm100` |
| Dense / 2SM | M=128,256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` |
| Sparse / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 1SM | M=128、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 2SM | M=256、N=128；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |
| Sparse / 2SM | M=256、N=128；K=128 | TN, TT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |
| Sparse / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |
| Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |

<a id="detail-15"></a>

## 常规输入格式

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=64,128、N=64,128,192,256；K=(4*MMA-K) | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 2SM | M=128,256、N=64,128,192,256；K=(4*MMA-K) | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` |
| Sparse / 1SM | M=128、N=64,128,192,256；K=(2/4*MMA-K) | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 2SM | M=256、N=64,128,192,256；K=(2/4*MMA-K) | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |

<a id="detail-16"></a>

## mx_float4_t x mx_float4_t (Row 2 and 13 of Table 3)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=128、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized1SmMxf4Sm100` |
| Dense / 2SM | M=256、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized2SmMxf4Sm100` |
| Sparse / 1SM | M=128、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized1SmNvf4Sm100` |
| Sparse / 2SM | M=256、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized2SmNvf4Sm100` |

<a id="detail-17"></a>

## mx_float4_t x mx_float4_t (Row 3 and 14 of Table 3)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=128、N=192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Dense / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Dense / 2SM | M=256、N=128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` |
| Dense / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` |
| Sparse / 1SM | M=128、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Sparse / 2SM | M=256、N=128,192；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` |
| Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` |

<a id="detail-18"></a>

## {float4_t, float6_t} x float8_t

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=64、N=64,128,192,256；K=128 | TN, TT | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 1SM | M=128、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 2SM | M=128、N=128,192,256；K=128 | TN, TT | `KernelTmaWarpSpecialized2SmSm100` |
| Dense / 2SM | M=128、N=64；M=256、N=64,128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` |
| Sparse / 1SM | M=128、N=128,256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 1SM | M=128、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 2SM | M=256、N=128,256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |
| Sparse / 2SM | M=256、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |

<a id="detail-19"></a>

## {float4_t, float6_t} x {float4_t, float6_t}

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=64、N=64,192；K=128 | TN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 1SM | M=128、N=64,192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 1SM | M=64、N=128,256；K=128 | TN, TT | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmSm100` |
| Dense / 2SM | M=128、N=64,128,192；K=128 | TN | `KernelTmaWarpSpecialized2SmSm100` |
| Dense / 2SM | M=256、N=64,128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmSm100` |
| Dense / 2SM | M=128、N=256；K=128 | TN, TT | `KernelTmaWarpSpecialized2SmSm100` |
| Dense / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmSm100` |
| Sparse / 1SM | M=128、N=128,256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 1SM | M=128、N=128,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmSm100` |
| Sparse / 2SM | M=256、N=128；K=128 | NN | `KernelSparseTmaWarpSpecialized2SmSm100` |
| Sparse / 2SM | M=256、N=256；K=128 | NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |
| Sparse / 2SM | M=256、N=128；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |
| Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmSm100` |

<a id="detail-20"></a>

## {mx_float4_t, mx_float6_t, mx_float8_t} x mx_float8_t

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=128、N=128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Dense / 2SM | M=256、N=128,192,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` |
| Sparse / 1SM | M=128、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Sparse / 2SM | M=256、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` |

<a id="detail-21"></a>

## {mx_float4_t, mx_float6_t, mx_float8_t} x {mx_float4_t, mx_float6_t}

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=128、N=192；K=128 | TN, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Dense / 1SM | M=128、N=128,256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Dense / 2SM | M=256、N=128,192；K=128 | TN, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` |
| Dense / 2SM | M=256、N=256；K=128 | TN, TT, NT, NN | `KernelTmaWarpSpecialized2SmMxf8f6f4Sm100` |
| Sparse / 1SM | M=128、N=128,192,256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized1SmMxf8f6f4Sm100` |
| Sparse / 2SM | M=256、N=128,192；K=256 | TN, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` |
| Sparse / 2SM | M=256、N=256；K=256 | TN, TT, NT, NN | `KernelSparseTmaWarpSpecialized2SmMxf8f6f4Sm100` |

<a id="detail-22"></a>

## nv_float4_t x nv_float4_t (Row 1 and 12 of Table 3)

| 稠密性 / 参与 SM | 配对的 M、N、K | 可用的 A/B 布局 | DispatchPolicy |
| --- | --- | --- | --- |
| Dense / 1SM | M=128、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized1SmNvf4Sm100` |
| Dense / 2SM | M=256、N=128,192,256；K=256 | TN | `KernelTmaWarpSpecialized2SmNvf4Sm100` |
| Sparse / 1SM | M=128、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized1SmNvf4Sm100` |
| Sparse / 2SM | M=256、N=128,256；K=256 | TN | `KernelSparseTmaWarpSpecialized2SmNvf4Sm100` |

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60006-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## Blackwell 的 scale atom 取哪个 M、N 和 VS

根据完整 MMA_Traits 名区分 SM100 和 SM103、1/2 CTA；MMA_ScaleFactor 是 scale 的内部 MMA 类型，SM103 的外层仍是 ULTRA。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60006-type-selections.tsv)

## 相关条目

[TMEM 传输形状和寄存器宽度](E60009-tmem-transfer-register-width.md) · [tcgen05 block-scaled MMA 的操作数和尺度](../ptx/E80001-blockscaled-mma-operands.md)
