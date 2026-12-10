# 单目录首次落点与结果
索引数含起始页。不将正文内找词算“仓级 grep”；独立真题已在 questions 中，以下按首次选路记。此前见过的索引/条目见题面文件首句。
|题|目录可见线索，首次目的地、索引数/无关正文数、额外找词|抵达后事实和缺口|
|---|---|---|
|D1|B300:32“指令缓存拐点”→E20038；同起点:40“取指与寄存器读模型”→E20108。各1/0。没有跨库搜|E20038#instruction-footprint:3,7ff 单线程四 FFMA 累加器，16→32→64KiB =1.0284→1.1397→2.1062 cyc/instr；E20108#instruction-fetch:44–45，连续 L1/L2 18.3842/49.2481 cyc/line，:15 标 experimental。可答。|
|D2|B300:21“双卡 NVLink”→E20005，1/0。页内查 peer/bidir/cudaMemcpyPeerAsync/67108864，原目录仅 NVLink|#p2p:121,134–141 针对 512 MiB 两方向各取7次中位 sum；真正同时双向 #nvlink-p2p-conditions:188,191,194 为 256/1/16 MiB，例 16MiB=451.97 每方向/903.94 GB/s 合计；GPU4/6 窗另计。64 MiB 双向的原始测量量不足。512 MiB 的 CE write vs SM write 是另矩阵。建议同页相邻入口指向矩阵及并发窗口。|
|D3|B300:40“控制流与同步释放模型”→E20107，1/0。按问题含“事件模拟器”命中，目录无 BSYNC/BAR.SYNC.DEFER_BLOCKING。页内用 BSYNC/BAR/cta release 搜|E20107#control-branch:24–35，predicated_on=1，taken=0/1 控制包络13/16、fallthrough resolve 8/6 cycles；#synchronization-cta-release:136–142，release 间隔2、defer-stop 距离5、1/4/8/16/32 actual_participant_warps 对应14 cycles，不是分支的固定值。应将准确 SASS 名的准入回实现核，不把这个 CTA anchor 自行视为本拼法 guard。|
|D4|B300:37“FlashKDA 分相”→E20052，1/0。search phase,row_cycles,regular,chunk_end|#row-phases 与 #whole-kernel:85–93，N16 chunk_end=192 行，row 67596.401、kernel 70330.179 cycles，epi/prologue 是kernel的1.665%/2.222%。裸“0.5”未给单位或 phase 名，不能映射整次 API。首次即命中。|
|D5|B300:39“指令服务与结果可用”→E20103，1/0，页内查 LDC,LDCU|#service-result-completion:114–115，LDC issue/result/completion 0/1/1 是结构约定，return_chain=2、return_interval=2/SM service interval=2；LDCU return_chain=4。可查但需能区别 E20039 的 LDC 实测。宜在 B300 直列“查 LDC 地址模式还是 SASS 模型字段？”各达准确锚。|
|D6|cute-cpp README:71 → E60021#contract/:11 首选正确主题，1/0；但交代些通则及 SM100，不能回答 SM90, 16 B, EpilogueScheduleAuto。本地程序目录再查 TmaAlignment/AlignmentC/AlignmentD/can_implement，下钻 E60011+E60012 两篇近邻，仍无 Auto 的完整 guard|实际模板或分派不明。不能用“row-major”反推出 D 的向量宽、C=void 特例，需固定原件确认。命中主题，首点未提供答案。|
