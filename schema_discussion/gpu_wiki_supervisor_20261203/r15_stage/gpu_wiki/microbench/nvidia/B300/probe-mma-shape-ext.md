# MMA 形状与依赖

按具体 MMA 形状、group、数据类型和等待点比较拟合斜率，保留小 burst 的离散差分。 [返回主题](instructions.md#mma-issue) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：GPU=[GPU5]；reps=[nrep=1500]。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-008245341433"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E3；axis=M=128，N=128，K=32，KMUL=1；probe=mma_shape_probe | m_cyc_per_mma=67.46 cyc/mma；m_eff_K=32 effective K | `get c:mma_shape_ext/120b2c3c` |
| <a id="v-24e1d1d42d4c"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E4；axis=op=mma，quantity=fixed_overhead_cyc；probe=issue_slot_probe | m_intercept_cyc=229.1 cyc；m_R1_cyc_per_burst=274.9 cyc/burst | `get c:mma_shape_ext/25e51b4d` |
| <a id="v-def5407b5d20"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E2；axis=M=128，N=128，K=32；probe=mma_shape_probe | m_issue_cyc=43.63 cyc；m_pipe_cyc=64.17 cyc/tile-mma；m_flop_per_mma=1048576 FLOP/mma；m_eff_pct_perSM=99.9 % | `get c:mma_shape_ext/2f89526a` |
| <a id="v-f3d418b45bff"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E4；axis=op=mma，quantity=issue_occupancy_cyc；probe=issue_slot_probe | m_slope_cyc=45.51 cyc；m_slope_points/0=45.53 cyc/新增 MMA；m_slope_points/1=46.51 cyc/新增 MMA；m_slope_points/2=45.5 cyc/新增 MMA | `get c:mma_shape_ext/35988d47` |
| <a id="v-373289c5745a"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E3；axis=M=128，N=128，K=64，KMUL=2；probe=mma_shape_probe | m_cyc_per_mma=64.17 cyc/mma；m_eff_K=64 effective K | `get c:mma_shape_ext/3e404951` |
| <a id="v-5e224a6e3810"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E1；axis=M=128，N=32，K=32；probe=mma_shape_probe | m_issue_cyc=44.0 cyc；m_pipe_cyc=44.17 cyc/tile-mma；m_flop_per_mma=262144 FLOP/mma；m_eff_pct_perSM=36.2 % | `get c:mma_shape_ext/7ec47b5c` |
| <a id="v-06d408bc6edf"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E1；axis=M=128，N=64，K=32；probe=mma_shape_probe | m_issue_cyc=44.0 cyc；m_pipe_cyc=51.52 cyc/tile-mma；m_flop_per_mma=524288 FLOP/mma；m_eff_pct_perSM=62.2 % | `get c:mma_shape_ext/8dacc5ff` |
| <a id="v-da0e6bead1ec"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E2；axis=M=64，N=128，K=32；probe=mma_shape_probe | m_issue_cyc=44.0 cyc；m_pipe_cyc=64.17 cyc/tile-mma；m_flop_per_mma=524288 FLOP/mma；m_eff_pct_perSM=50.0 % | `get c:mma_shape_ext/a64d0c82` |
| <a id="v-95b18437c6ef"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E1；axis=M=128，N=128，K=32；probe=mma_shape_probe | m_issue_cyc=43.63 cyc；m_pipe_cyc=64.17 cyc/tile-mma；m_flop_per_mma=1048576 FLOP/mma；m_eff_pct_perSM=99.9 % | `get c:mma_shape_ext/a8f83fe3` |
| <a id="v-c0cad2731d35"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E4；axis=op=mma，quantity=queue_credit_depth；probe=issue_slot_probe | m_knee_R=5 in-flight count；m_curve_cyc_per_mma/R1=274.9 cyc/mma；m_curve_cyc_per_mma/R2=160.2 cyc/mma；m_curve_cyc_per_mma/R4=103.1 cyc/mma；m_curve_cyc_per_mma/R6=102.2 cyc/mma；m_curve_cyc_per_mma/R8=92.3 cyc/mma；m_curve_cyc_per_mma/R16=76.8 cyc/mma；m_curve_cyc_per_mma/R32=70.5 cyc/mma | `get c:mma_shape_ext/b2540ca5` |
| <a id="v-0eebcc2371d4"></a>mma_shape_ext<br>["nrep=1500"]；measured | E=E1；axis=M=128，N=256，K=32；probe=mma_shape_probe | m_issue_cyc=119.0 cyc；m_pipe_cyc=128.16 cyc/tile-mma；m_flop_per_mma=2097152 FLOP/mma；m_eff_pct_perSM=100.0 % | `get c:mma_shape_ext/ba3d0b58` |
