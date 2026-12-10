# B300 张量指令与矩阵运算

[B300 总目录](../README.md) › 张量指令与矩阵运算（9 篇）

先区分三类路径：**`tcgen05` 异步 UMMA 与 TMEM 读写/分配/搬运/同步**看 `E20003`、`E20006`、`E20028`–`E20030`、`E20041`；**warp 级 `mma.sync` 与 `ldmatrix`**看 `E20031`；**整核 GEMM 时长与 148 SM SS/TS 峰值口径**看 `E20048`、`E20049`。按形状查模拟器参数表去 [E20101](../models/E20101-tensor-pipeline-issue-interval-by-kind.md)、[E20102](../models/E20102-tensor-completion-latency-by-kind.md) 与 [E20109](../models/E20109-tensor-memory-allocation-copy-and-service.md)。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E20003 TCGEN05 MMA 的发射与完成](E20003-tcgen05-mma-issue-and-completion.md#mma-issue) · [N128 五形态供数](E20003-operand-supply.tsv) | 各发等待、成组末尾等待和双 SM 计时各涵盖什么？ | BF16 单/双 CTA，F8F6F4 burst · [N128 供数与独立 bank 计数](E20003-tcgen05-mma-issue-and-completion.md#operand-supply-by-form) · [整次 GEMM 的 CUDA 时间](E20048-whole-kernel-gemm-shape-and-clock.md#matched-shapes) |
| [E20006 TMEM 读写与等待](E20006-tensor-memory-load-store-and-wait.md) · [TMEM 在途深度及中性共跑](E20006-tmem-ilp.tsv) | 同一 x128 读宽为什么会测到两种等待时间？ | 每步 wait 的 101 cyc，有旁路工作的 545.81 cyc · [M64 行标记读回与有效 lane](E20006-tensor-memory-load-store-and-wait.md#tcgen05-ld-operands-and-participants) |
| [E20028 TMEM 列的分配与归还](E20028-tensor-memory-allocation-and-release.md) | 哪些参与者能分配或归还列，冷分配要等多久？ | alloc/dealloc、relinquish，CTA group 1/2 |
| [E20029 SMEM 到 TMEM 的搬运](E20029-tensor-memory-copy-and-shift.md) | tcgen05.cp 或 shift 如何分别计算持续搬运和单次完成？ | 128×256b、128 个在途，commit 通知 |
| [E20030 Tensor Core 的同步](E20030-tensor-core-commit-wait-and-fence.md) · [屏障深度与组宽的 18 个窗口](E20030-barrier-depth-group-size.tsv) | commit、wait 和 fence 分别由谁发出、等哪一次完成？ | mbarrier、wait::ld/st，空组基线 |
| [E20031 warp 矩阵与 fragment](E20031-warp-matrix-instructions-and-fragment-loads.md) | mma.sync、ldmatrix 的依赖、独立累加和读回各测什么？ | m16n8k16、x4，矩阵布局与转置 · [S8 K32 两组持续测量](E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp) · [逐窗原数](E20031-dense-s8-windows.tsv) |
| [E20041 FP4 操作数与 scale 布局](E20041-fp4-matrix-operand-layout-and-scale.md) | 怎样放置 FP4 半字节和 scale，怎样检验每个输出？ | K-major 8×32 INTER，NVFP4 block16 |
| [E20048 整核 GEMM](E20048-whole-kernel-gemm-shape-and-clock.md#matched-shapes) | 怎样用 M/N/K 和一次完整调用的时间复算 GEMM 吞吐？ | 2MNK，BF16 decode、M=64 · [tcgen05 每发或每组等待](E20003-tcgen05-mma-issue-and-completion.md#mma-issue) |
| [E20049 SS/TS 与张量峰值](E20049-tensor-peak-by-cta-group-and-operand-source.md) | 一组单或双 CTA 的工作如何折算成每 SM 的峰值？ | [148 SM 模型的 SS/TS 与 A 供数条件](E20049-tensor-peak-by-cta-group-and-operand-source.md#ss-ts-peak) · [INT8 规格、warp 实测与 tcgen05 空值](E20049-tensor-peak-by-cta-group-and-operand-source.md#int8-denominators) |
