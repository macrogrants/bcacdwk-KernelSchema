# 给目录即可作答的复测题

独立读者每题只拿“起始目录”和问题；记录第一条可见链接、是否遇到无关页、几次点击到具体答案、所选输入和证据等级。可从首个答案正文找佐证。以下不含条目名或答案。

| 题 | 起始目录 | 问题 |
| --- | --- | --- |
| A01 | microbench/nvidia/b300 | 直方图输入分布使每个热点只有 32 个线程，而非整网格落入一个 bin。已有历史曲线能给出这两档的哪些量？能否抄用相邻独立 FP32 归约的 launch 作为曲线配置？ |
| A02 | microbench/nvidia/b300 | trace 分别出现 BSYNC、BAR.SYNC.DEFER_BLOCKING 与 BAR.RED.POPC.DEFER_BLOCKING。对 16 个 warp、其中后半晚到，哪些值是停顿组件，哪个模型量决定放行，哪种指令还向寄存器给出结果？ |
| A03 | microbench/nvidia/b300/memory | 64 KiB u32 的单 lane 日志同时出现 LDCU 和 LDG.E.CONSTANT，怎样找到各自的每 load 周期？若需求单上写 return_chain，应在哪一张表取哪个字段？ |
| A04 | microbench/nvidia/b300 | 每个 block 从 75 KiB 改成 76 KiB dynamic shared，希望三块一起驻留。如何用原实验的分母、block 预留和环境判断？设备属性中哪项决定要对函数 opt-in？ |
| A05 | microbench/nvidia/b300 | 一份日志是 SM peer write 的 [1][0]，另一份是两个 stream 每向 16 MiB。要分别填“payload 源→目的”“每向”和“双向 aggregate”，从哪条路径取值？ |
| A06 | microbench/nvidia/b300 | 四条随机行每行 256 B，4 stages、grid 148。怎么找这组 gather 的有用字节及带宽？一条 32 KiB bulk 等待的 cycles 可以替代哪个字段？ |
| A07 | programming/cute-cpp | Hopper row-major 输出，C 是 FP16 且声明 alignment=4 elements，D 是 FP16 且 alignment=16，另有自定义融合。Auto 和显式 TMA 分别先检查什么，增大 D 对齐能否使两路都通过？ |
| A08 | microbench/t-head/ppu001 | 对 rows=128 的 BF16 AIU 样例，单个 CTA 有几 warp？报告 GB/s 的字节分子及计时范围是什么？M890 的地址跨度和 2D 搬运能给出该卡的 GB/s 吗？ |
| A09 | microbench/nvidia/h100-pcie | 给定 M=2048、N=4096、K=8192，找两卡相同形状的 cuBLASLt 记录。在哪一个形状才有明确图注时长可独立核单位？能给其余形状统一换单位吗？ |
| A10 | microbench/nvidia/b200 | 记录 A 是 64 KB chunk 的队列扫描，记录 B 是 circuit5M。分别需要什么分母解释饱和和 speedup？是否可以算出这一矩阵由独立解压硬件节省的毫秒？ |
| A11 | microbench/nvidia/b300/tensor | 同一 M128N128K16，一项每次提交等待，另一项成组后才等。哪些数能比较单指令的热态，若要给 M=64 的完整 BF16 decode 报时应走哪条路径？ |
