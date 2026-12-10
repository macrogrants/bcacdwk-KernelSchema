# E60004　warp MMA 的输入和累加寄存器

用该 atom 的 ARegisters/BRegisters/CRegisters/DRegisters（稀疏另有 ERegisters）读取每 lane 的寄存器类型和数组 extent。寄存器个数取决于 shape、输入编码、主序与累加器；两个 half 可打进一个 32-bit 字。不要用 tile 的元素总数填每个 lane 的接口。

适用条件为 CuTe C++，具名 mma atom 的 A/B 转置布局和代码目标。

<a id="contract"></a>

## 输入和验证

以 SM80 m16n8k16 行列 FP16→FP32 的 mma.sync 为例，每 lane A/B 各 4/2 个 32 位打包字，C 和 D 各 4 个 FP32。更换 m16n8k8 或累加类型要按其签名重算。寄存器顺序还需按操作数在 lane/value 布局的坐标装载。

<a id="decide-fixtures"></a>

## 如何读取下表各架构的寄存器槽位

按架构与具体 `atom / 布局` 查同行 A、B、C、D（及稀疏 E）的每 lane 寄存器类型与数组长度；`—` 表示该 atom 无对应槽位。

<a id="detail-3"></a>

## SM70

| atom / 布局 | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| `SM70_8x8x4_F16F16F16F16_NN` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM70_8x8x4_F16F16F16F16_NT` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM70_8x8x4_F16F16F16F16_TN` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM70_8x8x4_F16F16F16F16_TT` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM70_8x8x4_F32F16F16F32_NN` | `uint32_t[2]` | `uint32_t[2]` | `float[8]` | `float[8]` | `—` |
| `SM70_8x8x4_F32F16F16F32_NT` | `uint32_t[2]` | `uint32_t[2]` | `float[8]` | `float[8]` | `—` |
| `SM70_8x8x4_F32F16F16F32_TN` | `uint32_t[2]` | `uint32_t[2]` | `float[8]` | `float[8]` | `—` |
| `SM70_8x8x4_F32F16F16F32_TT` | `uint32_t[2]` | `uint32_t[2]` | `float[8]` | `float[8]` | `—` |

<a id="atom-sm70-8x8x4-f32f16f16f32-tt"></a>

## SM75

| atom / 布局 | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| `SM75_16x8x8_F32F16F16F32_TN` | `uint32_t[2]` | `uint32_t[1]` | `float[4]` | `float[4]` | `—` |
| `SM75_8x8x16_S32S8S8S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |

<a id="atom-sm75-8x8x16-s32s8s8s32-tn"></a>

## SM80

| atom / 布局 | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| `SM80_16x8x128_S32U1U1S32_TN_ANDPOPC` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x128_S32U1U1S32_TN_XORPOPC` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_F16F16F16F16_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_16x8x16_F32BF16BF16F32_TN` | `uint32_t[4]` | `uint32_t[2]` | `float[4]` | `float[4]` | `—` |
| `SM80_16x8x16_F32F16F16F32_TN` | `uint32_t[4]` | `uint32_t[2]` | `float[4]` | `float[4]` | `—` |
| `SM80_16x8x16_S32S8S8S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_S32S8S8S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_S32S8U8S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_S32S8U8S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_S32U8S8S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_S32U8S8S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_S32U8U8S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x16_S32U8U8S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x256_S32U1U1S32_TN_ANDPOPC` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x256_S32U1U1S32_TN_XORPOPC` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S4S4S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S4S4S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S4U4S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S4U4S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S8S8S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S8S8S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S8U8S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32S8U8S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U4S4S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U4S4S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U4U4S32_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U4U4S32_TN_SATURATE` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U8S8S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U8S8S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U8U8S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x32_S32U8U8S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x4_F32TF32TF32F32_TN` | `uint32_t[2]` | `uint32_t[1]` | `float[4]` | `float[4]` | `—` |
| `SM80_16x8x64_S32S4S4S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x64_S32S4S4S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x64_S32S4U4S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x64_S32S4U4S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x64_S32U4S4S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x64_S32U4S4S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x64_S32U4U4S32_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x64_S32U4U4S32_TN_SATURATE` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[4]` | `uint32_t[4]` | `—` |
| `SM80_16x8x8_F16F16F16F16_TN` | `uint32_t[2]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_16x8x8_F32BF16BF16F32_TN` | `uint32_t[2]` | `uint32_t[1]` | `float[4]` | `float[4]` | `—` |
| `SM80_16x8x8_F32F16F16F32_TN` | `uint32_t[2]` | `uint32_t[1]` | `float[4]` | `float[4]` | `—` |
| `SM80_16x8x8_F32TF32TF32F32_TN` | `uint32_t[4]` | `uint32_t[2]` | `float[4]` | `float[4]` | `—` |
| `SM80_8x8x128_S32U1U1S32_TN_ANDPOPC` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x128_S32U1U1S32_TN_XORPOPC` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32S8S8S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32S8S8S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32S8U8S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32S8U8S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32U8S8S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32U8S8S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32U8U8S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x16_S32U8U8S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32S4S4S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32S4S4S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32S4U4S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32S4U4S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32U4S4S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32U4S4S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32U4U4S32_TN` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x32_S32U4U4S32_TN_SATURATE` | `uint32_t[1]` | `uint32_t[1]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM80_8x8x4_F64F64F64F64_TN` | `double[1]` | `double[1]` | `double[2]` | `double[2]` | `—` |

