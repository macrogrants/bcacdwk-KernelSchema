# E50006　Grouped GEMM 的 tile 坐标和有效行

各组 tile 数为 ceil(Mg/TM)×ceil(Ng/TN)，求其前缀和 P。对全局 tile t 找到满足 P[g]≤t<P[g+1] 的组，局部编号 t−P[g] 再按该组栅格次序解出 mn。持久 CTA 从本 block 编号起按 gridDim.x 加步长。masked 输入只写本组 row<M_actual，物理 backing 的补齐行须保护。

适用条件为 CUDA C++，按实际 batch/group/offset 区分 masked 与普通 grouped。

<a id="contract"></a>

## 输入和验证

若组 tile 数为 [2,0,3]，前缀为 [0,2,2,5]。全局 t=2 落在第 3 组的第一个 tile；对重复前缀用 upper_bound−1。不同 K 会改变每 tile 的工作量，即使相同 tile 数也可能有长尾。

<a id="bf16-grouped-gemm"></a>

## bf16_grouped_gemm

以 BF16 A/B 直接归约。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。原位写指定输出，返回 None。

<a id="bf16-grouped-gemm-masked"></a>

## bf16_grouped_gemm_masked

以 BF16 A/B 直接归约。只写 d[e,:masked_m[e]]，未选行必须保留。原位写指定输出，返回 None。

<a id="fp8-mxfp4-grouped-gemm"></a>

## fp8_mxfp4_grouped_gemm

FP8 A × MXFP4 packed B，A/B 的缩放沿 K32 展开。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。原位写指定输出，返回 None。

<a id="fp8-mxfp4-grouped-gemm-masked"></a>

## fp8_mxfp4_grouped_gemm_masked

FP8 A × MXFP4 packed B，A/B 的缩放沿 K32 展开。只写 d[e,:masked_m[e]]，未选行必须保留。原位写指定输出，返回 None。

<a id="fp8-scaled-grouped-gemm"></a>

## fp8_scaled_grouped_gemm

用 m_indptr 的相邻边界选当前 expert，空段跳过。源参考按被选的表示分别用 128 分块的 FP8 scale 或 K16 的 packed 解码帮助函数。改变 scale_major_mode 时核物理 stride。返回输出 tensor。

<a id="mxfp4-grouped-gemm"></a>

## mxfp4_grouped_gemm

A/B 都是 packed MXFP4，分别按 K32 解码 scale。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。原位写指定输出，返回 None。

<a id="mxfp4-grouped-gemm-masked"></a>

## mxfp4_grouped_gemm_masked

A/B 都是 packed MXFP4，分别按 K32 解码 scale。只写 d[e,:masked_m[e]]，未选行必须保留。原位写指定输出，返回 None。

<a id="mxfp8-grouped-gemm"></a>

## mxfp8_grouped_gemm

A/B 均由 MXFP8 的 K32 scale 恢复。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。原位写指定输出，返回 None。

<a id="mxfp8-grouped-gemm-masked"></a>

## mxfp8_grouped_gemm_masked

A/B 均由 MXFP8 的 K32 scale 恢复。只写 d[e,:masked_m[e]]，未选行必须保留。原位写指定输出，返回 None。

<a id="round-robin"></a>

## 用前缀和查某个 block 取哪个 tile

将各组的 tile 平铺到一个全局一维区间，CTA 使用自己的 block id 起步，每处理一次加 gridDim.x。例：三组各有 2、0、3 个 tile，前缀为 0、2、2、5。gridDim.x=2 时，CTA 0 取全局 0、2、4，即第一组局部 0、第三组局部 0、2；第二组没有有效工作。局部坐标再按该组 M/N 排布解码，不能拿总网格 M 代入。

<a id="triangle"></a>

## 对称 rank-2k 如何避免无效三角区

普通矩形 round-robin 会让部分 CTA 反复取到不用计算的上/下半区。下三角的方块可为第 i 行累计 i+1 个活动 tile；先由三角数确定工作编号 t 落入哪一行，再用 t 减去该行起点求列。3×3 的活动项顺序为 (0,0)、(1,0)、(1,1)、(2,0)、(2,1)、(2,2)。上三角交换宏观 i、j。非方形及不能整分的网格要核超出实际问题或三角区的 tile，不能把方阵简单推广。

