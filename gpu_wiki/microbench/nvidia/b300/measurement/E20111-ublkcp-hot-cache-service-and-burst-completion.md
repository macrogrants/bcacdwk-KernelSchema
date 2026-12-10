# E20111 UBLKCP 热缓存的服务和末次等待

热 L2、1,024 B UBLKCP.S.G、lane 0 发起并等同一 barrier，按 U≥1 的 OLS 拟合为 67.71 cyc/op。协议为 16 launches×33 次、两轮；末尾 wait 的截距与服务斜率分别约束完成和持续发起。

**U 与载荷改变时怎样从同一 barrier/OLS 对照提取每操作服务？**

<a id="service-and-completion"></a>

## 服务斜率与末次等待完成

下两表依次列出作者对本条件的原始测量观察，以及它们在 CycleScope 模型中的对应分支；均以同次操作与计时器确定分母，模型常量与结构回退另列。

| 对象与配置 | 原统计量及值 | 计时、分母及证据 |
| --- | --- | --- |
| UBLKCP.S.G uc-1024B-service · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 1024B payload，热 L2 | uc-1024B-service 67.71 cyc/op | OLS U≥1，16 launches×33 reps，两轮，热 · service ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G uc-4096B-service · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 4096B payload，热 L2 | uc-4096B-service 68.93 cyc/op | OLS U≥1，16 launches×33 reps，两轮，热 · service ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G uc-16384B-service · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 16384B payload，热 L2 | uc-16384B-service 126.65 cyc/op | OLS U≥1，16 launches×33 reps，两轮，热 · ,1467 · service ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G uc-32768B-service · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 32768B payload，热 L2 | uc-32768B-service 260.76 cyc/op | OLS U≥1，16 launches×33 reps，两轮，热 · service ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G mc-4096B-service · dc2/4 压至 dc2+，rank0 发，每侧本地 barrier，自身完成，U=0/1/2/4，service 拟合 U=1/2/4 · 4096B payload，热 L2 | mc-4096B-service 67.02 cyc/op | OLS U≥1，16 launches×33 reps，两轮，热 · ,1467 · service ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G mc-16384B-service · dc2/4 压至 dc2+，rank0 发，每侧本地 barrier，自身完成，U=0/1/2/4，service 拟合 U=1/2/4 · 16384B payload，热 L2 | mc-16384B-service 124.54 cyc/op | OLS U≥1，16 launches×33 reps，两轮，热 · ,1467 · service ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G uc-1024B-completion · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 1024B payload，热 L2 | uc-1024B-completion 408.04 cycles | 校正同源 SASS offsets，elapsed(U1)−elapsed(U0)，两轮，热 · completion ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G uc-4096B-completion · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 4096B payload，热 L2 | uc-4096B-completion 422.65 cycles | 校正同源 SASS offsets，elapsed(U1)−elapsed(U0)，两轮，热 · ,1467 · completion ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G uc-16384B-completion · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 16384B payload，热 L2 | uc-16384B-completion 515.56 cycles | 校正同源 SASS offsets，elapsed(U1)−elapsed(U0)，两轮，热 · completion ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G uc-32768B-completion · dc0–1，lane 0 发、等同一 barrier，U=0/1/2/4/8，32 KiB×8 省略 · 32768B payload，热 L2 | uc-32768B-completion 594.86 cycles | 校正同源 SASS offsets，elapsed(U1)−elapsed(U0)，两轮，热 · completion ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G mc-4096B-completion · dc2/4 压至 dc2+，rank0 发，每侧本地 barrier，自身完成，U=0/1/2/4，service 拟合 U=1/2/4 · 4096B payload，热 L2 | mc-4096B-completion 419.83 cycles | 校正同源 SASS offsets，elapsed(U1)−elapsed(U0)，两轮，热 · completion ·历史测量，模型格关联同一作者结果，无额外独立样本 |
| UBLKCP.S.G mc-16384B-completion · dc2/4 压至 dc2+，rank0 发，每侧本地 barrier，自身完成，U=0/1/2/4，service 拟合 U=1/2/4 · 16384B payload，热 L2 | mc-16384B-completion 564.15 cycles | 校正同源 SASS offsets，elapsed(U1)−elapsed(U0)，两轮，热 · completion ·历史测量，模型格关联同一作者结果，无额外独立样本 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| storage.async.service_start.root/operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 67.71 cycles/op | 2-run means, L2 hot, 16 launches × 33 reps，OLS on U>=1，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| storage.async.service_start.root/operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 126.65 cycles/op | 2-run means, L2 hot, 16 launches × 33 reps，OLS on U>=1，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| storage.async.service_start.root/operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 260.76 cycles/op | 2-run means, L2 hot, 16 launches × 33 reps，OLS on U>=1，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| storage.async.service_start.root/operation_class=UBLKCP/bulk_direction=load/destination_count=2-4294967295 124.54 cycles/op | 2-run means, L2 hot, 16 launches × 33 reps，OLS on U>=1，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| storage.tma.completion.root/operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 408.04 cycles | 2-run means, L2 hot, 16 launches × 33 reps，offset-corrected elapsed U1 minus U0，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| storage.tma.completion.root/operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 515.56 cycles | 2-run means, L2 hot, 16 launches × 33 reps，offset-corrected elapsed U1 minus U0，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| storage.tma.completion.root/operation_class=UBLKCP/bulk_direction=load/destination_count=0-1 594.86 cycles | 2-run means, L2 hot, 16 launches × 33 reps，offset-corrected elapsed U1 minus U0，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| storage.tma.completion.root/operation_class=UBLKCP/bulk_direction=load/destination_count=2-4294967295 564.15 cycles | 2-run means, L2 hot, 16 launches × 33 reps，offset-corrected elapsed U1 minus U0，dc0-1, U=0/1/2/4/8 except 32 KiB × 8 omitted 3% SE/run agreement，corrected one-process/family，controlled multicast does not establish DRAM suppression |
| UBLKCP.S.G service slope, 4 KiB dc0–1 68.93 cyc/op | orthogonal service slope over U vs completion，two-run mean，corrected one-process/family，dc0–1，old linear wait 未确定 / 作者来源记录，该次原始样本未发布 |
| UBLKCP.S.G completion, 4 KiB dc0–1 422.65 cycles | same run，4 KiB completion marked above 3% threshold / 作者来源记录，该次原始样本未发布 |
| UBLKCP.S.G multicast completion_own 4 KiB 419.83 cycles | dc2+/cluster 2,4，rank0 own-destination，4 KiB service 67.02 cyc/op flagged experimental (all multicast slopes over U∈{1,2,4})，no DRAM request count / 作者来源记录，该次原始样本未发布 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [TMA bulk 发起、预取与完成](../memory/E20021-tensor-memory-accelerator-bulk-and-prefetch.md#issue-and-completion)