<a id="atom-sm80-8x8x4-f64f64f64f64-tn"></a>

## SM89

| atom / 布局 | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| `SM89_16x8x32_F16E4M3E4M3F16_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM89_16x8x32_F16E4M3E5M2F16_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM89_16x8x32_F16E5M2E4M3F16_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM89_16x8x32_F16E5M2E5M2F16_TN` | `uint32_t[4]` | `uint32_t[2]` | `uint32_t[2]` | `uint32_t[2]` | `—` |
| `SM89_16x8x32_F32E4M3E4M3F32_TN` | `uint32_t[4]` | `uint32_t[2]` | `float[4]` | `float[4]` | `—` |
| `SM89_16x8x32_F32E4M3E5M2F32_TN` | `uint32_t[4]` | `uint32_t[2]` | `float[4]` | `float[4]` | `—` |
| `SM89_16x8x32_F32E5M2E4M3F32_TN` | `uint32_t[4]` | `uint32_t[2]` | `float[4]` | `float[4]` | `—` |
| `SM89_16x8x32_F32E5M2E5M2F32_TN` | `uint32_t[4]` | `uint32_t[2]` | `float[4]` | `float[4]` | `—` |

<a id="sm120-dense-sparse"></a>

## SM120 的同一输入类型换成稀疏形式，哪一侧的寄存器数变了

| atom | 输入 A | 原特化中的 B | 累加 | A / B / C / D / E 每 lane 寄存器 |
| --- | --- | --- | --- | --- |
| SM120_16x8x32_TN | float_e2m1_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[2] / float[4] / float[4] / — |
| SM120_16x8x32_TN | float_e2m1_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[2] / — |
| SM120_16x8x32_TN | float_e2m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[2] / float[4] / float[4] / — |
| SM120_16x8x32_TN | float_e2m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[2] / — |
| SM120_16x8x32_TN | float_e3m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[2] / float[4] / float[4] / — |
| SM120_16x8x32_TN | float_e3m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[2] / — |
| SM120_16x8x32_TN | float_e4m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[2] / float[4] / float[4] / — |
| SM120_16x8x32_TN | float_e4m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[2] / — |
| SM120_16x8x32_TN | float_e5m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[2] / float[4] / float[4] / — |
| SM120_16x8x32_TN | float_e5m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[2] / — |
| SM120_SPARSE_16x8x64_TN | float_e2m1_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[4] / float[4] / float[4] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e2m1_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e2m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[4] / float[4] / float[4] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e2m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e3m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[4] / float[4] / float[4] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e3m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e4m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[4] / float[4] / float[4] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e4m3_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e5m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | float | uint32_t[4] / uint32_t[4] / float[4] / float[4] / uint32_t[1] |
| SM120_SPARSE_16x8x64_TN | float_e5m2_t | float_e2m1_t, float_e2m3_t, float_e3m2_t, float_e4m3_t, float_e5m2_t | half_t | uint32_t[4] / uint32_t[4] / uint32_t[2] / uint32_t[2] / uint32_t[1] |

