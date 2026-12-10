# 扫描曲线上的单点怎样归入实际工况

以下各项按具名操作、来源修订和出现该结果的工况列出。 [返回主题](instructions.md#mma-issue) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 数组下标、窗口与精确配对

| 给定工况及原索引 | 本索引的读数和计量身份 | 对应测量与边界 |
| --- | --- | --- |
| <a id="v-464e3b7e0fb9"></a>in_flight 档位未定 · `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[0]` | 45.8 · 原投影未给单位；字段名含 cyc | 原投影待核。平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。 · `get c:mma_shape_ext/b2540ca5` · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` |
| <a id="v-77356557f15f"></a>in_flight 档位未定 · `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[1]` | 45.5 · 原投影未给单位；字段名含 cyc | 原投影待核。平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。 · `get c:mma_shape_ext/b2540ca5` · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` |
| <a id="v-de07998bd50b"></a>in_flight 档位未定 · `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[2]` | 100.3 · 原投影未给单位；字段名含 cyc | 原投影待核。平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。 · `get c:mma_shape_ext/b2540ca5` · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` |
| <a id="v-15af664cfd01"></a>in_flight 档位未定 · `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[3]` | 62.9 · 原投影未给单位；字段名含 cyc | 原投影待核。平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。 · `get c:mma_shape_ext/b2540ca5` · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` |
| <a id="v-c2848a85dda4"></a>in_flight 档位未定 · `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[4]` | 64.0 · 原投影未给单位；字段名含 cyc | 原投影待核。平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。 · `get c:mma_shape_ext/b2540ca5` · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` |
| <a id="v-7aea0b84114a"></a>in_flight 档位未定 · `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[5]` | 64.2 · 原投影未给单位；字段名含 cyc | 原投影待核。平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。 · `get c:mma_shape_ext/b2540ca5` · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` |
| <a id="v-3f2e5bcbdebe"></a>in_flight 档位未定 · `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[6]` | 130.5 · 原投影未给单位；字段名含 cyc | 原投影待核。平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。 · `get c:mma_shape_ext/b2540ca5` · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc` |
| <a id="v-e2b43af46d3c"></a>burst_n=1 · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc.curve[0]` | 59.0 · cyc/条（整窗除以 NB） | 具名工况互证。单 CTA，另一 warp 对同段 SMEM 读。TMA 为 4 KiB tile。每条均摊与边际斜率分列。 · `get c:async_occupancy/426c88c0` |
| <a id="v-9cd881f22a03"></a>burst_n=4 · `get q:arch/issue_cost.mma.default.issue_occupancy_cyc.curve[1]` | 49.25 · cyc/条（整窗除以 NB） | 具名工况互证。单 CTA，另一 warp 对同段 SMEM 读。TMA 为 4 KiB tile。每条均摊与边际斜率分列。 · `get c:async_occupancy/ab956bd3` |
| <a id="v-5deb0bf05db4"></a>issuers=1 · `get q:arch/issue_cost.mma.default.issuer_split_speedup.curve[0]` | 1.0 · × 相对单 issuer | 具名镜像。mirror 明指原量；发行 warp 分处不同 scheduler 时解释。固定总发射数的另一对照为 1.31×。 · `get q:arch/sched_remaining.S1_issuer_split_speedup` |
| <a id="v-eafa545b9f22"></a>issuers=2 · `get q:arch/issue_cost.mma.default.issuer_split_speedup.curve[1]` | 1.47 · × 相对单 issuer | 具名镜像。mirror 明指原量；发行 warp 分处不同 scheduler 时解释。固定总发射数的另一对照为 1.31×。 · `get q:arch/sched_remaining.S1_issuer_split_speedup` |
| <a id="v-63db59583083"></a>issuers=4 · `get q:arch/issue_cost.mma.default.issuer_split_speedup.curve[2]` | 1.6 · × 相对单 issuer | 具名镜像。mirror 明指原量；发行 warp 分处不同 scheduler 时解释。固定总发射数的另一对照为 1.31×。 · `get q:arch/sched_remaining.S1_issuer_split_speedup` |
| <a id="v-2586b711a330"></a>N∈{32,64}，两档均为44.0 · `get q:arch/issue_cost.mma.issue_occupancy_by_n.curve[0]` | 44.0 · cyc/新增 MMA（小 R 斜率） | 同值成对。M128 K32，同一次形状扫描。源投影两行数值相同，不能逐一指认旧 YAML 索引。 · `get c:mma_shape_ext/7ec47b5c` · `get c:mma_shape_ext/8dacc5ff` |
| <a id="v-1fd4eaaa85a3"></a>N∈{32,64}，两档均为44.0 · `get q:arch/issue_cost.mma.issue_occupancy_by_n.curve[1]` | 44.0 · cyc/新增 MMA（小 R 斜率） | 同值成对。M128 K32，同一次形状扫描。源投影两行数值相同，不能逐一指认旧 YAML 索引。 · `get c:mma_shape_ext/7ec47b5c` · `get c:mma_shape_ext/8dacc5ff` |
| <a id="v-3ee9b29162c8"></a>M128 N128 K32 · `get q:arch/issue_cost.mma.issue_occupancy_by_n.curve[2]` | 43.63 · cyc/新增 MMA（小 R 斜率） | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/a8f83fe3` |
| <a id="v-a0fd4d2bde64"></a>M128 N256 K32 · `get q:arch/issue_cost.mma.issue_occupancy_by_n.curve[3]` | 119.0 · cyc/新增 MMA（小 R 斜率） | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/ba3d0b58` |
| <a id="v-94f75a13c0ee"></a>M128 N32 K32 · `get q:arch/issue_cost.mma.pipe_occupancy_by_n.curve[0]` | 44.17 · cyc/tile-mma（大 R 斜率） | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/7ec47b5c` |
| <a id="v-4547aeddfc93"></a>M128 N64 K32 · `get q:arch/issue_cost.mma.pipe_occupancy_by_n.curve[1]` | 51.52 · cyc/tile-mma（大 R 斜率） | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/8dacc5ff` |
| <a id="v-53cbe793f0a6"></a>M128 N128 K32 · `get q:arch/issue_cost.mma.pipe_occupancy_by_n.curve[2]` | 64.17 · cyc/tile-mma（大 R 斜率） | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/a8f83fe3` |
| <a id="v-ecceaa6ff22c"></a>M128 N256 K32 · `get q:arch/issue_cost.mma.pipe_occupancy_by_n.curve[3]` | 128.16 · cyc/tile-mma（大 R 斜率） | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/ba3d0b58` |
| <a id="v-f6622ca5a161"></a>M128 N32 K32 · `get q:arch/issue_cost.mma.tensor_efficiency_by_shape.curve[0]` | 36.2 · % 每 SM 峰值 | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/7ec47b5c` |
| <a id="v-49cc1b82a288"></a>M128 N64 K32 · `get q:arch/issue_cost.mma.tensor_efficiency_by_shape.curve[1]` | 62.2 · % 每 SM 峰值 | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/8dacc5ff` |
| <a id="v-00a9fdb97725"></a>M128 N128 K32 · `get q:arch/issue_cost.mma.tensor_efficiency_by_shape.curve[2]` | 99.9 · % 每 SM 峰值 | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/a8f83fe3` |
| <a id="v-3f08fc1fe18d"></a>M128 N256 K32 · `get q:arch/issue_cost.mma.tensor_efficiency_by_shape.curve[3]` | 100.0 · % 每 SM 峰值 | 具名工况互证。四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。 · `get c:mma_shape_ext/ba3d0b58` |
| <a id="v-bea9fcbffd3b"></a>burst_n=4 · `get q:arch/issue_cost.tma_load.default.issue_occupancy_cyc.curve[1]` | 71.25 · cyc/条（整窗除以 NB） | 具名工况互证。单 CTA，另一 warp 对同段 SMEM 读。TMA 为 4 KiB tile。每条均摊与边际斜率分列。 · `get c:async_occupancy/53447d78` |
| <a id="v-d753b0ef2a78"></a>burst_n=16 · `get q:arch/issue_cost.tma_load.default.issue_occupancy_cyc.curve[2]` | 52.0 · cyc/条（整窗除以 NB） | 具名工况互证。单 CTA，另一 warp 对同段 SMEM 读。TMA 为 4 KiB tile。每条均摊与边际斜率分列。 · `get c:async_occupancy/7023aac2` |
| <a id="v-e3d9007f3625"></a>burst_n=1 · `get q:arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve[0]` | 8.0 · cyc/burst 整窗 | 具名工况互证。32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。NB&gt;1 时与每条和边际斜率分列；NB=1 的整窗数值与每条相同。 · `get c:async_occupancy/831030b7` |
| <a id="v-1008f870196c"></a>burst_n=4 · `get q:arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve[1]` | 11.0 · cyc/burst 整窗 | 具名工况互证。32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。NB&gt;1 时与每条和边际斜率分列；NB=1 的整窗数值与每条相同。 · `get c:async_occupancy/4a892954` |
| <a id="v-6cf8b21ee8f2"></a>burst_n=16 · `get q:arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve[2]` | 23.0 · cyc/burst 整窗 | 具名工况互证。32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。NB&gt;1 时与每条和边际斜率分列；NB=1 的整窗数值与每条相同。 · `get c:async_occupancy/aadde839` |
| <a id="v-079e1ab7b862"></a>burst_n=64 · `get q:arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve[3]` | 71.0 · cyc/burst 整窗 | 具名工况互证。32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。NB&gt;1 时与每条和边际斜率分列；NB=1 的整窗数值与每条相同。 · `get c:async_occupancy/2a4d4670` |
