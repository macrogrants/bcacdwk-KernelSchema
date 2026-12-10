# E50013　向量访问的对齐与尾部保护

float4 一次读 16 B，实际指针（含切片 offset）须 16 B 对齐。令 n4=n//4，只有 j<n4 的线程读写向量，尾部从 4*n4 至 n−1 各一次标量处理。单独保证分配基址对齐不足以支持 offset=1 个 float 的切片。

适用条件为 CUDA C++，基址和偏移同时满足自然对齐；元素数、向量宽度、线程分工。

<a id="contract"></a>

## 输入和验证

例如 n=7，由一个向量搬 0–3，再标量搬 4、5、6。源和目的都要过对齐检查。做 dot/reduce 时还要把尾项贡献并入同一参考；消去一次越界不应顺带漏掉最后三项。

<a id="instruction-dtype"></a>

## float4、FP16/BF16 和 FP32 累加分别改变什么

4 个 FP32 连续值可用对齐到 16 B 的向量访问；有尾部时需掩码或标量余项，两端的 layout 和长度都要匹配。输入压为 FP16/BF16 可减小流量并改变可用算术路径，仍可保留 FP32 累加，最后输出转换和溢出/舍入条件单列。

<a id="legacy-gemm-vector-pipeline"></a>

## float4、shared padding 与双缓冲的收益会互相抵消吗

对齐两端的 16 B 地址与长度可用 float4 合并读写，余数仍需处理；列向 shared 的 bank 映射可能由 padding 或 swizzle 改善，但 padding 行距又会破坏下一行的 16 B 对齐。

<a id="detail-4"></a>

## 按该示例能否断言第 2 段访问均为跨步

取 blockDim.x=256，每个 warp 的 t=0…31 各取一个对齐起点的 FP32。旧式 idx=blockIdx.x*t+256 在 block 0 广播单个字、block 1 连续、block 2 步长 2，分别落入 1、4、8 个 32 B sector。先代入 block 和 lane，再判断访存模式；这些计数不含缓存命中或整核时长。对照 idx=blockIdx.x×blockDim.x+threadIdx.x 时，blockDim.x=256 下三个块都只覆盖四个连续 sector。

<a id="detail-5"></a>

## 读取 Point3D.x 为何仍能合并部分请求

32 个 lane 只读各点的 x，float x/y/z 连排、结构跨度 12 B、数组起点按 32 B 对齐。128 B 有效数据落在 12 个 sector；分列的 x 数组触及 4 个。读取 y/z、换对齐或改变访问宽度须重新算；一个 warp 发出的内存请求和触及的 sector 含义各异。

<a id="detail-6"></a>

## 把 float tile[32][32] 改成 [32][33]，列读和行首向量对齐分别怎样

按 32 个 4 B bank 的一次 warp 标量读计算，读不同的 tile[lane][c]，行距 32 字时 32 个地址在同一 bank；行距 33 时每个 bank 一个字。行距 2 时每 bank 两个不同字，同一地址则可广播。行距 33 是 132 B，即使行 0 有 16 B 对齐，行 1/2/3 的行首余数也是 4/8/12；移植 float4 行向量前应逐行验地址。

<a id="detail-7"></a>

## MMA 加载采用 swizzle 时，A 的生产和消费如何保持一致

LeetCUDA 的 FP16 16 列 A tile 把每行分成起点 j=0、8 的两组，每组 8 个 half。映射取 ((j/8 XOR i/4) mod 2)×8，行 0–3 保留 (0,8)，4–7 交换到 (8,0)，8–11 保留，12–15 再互换。生产端 128-bit 写入和 ldmatrix 的行指针都用这一映射，B 的对应原子路径另核。它只映射组起点；不能拿返回值作为所有标量 j 的列号。

<a id="detail-8"></a>

## README 中的 0 bank conflict 和 58.61 TFLOP/s 属于同一个设备窗吗