<a id="visitor"></a>

## 哪些输入值得让 host 预先计算调度

默认 kDeviceOnly 由 warp 内每 lane 取一个问题，算它包含的 tile 数，再以 warp 前缀和建立各问题覆盖区间；命中当前全局 tile 的 lane 广播 problem_idx 和起始 tile。kHostPrecompute 预先为每个 block 保存一串 (problem_idx, problem_starting_tile)。当形状当前只在设备上可见，回传和预计算可能抵消收益；当 host 已有问题列表且可与其他 kernel 重叠，则可单独测这笔成本。各组 K 长度差异很大时，即使 tile 个数均分，CTA 的实际计算时间也会不同。按 K 排序后应核整批时长，短组与长组的新分配、调度开销和输出的组次序分别验。

<a id="problem-visitor-boundary"></a>

## 跨 GEMM 边界时哪个 tile 属于本 CTA

在旧 grouped `ProblemVisitor` 的轮转循环中，CTA 的工作序号从 `blockIdx.x` 开始，`advance(gridDim.x)` 跳至下一轮。三个 GEMM 若各有 2、5、1 个 tile，前缀为 [0,2,7,8]。gridDim.x=3 时，CTA 1 取全局编号 1、4、7，依次是问题 0 的局部 1、问题 1 的局部 2、问题 2 的局部 0。判断采用左闭右开区间，因此全局编号 7 已转到最后一组，8 结束。随后按该 GEMM 的排布拆局部 M/N 坐标。

<a id="stream-k-reduction-unit"></a>

## Stream-K 调度遇到没有 K 乘加的工作，应该结束还是继续

SM90 的 WorkTileInfo 用 k_tile_count 表示当前计算量，k_tile_remaining 跟踪整个工作单元剩余的 K tile。is_valid 在 count>0 或 is_separate_reduction 为真时成立。普通工作若 K_idx=4、count=2、每输出 tile 的 K tile 数为 6，则 is_final_split 为真；改为 count=1 就为假。独立归约单元 count=0 仍有效，此时 K_idx 被重用为 epilogue subtile 编号。主循环若只以 count==0 为结束条件，会跳过应进行的归约和写回。

<a id="detail-16"></a>

## 九个 tile 的 75% 是矩阵几何浪费还是最后一波空闲

假定 4 个等价槽、每槽一次处理一个等时 CTA，9 个完整 tile 需 3 波，槽利用率 9/12=75%。另设一槽，M=65、N=64，tile=64×64，单槽始终忙；若按整 tile 支出，输出几何覆盖率为 65/128。提高驻留 CTA、多阶段长短不一、尾部掩码均需更换模型。

<a id="detail-17"></a>

## 怎样识别静态持久 tile 与该 CTA 的下一块

scheduler tag、架构与 kernel 实例一起选择实现，并非所有 3.x 实例都持久。静态 SM90 例的 WorkTileInfo 有 M/N/L 与 valid；该类 is_final_split 返回真。由 blockIdx 取起点，按 grid 大小推进，按 max_swizzle_size 和 AlongM/AlongN/Heuristic 将线性 cluster 序号映回二维。此路径无需跨 CTA 部分和 workspace，grid 取值仍要结合可驻留的 cluster。

<a id="detail-18"></a>

## SM100 的四个 uint32_t 响应字能作 tile 坐标直接用吗

CLCResponse 的 4×uint32_t 共 16 B；调度有独立 pipeline、throttle 与多个 stage 的共享槽。发 query 后要等该槽完成并读成功标志，才可使用返回坐标。首 tile 可直接取 launch 坐标；后续领取与当前 MMA 的重叠取决于 stage 数和依赖。

<a id="detail-19"></a>

## Stream-K 的尾块如何得到完整输出

DataParallel 让 CTA 拥有整个输出 tile，SplitK 固定分割 K，StreamK 按 K tile 工作量划分，可跨输出 tile 边界。WorkTileInfo 的范围与所选模式决定是否最后一个 split。deterministic 可按 turnstile 顺序归并，nondeterministic 使用允许的原子路径。先按 splits、tile 数、累加类型求并初始化 workspace；最终负责者仅在部分和完整后执行 epilogue。