<a id="detail-8"></a>

## 128 线程持有 128×128 个 FP32 结果要多少寄存器

平均每线程 (128×128)/128=128 个 32-bit accumulator；64×128、64×64 分别为 64、32。还需输入 fragment、指针、谓词、流水和输出临时值。Hopper 例中一组 producer 40、一对 consumer 各 232，共 (40+232+232)×128=64,512，约占 65,536 的 98.44%。指令配额、静态编译分配、硬件分配粒度与 SM 可驻留 CTA 是不同约束。

<a id="detail-9"></a>

## 4096³ 的算术强度分母要按元素还是字节

2MNK 是 FLOPs。读旧 C、低复用及溢出会增加真实字节。H100 的 989 TFLOP/s 与 3.35 TB/s 给约 295 FLOP/B 的理论交点；8 warp/SM 即某配置的 12.5% 占用，不能据此保证算力受限。

<a id="detail-10"></a>

## setmaxnreg 的平均预算、指令上限和已分配寄存器有何不同

每 SM 寄存器数先除 CTA 数与线程数只是平均可供预算。旧 160-thread 例 65536/160=409.6，不能给每线程分配 409 个寄存器。warpgroup 的 dec/ inc 以 8 为步长在 24…256 使用，资源释放前 inc 可能等待；另有实际 per-thread 编译器上限。五角色估 (96+32+40+40+128)×32=10,752，65536/10752≈6.10 仅是忽略共享内存和其他限制的上界。HeavyRegisterPressure 可把 producer 从 40 减到 24、消费者提高到 240。检查 ptxas -v、local spill 和实际驻留；TMEM 正确结构是 128 行×512 列。

<a id="detail-11"></a>

## 为节省寄存器改 SS 或把部分和放 shared 能否总提速

Hopper SS 从 SMEM 读取两操作数，RS 把 A 放寄存器便于预处理但要额外存储。缩小输出 tile 让 accumulator 减少，可能失去数据复用。分 K 段把部分和暂存 shared 需同步和必要归并，如果控制有多个写方才需相应原子。少量 spill 的 ptxas 静态字节数不能代替热点循环里的动态读写；应比较同输入的正确性、时间与 local traffic。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `MMA_Atom` | 真 / 假的类型 | `std::is_same_v<T,half_t>` | `MMA_Atom<SM80_16x8x8_F32F16F16F32_TN> / MMA_Atom<SM80_16x8x8_F32BF16BF16F32_TN> @ flash_attn_cute` |
| `MMA_Atom_Arch` | 真 / 假的类型 | `std::is_same_v<ElementInput,half_t>` | `MMA_Atom<SM80_16x8x16_F32F16F16F32_TN> / MMA_Atom<SM80_16x8x16_F32BF16BF16F32_TN> @ fused_moe_kernel_traits` |
| `MMA_Atom_Arch` | 真 / 假的类型 | `std::is_same_v<elem_type,half_t>` | `MMA_Atom<SM80_16x8x16_F32F16F16F32_TN> / MMA_Atom<SM80_16x8x16_F32BF16BF16F32_TN> @ kernel_traits [defined(__CUDA_ARCH__), defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800]` |

<a id="type-selections"></a>

## 具名 MMA 的操作数槽位

每一行对应一个 atom 的 A、B、C 或 D 寄存器声明。uint64_t 是一个操作数槽；换算到 32 位寄存器字时计两个。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60004-type-selections.tsv)

## 相关条目

[Hopper GMMA 的 SS、RS 与累加片段](E60005-hopper-gmma-operands.md) · [mma、wgmma、tcgen05 的寄存器与描述符](../ptx/E80005-matrix-mma-fragments-and-descriptors.md)
