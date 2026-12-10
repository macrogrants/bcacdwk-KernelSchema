# E60010　TensorOp 操作数的 shared 布局

从消费者的 operand role、GMEM major、元素位宽和 MMA 形状反推 shared layout。TensorOp 的 Congruous/Crosswise 是指定形态的地址置换；两者占相同容量也不保证同一 (row,k) 在同一 shared bank。producer copy 与 MMA descriptor/iterator 必须对每个逻辑坐标指向同一元素。

适用条件为 CuTe C++，固定 SM70/75/80/90/100 特化，按操作数和访问窄宽区别。

<a id="contract"></a>

## 输入和验证

先把 A 与 B 各填一组编码了行/列/K 的值，统计每 lane 每条 shared 指令的字节地址与 bank。分别验证拷入和消费者重读后的坐标。广播同址和不同地址落同 bank 的冲突口径不同。

<a id="major"></a>

## 为什么历史 API 令 A/B 同为 RowMajor，到 CuTe 却不是同一主轴

旧 A 用 (M,K)，row-major 令 K 连续；旧 B 用 (K,N)，row-major 令 N 连续。但新 GEMM 以 (N,K,L) 描述 B，N 连续对应 B 的第 0 轴，而 A 的 K 连续对应其第 1 轴。C 以 (M,N,L) 描述：旧 ColumnMajor 是 M-major，RowMajor 是 N-major。按实参的实际 stride 验证，不能把字符串 RowMajor 当作恒等的 mode 编号。

<a id="detail-3"></a>

| 输入约定 | CuTe A (M,K) stride | CuTe B (N,K) stride |
| --- | --- | --- |
| NT | (1, ldA) | (1, ldB) |
| TN | (ldA, 1) | (ldB, 1) |
| NN | (1, ldA) | (ldB, 1) |
| TT | (ldA, 1) | (1, ldB) |

<a id="clc-warps"></a>

## 一个 persistent CTA 不同 warp 要履行哪种角色

固定的 Blackwell CLC 教程示例将 warp 0 给 MMA、warp 1 给 scheduler、warp 2 给 mainloop load、warp 3 给 epilogue load，warp 4–7 给 epilogue。这个分工属于该 kernel；把 block 从 256 改为 128 线程会直接移除原定的后四个 warp，不能只改 grid 即沿用此协议。比较另一个 persistent kernel 要先从它自己的角色分配和 barrier 到达数开始。

<a id="detail-5"></a>

## 哪些输入组合在该版 device GEMM 或卷积表中有依据

