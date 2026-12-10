# E50011　stream、event 与异步错误的观察边界

cudaEventRecord 将事件入队到指定 stream，cudaStreamWaitEvent 在目标流后续操作前建立依赖。enqueue 成功只表示提交成功。紧跟 launch 查询 cudaGetLastError 检查配置/发射状态，再在选定 stream 或终止 event 上同步以暴露执行中的错误。检查每次返回，避免上一操作的错误被误归到下一次调用。

适用条件为 CUDA C++，按 CUDA Runtime 版本、当前设备、流依赖和错误发生点。

<a id="contract"></a>

## 输入和验证

测单次 kernel 时先预热，起止 event 在同一条有依赖的流，等待结束 event 后用 cudaEventElapsedTime 得 ms。另一个流同时执行的无依赖工作没有自动纳入此序列；端到端墙钟须另设计时边界。

<a id="contract-graph-stream"></a>

## STF、CUDA graph 和计时对象各在什么时候执行

创建/查询 kernel handle、设 dependency、加 graph node、给 stream 命名和真正提交/等待是不同动作。C API 使用输出指针构造对象，然后给任务加依赖或参数、提交/end，最后销毁；依赖和描述符绑定不等于已经执行。计时取同一 stream/event 与相同单位；将 CUDA 毫秒换成 chrono nanoseconds 乘 1,000,000。

<a id="detail-3"></a>

cublasSetStream 把后续工作与 handle 的指定流关联；cudaDeviceEnablePeerAccess(peer,0) 是从当前设备对该 peer 的方向性许可。NVTX 命名没有带宽数；用 nvbench 登记的读写元素也是模型量而不是实测 DRAM 字节。

<a id="fixed-stream-conversion"></a>

## 转换成 cudaStream_t 会创建流吗

测试类型保存 ::cudaStream_t stream_；它的 __host__ __device__ 隐式转换为 const noexcept，直接返回 stream_。此路径传递已有句柄。

<a id="select-device"></a>

## 怎样切换并恢复设备

传目标设备的可见 ordinal。检查返回状态后，再创建 stream、分配设备内存或启动 kernel。多线程调用者需各自设定。

<a id="detail-6"></a>

作用域入口读原 ordinal、切到目标，成功退出与提前返回都恢复原 ordinal。

<a id="stream-order"></a>

## 哪一个等待能保护消费者

EventRecord 在给定 stream 建立完成点，StreamWaitEvent 为另一个 stream 添加依赖，EventSynchronize 或 StreamSynchronize 让 host 等待。EventElapsedTime 取已完成事件对的时间差，单位 ms。

<a id="detail-8"></a>

A 在流 s0 写缓冲、record(e,s0)，B 在流 s1 wait(e) 后读。只让 host 调用 EventRecord 不会让 s1 等待。

<a id="events"></a>

## 两个事件量的是一次 kernel 还是整个迭代区间

`cudaEventRecord` 将事件排在指定 stream 当前已有工作之后；单独创建事件不会开始计时。常规做法是在同一 stream 记录 `start`、连续发出 `repetitions` 次工作、记录 `stop`，同步 `stop` 后用 `cudaEventElapsedTime` 取毫秒数再除以 `repetitions`。例如 CUTLASS 例 09 的 Turing 卷积先选定实现，再用一对事件夹住迭代循环（算 GFLOP/s 前另将毫秒除以 1,000）。未建立显式依赖的其他流工作不自动纳入该依赖链，但仍可能影响事件计时。

<a id="detail-10"></a>
<a id="detail-11"></a>

具体换算：在两个 CUDA event 之间向同一 stream 依次提交 `repetitions` 次卷积，若区间耗时 `total_ms` 毫秒，则单次均值为 `1000 × total_ms / repetitions` 微秒。

<a id="detail-12"></a>

`start`/`stop` 须先成功创建且启用计时，`repetitions` 须大于 0；若要同时捕捉前置异步错误，应检查每个 API 的返回码。`cudaStreamWaitEvent` 只在消费流插入顺序依赖，不阻塞 CPU；`cudaStreamSynchronize` 等指定流，而 `cudaDeviceSynchronize` 等整张设备，混用会改变主机或多流工作的归因。