<a id="detail-20"></a>

## Grouped GEMM 适合宿主预排还是设备查找

device-only 可在 warp 内对题目求前缀起始 tile 并查归属，能用上一 kernel 产生的问题。host-precompute 先在宿主生成 (problem_idx,starting_tile) 并传设备，可在小题组摊销查找；复制/构建成本另计。SM120 的 group selector 要查该版本是否回落到 SM90Group。

<a id="detail-21"></a>

## PDL 权重预取为何只能提前读某些输入

两个 kernel 在同一 stream 按程序依赖配置启动。前驱显式触发，后继可对独立权重预取，读由前驱生产的 activation 前必须等待；源中的 SM90/SM100 GDC 构建开关与实际 launch 配置缺一均需重核。Example 63 的权重和激活依赖不同，是否有加速依形状和带宽测量。

<a id="detail-22"></a>

## heuristics 的 testlist 是否包含实测结果

旧流程为 JSON 提供 M/N/K、dtype、layout，CMake 指定目标如 90a、输入文件及每题配置数（例 5），工具输出候选配置的 testlist CSV。它覆盖的 dense dtype 与 SM9x/SM10x 取决于该版本，testlist 要送 profiler 在相同环境计时才得到排序结果。

<a id="detail-23"></a>

## CLC 领取失败和静态 persistent 的尾波分别怎样处理

静态调度按 gridStride 分配预定 tile。Blackwell CLC 向尚未启动的 CTA/cluster 提交取消请求，wait 后仅在成功时读回复的 CTA ID 并开始新 tile，失败时退出。H100 的静态例用 132 个 SM 作 grid 计算的输入，实际要查 SM 数、驻留和 cluster 约束。swizzle 可以独立于 persistent 选择；均匀矩阵与偏斜/并发负载的收益需分别计时，不能保证硬件领取一定快过原子队列。

<a id="detail-24"></a>

## MoE 的 contiguous、masked 和 K-grouped 是同一批次布局吗

contiguous 沿 M 拼有效 token，并用专家索引/offset 取该专家的 B；masked 为每专家分配 capacity、显式给真实 token 数，适于固定地址的 CUDA graph；K-grouped 把归约域按专家分组，多见于权重梯度。静态预排给每 CTA 归属，persistent 再动态领下一 tile。旧竞赛第四题权重 40% 是题目元数据，吞吐还需 token 直方图、padding 和真实 group shape。

<a id="detail-25"></a>

## tile 栅格沿 M 与沿 N 哪个输入复用

固定 m、相邻 n 对 A[m,:] 有重用，固定 n、相邻 m 对 B[:,n] 有重用。线性 tile 编号经主序、组大小、cluster 形状映为 (m,n)，只改变遍历与复用距离；实际硬件 CTA 发块顺序及 L2 驻留无法由索引保证。尾组不足 swizzle_size 时要处理余数。例 156 tile、148 同时驻留槽，第二波 8/148≈5.41%，整体两等时波平均 156/296≈52.7%。CLC 不能凭空创造更多独立 tile，Stream-K 可分归约但需要合并。

<a id="detail-26"></a>

## 原子取 tile、静态栅格与 Stream-K 的归约工作怎样区分

按 A/B 工作集、有效 L2、cluster 粒度选遍历组，M/N 比例和 batch 影响获益。静态持久用 blockIdx+q·gridDim，示例软件队列用 atomicAdd 取唯一索引并检查总 tile 数；Blackwell CLC 的成功响应是另一种取得工作的办法。Stream-K 还改变 K 的归属，跨 CTA 部分和需在最终 epilogue 前归并。只改 tile 坐标没有这些部分和。

<a id="detail-27"></a>

## 8192²×4096 的 4 GiB→576 MiB 为什么不是 4.5×