| 原层级 / 运算类 | CC / Toolkit | A × B、累加与输出选择 | 布局 |
| --- | --- | --- | --- |
| CUTLASS 2.x Kernels / Simt | 50+ / 11.4+ | `f32 * f32 + f32 => f32`, `f64 * f64 + f64 => f64` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / Simt | 60+ / 11.4+ | `f16 * f16 + f16 => f16` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / Simt | 61+ / 11.4+ | `s8 * s8 + s32 => {s32,s8}` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / SpTensorOp | 80+ / 11.4+ | `bf16 * bf16 + f32 => {bf16, f32}`, `f16 * f16 + f32 => {f16, f32}`, `s4 * s4 + s32 => {s4, s32}`, `s8 * s8 + s32 => {s8, s32}`, `tf32 * tf32 + f32 => f32` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / TensorOp | 70+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / TensorOp | 75+ / 11.4+ | `b1 ^ b1 + s32 => {s32, b1}`, `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `` |
| CUTLASS 2.x Kernels / TensorOp | 75+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / TensorOp | 80+ / 11.4+ | `b1 ^ b1 + s32 => {s32, b1}`, `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `` |
| CUTLASS 2.x Kernels / TensorOp | 80+ / 11.4+ | `bf16 * bf16 + f32 => {bf16, f32}`, `cf32 * cf32 + cf32 => cf32`, `cf64 * cf64 + cf64 => cf64`, `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}`, `f64 * f64 + f64 => f64`, `tf32 * tf32 + f32 => f32` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / TensorOp | 90+ / 11.8+ | `f64 * f64 + f64 => f64` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / WmmaTensorOp | 70+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 2.x Kernels / WmmaTensorOp | 75+ / 11.4+ | `b1 ^ b1 + s32 => {s32, b1}` | `` |
| CUTLASS 2.x Kernels / WmmaTensorOp | 75+ / 11.4+ | `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `{N,T} x {N,T} => {N,T}` |
| CUTLASS 3.x Kernels / TensorOp | 90a / 12.0+ | `f32`, `s8 * s8 + s32 => {s32, s8}` | `` |
| CUTLASS 3.x Kernels / TensorOp | 90a / 12.0+ | `bf16, f16, f32`, `f16, f32` | `{N,T} x {N,T} => {N,T}` |
| Device-level Implicit GEMM convolution / Simt | 50+ / 11.4+ | `cf32 * cf32 + cf32 => cf32`, `f32 * f32 + f32 => f32` | `NHWC` |
| Device-level Implicit GEMM convolution / Simt | 80+ / 11.4+ | `cf32 * cf32 + cf32 => cf32`, `f32 * f32 + f32 => f32` | `NHWC` |
| Device-level Implicit GEMM convolution / TensorOp | 70+ / 11.4+ | `f16 * f16 + f32 => {f16, f32}` | `NHWC` |
| Device-level Implicit GEMM convolution / TensorOp | 75+ / 11.4+ | `f16 * f16 + f32 => {f16, f32}` | `NHWC` |
| Device-level Implicit GEMM convolution / TensorOp | 75+ / 11.4+ | `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `NHWC, NCxHWx` |
| Device-level Implicit GEMM convolution / TensorOp | 80+ / 11.4+ | `f16 * f16 + f16 => f16`, `f16 * f16 + f32 => {f16, f32}`, `tf32 * tf32 + f32 => f32` | `NHWC` |
| Device-level Implicit GEMM convolution / TensorOp | 80+ / 11.4+ | `s4 * s4 + s32 => {s32, s4}`, `s8 * s8 + s32 => {s32, s8}` | `NHWC, NCxHWx` |

<a id="mixed-hopper"></a>

## Hopper 的混合输入能把 A/B 随便互换吗

| 原配置/层级 | 允许的搭配或接口 |
| --- | --- |
| e4m3 | dtype(B) `f16, bf16` |
| e5m2 | dtype(B) `f16, bf16` |
| int8 | dtype(B) `f16, bf16` |
| uint8 | dtype(B) `f16, bf16` |
| int4 | dtype(B) `f16, bf16` |
| int4 | dtype(B) `e4m3, e5m2` |
| uint4 | dtype(B) `f16, bf16` |
| int2 | dtype(B) `f16, bf16` |
| uint2 | dtype(B) `f16, bf16` |

<a id="conv-instr"></a>

## 隐式 GEMM 卷积的 TensorOp 采用什么输入与累加

这里的 M/N/K 是底层 Tensor Core 指令形状，而非一次卷积的 N/H/W/C。相同 16×8×8 half 乘数可采用不同的 C 累加表示。

<a id="detail-8"></a>

| 原配置/层级 | 允许的搭配或接口 |
| --- | --- |
| 8x8x32 | A `int4b_t`，B `int4b_t`，C `int32_t` |
| 8x8x16 | A `int8b_t`，B `int8b_t`，C `int32_t` |
| 16x8x8 | A `half`，B `half`，C `half` |
| 16x8x8 | A `half`，B `half`，C `float` |

<a id="detail-9"></a>

## TensorOp · 从全局行列主序选择 shared 的实际布局