原 NCU 文本为 1024³、设备字段仅 Device 0、CC 8.9。同一 grid 128×64、block 32 的 naive/swizzle，ldsm.sum 从 2097152 到 0；同一 grid 8×8、block 256 的 warp-tiled 两核从 2359296 到 0，模板末参也由 0,0 变 0,8。它们提供 LDSM 冲突计数而没有生产版本与两个对应时长。后续明确写 RTX 3080 Laptop 的 4096³、W=1、R=10 时间 0.00392888→0.00234496 s，约 1.68 倍；不能把两个窗口拼为同卡归因。

<a id="ldsm-control-windows"></a>

## 怎样用 load/store 两侧的 bank 指标对照 swizzle

LeetCUDA 该版本示例同时出现采集命令注释、bank 计数和计时。先在采集端 --query-metrics 确认支持的 l1tex 指标名，分开读 shared load、store 和 LDSM 的冲突子项，再依 kernel/launch 的 grid、block、dtype 核计数。同一名称的 load 和 store 聚合列不可代换。保留注释或源码目标 sm_89 的示例没有独立测量值。1024³ 的 CC 8.9 冲突输出和另一个 RTX 3080 Laptop 4096³ 的 W=1、R=10 计时分别解读。

<a id="cuda-access-lane-address"></a>

## 线程相邻时，怎样逐地址计算 sector 和向量尾部

全活跃 32 个 lane 连续读 4 B FP32 且对齐 32 B sector 时覆盖 4 个 sector，首地址偏移 4 B 则跨入 5 个 sector；跨步索引、AoS `Point3D.x` 与 SoA 分列的 sector 对照见上文 [按 block/lane 算 sector](#detail-4) 与 [Point3D.x 合并分析](#detail-5)。改用 `float4`（每次 16 B）时，须同时处理非 4 倍数尾部及原指针/子视图偏移。社区资料中给出的未对齐带宽惩罚百分比缺乏统一卡型、缓存与采样口径，不可当作固定罚时。

<a id="cuda-access-tile-residency"></a>

## 共享 tile 的 padding、归并和拷贝完成条件有何关系

`float tile[32][32]` 改为 `[32][33]` 对列读 bank 冲突与 `float4` 行首对齐的影响见 [上文计算](#detail-6)。共享 tile 的典型 CTA 生命周期为：线程协作装入 tile → `barrier` 后消费 → 下一轮覆盖前再次同步；改用异步拷贝则按对应 copy group 或 `mbarrier` phase 等待。增大 shared padding 或多级缓冲也可能减少每 SM 可驻留 CTA 数。

<a id="cuda-access-warp-control"></a>

## 如何区别分歧、predication、vote 与 warp shuffle

分支按 lane 数据变化可能让不同活跃子集依次执行，按 warp 一致的分支可避免同一 warp 内的路径分裂。短路径是否 predicated 由实际 SASS 判断。shuffle 的 source lane 必须在参与掩码内；跨 warp 的交换还需 shared 和同步。将 not_selected、barrier、scoreboard 与原指令数据流对上再归因。

<a id="cuda-access-launch-window"></a>

## 短 kernel 应比较 graph、融合还是常驻 worker

若计算本身约 1 µs，宿主调度可占很大部分。事件对 GPU 同一流内工作计时，API wall 包含提交与等待，两者分开。复用 CUDA Graph 需付首次捕获、实例化并保持地址/依赖可重放；融合可去掉中间写回和 launch，可能增加寄存器/共享占用；persistent worker 可摊销启动，却会改变队列、尾部和其他工作抢占条件。不要把某次图的倍数作为普适收益。

<a id="cuda-access-hidden-extra"></a>

## 哪些隐式行为会改变同一次 A/B

浮点字面量或整数运算类型提升、昂贵除法/取余、隐式 host sync 与进程 spin-wait 都可能在不同层消耗时间。应通过 `f` 后缀与显式类型核对 FP32 路径，且带符号负数不可直接用右移替代向零截断的除法。结合 CPU 时间线、高占比 `cudaDeviceSynchronize`、`LDL`/`STL` 与 `ptxas` spill 定位问题，既不要把同步等待全算成 kernel 耗时，也不要凭 local 空间单个计数反推 spill 原因。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50013-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[tile、thread 切片与 copy atom](../cute-cpp/E60003-thread-partition-and-copy-atoms.md) · [比较器、原位输出和浮点容差](E50022-numeric-oracles-and-observable-outputs.md)
