# 各发射条件下的 BFFMA2

选择指令和活动 warp 后，先核独立累加器、掩码和共存负载。op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。循环回边中的代价包括控制指令。 [返回主题](instructions.md#units-bffma2) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-ab4e19311c90"></a>BFFMA2<br>源格未单列计时窗；measured | 线程=1024；掩码=0xffffffff；活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]；调度器=[0, 1, 2, 3]；执行单元=FP16x2-ALU(packed)；被测指令=BFFMA2；格式=bf16x2(packed)；独立累加器=8；依赖=all-independent；共跑=exclusive；谓词=all-32-lane；探针=compute_units_ext.cu；驱动脚本=drive_compute_units_ext.py；GPU=1；阶段=table | throughput_op_per_cyc_sm=44.518 op/cyc/SM；elem_per_cyc_sm=89.036 elem/cyc/SM；issue_occupancy_cyc_per_unit_per_warp=23.0018 cyc/unit/warp；cyc_per_loop_instr=12.2676 cyc/loop-instr；pct_of_structural_limit=34.8 % | `get c:compute_units_ext/8af4dc5b` · [未报告字段](#missing-9ec9e22e5be1) |

## 执行旁证与缺项

| 对应工况 | 状态 | 执行条件或原格未给的量 |
| --- | --- | --- |
| <a id="v-60aeebc40913"></a>`get c:compute_units_ext/8af4dc5b` · [未报告字段](#missing-9ec9e22e5be1) | 核验 | 启动资源/regs_per_thread=22 reg32/thread；启动资源/spill_bytes=0 B；启动资源/threads=1024 count；启动资源/regs_used_of_65536=22528 reg32 |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-9ec9e22e5be1"></a>BFFMA2 | coexist_degradation、latency_cyc 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |
