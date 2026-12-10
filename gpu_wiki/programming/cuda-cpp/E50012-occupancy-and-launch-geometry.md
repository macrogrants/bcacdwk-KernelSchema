# E50012　启动几何、共享内存与可驻留块数

<a id="resources"></a>

resident CTA/SM ≤ min(块数上限，线程上限/每块线程，寄存器预算/每块分配，shared 预算/每块分配)，各项取整。实际寄存器按 warp 等粒度分配，shared 含静态、动态与预留，cluster 另受成组驻留限制。B300 的 256 线程例，128/40 regs/thread 对应 occupancy API 2/6 CTA/SM。

适用条件为 CUDA C++，CC 与实例资源模型分开；B300 的 256 线程例有实数。

<a id="contract"></a>

## 输入和验证

grid 大小决定总任务数，block 大小决定每 CTA 的线程，launch 第三项为动态 shared 字节，第四项是 stream。B300 SXM6 AC 默认 49,152 B/block，显式 opt-in 上限 232,448 B/block，233,472 B/SM；大动态申请还要设置具体函数的 cudaFuncAttributeMaxDynamicSharedMemorySize 并检查返回。

<a id="simt-occupancy"></a>

## 128、256 个线程是必须的 block 大小吗

理论 occupancy 是可驻留 warp 数/SM 上限，受寄存器、动态/静态 shared、线程、CTA 限额及分配粒度共同约束。128/256 只是候选；非 32 的整数倍可合法 launch，但末 warp 有空 lane。特定 WGMMA 的 128 线程参与条件属于该指令，不是 Hopper 的通用 block 约束。ILP 与 TLP 可能互换，应核实际 occupancy API、grid 与相同输出的时间。

<a id="cuda-runtime-decisions"></a>

## 用一个设备、一个 stream 验证异步调用

先确定当前 host 线程的设备，再用同一 stream 排序写入和读取。`cudaMemsetAsync` 填 1 后，一个 32 位字的位型是 `0x01010101`。

<a id="detail-4"></a>

