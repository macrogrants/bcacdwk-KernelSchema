# E50014　原子顺序、作用域和返回值

发布 payload 的 producer 先写数据，再对同一个 flag 作 release store。consumer 在覆盖双方的 scope 用 acquire load 读到相应发布值，之后才读 payload。device scope 不覆盖另一 GPU 或 host observer；system scope 还要求该地址、设备及互连真的支持该操作。

适用条件为 CUDA C++，CCCL/CUDA 固定声明，地址对齐、空间、内存 order/scope。

<a id="contract"></a>

## 输入和验证

atomicAdd 等读改写的返回通常是旧值，计数达到门限与数据可见是不同条件。fence 只约束执行它的线程的顺序，仍需双方匹配的通知和观察。先在两个参与者和一个 payload 的小例中指出谁等待什么，再扩大到 CTA/cluster/跨设备。

<a id="contract-atomic-matrix"></a>

## 怎样把原子测试的类型、存储选择器和线程 scope 分开

TestEach… 这一级枚举类型并调用 TestFn<T,Selector,Scope>。local/shared/global 选择对象的放置位置；thread_scope 表示同步参与者，不能用一个替代另一个。具体 load/store/exchange、预期值以及 host/device 或目标 gate 来自各个实际测试体。

<a id="contract-atomic-memory-order"></a>

## 同一种原子操作为什么还有多个 fence 和访问变体

源码按 memory_order 和目标能力分别分派。seq_cst 路径可先发额外 fence 再进入 acquire/相应访问；relaxed、acquire、release、acq_rel 的访问形式和顺序必须分别看同一 switch。CAS 还将成功与失败 order 一起带入选择。_Sco 的作用域参数独立于数据位宽。

<a id="contract-atomic-align"></a>

## 类型或线程维度的边界来自哪一个原约束

这些调用点的支持范围由实际原谓词确定：semaphore 的模板上界不超过底层实现上限；for_each_canceled 的 thread-block rank 在 1 到 3；访问属性必须是接受的 property 类型。对齐测试使用派生的原子类型去核 ABI。

<a id="detail-5"></a>

rank=4 会越过已写明的上界。把 scope 或 property 名作为数值结果没有根据，应核实例化条件。

<a id="contract-vendor-handles"></a>

## 库 handle、矩阵/张量描述符、texture 和 NVRTC 程序怎样配对

create 通过输出位置返回资源，set/initialize 为指定对象给布局、dtype、步幅或 stream，destroy 释放对应 handle；描述符本身不分配整块张量或执行矩阵乘。NVRTC 的类型名、编译、链接和销毁也各有独立阶段，错误字符串只解释状态。

<a id="detail-7"></a>

cuDNN 的 tensor descriptor 可先 create 再设 4-D 或 N-D 参数；只获得 descriptor 时还没有卷积结果。cuBLASLt 的 matmul descriptor、matrix layout 和 preference 各自销毁，不能互换。

<a id="contract-library-registration"></a>

## 布局枚举、查找表与 C ABI 配置在何处真正消费

LayoutMap<Layout> 将具体 layout 对应到 LayoutTypeID；这是一种软件表示。OperationTable 先按类别找到 functional_key，再以 preference_key 将 op 登记到候选集合。工具参数或 ABI 的指针数组要与其元素数配对，登记名和 feature flag 均不产生实测结果。

<a id="detail-9"></a>

ColumnMajorInterleaved<4> 和普通 ColumnMajor 的 kId 不同。build-config 的 extra_compile_flags 与 extra_include_dirs 各有自己的计数；把 include 个数当作 flags 个数会改变调用协议。

<a id="contract-cutlass-loop"></a>

## 迭代器、输出对齐、alpha/beta 与 cluster 应按哪个对象判断

以固定原函数的操作数和谓词为准。axpby 对复数 beta 同时检查实部和虚部为零，实标量只比较零。SM90 epilogue 对非 void 的 C、D 分别用各自 sizeof_bits×Alignment 核所需输出粒度。tile swizzle 由当前 grid 的 log_tile 解释，cluster 占用查询返回当前配置的资源上界。

<a id="detail-11"></a>

复数 beta=(0,1) 不满足跳过加数的零值条件。C=void 时跳过 C 的对齐检查，不等于 D 的检查也可以跳过。打印一个 tensor 元素只观察对应位置，不能证明整输出正确。

<a id="contract-memory-resource"></a>

## 内存池、异步复制、TMA 描述符和执行策略的资格如何核

能力检查要按具体 device 和 toolkit 条件区分。固定 memory_pool_base 分别查询 device memory pool、host 或 host-NUMA 的支持；不满足时用 cudaErrorNotSupported 报出对应类型。异步 barrier 和 pipeline 持有不同的完成状态，TMA 描述符的 rank/位宽、swizzle、L2/OOB 设置要与调用者配对。

<a id="detail-13"></a>

## GemmCoord

<a id="detail-15"></a>
<a id="detail-17"></a>

坐标/形状类型或它的构造实参描述逻辑轴；步幅给坐标到元素偏移的映射。类型名、坐标值和一次设备搬运分别核。GemmCoord(2,3,4) 依此接口描述 M/N/K，不是 CUDA grid/block 三维配置。

<a id="detail-14"></a>

以 (tile_m,tile_n,split_k_slices) 构造 GemmCoord 时，第三槽是 K 的分片数。同一操作的逻辑 K 长度仍须另给。

<a id="detail-16"></a>

CuTe 二维 stride=(1,0) 让第二轴广播，多个逻辑坐标可落在同一位置。这样的 layout 描述逻辑坐标映射，不能用每轴长度之积推算独立写槽数。

<a id="detail-18"></a>

以基址 o 为起点，stride=(1,−1) 把坐标 (i,j) 映为 o+i−j，stride=(0,0) 把整块映为 o。反向步幅需给出能覆盖最小偏移的起点。

<a id="native-bfloat162float"></a>

## __bfloat162float

<a id="native-float2bfloat16"></a>

从函数名分别核源与目标格式。_rn 是舍入到最近偶数，_rz 是向零；__half2float 是扩大已有 FP16，不能恢复之前被舍掉的位。在 1 附近的 FP16 中点 1+2^-11，RN-even 选 1；扩大结果仍为 1。

<a id="detail-21"></a>

`__bfloat162float(__x)` 先把现存 BF16 精确扩大到 float，再将该 float 交给 `lgammaf`。

<a id="native-memcpy-async-check-pre"></a>

## __memcpy_async_check_pre

有类型指针的有效对齐取 max(alignof(T), size 类型承诺的对齐)。源和目的地址都须整除该值，两个半开字节区间不得相交。测试宏可在失败时返回 false；普通构建按该版断言配置处理。对齐 16、大小 16，地址 0x1000 与 0x1010 刚好相邻不重叠；改成 0x1008 会违反对齐且发生重叠。

<a id="native-shfl-down-sync"></a>

## __shfl_down_sync

<a id="native-shfl-sync"></a>
<a id="native-shfl-xor-sync"></a>

只在所给 warp 参与 mask 和有效 width 子组内交换值；直接版指定源 lane，XOR/up/down 分别使用相应 lane 映射。它不是 CTA 的存储可见性屏障。同一 mask 中读取已退出的 lane 没有可依赖的值；不要以 width=16 代替同步参与 mask。

<a id="detail-25"></a>

在一维整 warp 中，`__shfl_sync(0xffffffff, threadIdx.x / 32, 0)` 取 lane 0 的 warp 编号并广播。若改用 `__shfl_down_sync`，第三个参数解释为向下偏移，0 会读取各 lane 自己的输入。

<a id="native-syncthreads"></a>

## __syncthreads

<a id="native-syncwarp"></a>

CTA barrier 与 warp 内指定 mask 的同步具有不同参与集合；所有应参与的线程必须按对应协议到达。一个 warp 的 __syncwarp 不能使另一个 warp 生产的 shared 数据自动可读。

<a id="detail-29"></a>

## atomicAdd

<a id="detail-30"></a>

返回更新前的值。atomicAdd 原子加上增量；atomicCAS 仅在旧值等于 compare 时写入替代值。满足该地址的原子性不等于任意其他地址已对另一线程可见。旧值 7，CAS 的 compare=5、replacement=9，只返回7且保持7；compare=7 时返回7并改为9。

<a id="native-binary-semaphore"></a>

## binary_semaphore

<a id="native-counting-semaphore"></a>

计数型信号量的 acquire 消耗可用计数，release 增加计数；模板最大值、初始计数与同步 scope 分开。一次到零并不等同于 latch 的永久开放。初始 1 时一次 acquire 后不能让另一个线程无条件取得；先有相应 release 才有新可用量。

<a id="native-bitfield-extract"></a>

## bitfield_extract

从 start 开始抽取 width 位，源类型及区间必须满足原门限。从 0xF4 的 bit 2 起取两位得到 1。