<a id="hash-oracle"></a>

## 找到已有 D 哈希，可以免验不同的卷积参数吗

这些 CUTLASS 缓存行把 operation、problem/layout、类型组和 A/B/C 三个输入摘要一起作为查找条件，另保存参考 D 摘要。固定 SIMT conv2d 的相邻两行形状和数据类型相同，均为 padding 1、stride 1、dilation 1、alpha=1、beta=0；一个关键字是 corr，另一个是 conv。卷积核是否翻转会改变实际运算，不能用其中一行给另一行做缓存命中。该文件记录的是参考工件，即使查到 D 也不能证明用户当前候选在该板卡已运行或通过。

<a id="zero-fill"></a>

## 怎样初始化零，怎样检验输出槽未被意外写入

cudaMemset[Async] 的 count 是字节，值按 byte 重复。清零四个 float 需要 16 B；用字节 1 填它们得到 0x01010101，不能据此构造四个 1.0f。测试原位输出时可以先按目的 dtype 写入能区分未写区域的哨兵；异步初始化和消费若分属不同流，先建立事件依赖。masked grouped GEMM 尤其需要检查每个 expert 的无效行仍保持哨兵。[masked grouped GEMM 的有效行与写回](E50006-grouped-gemm-tiles-and-mask.md#bf16-grouped-gemm-masked)

<a id="launch-config"></a>

## 设置函数的动态 shared 上限，是否等于本次实际分配

cudaFuncSetAttribute(kernel, cudaFuncAttributeMaxDynamicSharedMemorySize, B) 以字节为指定函数设置动态 shared 的 opt-in 上限。真正请求的动态字节是本次 <<<grid,block,dynamic_bytes,stream>>> 的第三项；静态与 driver 预留另算。即使函数选择了足够大的上限，仍要受每 SM 总容量、每 CTA 线程/寄存器和分配粒度限制。PreferredSharedMemoryCarveout 是共享内存/L1 划分偏好，不能用来证明某次发射取得某个固定容量。cudaOccupancyMaxActiveBlocksPerMultiprocessor 的输入则是具体函数、线程数和动态 shared，返回理论可驻留块数而非实测 occupancy。[B300 一次实际启动的动态、预留与分配字节](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#resources)

<a id="copy-direction"></a>

## 拷贝 API 的方向、字节数与流分别决定什么

CUDA runtime 的普通一维 memcpy 接口依序接收 dst、src、字节数与 copy kind，Async 还带 stream。H2D、D2H 和 D2D 给出传输端点；Default 依地址属性判定，不能仅从变量名猜方向。复制 N 个 BF16 元素的逻辑载荷是 2N B，但不同流/引擎是否重叠、主机内存是否可以异步传输及实际总线用时不是这条调用能保证的。使用 CPU 端内存时核其注册/页锁定属性，消费/复用前对同流或跨流建立适当依赖。P2P 另要写清发起端与源/目的设备。[P2P 发起端、方向和统计范围](../../microbench/nvidia/b300/memory/E20005-peer-transfers-and-nvlink-direction.md#p2p)

<a id="warp-and-block"></a>

## warp 内交换索引能否替代整个 CTA 的同步

__syncthreads() 让参与此 CTA 的线程会合并建立相应块内可见性。分支若不是整个 block 一致到达，就不能直接把它移入该分支。__syncwarp(mask) 的对象是该 warp 的指定成员，不能让其他 warp 的 producer 完成。__shfl_up_sync、__shfl_down_sync、__shfl_xor_sync 依次由较低 lane、较高 lane或异或索引取寄存器；传递数据的目标 lane 还必须活跃并参与同一交换。对部分 warp，应从真实活跃执行路径得到相容的成员掩码，而不是把满掩码当作固定输入。warp shuffle 交换寄存器，跨 warp 的 shared 汇总仍要块范围交接。[从 warp shuffle 到每个 warp 一项的 shared 归约](#detail-35)

<a id="detail-18"></a>

## TestAllConv 返回 true，哪一段真的执行并核 D

默认 alpha=1、beta=0、epsilon=0；SupportStrides 默认为 ConvOp != kDgrad。run 先比单块可选共享内存与 SharedStorageSize，不足时直接返回 true。can_implement 失败返回 false；initialize 失败会打印并返回 true；之后才发出 conv_op、设备同步并做 reference/cache 对比。使用 StreamKScheduler 时才把 DataParallel/SplitK/StreamK 加入默认 Heuristic，且只给 SplitK 加 splits=2,4。

<a id="detail-19"></a>

初始有符号例把 opt-in 上限设想为比所需少 1 字节，控制流会在调用前返回 true。已真正比较 D 且 epsilon=0 时单个不同元素足以失败。

<a id="detail-20"></a>

## 哪些 SM100 int8 卷积融合测试允许数值误差

3D fprop 的 scalar alpha/beta 例以 (2,1) 调用，默认 epsilon=0。GELU_taylor、GELU 和 SiLu 各自有 (2,1,0.005) 的实际调用。非零 epsilon 比较用 abs=|a-r|、rel=abs/(max(|a|,|r|)+1e-5)，NaN 拒绝，min(abs,rel)>epsilon 拒绝；数值判定发生在 testbed 的 compare_reference 路径。

<a id="detail-21"></a>

若 reference=100、actual=100.4 且已转换为这两个可表示的比较值，abs=0.4、rel≈0.00398，epsilon=0.005 通过该数值谓词；reference=1、actual=1.01 则拒绝。此例刻意直接演示比较器，实际整数输出有自身量化刻度。

<a id="detail-22"></a>

## CUB FindIf 的 no_init 会不会让计时窗口读入未写好的数据

此基准先建未初始化 device_vector，再用两次 fill 按 mismatch_point 覆盖输入左右半段，给结果分配一个输出位置。空临时指针第一次调用查询字节，随后分配所需空间；state.exec 只包住带 launch.get_stream() 的第二次 FindIf。

<a id="detail-23"></a>

8 个元素、若 mismatch_point=6 且 val 非零，则前6个填0，后2个填val。源码向 nvbench 登记的读取量为 mismatch_point 个 T，输出量为一个 OffsetT；实际 DRAM 字节须由同次报告解释。

<a id="detail-24"></a>

## 个数与填充值怎样影响向量来源

计数和值构成 n 个 T，其值由第二个实参初始化。例如 (3,7) 产生三个 7；同型元素的 {3,7} 则会优先匹配初始化列表。

<a id="host-scalar-vs-shape"></a>

## 读取一个 GPU 标量和读取张量 shape 为何给出不同的 launch 间隔

旧 sparse decode 作者的 12 µs 工作在 launch 前读取 num_valid.item() 增加约 60 µs 串行等待，挪到 launch 后仍见约 30 µs。作者另报约 9 倍的某整段变化；只用 12 和 60 相加除 12 得 6，无法由这两个值独立复算 9。block_table.shape[1] 是已有的宿主元数据，可据之选 max_num_pages==1 的分支；原文另报这种选择约 0.3 µs。按数据内容选路时可在设备端保留判断并让空 split 自行退出。

<a id="detail-26"></a>

## 谁释放 STF 的 graph executable，DOT 输出会不会启动它

STF 在缺少可复用的 executable 时为 cudaGraphExec_t 建 shared_ptr，并在相应 deleter 中用 cudaGraphExecDestroy(*p) 销毁实际 CUDA handle。另一处 cudaGraphDebugDotPrint 只把 graph 的结构写到构造的文件。同一 executable 的共享所有者与打印一次 DOT 是不同事件，均不能作为一次 kernel 时长。

<a id="detail-27"></a>

## 同一对 peer 重复 enable 时怎样解释返回状态

只有 can_access_peer 为真才从当前设备调用 cudaDeviceEnablePeerAccess(peer_d,0)，源码接受 cudaSuccess 和 cudaErrorPeerAccessAlreadyEnabled，后者走独立提示。启用 d→peer_d 不能自动证明反向可访问，也不能给出链路带宽。

<a id="detail-28"></a>

## STF 注册既有 host 缓冲区时长度和 ownership 怎样计算

原函数以 n*sizeof(T) 字节和 cudaHostRegisterPortable 注册 caller 的已有地址，去掉指针的 const 是为了匹配 API，不表示写入了缓冲内容。释放注册时先处理前序错误，再区分 cudaErrorHostMemoryNotRegistered。n=3、sizeof(T)=4 时注册 12 字节；unregister 不是 cudaFreeHost，不应把 caller 原分配一并释放。

<a id="detail-29"></a>

## 当前 CTA 的 tile offset 是从哪里来的

固定 GemmPipelined 先令 swizzle_log_tile=ThreadblockSwizzle().get_log_tile(grid_tiled_shape)，再将它传给 threadblock_swizzle.get_tile_offset；核映射还要保留实际 swizzle 类型与 grid_tiled_shape。改变 grid 的 tiled shape 后复用另一次的 log_tile，不能据旧 caller 证明当前 CTA 仍对应同一 M/N tile。

<a id="detail-30"></a>

## stream.wait()/sync() 的测试用了什么完成标记

源测试用 host callback 延迟后设置 atomic_flag。wait()/sync() 前后的检查分开。另一份 smoke 用例用不同的 waiter、waitee 和 atomic_ref 控制推进：在释放阻塞前原子值仍不同于 42，waiter 也未完成，随后宿主 store(80) 使测试继续。回调中的 1,000 ms 是人为延迟；不能把它直接解释为 GPU kernel 的耗时。

<a id="detail-31"></a>

## runtime 创建的 stream 怎么与 Driver 包装配对

固定用例以 cudaStreamCreate 得到 handle，再分别用 Runtime 销毁或通过 driver::__streamDestroyNoThrow 包装销毁；成功/失败以各自 API 状态核。ensure_current_context 用 Runtime 取得 ordinal，又以 Driver 检查活动 context 与栈，证明所测调用前后的上下文条件。stream handle、device ordinal 与 CUcontext 并非同一个身份。两个不同 ordinal 或另一线程的 context stack 需各自检查。

<a id="detail-32"></a>

## 任意两个层级都能作为原生可达的上、下层吗

固定 trait 以 FromLevel、ToLevel 的有序对计算。该测试明示 thread→thread 与 thread→warp 为假，thread→block 与 thread→cluster 为真。对其他方向按各自原断言核。反转一对层级会改变方向；不要由“同属某 CTA”推导该 trait 对所有层级均为真。

<a id="detail-33"></a>

## producer/consumer 测试怎样确定 group 和共享状态

源测试用 PipelineScope/Stages 构造 shared pipeline state，然后取 cooperative_groups::this_thread_block()，由 thread_rank()==0 分配并初始化源，再按实际生产/消费角色同步。this_thread_block() 标识当前 CTA，单个 lane 完成初始化不自动建立跨 CTA 的可见性。

<a id="detail-34"></a>

## 归约的 roofline 如何选字节、FLOP 和峰值

算术强度=有效 FLOP/实际或明确定义的模型字节。以 H100 3.35×10¹² B/s 为分母，989.4×10¹²/3.35×10¹²≈295.3，1978.9/3.35≈590.7 FLOP/B；只有峰值的 dtype、dense/sparse 与算子实际运算一致，这两个数才是合适交点。scalar FP32 与 Tensor Core 峰值不可仅因累加为 FP32 就混用。NCU 的 dram__bytes_read.sum、dram__bytes_write.sum 与相同 kernel 时长给 DRAM 测量，模型最少一读一写则给有效吞吐。若把 16K 与 131K 取作 16,384、131,072，最低 16 GiB / (3.35×10¹² B/s)=5.128 ms；作者把“16 GB”按十进制代入才得 4.78 ms。这两个算法不能混写。

<a id="detail-35"></a>

## 线程私有、warp 与 CTA 归约各需要交接多少值

先让每线程对自身的多个元素求局部结果；warp 用对有效 lane 的 shuffle 和 combine，可覆盖 32 lane 的五级树。最后按每个 warp 一项写 shared，CTA 同步后由一个 warp 汇总，非整 warp 或非 2 的幂时 mask 与越界中性值必须配对。128 bit 访问相当于 4 个 FP32 或 8 个 BF16，需要对齐和合法尾部；不满足时应分开处理。原例每 shuffle 步约 5 cycles、CTA barrier 约 20 cycles 是估计，缺该指令链计时。

<a id="detail-36"></a>

## 何时 cluster DSMEM 比再次读取 GMEM 更合算

同 cluster 的 CTA 各做局部归约，先建立/同步远端 shared，再用映射地址读写局部统计，所有 peer 结束后方能退出或复用。每层传摘要而非搬运整行；softmax 摘要至少包括 max 和 sum。该示例以 cluster_n=16、每分区 16K BF16 解释 256K 行，实际可用 cluster 上限、寄存器、shared 和 occupancy 都要查询。DSMEM 30–50 ns、GMEM 约 400 ns 和 N≥65K 的收益仅属作者模型/图表。LDL 显示 local load，确认 spill 还需编译器/局部数组与动态访存证据。

<a id="detail-37"></a>

## online softmax 怎样合并两个局部极大值

对 (m_a,s_a)、(m_b,s_b)，m=max(m_a,m_b)，s=s_a·exp(m_a−m)+s_b·exp(m_b−m)。全 masked 输入要防 −∞−(−∞)。可用两个 FP32 的 bit pattern 封装成 64-bit 传递，但打包不改变计算精度。RMSNorm 则累积 sum(x²) 与计数，归并后计算 rsqrt(mean+epsilon)；若数据未保留，最终逐元素输出仍需重读。训练要保存的中间量、行宽、数据能否驻留决定 online、两遍或 cluster 路径。

<a id="pytorch-observation-levels"></a>

## NVTX、PyTorch Profiler、Nsight Systems 和 NCU 分别观察什么

NVTX 标出 CPU 线程/训练阶段与范围；算子 profiler 记录 CPU 与 GPU 活动，可选 shapes、内存、堆栈。Nsight Systems 追 host、stream、复制与通信的时间线，NCU 针对一个 kernel action 的硬件计数。profiling 关闭时标记成本、打开时额外采样/回放开销依配置，不能由某个采样占比推出墙钟热点。

<a id="pytorch-observation-torch-profiler"></a>

## 如何从 PyTorch 的 scheduled profile 找到实际 CUDA 热段

安排 wait/warmup/active 及 repeat 窗，按 trainer.step 推进；对照 key_averages、时间线 trace、record_shapes、profile_memory 与 stack 选项。self CPU、总 CPU、设备活动和调用次数分开，异步 launch 的 CPU 耗时不是 kernel duration。联合 CPU 栈/系统 trace 可定位 DataLoader、Python、同步或不同 stream 间的 gap，单机 perf/PMU 的 fabric 计数不能取代 SM、Tensor 或 warp 计数。

<a id="pytorch-observation-compile"></a>

## torch.compile 的提升取决于哪种工作与何种基线

Dynamo 捕图、AOTAutograd 和 Inductor 编译/融合各有不同开销。固定 eager 与 compiled 的真实输入、模式、动态图形和 graph break；首次编译与稳态单独计量。旧 MoE 例 248→173 ms/iter 约少 30.2% 时延，不能把它当成 dense GEMM 的收益。存在动态形状、自定义 op 或重编译时应分开验证，精度和梯度合同留原。

<a id="pytorch-observation-streams-graphs"></a>

## 跨流等待与 CUDA Graph 复用怎样保持原输出

同 stream 内有序，跨流 producer/consumer 用 event 或显式等待；分配的有效期与 record_stream、引用存活或等价同步配对。图捕获需管理静态输入/输出地址、预热和 capture stream，重放时改变内容、保留地址。用不同输入或哨兵验证真实执行，避免陈旧输出使时间虚低。小 kernel 多次提交最可能受益，CPU 时间、GPU 活动及 graph wall 分开。

<a id="pytorch-observation-memory-input"></a>

## 峰值显存、allocator 碎片、checkpoint 与输入加载如何定位

区别 allocated/reserved、活张量及不可重用碎片，记录同形状分配/释放与快照；empty_cache 不会释放仍被引用的张量。activation checkpoint 用反向重算换较少保存值，offload 增 H2D/D2H；混合精度、FSDP shard 和预取改变活期。DataLoader worker/prefetch、pin_memory、持久 worker、存储格式/DALI 可影响饥饿，需与相同模型的 CPU→GPU 时间线对照。

<a id="pytorch-observation-distributed"></a>

## 增大 DDP bucket 为什么可能同时改善和损伤性能

把多梯度合并可降每消息启动成本，延后 bucket 准备又会减通信/计算重叠。该示例 25 MB→50 MB 是候选而非所有网卡、GPU 的默认最优。FSDP 按 block 包装、分片/下一块预取改变显存峰与重叠；TP/PP 的跨 rank 同步、NCCL collectives 与编译的局部算子分别计量，不把多个 rank 的重叠时长直接求和为端到端墙钟时间。

<a id="pytorch-observation-regression"></a>

## 怎样报告训练迭代的回退与性能 CI

该示例“≥5% 连续三轮”和样例的前后向 81.3%、通信 16.7% 都属于其统计窗；互相重叠的事件不一定能组成互斥百分比。设回归门槛时还要保留编译热身、精度、内存和实际错误。

<a id="detail-45"></a>

## 不同候选的覆盖率和时长怎样比较

十次调用中九次有可用时长，计时覆盖率为 0.9。另一个正确性通过的候选为 119.87 µs，对照为 123.45 µs，只有在输入、计时窗口和有效样本集合相同时才能计算两者差值。缺测的输入应留空；计算跨形状几何平均时给出共同纳入的形状数。

<a id="detail-46"></a>

## vector_add 样例的语义流量怎么从 dtype 和元素数复算

公开输入为相同 dtype 的连续一维张量，逐元素一次加法。N 个宽 w 字节的元素需要逻辑读 2Nw，写 Nw，做 N 次加法。例如 N=1 的 FP32 是读 8 B、写 4 B，N=17 的 FP16 为读 68 B、写 34 B。metadata 的 shape 域与 roofline JSON 的语义值不是 NCU 的实测 DRAM traffic。

<a id="detail-47"></a>

## Cutex 的 trace 时间是墙钟还是设备时钟

事件以 64 位字记录，低 32 位为 clock 低位，高半字包 clock_hi 的 11 位、8 位 scope ID 和 1 位开始/结束标志。各 warp 的环形缓冲刷到 global，宿主解码 Chrome/Perfetto JSON。换算 tick 需要对应时钟，跨 SM 对时、回卷和环缓覆盖必须独立处理。

<a id="detail-48"></a>

## 哪些检查决定失败，哪些只约束调试输出

FlashMLA/flash-attn/cuLA 分别核 CUTLASS 状态、CUDA 返回码或 FLASH_MLA_ASSERT；CHECK_CUDA_KERNEL_LAUNCH 用 cudaGetLastError 查询启动错误，不保证 kernel 已完成。ffpa 的张量检查比较实际 dtype 与四维尺寸，HALF2 是对原存储的重解释；_ffpa_attn_backward_cuda 保留旧签名，进入后无条件抛 RuntimeError，提示 triton/sdpa 后端。debug 宏可按 block、threadIdx.x==0、%32 或 %128 过滤打印；NamedBarrier 的编号须在所属 Fwd 枚举内解释，和打印选择无关。MaskMode 在 FlashMLA 源为 kNone=0、kCausal=1、kCustom=2。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `compute_stream_layout` | 满足时拒绝 | `(cache_mode == 'streaming') 下：slot_count < min_slots` | `ValueError` |
| `compute_stream_layout` | 满足时拒绝 | `pattern_id in {PAT_B, PAT_C, PAT_D} and stream_span_bytes < far_stride_bytes` | `ValueError` |
| `compute_stream_layout` | 满足时拒绝 | `pattern_id in {PAT_E, PAT_F} and stream_span_bytes < region_stride_bytes` | `ValueError` |
| `compute_stream_layout` | 满足时拒绝 | `stream_span_bytes <= 0 or slot_count <= 0` | `ValueError` |

## 相关条目

[选择 kernel、范围与重放方式](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40003-range-replay-and-kernel-filters.md) · [启动几何、共享内存与可驻留块数](E50012-occupancy-and-launch-geometry.md) · [双卡 NVLink 读写方向 · p2p](../../microbench/nvidia/b300/memory/E20005-peer-transfers-and-nvlink-direction.md#p2p) · [H100 的地址、sector 与 shared bank · address-sectors](../../microbench/nvidia/h100/E21101-warp-address-sectors-and-shared-memory-banks.md#address-sectors)