| 该版指令形状 | 操作数 | 元素 | GMEM layout | SMEM layout |
| --- | --- | --- | --- | --- |
| SpTensorOp 16-by-8-by-128. | C | `int32_t` | `RowMajor` | `RowMajor` |
| SpTensorOp 16-by-8-by-128. | B | `int4b_t` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<4, 256>` |
| SpTensorOp 16-by-8-by-128. | A | `int4b_t` | `RowMajor` | `RowMajorTensorOpCrosswise<4, 256>` |
| SpTensorOp 16-by-8-by-16. | C | `float` | `RowMajor` | `RowMajor` |
| SpTensorOp 16-by-8-by-16. | B | `tfloat32_t` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<32, 32>` |
| SpTensorOp 16-by-8-by-16. | A | `tfloat32_t` | `RowMajor` | `RowMajorTensorOpCrosswise<32, 32>` |
| SpTensorOp 16-by-8-by-32. | C | `float` | `RowMajor` | `RowMajor` |
| SpTensorOp 16-by-8-by-32. | B | `half_t` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<16, 64>` |
| SpTensorOp 16-by-8-by-32. | A | `half_t` | `RowMajor` | `RowMajorTensorOpCrosswise<16, 64>` |
| SpTensorOp 16-by-8-by-64. | C | `int32_t` | `RowMajor` | `RowMajor` |
| SpTensorOp 16-by-8-by-64. | B | `int8_t` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<8, 128>` |
| SpTensorOp 16-by-8-by-64. | A | `int8_t` | `RowMajor` | `RowMajorTensorOpCrosswise<8, 128>` |
| TensorOp 16-by-8-by-16. | C | `float` | `RowMajor` | `RowMajor` |
| TensorOp 16-by-8-by-16. | C | `half_t` | `RowMajor` | `RowMajor` |
| TensorOp 16-by-8-by-16. | A | `half_t, bfloat16_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<16>` |
| TensorOp 16-by-8-by-16. | B | `half_t, bfloat16_t` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<16>` |
| TensorOp 16-by-8-by-16. | B | `half_t, bfloat16_t` | `RowMajor` | `RowMajorTensorOpCongruous<16>` |
| TensorOp 16-by-8-by-16. | A | `half_t, bfloat16_t` | `RowMajor` | `RowMajorTensorOpCrosswise<16>` |
| TensorOp 16-by-8-by-32. | C | `int32_t` | `RowMajor` | `RowMajor` |
| TensorOp 16-by-8-by-32. | B | `int8_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<8>` |
| TensorOp 16-by-8-by-32. | A | `int8_t` | `RowMajor` | `RowMajorTensorOpCrosswise<8>` |
| TensorOp 16-by-8-by-64. | C | `int32_t` | `RowMajor` | `RowMajor` |
| TensorOp 16-by-8-by-64. | B | `int4b_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<4>` |
| TensorOp 16-by-8-by-64. | A | `int4b_t` | `RowMajor` | `RowMajorTensorOpCrosswise<4>` |
| TensorOp 16-by-8-by-8. | C | `float` | `RowMajor` | `RowMajor` |
| TensorOp 16-by-8-by-8. | A | `half_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<16>` |
| TensorOp 16-by-8-by-8. | B | `half_t` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<16>` |
| TensorOp 16-by-8-by-8. | C | `half_t` | `RowMajor` | `RowMajor` |
| TensorOp 16-by-8-by-8. | B | `half_t` | `RowMajor` | `RowMajorTensorOpCongruous<16>` |
| TensorOp 16-by-8-by-8. | A | `half_t` | `RowMajor` | `RowMajorTensorOpCrosswise<16>` |
| TensorOp 16-by-8-by-8. | A | `tfloat32_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<32>` |
| TensorOp 16-by-8-by-8. | B | `tfloat32_t` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<32>` |
| TensorOp 16-by-8-by-8. | B | `tfloat32_t` | `RowMajor` | `RowMajorTensorOpCongruous<32>` |
| TensorOp 16-by-8-by-8. | A | `tfloat32_t` | `RowMajor` | `RowMajorTensorOpCrosswise<32>` |
| TensorOp 8-by-8-by-128. | B | `bin1_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<4>` |
| TensorOp 8-by-8-by-128. | A | `bin1_t` | `RowMajor` | `RowMajorTensorOpCrosswise<4>` |
| TensorOp 8-by-8-by-128. | C | `int32_t` | `RowMajor` | `RowMajor` |
| TensorOp 8-by-8-by-16. | C | `int32_t` | `RowMajor` | `RowMajor` |
| TensorOp 8-by-8-by-16. | B | `int8_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<8>` |
| TensorOp 8-by-8-by-16. | A | `int8_t` | `RowMajor` | `RowMajorTensorOpCrosswise<8>` |
| TensorOp 8-by-8-by-32. | C | `int32_t` | `RowMajor` | `RowMajor` |
| TensorOp 8-by-8-by-32. | B | `int4b_t` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<4>` |
| TensorOp 8-by-8-by-32. | A | `int4b_t` | `RowMajor` | `RowMajorTensorOpCrosswise<4>` |
| TensorOp 8-by-8-by-4. | A | `double` | `ColumnMajor` | `ColumnMajorTensorOpCongruous<64>` |
| TensorOp 8-by-8-by-4. | B | `double` | `ColumnMajor` | `ColumnMajorTensorOpCrosswise<64>` |
| TensorOp 8-by-8-by-4. | C | `double` | `RowMajor` | `RowMajor` |
| TensorOp 8-by-8-by-4. | B | `double` | `RowMajor` | `RowMajorTensorOpCongruous<64>` |
| TensorOp 8-by-8-by-4. | A | `double` | `RowMajor` | `RowMajorTensorOpCrosswise<64>` |
| TensorOp 8-by-8-by-4. | C | `float` | `RowMajor` | `RowMajor` |
| TensorOp 8-by-8-by-4. | A | `half_t` | `ColumnMajor` | `ColumnMajorVoltaTensorOpCongruous<16>` |
| TensorOp 8-by-8-by-4. | B | `half_t` | `ColumnMajor` | `ColumnMajorVoltaTensorOpCrosswise<16>` |
| TensorOp 8-by-8-by-4. | C | `half_t` | `RowMajor` | `RowMajor` |
| TensorOp 8-by-8-by-4. | B | `half_t` | `RowMajor` | `RowMajorVoltaTensorOpCongruous<16>` |
| TensorOp 8-by-8-by-4. | A | `half_t` | `RowMajor` | `RowMajorVoltaTensorOpCrosswise<16>` |
| WmmaTensorOp (all matrix sizes and data types). | A,B,C | 由原运算类型给定 | `RowMajor, ColumnMajor` | `RowMajor, ColumnMajor` |