<a id="native-bitfield-insert"></a>

## bitfield_insert

在目标的 [start,start+width) 位段写入源的相应低位，掩码之外的目标位保留。核原 unsigned 整数与区间约束。目标 0xF0、源 3、start=2、width=2，所得 0xFC。

<a id="native-ceil-div"></a>

## ceil_div

计算正整数范围的上取整商。原模板类型与负数/溢出的允许范围依对应重载。n=65，分块为 32 时需 3 个块；余下最后一块只有一个元素。

<a id="detail-35"></a>

若每轮容量为 sm_count×block_threads×max_occupancy 个元素，所需轮数是 num_items 除以该容量向上取整。例如 129 项、每轮 128 项需两轮。

<a id="native-ceil-ilog2"></a>

## ceil_ilog2

求整数的向上取整二进制对数，按该固定函数对输入的前提调用。在合法的正整数域，8 得 3，9 得 4。

<a id="native-copy-if"></a>

## copy_if

该形式用谓词或 stencil 决定哪些位置实际复制。Thrust 的压缩写出和 CuTe 的按元素谓词保护是不同的接口；按来源模块和形参判断。尾 tile 的越界位置必须禁止相应访问。Thrust 的输出尾端则按返回 iterator 判断。

<a id="detail-38"></a>

CuTe 的这种 copy_if 让 predication tensor 与按同一 vec 分块的源、目的片段配对。最后一块的越界坐标应关闭相应槽。

<a id="detail-40"></a>

系统内存作用域约束哪些观察者与该原子操作同步。对于带条件的复制，仍要对每个位置判定复制条件；内存作用域本身不会生成筛选掩码。

<a id="native-cp-async-wait"></a>

## cp_async_wait

SM80 异步搬运使用组提交/等待。固定实现 N=0 发 wait_all，其他 N 发 wait_group N；它不代替跨线程的 shared 消费边界。生产线程 wait 完成后，另一个 warp 要消费仍核 CTA/跨组同步。

<a id="detail-42"></a>

## cudaDeviceGetAttribute

`cudaDeviceGetAttribute(&max_SMs, cudaDevAttrMultiProcessorCount, devid)` 接收设备序号；检查返回状态后，max_SMs 给出该设备可见的 SM 数。

<a id="detail-43"></a>

## cudaHostAlloc

`cudaHostAlloc(&addr, sz, cudaHostAllocMapped)` 申请 sz 字节的页锁定、可映射主机内存。成功后通过 addr 取得宿主地址，释放使用 cudaFreeHost。

<a id="native-elem-less"></a>

## elem_less

按具体比较函数读取坐标关系。elem_less 递归要求对应元素均较小；lex/colex 按相应次序在首个不同元素作决定。对 (1,5) 与 (2,4)，逐轴均小为假；按第一轴优先的字典比较为真。

<a id="native-get"></a>

## 按静态下标取 tuple 的成员

CuTe 的 `get<1>` 从 (M,N,K) tuple 选出 N。它返回相应成员；是否随后发生全局访存取决于该值是否被用于实际加载或存储。

<a id="native-in-range"></a>

## in_range

检查一个整数值能否由所请求目标整数类型表示；有符号负值向 unsigned 和超出上界的值均需按实际目标核。目标 uint8_t 时 255 可表示，256 和 -1 不可表示。

<a id="native-make-layout-like"></a>

## make_layout_like

<a id="native-make-ordered-layout"></a>

构造布局时按实际 shape 和所选 mode 顺序确定 stride；生成相容布局和复制底层元素是两回事。shape=(2,3) 中第0轴或第1轴优先紧致会给不同 offset；先展开实际 stride。

<a id="detail-48"></a>

将线程/值布局 tv_layout_mma 与 warp tiler 组合后，再以所得布局为输入创建类似形状的新布局。须分别核两次变换后的 shape 与 stride。

<a id="detail-50"></a>

按 Shape<128,16> 和 Step<2,1> 构造有序紧凑布局，第二轴优先连续：stride 为 (16,1)，坐标 (1,1) 的元素偏移为 17。

<a id="native-require"></a>

## require

向执行环境请求 run_to_run 时，约束的是重复运行结果的一致性；换不同 GPU 的一致性须看该算法接受的 determinism 要求。

## 相关条目

[通信端点、信号、窗口与错误](E50016-transport-signals-windows-and-errors.md) · [mbarrier、fence、atom 和 cluster 同步](../ptx/E80004-barriers-fences-and-memory-orders.md)
