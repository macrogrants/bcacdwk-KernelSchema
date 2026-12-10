# R3B　只给目录的验收题

每一题从给定目录的 README 打开。先写选中的第一篇、读过的其他正文和结论，再独立检验。每题可用题内条件，不能预设编号、正文文件名或全库 grep。

| 题 | 给定目录 | 技术问题 |
| --- | --- | --- |
| B01 | profile/nsight-compute/nvidia-sm103/2025.4.0.0 | campaign-3 的两个 01 都是 range/action 0，能从哪一份读 DRAM 写量，哪一份读平均 SM 时钟？各给完整文件名、核、寄存器、几何和原单位。计算其中可计算的 GB/s。 |
| B02 | programming/cuda-cpp | TRTLLM-gen 的 Q 是 [4,8,128] E4M3FN，已有 128×64 的 scale。起点 124 和 125 能否复用？传 dtype 字符串不预置 out，或只传 FP4Tensor，分别会给什么对象和存储？ |
| B03 | programming/cuda-cpp | FP16 paged prefill 已给有 stride 的 FP32 LSE 又关掉 return_lse，怎么判它有没有被填？在 cascade 里换成 BF16 S、令 mask 来自 [真,假,假,真,真,假] 的 [::2]，源码会跳过哪几行？ |
| B04 | programming/cute-dsl | 定长 BF16、head dim 128、非因果无窗口，B=2、Hkv=1、Hq=4。尝试 (160,128) 与 (256,128) 的稀疏反向，SM90 和 103 怎样选择？稠密 SK=385 遇 2CTA 开关，dK 临时区要几字节？缺 dq_write_order 时 deterministic 能否通过？ |
| B05 | programming/cute-cpp | 例 89 中 M128、N256、VS16，把 K 从 64 变成 96、L=2，两个 scale 的有效元素数、下一批首地址与第二 K 原子如何核？能由此推断 GEMM 已运行吗？ |
| B06 | programming/ptx | 多设备各有一个 FP32，需求分别为本线程拿到和、在各设备本地加同一个数、向各设备写同一结果。每种用哪条指令、哪个 VA？读的 acquire/relaxed/release 怎样从编译结果区分？ |
| B07 | profile/nsight-compute/nvidia-sm103/2026.1 | Tensor active 近零，想找能说明指令路径的正控、准确的 collector patch 和真的 GEMM 输出验证。先看哪个入口？哪些结果能连在同一个 Session 上？ |
| B08 | profile/nsight-compute/nvidia-sm103/2026.1 | 变更前后应用吞吐 250→275 GB/s，单 launch 80→92 ns；after 显示 0/0 和 EFFECTIVE。能否宣布优化通过、按哪个窗计算变化？双方都无吞吐只有时长又会怎样？ |