改用另一个 stream 读取时，在原 stream 记录 event 并让读者 stream 等待。确认执行门禁时按具体问题进入 [启动几何](#launch-configuration)、[运行时缓冲](E50011-stream-event-and-launch-status.md#zero-fill)、[模板准入](E50018-cutlass-template-preconditions.md#contract)、[通信完成状态](E50015-nccl-counts-registration-and-completion.md#net-registration-and-flush) 或 [库重载与实参](E50019-thrust-iterator-and-policy-overloads.md)。

<a id="current-device"></a>

## 当前线程选了哪块 GPU

在可见设备至少两块的进程，先保存 ordinal，再 cudaSetDevice(1)，第二次查询应得 1。CUDA_VISIBLE_DEVICES 会重编号。NCCL 这一版的 commDeregister 在 reg 为空时直接退出；非空则保存设备并切到 comm->cudaDev。若找不到 handle，或递减后仍有 localRefs/graphRefs，都会先于恢复设备的 L191 返回。blocking group 则在 groupLaunch 成功后才恢复，失败转 fail。移植时用这些提前返回逐条验证线程设备是否按调用方预期恢复。

<a id="device-attributes"></a>

## 设备可见性、能力与函数预算

选定 ordinal 后分别读默认每块与 opt-in 每块 shared 上限。把上限和该函数的请求比，不能拿 GPU 的 shared/SM 直接批准单 CTA 请求。

<a id="cuda-error"></a>

## 启动提交和异步失败怎样分开

保留 launch 后的检查结果，再保留 cudaStreamSynchronize(stream) 的结果；调用错误与执行期间越界可能在不同位置出现。

<a id="device-alloc"></a>

## 内存分配的单位与寿命

cudaMalloc/Async 的大小是字节，成功时写出设备指针。异步申请和释放受指定 stream 排序。Managed 分配还涉及访问者和迁移。empty_cache 释放分配器缓存中可回收的块，仍被张量持有的存储继续存活。

<a id="detail-9"></a>

64 个 float 的裸空间为 256 B。另一 stream 第一次使用之前建立依赖，最后使用之后才排入释放。

<a id="cuda-memcpy"></a>

## 怎样确定复制的方向、字节与等待方

runtime 一维复制的前三个操作数依次是目的、源和字节数。kind 确定地址空间，Async 的 stream 决定队内顺序。Peer 接口还单列两端的设备号，二维复制的 width 按字节且与行距 pitch 分开。

<a id="detail-11"></a>

拷 64 个 float 用 256 B；D2H 异步后要让 host 等待完成才能读取。跨流消费者可等待 producer 记录的 event。

<a id="cuda-fill"></a>

## 填充值按什么单位重复

一维 cudaMemset 在指定字节数内重复低八位。异步版本还接收 stream，二维版本分别指定 pitch、width 与行数。

<a id="detail-13"></a>

向一个 float 的四个字节填 1，位型为 0x01010101；写 1.0f 应使用类型化写入。

<a id="function-opt-in"></a>

## 动态 shared 的 opt-in 绑定到谁

设 98,304 B 上限再以较小动态 shared 启动，只分配 launch 请求的字节数。改变函数实例或超出设备 opt-in 上限时重新检查返回码。

<a id="launch-configuration"></a>

## grid、block、动态 shared 与 stream 如何进入启动

普通启动传函数、grid、block、实参区、动态 shared 字节和 stream。扩展启动将相应配置与可选 cluster 属性放进 config；协作启动还受协作能力和同时驻留约束。

<a id="detail-16"></a>

固定 block 和工作集，改变 grid 前先算每个 CTA 的 tile 和尾块覆盖；调整 cluster 后要再核 grid 的整组切分。

<a id="occupancy"></a>

## 每个 SM 能驻留几个 CTA

要换算活跃 warp 比例，用 blocks/SM 乘每 CTA 的 warp 数再除以设备的最大 warps/SM；此上界不能代替一次 kernel 的实测利用率。

<a id="shuffle"></a>

## 怎样指定参与 shuffle 的 lane

width=16 将 warp 分成两组。以 xor 1 交换每组中相邻 lane 时，两端均须参与同一条指令。

<a id="warp-mask"></a>

## 活跃掩码与参与者在哪里确定

ballot_sync 收集给定掩码中谓词为真的 lane，activemask 返回当前发散位置的活跃掩码。syncwarp 的会合范围是其掩码，syncthreads 要求 CTA 的参与线程按同一控制协议到达。

<a id="detail-20"></a>

条件分支前对参与谓词 ballot，然后用同一组的掩码作 warp 操作；跨 CTA 通信另需匹配范围的协议。

<a id="detail-21"></a>

## 当前设备被后续哪一步消费

| 改一个输入 | 从调用端可以确定的行为 |
| --- | --- |
| 调用者省略设备，还是显式指定设备？ | NCCL 的 PyTorch 包装器在未指定设备或 CUDA device 没有 index 时取线程当前 ordinal；显式有 index 的 CUDA device 用自己的 index，非 CUDA 设备会被拒绝。FlashInfer 的 trace_apply 也把 None、int 和已有 device 分开。NCCL EP 无 torch 的路径另试可见列表第一项，解析失败取 0 |
| 可见设备重排后，子进程应选哪个标识？ | QuACK 用逻辑 ordinal 索引父进程的 CUDA_VISIBLE_DEVICES，越界返回 None；未设列表时返回 ordinal 的字符串。tune_ex2_emu 的 nvidia-smi 选择器遇越界改取 entries[0]。同一逻辑编号不能直接当作全机编号 |
| 给 SM 数查询函数传 1 会固定查询 GPU 1 吗？ | 这些 CUTLASS 修订先将 cudaGetDevice 的输出写回形参 device_id，然后才取 cudaDevAttrMultiProcessorCount。如果线程当前设备为 0，即使传入 1 也查询 0；设备或属性查询失败返回 0。FlashAttention 的 split-K 扫描也从当前设备属性取 SM 数 |
| SM 数怎样进入注意力调度？ | HPC-OPS 用当前设备 SM 数乘 kMaxCtaPerSm 作可调度 CTA 上限。按 64-token 最小 tile 得最坏任务数 batch×KV heads×ceil(max_seqlen/64)，每 CTA 的任务上界还与 min_process_len/64 比较 |
| buffer 或 autotune 输入上限是由哪种显存量决定？ | FlashInfer 的 L2 查询在未传 device_id 时用当前设备。QuACK 取 ceil(target_ratio×L2_bytes/tensor_bytes)，再以空闲显存的一半和 min/max_buffers 限制轮换数量。FFPA 的序列扫描则按设备总显存：至少 48 GiB 保留全部默认长度，否则只留小于 16,384 的项 |
| 哪些对象应跟随创建时的当前设备？ | STF 逐设备设置默认 mempool，pdgemm 按设备号缓存 cuBLAS handle，green-context 测试把当前设备与每个上下文 8 SM 同传。FlashInfer 的两处 MoE workspace 在当前设备分配 int8 缓冲，TVM FFI 以 (kDLCUDA, ordinal) 取 stream，通信控制张量在当前设备分配 uint32。更换 ordinal 时也要更换相应资源 |
| 正常路径恢复了设备，提前返回也会恢复吗？ | STF 的 activate/deactivate 测试分别比较切换前、切到 1、恢复后的 ordinal，还用递归验证 runtime ordinal 与 driver context 都恢复。NCCL blocking group 成功后恢复。commDeregister 的 handle 缺失或引用仍在会早于恢复位置返回；reg 为空则在切换前退出 |
| 设备查询失败会得到零值、错误还是仅日志？ | NCCL 的能力 helper 任一查询失败均返回 0，成功才计算 major×10+minor。Inspector 在 ordinal 获取失败时返回 inspectorCudaError，成功才填写通信信息并继续找 driver 句柄。debug 日志在 TRACE/CALL 组合跳过这次查询；普通日志路径有意忽略查询状态 |
| 拿到 ordinal 就能启用 fabric 吗？ | NCCL 把 runtime ordinal 转为 CUdevice，再查 fabric handle 支持，任一 rank 的 fabric state 未完成也提前成功返回，不启用该路径。FlashInfer 的 support_nvlink 改用 NVML 逐链检查 P2P 能力和 active 状态；CUDA 可见设备顺序与 NVML 编号是否一致需单独配准 |
| 显式请求其他 GPU 上的 NVSHMEM 张量会怎样？ | FlashInfer 把无 index 的设备解析为当前设备，再将请求 index 和当前值比较。不同就抛 ValueError；相同才把 shape 和 dtype 交给 nvshmem.core.tensor |
| 不同入口怎样拿当前设备做后端筛选？ | FlashInfer TRT-LLM MoE 在 major<10 时返回 false，并继续筛权重与激活格式；FFPA 的基础可用性还区分 CUDA device 与 major≥8。其命令行在 cute_forward_available 为假时报告检测到的设备并退出。另一个分布式测试在无 CUDA 时改走 CPU/Gloo，有 CUDA 时选当前设备/NCCL |
| 设备名字、算力字符串和日志中的编号各能说明什么？ | STF 绘图按 ordinal 索引颜色，先检查索引小于颜色数。几套 benchmark 用当前设备记名称、rank 或缓存元数据：FlashInfer 名称查询异常时写 unknown，FFPA 无 CUDA 时显示 CUDA Unavailable。LeetCUDA 仅在显示名含 Laptop 时附加 WSL2；实际 capability 单查 (major,minor)，FFPA 构建参数将二者拼作字符串 |
| NVTX 的 devicePeer 是运行时切换吗？ | 该头的 devicePeer 是权限描述中的设备编号槽，允许传具体 ordinal 或 NVTX_MEM_CUDA_PEER_ALL_DEVICES；这里只定义注释和参数，没有调用 cudaGetDevice 或切换设备 |

<a id="copy"></a>

## 向量化访问究竟要对齐什么

一个 128-bit cp.async 搬八个 bf16。除了第一条源地址，还要检查相邻线程的访问宽度、shared 下一行的 stride 和尾部。旧 SM120 GDN 示例的 stride 为 130 个 bf16，每行前进 260 B，破坏下一行所需的 16 B 对齐。TMA 的 tensor map 则核类型、维度、byte stride、box 和原语版本。

<a id="types"></a>

## 输入、累加、回写的精度分别是谁定的

以实际参数和消费端定解码方式。FP4 payload 的存储宽度可相同，scale 却可能是逻辑 FP32 powers of two、packed UE8M0 或 UE4M3。输入转换、累加器、epilogue 缩放、最后 cast 按运算顺序测试。

<a id="detail-24"></a>

FP8 与 INT8 的紧凑 payload 均为 **1 B/元素**；给 128 个元素预留 128 B 是裸数据量。额外 scale、对齐和实际内存事务各有分母。[量化数据与尺度的不同布局](E50007-quantized-gemm-scale-contracts.md)

<a id="geometry"></a>

## grid、block 和 cluster 怎样对应工作量

核绑定到实际 kernel 的 launch 配置、每 CTA 处理的 tile、尾块谓词及 cluster 维度。小 grid 在只量一或两个 SM 的探针有意如此；对完整算子要另外评估剩余波次与各组行数。

<a id="synchronization"></a>

## 异步错误和数据可见性在哪里查

CTA 会合、warp 掩码和 stream event 分属不同范围。核调用返回及后续同步的异步错误，再看生产者完成、消费者何时读以及 buffer 何时允许覆盖。跨 stream 的事件依赖要对上实际 record 和 wait。

<a id="dispatch"></a>

## 怎样识别实际后端

从 forward 或导入的实际 callable 追到 native binding、构建参数、运行门禁与被选函数。一个 header 中有若干 specialization，运行条件或 NCU 窗才能确定哪支被测。

<a id="validation"></a>

## 怎样发现只在尾块出错的实现

按调用合同比较可观察输出，含写回 D、LSE 或持久 state。零长度分段、末块谓词、最后一组 scale、别名和 graph replay 的输出覆盖是不同条件。

<a id="access-property-size"></a>

## 把每个 access_property 标签存成一个运行时对象需要多少字节

在 CCCL 的固定测试中，shared、global、persisting、normal、streaming 五个标签各 sizeof=1、alignof=1，能携带属性的 cuda::access_property 对象则 sizeof=8、alignof=8。按 object 保存 32 项要预留 256 B，不能按 32 个空标签估算。标签对 cache 的实际效果还取决于访问和硬件。

<a id="thrust-overload-check"></a>

## Thrust 测试返回 13 或 sys.is_valid()，验证了什么

显式执行策略测试向算法传 my_system，替代重载调用 validate_dispatch，随后 sys.is_valid() 应为真。隐式版本给迭代器加 my_tag；替代重载会在目标位置写 13，调用者用 vec.front() 的 13 检查是否走到了这条重载。partition 的正确性要另用可分的真实序列和返回的分界迭代器验证。输入 [1,2,1,1,2] 按偶数分区，应有两个元素在分界之前。

<a id="detail-31"></a>

## 21 个活跃 lane 时，lane mask 哪些位能用于当前参与者

CCCL 的 `lane_mask::all()` 固定 32 位全置 1，`all_active()` 读取当前 `__activemask()`，`all_less`/`all_greater` 读相对 lane ID 的特殊寄存器（可能包含不活跃 lane）。取两者交集才能限定到“当前活跃且满足方位”的 lane；与 `uint32_t` 之间的转换均须显式进行。

<a id="detail-32"></a>

在测试设定的 1×32 warp 中，当 lane 21–31 已退出、仅 0–20 活跃时，`all_active = 0x001fffff`，lane 20 的 `all_greater = 0xffe00000`，两者交集为 0。用 `nvcc` 编译可见 `activemask.b32` 与 `%lanemask_lt`。给 `Mask` 直接赋 `7u` 会被编译拒绝，`Mask{7u}` 才满足显式构造约束。

<a id="detail-33"></a>

该测试文件含 53 条编译期静态断言（验证返回类型、`noexcept` 或可转换性），其中第 34、45、57、58 行校验公开的 `uint32_t` 显式转换与值类型约束；另有一条注释虽提及 `lane_mask`，实际检查的是 `is_nothrow_constructible_v<uint32_t>`（不含 `lane_mask` 实参）。运行时究竟命中哪一位仍取决于实际启动与分支条件。

<a id="detail-34"></a>

## retag 了迭代器，是否发生数据搬运？测试中的 13 从何而来

固定 Thrust 通过两个 system tag 任一方向可隐式转换的 `enable_if`，直接包装原迭代器或原指针，不搬运数据；更改 tag 仅用于引导后续重载解析。测试中的 `lower_bound(my_tag, ...)` 显式执行 `*output = 13`，用该哨兵值验证命中了测试重载。

<a id="detail-35"></a>

`device_ptr<int>` 配与 `device_execution_policy<Region>` 关联的 tag 可编译，换成无关类型 `Other` 则被拒绝。单个 `int` 容器加自定义 tag 被改写成 13 仅作重载哨兵，不能当作标准 `lower_bound` 的查找结果。`swap_ranges` 的 `cpp::tag` 是另一个仅在 OMP 后端编入的案例。

<a id="detail-36"></a>

## 核配置、函数属性和随后等待属于同一项吗

比较核函数的实际 grid、block、动态 shared 与 stream，再对照设置属性的目标和 occupancy 查询的实参。代码里的错误文字不会提交工作。[实际调用中的 grid、block、动态 shared 和 stream](#launch-configuration)

<a id="detail-37"></a>

## 从一个实际调用追形参、分派和结果

函数指针、实际 block 大小及动态 shared 字节决定 occupancy 查询。即使数据类型和 launch grid 相同，换成另一个 kernel 也可能改变寄存器/线程，改变每 SM 的理论驻留。

<a id="native-client-interfaces"></a>

## 怎样核对通信、分派、内存和宿主包装器真正传给下层的值

用实际被调用对象、实参及返回去向辨别配置。跨进程插件接口可因运行时加载的 provider 改变实现，静态源码只对具名调用和本地分支负责。返回状态、字节大小、stream 与对象拥有者分别读取。

<a id="detail-39"></a>

## global→shared 的异步拷贝在哪一级等待

SM80 cp.async 将按线程提交的有对齐要求的数据从 global 带到 shared，可少用中间寄存器；等已提交组后，若其他线程读取还要合适的线程同步。SM90 cluster 保证 cluster 内 CTA 的协作驻留，可对远端 shared 地址显式映射。TMA 用 tensor map、多维坐标和 mbarrier 字节完成，multicast 指定目标 CTA。结束前保证远端访问完成，不能跨任意 CTA 推断合法。

<a id="detail-40"></a>

## accessPolicyWindow.hitRatio=1 会把数据永久锁进 L2 吗

在支持的设备上为 persisting L2 设限，并给对应 stream 设置窗口起址、num_bytes、hitRatio、hitProp/missProp。hitRatio 是访问策略命中的提示，和实测命中率不同；多条 stream 的热集还会竞争 set-aside。结束时恢复策略并在适用时清理 persisting 状态。

<a id="rounding"></a>

## 寄存器乘积没超 65,536，为什么模型仍不给一个 CTA

SM103 的离线 occupancy 模型示例中，138 regs/thread×416 或 448 threads 分别只有 57,408 / 61,824 个寄存器。按实际分配粒度，每 warp 却要 4,608 个，warp 组向上取整到 16 warp，给 73,728，超过每 SM 65,536。这一版模型给两组 0 CTA/SM；降到 128 regs/thread 或把 138-reg 配置改为 384 threads 都能让模型给出 1 CTA。不要把“count × threads”当作充分条件。实际排查先对上函数、目标、block、动态 shared 和 launch 返回状态。[同一 launch 的理论驻留限制](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md)

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `BlackwellDenseGemmBf16Fp4Kernel._setup_attributes` | 满足时拒绝 | `self.ab_stage == 0` | `RuntimeError` |
| `SSDKernel.__call__` | 满足时拒绝 | `cutlass.const_expr(self.shared_storage.size_in_bytes() > self.smem_capacity)` | `ValueError` |

<a id="green-partition"></a>

## 例 95 的 SM 请求值、分区 SM 数和 cluster 驻留数

CUTLASS `e8ecfad7` 的 FP16 例 95 先要求 nvcc≥12.9 且当前设备 CC 恰为 10.0。默认 max_num_sm=0 时走默认 stream；请求达到或超过可见设备的 SM 数时建全卡非阻塞 stream；介于两者之间才切分并在主分区 stream 上启动。CUDA 13 起读取 `smCoscheduledAlignment`，以 `max(1,floor(请求/粒度))×粒度` 交给驱动分割。若粒度为 8，1→8、19→16，实际分到多少要读返回 resource 的 `sm.smCount`。CUDA 12.x 的对应分支直接把请求值交给分割 API。

`make_kernel_hardware_info(0,0,0,stream)` 对 sm_count=0 查 device 0 整卡的 multiprocessor count；对 max_active_clusters=0 用实际 kernel、cluster、block 和传入的分区 stream 调 `cudaOccupancyMaxActiveClusters`。分区的 SM 数与可活跃的 cluster 数单位不同。静态 persistent 用后者限制 grid，错传默认 stream 可能得到全卡的过大 grid 并改变后续 tile 步进。该例的动态 persistent 默认走 CLC，由分区 stream 启动；Hopper 版本有自己的调度约束。上述完整例已用 nvcc 13.1.115、GCC 13、sm_100a 构建并链接，未测分区 GPU 实际驻留或时延。[NCU green context 的版本和周期归属](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#green-context-normalization)

## 相关条目

[占用预算、周期和计数归一化](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md) · [向量访问的对齐与尾部保护](E50013-aligned-vector-io-and-tails.md) · [E10001 b300-hardware-specifications](../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [B300 的硬件规格与适用条件 · interconnect](../../hardware/nvidia/E10001-b300-hardware-specifications.md#interconnect) · [双卡 NVLink 读写方向 · p2p](../../microbench/nvidia/b300/memory/E20005-peer-transfers-and-nvlink-direction.md#p2p) · [FP4 MMA 操作数布局 · precision-and-packed-input](../../microbench/nvidia/b300/tensor/E20041-fp4-matrix-operand-layout-and-scale.md#precision-and-packed-input) · [B300 的硬件规格与适用条件 · execution-limits](../../hardware/nvidia/E10001-b300-hardware-specifications.md#execution-limits)