FP16、128×128 输出 tile，64×64=4096 块，一条 A/B 带分别为 1 MiB。无复用上界 8 GiB；A/B 各读一次的理想下界 128 MiB。按旧算法只复用 A 的估计为 64+4096=4160 MiB；与 576 MiB 比约 7.22，若把前者近似为 4 GiB 约 7.11。换成 K=8192，每个 tile 读 4 MiB、4096 个 tile 共 16 GiB。[比较两个 K 的输入流量](E50024-kernel-bottlenecks-by-measurement.md#raster-l2-bytes)。形状 2048³、4096³、8192³ 及 16384×1024 的旧表给两列相对值 5/5、15/18、22/28、8/8%；缺报告，不能从模型直接换算时间。

<a id="detail-28"></a>

## batch 与 Tensor Parallel 切分为何改变 swizzle 选择

不同 batch 若 A/B 独立，穿插 batch 会拉长复用距离；共享权重时可另行比较。TP 若切 N，每卡只读取本地 B 列，可能使工作集已能放入 L2。implicit convolution 的输出 tile 相邻性还要经 stride/dilation 映到真实输入地址。旧建议 L2 命中<60%、max_swizzle_size=8 只作调参起点；对同一形状保留计时和 DRAM/L2 counter 才能验效。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50006-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="grouped-workspace"></a>

## 旧式 grouped GEMM 的五个 tile 为什么要留六个表项

在 cute-gemm `37f3a01e` 内嵌的 CUTLASS `GemmGrouped` 中，DeviceOnly visitor 的调度 workspace 大小为 0。HostPrecompute 对正数 tile 总数 T、启动 block 数 B 分配 `B×ceil(T/B)` 个 ProblemInfo，每项含 32 位的问题号、32 位的起始全局 tile 号。全局 tile t 填在 `(t%B)×ceil(T/B)+floor(t/B)`，让每个 CTA 的表段连续。两个问题分别有 2 和 3 个 tile，B=2 时要 6×8=48 B。block 0 查 tile 0、2、4，block 1 查 1、3，后者最后一个槽未填。若 `BaseGrouped::group_tile_count(args)` 缺 host 形状，它返回 −1；HostPrecompute 需提供可读的 host 数组来构表。这里计算旧式调度元数据，SM103 用例另有自己的参数合同。[SM103 grouped 的设备与宿主形状](../cute-cpp/E60016-gemm-test-shapes-and-fixtures.md#grouped-inputs)

<a id="streamk-original-timings"></a>

## Stream-K 默认负载均衡与模拟 DP 的计时能否共用？

CUTLASS 例 47 的注释给出 2048³、10,000 次计时的五种模式。配置说明假定 device 0 为 A100，列 400 W 和 1,005 MHz 的评测设置；输出样例没有单次 GPU 属性和时钟记录。计时器框住循环，对总毫秒除以迭代数。源程序的 A、B 为 FP16，五种均打印参考校验通过。

| 数学任务相同的调度模式 | 平均 ms | 报告 GFLOP/s |
| --- | ---: | ---: |
| 基本 DP | 0.112633 | 152530 |
| 默认 Stream-K | 0.0941929 | 182390 |
| Stream-K 模拟 DP | 0.113119 | 151875 |
| 基本 split-K，因子 2 | 0.104772 | 163973 |
| Stream-K 模拟 split-K，因子 2 | 0.105379 | 163029 |

默认 Stream-K 相对 DP 的时间比约 1.196；模拟 DP 的同一比值约 0.996，模拟 split-K 须用自己的基准 0.104772/0.105379≈0.994。例 47 的 broadcast 变体没有附这五行结果。Hopper 例 63 的权重预取教程也写了 1,005 MHz，但假定 H100、350 W，该例的运行指令不能用作 A100 或 H100 的实测频率。

另一个 A100 教程只调整 M/N 平面内 tile 的访问顺序，作者举 220→245 TFLOP/s，约提升 11.4%，未附该点具体板型与形状。此例按输出 tile 分组以影响缓存重用，未报告 split-K 的部分和开销。

## 相关条目

[低精度 MoE 的 expert 寻址和量化写回](E50005-quantized-moe-expert-dispatch.md) · [FP8、FP4 与分组 GEMM 的缩放轴](E50007-quantized-gemm-scale-contracts.md)
