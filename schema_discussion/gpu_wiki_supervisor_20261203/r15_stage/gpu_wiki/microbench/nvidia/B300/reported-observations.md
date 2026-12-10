# 使用者上报的条件与待验证现象

以下各项属于 ATH 用户上报的 pending-review 带。复现步骤和环境见各自 get 的 repro/hw_context。未通过原探针 harness，报告者的数值只供核查该复现，不计入确证实测。 [返回主题](instructions.md#timing-windows) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 待复核

| 原主题及设备 | 报告者观察 | 原方法与回查 |
| --- | --- | --- |
| <a id="reported-compute-pr010"></a>compute/PR010 · [sm_103a, CUDA 13.2, B300, cc 10.3, 148 SM, 228KB, device 4] | 所述 BF16 WMMA 使用通用加载和 MOVM，少累加器案例受共享读约束，增 tile 的实得仅约 1.28 倍。 | SASS 静态检查、运行前后计时 · `get pr:compute/PR010` |
| <a id="reported-compute-pr015"></a>compute/PR015 · [B300, sm_103a, 148 SM, CUDA 13.2, 1 CTA/SM] | 同 TMEM/SMEM 预算的 KV 宽256 比128约慢 9%，热态 92.4 对 84.8µs。 | 未明示 · `get pr:compute/PR015` |
| <a id="reported-compute-pr017"></a>compute/PR017 · [B300, sm_103a, 148 SM, 2.032 GHz, compute_103a, device 2] | F8F6F4 的 F16 累加器可启动，但把结果简单解为 64 列 F16x2 无法验证；与 F16-kind 单独区分。 | 编译可接受性 · `get pr:compute/PR017` |
| <a id="reported-cp-async-bulk-tensor-pr001"></a>cp_async_bulk_tensor/PR001 · [sm_103a, CUDA 13.2, B300, L20D, cc 8.9, device 5] | 远端 cluster arrive 与把 TMA 完成直接写向对端对象是不同合同，后者本例未完成。 | 编译可接受性、运行返回/正确性 · `get pr:cp_async_bulk_tensor/PR001` |
| <a id="reported-cp-async-bulk-tensor-pr012"></a>cp_async_bulk_tensor/PR012 · [sm_103a, CUDA 13.2, B300, L20D, cc 8.9, device 0] | rank4 无 swizzle 的 TensorMap 可通过维序安排产生 K-major INTER 的 SMEM 字节顺序。 | 编译可接受性、运行返回/正确性 · `get pr:cp_async_bulk_tensor/PR012` |
| <a id="reported-dequant-bitops-pr009"></a>dequant_bitops/PR009 · [sm_103a, CUDA 13.x, B300, L20D, device 7, compute_103a] | 数据相关的 FP4/FP8 LUT 从常量区转到 SMEM，该 GEMM1 从 4165 到 1496 µs。 | 未明示 · `get pr:dequant_bitops/PR009` |
| <a id="reported-formats-pr016"></a>formats/PR016 · [B300, sm_103a, 148 SM, 2.032 GHz, compute_103a, device 2] | FP8 x4 随机舍入打包限所试 FP32 源，第一源放最高字节；八 warp 子步 628 cyc，两个 x2 加合并为 614。 | 编译可接受性 · `get pr:formats/PR016` |
| <a id="reported-instructions-pr007"></a>instructions/PR007 · [sm_103a, CUDA 13.x, B300, L20D, device 7, 148 SM] | 逐 lane 不同常量索引的查表受重放拖累，改用 ALU 反量化显著缩短该 NVFP4 GEMM。 | 运行前后计时 · `get pr:instructions/PR007` |
| <a id="reported-instructions-pr038"></a>instructions/PR038 · [sm_103a, B300, cc 10.3, compute_103a] | 另一份指称 N128 的 F16 D 仍占 128 列，所试按行映射有 16507/32768 半字错，具体布局仍有争议。 | 编译可接受性 · `get pr:instructions/PR038` |
| <a id="reported-launch-pr042"></a>launch/PR042 · [B300, sm_103a, cc 10.3, 148 SM, CUDA 13.x] | 短 kernel 的热 CUDA Graph replay 在此样例约额外 2–2.5µs，dispatch 与 kernel 时间须区分。 | 未明示 · `get pr:launch/PR042` |
| <a id="reported-mbarrier-pr025"></a>mbarrier/PR025 · [B300, sm_103a, cc 10.3, 148 SM, 233472 B, 65536 regs, CUDA 13.2, compute_103a] | 18 warp/CTA、1 CTA/SM 的流水中额外 arrive 的边际成本约 1.4 cyc/arrive，不能代替单发延迟。 | 与规格/库对照 · `get pr:mbarrier/PR025` |
| <a id="reported-mma-sync-ldmatrix-pr008"></a>mma_sync_ldmatrix/PR008 · [sm_103a, CUDA 13.x, B300, L20D, cc 10.3, device 7, 148 SM] | 换用较宽共享读所需 padding 使双缓冲由 64KiB 升到 78KiB、驻留由 3 降至 2，抵消读指令节省。 | 未明示 · `get pr:mma_sync_ldmatrix/PR008` |
| <a id="reported-packed-half-math-pr004"></a>packed_half_math/PR004 · [sm_103a, CUDA 13.2, nvcc V13.2.51, B300, L20D, device 5] | FP32 成对 FMA/add/mul 在自报目标各为一条双宽 SASS，max 的同形态未通过；这是代码形态。 | SASS 静态检查、编译可接受性 · `get pr:packed_half_math/PR004` |
| <a id="reported-packed-half-math-pr022"></a>packed_half_math/PR022 · [B300, sm_103a, cc10.3, 148 SM, CUDA 13.2] | 从 F32 动态压成 F16x2 再做指数的转换成本可能盖过发射节省，直接得到 F16 输入时条件不同。 | 编译可接受性 · `get pr:packed_half_math/PR022` |
| <a id="reported-packed-half-math-pr023"></a>packed_half_math/PR023 · [B300, sm_103a, cc 10.3, 148 SM, L20D, sm_89, CUDA 13.2, compute_103a] | F16x2 的 EX2 报 0.52 warp-inst/cyc/SM，元素速率约 33/SM/cyc，接近标量。 | 编译可接受性、运行返回/正确性 · `get pr:packed_half_math/PR023` |
| <a id="reported-scheduler-pr039"></a>scheduler/PR039 · [sm_103a, B300, L20D, cc 8.9, cc 10.3, CUDA 13.x, device 2] | 148 个同工作 CTA 的生存时长随 SM 位置出现约 10% 离散，基准比较需考虑位置和波次。 | 编译可接受性 · `get pr:scheduler/PR039` |
| <a id="reported-scheduler-pr041"></a>scheduler/PR041 · [B300, sm_103a, cc 10.3, 148 SM, CUDA 13] | 从已同步 stream 发空 kernel 的 event 包络约 5.31µs，参数、动态 SMEM 和 grid 改动在该对照影响小。 | 编译可接受性 · `get pr:scheduler/PR041` |
| <a id="reported-setmaxnreg-pr026"></a>setmaxnreg/PR026 · [B300, sm_103a, cc 10.3, 148 SM, 65536 regs, 233472 B, CUDA 13.2, compute_103a] | 报告的 896 线程构建已按 72 寄存器编译，事后提高硬件预算没有恢复编译时未分配的寄存器。 | 编译可接受性、与规格/库对照、运行返回/正确性 · `get pr:setmaxnreg/PR026` |
| <a id="reported-softmax-pr020"></a>softmax/PR020 · [B300, sm_103a, cc 10.3, 148 SM, compute_103a] | 八 warp 的 softmax 子步中，位近似 EXP2 因转换受限慢于原生 EX2，1092 对 614 cyc。 | 编译可接受性 · `get pr:softmax/PR020` |
| <a id="reported-sync-pr014"></a>sync/PR014 · [B300, sm_103a, 148 SM, CUDA 13.2, compute_103a, 1 CTA/SM, 133120 B, 167 reg] | 用 test_wait 热轮询替代 try_wait 睡眠，该 FP8 attention 从 84.8 增至 93.2µs；这是热整核 A/B。 | 编译可接受性 · `get pr:sync/PR014` |
| <a id="reported-tcgen05-alloc-pr006"></a>tcgen05_alloc/PR006 · [sm_103a, CUDA 13.2, B300, device 4] | 报告者的特定编译/启动条件下含 alloc 的驻留查询得到 1 CTA/SM，需与已测 permit、资源及 N-split 分开核对。 | 编译可接受性 · `get pr:tcgen05_alloc/PR006` |
| <a id="reported-tcgen05-dealloc-pr002"></a>tcgen05_dealloc/PR002 · [sm_103a, CUDA 13.2] | 单 kernel 混用 group1 与 group2 在函数级被 ptxas 拒，同核的尾部切换不可依靠。 | 编译可接受性 · `get pr:tcgen05_dealloc/PR002` |
| <a id="reported-tcgen05-ld-pr005"></a>tcgen05_ld/PR005 · [sm_103a, CUDA 13.2, B300, device 4] | 八 warp 的同列 TMEM 读取重复前四 warp 的 datapath，跨组分工应按列区区分。 | 编译可接受性 · `get pr:tcgen05_ld/PR005` |
| <a id="reported-tcgen05-mma-pr003"></a>tcgen05_mma/PR003 · [sm_103a, CUDA 13.2, B300, L20D, cc 8.9, device 5] | M256N256K16 双 CTA 的纯发起窗口每 SM 四 tile 为 507.5 cyc，等每 SM 工作单 CTA 为 510.8；完成通知另有约 151 cyc 的组间差。 | 编译可接受性 · `get pr:tcgen05_mma/PR003` |
| <a id="reported-tcgen05-mma-pr011"></a>tcgen05_mma/PR011 · [sm_103a, CUDA 13.2, B300, L20D, cc 8.9, device 0] | E4M3 双 K-major、M128N128、普通 FP8 的 idesc 0x08200010 在本例逐项对齐。 | 编译可接受性、运行返回/正确性 · `get pr:tcgen05_mma/PR011` |
| <a id="reported-tcgen05-mma-pr013"></a>tcgen05_mma/PR013 · [sm_103a, B300, L20D, cc 8.9, CUDA 13.x, device 1] | M128、FP8 K32，输出 N128/64 的开销约 64/48 cyc；输出减半不等于耗时减半。 | 编译可接受性 · `get pr:tcgen05_mma/PR013` |
| <a id="reported-tcgen05-mma-pr018"></a>tcgen05_mma/PR018 · [B300, sm_103a, cc 10.3, 148 SM, 228KB, compute_103a] | 自报 F8F6F4/F16 占 128 列且低半存值；与 PR028/030/038 的读回模型一起复核。 | 编译可接受性、运行返回/正确性 · `get pr:tcgen05_mma/PR018` |
| <a id="reported-tcgen05-mma-pr019"></a>tcgen05_mma/PR019 · [B300, sm_103a, cc 10.3, 148 SM, compute_103a] | FP8 的 N128/64/32 各约 64.04/48.02/45.45 cyc，固定总输出下两次/四次窄操作更慢。 | 编译可接受性 · `get pr:tcgen05_mma/PR019` |
| <a id="reported-tcgen05-mma-pr021"></a>tcgen05_mma/PR021 · [B300, sm_103a, cc10.3, 148 SM, compute_103a, CUDA 13] | 所试 .x8.pack::16b 需八目的寄存器，报告跨 16 列；条件限该 F16 累加读回模型。 | 未明示 · `get pr:tcgen05_mma/PR021` |
| <a id="reported-tcgen05-mma-pr024"></a>tcgen05_mma/PR024 · [B300, sm_103a, cc 10.3, 148 SM, 233472 B, CUDA 13.2, compute_103a] | 直接从 BF16 套用 SW128 描述符到该 FP8 形状的六种尝试失败；同构建的 INTER 对照通过。 | 编译可接受性、参数扫量、运行返回/正确性 · `get pr:tcgen05_mma/PR024` |
| <a id="reported-tcgen05-mma-pr027"></a>tcgen05_mma/PR027 · [B300, sm_103a, CUDA 12.x] | 报告者称普通 FP8 的 F16 D 未按元素宽度把列数减半。PR028 曾撤回，PR030 再撤回该撤回。 | 编译可接受性、运行返回/正确性 · `get pr:tcgen05_mma/PR027` |
| <a id="reported-tcgen05-mma-pr028"></a>tcgen05_mma/PR028 · [B300, sm_103a, cc 10.3, CUDA 13.x, 148 SM, device 3] | 此记录一度撤回 PR027 的列数判断，称读取错误也可能来自布局；该表内保留后续 PR030。 | 编译可接受性、运行返回/正确性 · `get pr:tcgen05_mma/PR028` |
| <a id="reported-tcgen05-mma-pr029"></a>tcgen05_mma/PR029 · [B300, sm_103a, cc 10.3, 148 SM, 228KB, compute_103a] | 自报普通 FP8 的 F16 累加仍用 128 列；列内格式与 PR038 等读图冲突须复核。 | 编译可接受性、运行返回/正确性 · `get pr:tcgen05_mma/PR029` |
| <a id="reported-tcgen05-mma-pr030"></a>tcgen05_mma/PR030 · [B300, sm_103a, cc 10.3, CUDA 13.x, 148 SM] | 报告者撤回 PR028，重新主张 F16 不释放列；F32 对照零错，仍属未通过 harness 的提案。 | 编译可接受性 · `get pr:tcgen05_mma/PR030` |
| <a id="reported-tcgen05-mma-pr031"></a>tcgen05_mma/PR031 · [B300, sm_103a, cc 10.3, CUDA 13.x, 148 SM] | 普通 E4M3 的 B-MN idesc 可执行；不要把针对 block_scale 的双 K-major 限制外推。 | 编译可接受性、运行返回/正确性 · `get pr:tcgen05_mma/PR031` |
| <a id="reported-tcgen05-mma-pr032"></a>tcgen05_mma/PR032 · [sm_103a, B300, nvcc 12.x, compute_103a] | 普通 E4M3 的 B-MN、LBO1024/SBO128/LT0 在该形状按 N 连续字节布置可逐项读对。 | 编译可接受性、参数扫量、运行返回/正确性 · `get pr:tcgen05_mma/PR032` |
| <a id="reported-tcgen05-mma-pr035"></a>tcgen05_mma/PR035 · [sm_103a, B300, nvcc 12.x, compute_103a] | 固定总工作将 N128 改两次 N64 或四次 N32，分别需 1.50 与约 2.84 倍的 MMA 时间。 | 编译可接受性 · `get pr:tcgen05_mma/PR035` |
| <a id="reported-tcgen05-mma-pr036"></a>tcgen05_mma/PR036 · [sm_103a, B300, nvcc 12.x, compute_103a] | 在该按 M 分的 M256N128 双 CTA 里每侧仍持 N128 列，报告每 SM 的计算成本比约 1。 | 编译可接受性 · `get pr:tcgen05_mma/PR036` |
| <a id="reported-tcgen05-mma-pr037"></a>tcgen05_mma/PR037 · [sm_103a, B300, nvcc 12.x, compute_103a] | 双 CTA 的 M256 以 rank×128 加本地 warp×32+lane 定行，各侧按自身 M128 输出布局读取。 | 编译可接受性、分析/估计 · `get pr:tcgen05_mma/PR037` |
| <a id="reported-tcgen05-mma-pr040"></a>tcgen05_mma/PR040 · [sm_103a, B300, L20D, cc 8.9, cc 10.3, CUDA 13.x, device 2] | E4M3 的 B-MN 直读行主序 V 虽位级等价，T2944/3328/5632 的整体额外耗时约 12.5/16.5/30µs。 | 编译可接受性 · `get pr:tcgen05_mma/PR040` |
| <a id="reported-tma-gather-scatter-pr033"></a>tma_gather_scatter/PR033 · [sm_103a, B300, nvcc 12.x, compute_103a] | 无 swizzle 的四维 TensorMap 交换箱体外轴，能从行主序 FP8 直接形成所验证的 MN-major B 排列。 | 编译可接受性、运行返回/正确性 · `get pr:tma_gather_scatter/PR033` |
| <a id="reported-tma-gather-scatter-pr034"></a>tma_gather_scatter/PR034 · [sm_103a, B300, nvcc 12.x, compute_103a] | 16B 内层维度的 16KB tile 需要约 1024 次小请求，该 attention 整核慢约 20–26µs。 | 编译可接受性 · `get pr:tma_gather_scatter/PR034` |
