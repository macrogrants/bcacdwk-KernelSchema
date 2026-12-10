# 增补的只给目录地址任务（读各目录 README 前先固定）
- microbench/nvidia/b300：编写动态 shared 缓冲后，想判断把 per-block shared 调到约 200 KiB 后能否同时保留两个 CTA；模型上的 2 CTA 和实际 launch 的证据去哪里？只收到该目录。
- programming/cute-cpp：为 SM103 block-scaled GEMM 给 mainloop 留 SMEM，两条 operand 环、scale 环分别有几级？如何解释只改 1CTA/2CTA 会改 barrier 计数？只收到该语言目录。
- profile/nsight-compute/nvidia-sm103/2026.1：规约内核显示 pipe 计数接近零，想先找一个同 GPU 的 GEMM 作正向对照并区分“所采指标没有计这条路”与“机器没有发出 Tensor 指令”。能从目录找到带指标名、有效工况及实测的证据吗？
