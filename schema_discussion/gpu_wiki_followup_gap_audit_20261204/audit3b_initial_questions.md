# 第三轮 B 自拟 holdout 题（读目录前立题）

每题只给下列目录，独立重启，不借上一题的命中文件。时间取本机 UTC。

|题|给定目录|工程问题|
|---|---|---|
|H1|microbench/nvidia/b300/|要用 pointer chase 估算一次热 L2 依赖读的延迟，能否把大 working set 的 DRAM 跑分或高并行 GB/s 当成同一个数？找 B300 原始命中条件与单位。|
|H2|microbench/nvidia/b300/|warp 里交换 32-bit 标量，在寄存器用 SHFL 和写读 shared 的 bank conflict 性质是否一样？我想找实际测到的 shuffle 数据、它的依赖形态和单位，而非凭次数选快者。|
|H3|microbench/nvidia/b300/|做 GEMM epilogue 时，同事说“TMEM 读一次的延迟乘以 32 就是 x32 的代价”。有没有读出重复数/形状不同的实测，可以否定或支持这种外推？|
|H4|microbench/nvidia/b300/|warpgroup 把同一个全局地址反复喂给 atomicAdd，能拿地址分散的 throughput 预估热点么？从目录查是否有同地址/分散或其他 atomic 条件实测；没有就指出缺口。|
|H5|microbench/nvidia/b300/|MMA 标称峰值拿来做小 K pipeline 预算，单条 tcgen05.mma 的依赖延迟与 steady-state 发射代价应该取同一个数吗？请找至少一种输入精度的实测口径。|
|H6|microbench/nvidia/b300/|warp 都访 shared 时，stride=1 与 stride=32 的广播或冲突说法怎么区分？能从此目录拿到固定元素宽度下 stride 变化的测量吗？|
|H7|programming/ptx/|向 128B tile 发异步 copy 后，producer 已等到 bulk group 完成，我的另一个 warp 可以直接消费 shared 吗？哪个方向、哪种 completion primitive 或可见性约束才适用？|
|H8|programming/cute-dsl/|写 CuTe tiled copy，想用动态 M 尾块，能用 padding 或 predication 避免越界？找可执行的条件或调用例，而非仅凭 tile layout 判断有效地址。|
|H9|profile/nsight-compute/nvidia-sm103/2025.4.0.0/|时间线有 barrier stall 和很低的 eligible warps；该版本有哪个 scheduler 类计数/派生指标来判断是否真的发射空泡？求指标名或获取命令，以及缺样限制。|
|H10|profile/nsight-compute/nvidia-sm103/2026.1.0.0/（以实际目录名为准）|有 throughput 百分比想与前一个 NCU 的 occupancy/issue 数据横比。如何核对 SM103 版本及同名指标的单位/来源？能否把每份 list 中的名称当成一次实测？|