<a id="detail-10"></a>

## 为何 32 行转置会撞 bank，而读取同一字可能广播

以 32 个 4 B bank、32 位字为例，bank=(byte_address/4) mod 32。32 个线程按 stride=32 个 float 读同一列会访问同一 bank 的 32 个不同字；所有线程读取同一字则是广播。64-bit/128-bit 或矩阵指令按实际拆分的事务与 lane 布局分析。把 bank 说成 32 B 的旧表述应改为 bank 数 32、示例 bank 宽 4 B。

<a id="detail-11"></a>

## 分配 shared float tile[32][33] 多花多少

每行加一个 float，32×32→32×33，多 128 B，占原数组 3.125%；列访问的 stride 从 32 变 33，bank index 每 lane 递增 1。padding 改实际分配和 stride，写方读方要用同一布局。异或 swizzle 则改变地址置换，可在合适布局中不增加元素数，两者的条件不同。

<a id="detail-12"></a>

## B128 与 B128_32B 保留多少个低地址位

Swizzle<3,4,3> 用第 7–9 位异或 4–6 位，保留低四位。例 FP16[8][64] 的地址为 128·row+2·col；对 col=0，八行原 bank 均为 0，变换后为 0、4、8、12、16、20、24、28。B128_32B 对应 <2,5,2>，保留低五位。TMA layout 与 MMA/shared 读方要表达相同置换，否则数据即使无 bank conflict 也会读错。合法的无 swizzle、32/64/128 B 选择视描述符及指令而定。

<a id="detail-13"></a>

## padding、swizzle 和多级缓存各改变哪项开销

padding 改行距与 cosize；swizzle 用低位与另一组位异或，MN_SW32/64/128 和 K_SW32/64/128 的主序与周期不同。更多 stage 占更多存储，效果依驻留与延迟。

<a id="detail-14"></a>

## make_tensor

在明确给定 iterator/pointer 时与 layout 组成 view；给元素类型和静态 layout 的 owning 重载可分配内部存储。复制非 owning view 只保留访问同一存储的方式。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60010-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## SM80 的 double A/B 主序怎样决定 shared layout

对同为 TensorOp 的 FP64 kernel，用 A 与 B 两个输入主序匹配完整 DefaultMmaCore 特化，再读两个 shared 布局。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60010-type-selections.tsv)

## 相关条目

[A/B/C 的布局、主序和每线程访问宽度](E60020-mma-operand-layout-and-access-width.md) · [tile、thread 切片与 copy atom](E60003-thread-partition-and-copy-atoms.md)
