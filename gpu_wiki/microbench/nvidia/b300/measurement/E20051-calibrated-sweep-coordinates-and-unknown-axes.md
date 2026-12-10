# E20051 扫描点、拟合与未给出的物理轴

MMA 连发曲线七点的第一项是 45.8，旧实验明确标出的 in_flight=64 则为 130.5。索引 0 只表示顺序。另有同输入确认的例子：burst 1/4、另一 warp 读取同段 shared 的整窗均摊分别为 59.0/49.25 cyc/条。

**返回下标何时能对应切实的工作点，缺轴或单位时能计算到哪一步？**

<a id="axis-and-unit"></a>

## 横轴、单位与可比较的点

| 参数、探针或派生请求 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| arch/issue_cost.mma.default.back_to_back_cyc.curve[0] | 130.5 | 旧曲线在 in_flight=64 的投影为 130.5。 新七点曲线覆盖旧数组，[0] 改为 45.8，不可认为两次实验都在相同并发度。 |

| 给定工况及序号 | 读数与性质 | 对应测量与边界 |
| --- | --- | --- |
| in_flight 档位未定 · 发起开销 / mma / 默认条件 / back to back cyc / curve[0] | 45.8 · 该曲线未给单位，字段名含 cyc | 该曲线待核。 平均每条/整窗数与边际斜率另属口径，不做一一映射。 基线旧曲线只明示 64→130.5。 发起开销 / mma / 默认条件 / 发起占用（cyc） |
| in_flight 档位未定 · 发起开销 / mma / 默认条件 / back to back cyc / curve[1] | 45.5 · 该曲线未给单位，字段名含 cyc | 该曲线待核。 平均每条/整窗数与边际斜率另属口径，不做一一映射。 基线旧曲线只明示 64→130.5。 发起开销 / mma / 默认条件 / 发起占用（cyc） |
| in_flight 档位未定 · 发起开销 / mma / 默认条件 / back to back cyc / curve[2] | 100.3 · 该曲线未给单位，字段名含 cyc | 该曲线待核。 平均每条/整窗数与边际斜率另属口径，不做一一映射。 基线旧曲线只明示 64→130.5。 发起开销 / mma / 默认条件 / 发起占用（cyc） |
| in_flight 档位未定 · 发起开销 / mma / 默认条件 / back to back cyc / curve[3] | 62.9 · 该曲线未给单位，字段名含 cyc | 该曲线待核。 平均每条/整窗数与边际斜率另属口径，不做一一映射。 基线旧曲线只明示 64→130.5。 发起开销 / mma / 默认条件 / 发起占用（cyc） |
| in_flight 档位未定 · 发起开销 / mma / 默认条件 / back to back cyc / curve[4] | 64.0 · 该曲线未给单位，字段名含 cyc | 该曲线待核。 平均每条/整窗数与边际斜率另属口径，不做一一映射。 基线旧曲线只明示 64→130.5。 发起开销 / mma / 默认条件 / 发起占用（cyc） |
| in_flight 档位未定 · 发起开销 / mma / 默认条件 / back to back cyc / curve[5] | 64.2 · 该曲线未给单位，字段名含 cyc | 该曲线待核。 平均每条/整窗数与边际斜率另属口径，不做一一映射。 基线旧曲线只明示 64→130.5。 发起开销 / mma / 默认条件 / 发起占用（cyc） |
| in_flight 档位未定 · 发起开销 / mma / 默认条件 / back to back cyc / curve[6] | 130.5 · 该曲线未给单位，字段名含 cyc | 该曲线待核。 平均每条/整窗数与边际斜率另属口径，不做一一映射。 基线旧曲线只明示 64→130.5。 发起开销 / mma / 默认条件 / 发起占用（cyc） |
| burst_n=1 · 发起开销 / mma / 默认条件 / 发起占用（cyc） / curve[0] | 59.0 · cyc/条（整窗除以 NB） | 具名工况互证。 单 CTA，另一 warp 对同段 SMEM。 TMA 为 4 KiB tile。 每条均摊与边际斜率分列。 |
| burst_n=4 · 发起开销 / mma / 默认条件 / 发起占用（cyc） / curve[1] | 49.25 · cyc/条（整窗除以 NB） | 具名工况互证。 单 CTA，另一 warp 对同段 SMEM。 TMA 为 4 KiB tile。 每条均摊与边际斜率分列。 |
| issuers=1 · 发起开销 / mma / 默认条件 / issuer split speedup / curve[0] | 1.0 · × 相对单 issuer | 具名镜像。 mirror 明指原量，发行 warp 分处不同 scheduler 时解释。 固定总发射数的另一对照为 1.31×。 sched remaining / S1 issuer split speedup |
| issuers=2 · 发起开销 / mma / 默认条件 / issuer split speedup / curve[1] | 1.47 · × 相对单 issuer | 具名镜像。 mirror 明指原量，发行 warp 分处不同 scheduler 时解释。 固定总发射数的另一对照为 1.31×。 sched remaining / S1 issuer split speedup |
| issuers=4 · 发起开销 / mma / 默认条件 / issuer split speedup / curve[2] | 1.6 · × 相对单 issuer | 具名镜像。 mirror 明指原量，发行 warp 分处不同 scheduler 时解释。 固定总发射数的另一对照为 1.31×。 sched remaining / S1 issuer split speedup |
| N∈{32,64}，两档均为44.0 · 发起开销 / mma / issue occupancy by n / curve[0] | 44.0 · cyc/新增 MMA（小 R 斜率） | 同值成对。 M128 K32，同一次形状扫描。 源投影两行数值相同，不能逐一指认旧 YAML 索引。 |
| N∈{32,64}，两档均为44.0 · 发起开销 / mma / issue occupancy by n / curve[1] | 44.0 · cyc/新增 MMA（小 R 斜率） | 同值成对。 M128 K32，同一次形状扫描。 源投影两行数值相同，不能逐一指认旧 YAML 索引。 |
| M128 N128 K32 · 发起开销 / mma / issue occupancy by n / curve[2] | 43.63 · cyc/新增 MMA（小 R 斜率） | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N256 K32 · 发起开销 / mma / issue occupancy by n / curve[3] | 119.0 · cyc/新增 MMA（小 R 斜率） | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N32 K32 · 发起开销 / mma / pipe occupancy by n / curve[0] | 44.17 · cyc/tile-mma（大 R 斜率） | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N64 K32 · 发起开销 / mma / pipe occupancy by n / curve[1] | 51.52 · cyc/tile-mma（大 R 斜率） | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N128 K32 · 发起开销 / mma / pipe occupancy by n / curve[2] | 64.17 · cyc/tile-mma（大 R 斜率） | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N256 K32 · 发起开销 / mma / pipe occupancy by n / curve[3] | 128.16 · cyc/tile-mma（大 R 斜率） | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N32 K32 · 发起开销 / mma / tensor efficiency by shape / curve[0] | 36.2 · % 每 SM 峰值 | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N64 K32 · 发起开销 / mma / tensor efficiency by shape / curve[1] | 62.2 · % 每 SM 峰值 | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N128 K32 · 发起开销 / mma / tensor efficiency by shape / curve[2] | 99.9 · % 每 SM 峰值 | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| M128 N256 K32 · 发起开销 / mma / tensor efficiency by shape / curve[3] | 100.0 · % 每 SM 峰值 | 具名工况互证。 四个固定 M128/K32 的 N 档对照，数值在本系列唯一。 M64 对照另列。 |
| burst_n=4 · 发起开销 / tma load / 默认条件 / 发起占用（cyc） / curve[1] | 71.25 · cyc/条（整窗除以 NB） | 具名工况互证。 单 CTA，另一 warp 对同段 SMEM。 TMA 为 4 KiB tile。 每条均摊与边际斜率分列。 |
| burst_n=16 · 发起开销 / tma load / 默认条件 / 发起占用（cyc） / curve[2] | 52.0 · cyc/条（整窗除以 NB） | 具名工况互证。 单 CTA，另一 warp 对同段 SMEM。 TMA 为 4 KiB tile。 每条均摊与边际斜率分列。 |
| burst_n=1 · 发起开销 / tmem ld / 默认条件 / 发起占用（cyc） / curve[0] | 8.0 · cyc/burst 整窗 | 具名工况互证。 32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。 NB>1 时与每条和边际斜率分列，NB=1 的整窗数值与每条相同。 |
| burst_n=4 · 发起开销 / tmem ld / 默认条件 / 发起占用（cyc） / curve[1] | 11.0 · cyc/burst 整窗 | 具名工况互证。 32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。 NB>1 时与每条和边际斜率分列，NB=1 的整窗数值与每条相同。 |
| burst_n=16 · 发起开销 / tmem ld / 默认条件 / 发起占用（cyc） / curve[2] | 23.0 · cyc/burst 整窗 | 具名工况互证。 32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。 NB>1 时与每条和边际斜率分列，NB=1 的整窗数值与每条相同。 |
| burst_n=64 · 发起开销 / tmem ld / 默认条件 / 发起占用（cyc） / curve[3] | 71.0 · cyc/burst 整窗 | 具名工况互证。 32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。 NB>1 时与每条和边际斜率分列，NB=1 的整窗数值与每条相同。 |

这 30 个曲线点中，18 项能回到具名 cell，3 项有明确镜像，另 2 项同为 `44.0`、只能与 N=32/64 成对归属；其余 7 个 back-to-back 点缺少原 `in_flight` 横轴。查阅时按各行的分母、几何及序号取用，数值相同不能用来反推两个旧下标的次序。

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [TCGEN05 MMA 的发射、完成和供数](../tensor/E20003-tcgen05-mma-issue-and-completion.md#mma-issue)
