# E60012　由输入选择 mainloop、kernel 和流水

先选 ArchTag、OperatorClass、输入/累加类型、访存对齐，再选 tile、cluster、stage 预算与 schedule。CollectiveBuilder 根据它们构建实际 mainloop。异步 A/B 数据搬运、MMA 所有权和 epilogue 的 consumer/producer 都要与 kernel schedule 相容。

适用条件为 CuTe C++，CUTLASS 各版本 SM80/90/100/103/120 按具名 build 分支。

<a id="contract"></a>

## 输入和验证

同一个 M×N 可以对应不同 CTA group、TMA/普通 copy、SS/TS 或缩放操作。用具体 tile 与 C/D 类型查询已实例化的 DispatchPolicy；核可用 shared 需扣掉 epilogue、barriers 和存储对齐，再评估实际 stage 数。

<a id="manual-03-tensor"></a>

## 复制 Tensor 对象会不会移动底层数据

Tensor 由 engine 与 layout 配对。非 owning 指针视图复制的是视图状态；指向同一地址的两份视图仍能读到同一数据。要生成独立值需与目标空间匹配的 copy。owning engine 有自己的静态存储。

<a id="manual-04-algorithms"></a>

## 相同数组大小能否直接套一个 copy 或 MMA

先用同一 atom/tiled operation 的线程和值布局分片，再按源、目的、数据位宽与各自 mode 核对应关系。若生产者先写 shared、另一 warp 再消费，应使用适合该实现的可见性与完成协议。

<a id="manual-0t-mma-atom"></a>

## 每个线程的 MMA fragment 从哪里来

atom 有硬件运算形状和 A/B/C 的线程—值映射，tiled MMA 才将其扩成更大的线程/值 tile。一个 m16n8k16 的形状不是某线程独占 16×8 个输出。

<a id="manual-0y-predication"></a>

## 边缘 tile 中哪些 lane 可以写回

对 identity tensor 做和真实数据完全相同的 tile、partition、slice，逐个用所得原问题坐标与实际边界比较。M=129、M tile=128 时，第二个完整逻辑 tile 只有原行 128 在界内。

<a id="manual-building-in-windows-with-visual-studio"></a>

## 配置 Visual Studio 是否已经选定设备代码

生成器、工具集、host 编译器与 CUDA 目标分开。成功生成工程只证明 host 构建配置已被接受；目标内核还需按选中的架构实际编译。

<a id="manual-building-with-clang-as-host-compiler"></a>

## Clang 当 host compiler 对 device 架构有什么影响

host 编译器负责 CUDA 代码的主机部分，device 目标按 NVCC/CMake 架构参数另外决定。能编译宿主头与能生成所需 cubin 的证据不同。

<a id="manual-code-organization"></a>

## 库头、参考工具和测试目录应分别用来判断什么

核心 include 提供模板实现；tools/util 包含参考计算和宿主辅助；examples 和 test 提供具体输入/调用。要核算法正确性，看被选的 reference 和实际结果，不能由目录名断定已执行。

<a id="manual-cutlass-3x-design"></a>

## 3.x GEMM 要在哪一层改写回而不动 MMA

atom 与 tiled operation 给分片运算；collective mainloop 与 epilogue 在 kernel 层组成算法，device adapter 给调用接口。改变输出 dtype 或添加 bias 时核实际 epilogue 和 D buffer，改 A 的共享布局时核 mainloop。

<a id="manual-dependent-kernel-launch"></a>

## PDL 提前启动后，消费者可在等待前读取哪些数据

主 kernel 表示依赖可释放，次 kernel 对依赖数据的消费受等待操作约束。启动许可与数据可读点分别判断。FlashInfer 的 LayerNorm 和 GQA 的具体触发相对于 store 的顺序在各自固定实现不同。

<a id="manual-efficient-gemm"></a>

## tile 大小、流水深度和尾波为什么必须分开看

CTA、warp、instruction 的 tile 位于不同层级；K 循环可让下一 tile 的搬运与当前 MMA 重叠。加大 tile 或 stage 的资源代价可能降低驻留数量，小问题的尾波也可能主导总时间。

<a id="manual-fundamental-types"></a>

## packed 子字节元素的 C++ 指针加一会跨多少逻辑值

逻辑元素位宽与 C++ storage/array 元素粒度分开。两个 4-bit 值可占一个字节，从低/高 nibble 换位并不会等于把字节指针增一；取元素应按该版 subbyte reference 和布局。

<a id="manual-grouped-scheduler"></a>

## 持久 grouped GEMM 如何把全局 tile 归给有不同工作量的问题

按每组实际 tile 数做前缀。三组有 2、0、3 个 tile 时，编号 2 属第三组的局部 0。设备端查找与 host 预计算的成本依原问题列表和计算/传输边界。

<a id="manual-heuristics"></a>

## 某候选被启发式推荐就一定更快吗

形状、数据类型、布局和目标架构作为筛选输入；候选还须可编译、可运行及按相同工作量与计时窗比较。启发式顺序不提供目标设备的独立性能数据。

<a id="manual-ide-setup"></a>

## IDE 索引或代码补全可否证明模板在目标卡可执行

索引/工程配置帮助定位声明；选中的 include、宏和 device target 要在实际翻译单元查。验证正确性与性能还需真正执行。

<a id="manual-programming-guidelines"></a>

## host/device 修饰符和真实编译目标如何对照

CUTLASS_HOST_DEVICE 的接口可在两端形成编译实例；内部受 __CUDA_ARCH__ 和工具版本保护的分支仍依具体 device 编译目标。只运行 host 参考不产生该 device 实现的结果。

<a id="manual-quickstart"></a>

## 从构建示例到得到正确输出还缺哪一步

配置 include 和 CUDA target 后编译指定示例或 profiler，再按原输入运行并查看 reference 判定。只看到目标文件、help 或生成名称不能当作一次通过。

<a id="manual-terminology"></a>

## 标注 M、N、K 的形状时必须写明哪一层

一个 threadblock tile 可以包含多个 warp tile，每个 warp 又发多条 MMA。epilogue 处理已累加的输出。比较 m16n8k16 指令形状与 128×128×64 CTA tile 时，两者的参与者和计量粒度不同。

<a id="manual-tile-iterator-concept"></a>

## 访问粒度和 predication 有什么关系

iterator 的元素向量宽度、坐标步进和有效掩码共同决定一次访问。尾部只有部分元素在界内时，要检查此迭代器允许的掩码粒度和对齐，不能以完整 tile 大小替代实际范围。

<a id="manual-utilities"></a>

## 参考计算、HostTensor 和正式计时应该怎样分开

tools/util 可以生成输入或保存 host/device tensor，用已知 reference 验输出。初始化、拷贝、参考和运行区间通常不同，报告 kernel-only 性能时核函数与实际计时边界。

<a id="detail-21"></a>

## 底层 atom 接受的 tile 能否直接用于 collective

静态编译可定位最先失败的 atom、collective 或 epilogue。例如底层 Ultra atom 和 builder 接受的 N=64 仍过不了例 89 的 collective。[例 89 的 N 粒度](E60001-blockscaled-scale-layout.md#atom-selection)

<a id="detail-22"></a>

## 同一坐标 (1,1) 在 4×2 布局里会落哪

列主 (1,4) 的偏移为 5，行主 (2,1) 为 3。LayoutLeft 由左至右算前缀积，LayoutRight 相反。对 (3,(2,3)):(3,(12,1))，自然坐标 (1,(1,2)) 对应偏移 17；域内序号 16 也可先分解成该坐标。idx2crd 与 crd2idx 要分别传相应 shape 与 stride，域内序号未必等于地址偏移。

<a id="detail-23"></a>

## complement、divide 与 product 如何区分

对 4:1、目标长度 24，补布局 6:4；与原布局相加的坐标覆盖 0…23，两者在 0 有共同值，不能字面说值域不相交。logical_divide 用 tiler 与它的补布局生成 tile 内/外坐标，zipped_divide 把相应 mode 聚成两组。product 保留原单块并按新布局复制，blocked 与 raked 改变块与 lane 的交错次序。若原布局为 4:2，以 24 为目标，补布局 (2,3):(1,8) 填各奇偶与 8 个元素之间的间隔。

<a id="detail-24"></a>

## 复制 tensor 视图与生成寄存器 tensor 有何区别

tensor 存取是 engine(layout(coord))，迭代器或 gmem/smem/rmem 指针决定存储。给同一指针构造两个 view 仍可能别名。make_tensor_like 或 make_rmem_tensor_like 建线程局部值，copy/fill/clear/axpby 等操作在对应元素上产生实际读写；仅复制指针视图不复制数据。axpby 的目标是 y←αx+βy，fill 写同一给定值，clear 写零。

<a id="detail-25"></a>

## MMA 与 Copy 的线程切片为什么不能混用

MMA operation 是目标指令封装，traits 分别定义 D/A/B/C 类型、Shape_MNK、ThrID、各 (thread,value) 布局；atom 和 tiled MMA 再按 layout 展开。SM70_8x8x4 是该指令层的形状。对真实 threadIdx 的 get_slice 形成 partition_A/B/C。TiledCopy 有自己的 partition_S/D，首 mode 是该指令一次消耗的值；4×FP32=128 bit，还需地址/布局允许宽访存。该 SM70 例的 D/C 为 FP32、A/B 为 FP16；8×8×4 是整个 MMA，而非每个 lane 的输出面积。

<a id="detail-26"></a>

## 同一个 gemm 名字怎样按 mode 改变运算

向量 V 的 atom/FMA、长度 M 与 N 两向量的 outer product、含 K 的矩阵乘以及另有 V 子 mode 的 tile 都按操作和 rank 选择重载。copy 可在内存空间、静态连续性、对齐和谓词允许时向量化；copy_if 对无效元素不发相应写操作。总元素数相同不保证所选 atom 的线程、类型与布局相容。

<a id="detail-27"></a>

## SM103 例中的 SFB 宽度与通用 scale 布局用同一个整除式吗

| 生效的代码 | 如何从输入 N 算出 SFB 使用的宽度 |
| --- | --- |
| SM103 的 blockscaled UMMA builder | 从 MmaShapeB_NK 的第 0 轴取 MMA_N。只有 192 改为 256，其余取原数。单看该表达式，N=128 保持 128；这个静态字段还要与实际合法 MMA tile 配对 |
| SM100/SM1xx 的 blockscaled layout helper | 从 TileShape_MNK 的第 1 轴取 MMA_N，按 Blk_MN 向上取整再乘回。固定 Sm100BlkScaledChunk 的宽度为 128，因而 128→128、192→256。移植时要选与实际调用匹配的 helper；可用纯算式复核差别：输入 64 时，按 128 向上取整得 128，上一行的 192 特例式得 64。这个对照只核公式，tile 的准入须在各自 builder 另查 |

<a id="align"></a>

## 16 字节对齐究竟对应多少个元素

CUTLASS builder 在多个 A/B/C/D 参数位置用元素个数表达对齐。若该具体路径写的是 128 / sizeof_bits<Element>::value，它的物理粒度是 128 bit = 16 B：BF16 对应 8 个元素，FP8 对应 16 个，FP4 对应 32 个。不能把“对齐 16 个元素”一律翻成 16 B。还须检查基址和每行有效 stride；第一个 tile 起址对齐不保证下一行对齐。例 89 的输入、scale、输出分别有自己的类型和布局。

<a id="test-name"></a>

## 测试名中的 256×256 就是实际的主循环 tile 吗

不是。测试名常含 cluster 级拼接尺寸或历史命名，实际主循环 MMA tile 与 cluster 须以模板实参成对核对（如下表）：

| mainloop | A/B：元素与 scale 表示 | 已配对的 MMA tile → cluster | 检查驱动 |
| --- | --- | --- | --- |
| 指针数组 · 1 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `2x1x1`, `4x2x1`；`128x192x768` → `4x2x1` | `TestSmall(1.0, 0.0)` |
| 指针数组 · 1 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `2x4x1`；`128x192x768` → `4x2x1` | `TestSmall(1.0, 0.0)` |
| 指针数组 · 2 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` |
| 指针数组 · 2 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` |
| 普通矩阵 · 1 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `4x2x1`；`128x192x768` → `4x2x1`；`128x256x768` → `2x2x1` | `TestSmall(1.0, 0.0)` |
| 普通矩阵 · 1 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `2x1x1`, `2x2x1`, `4x2x1`；`128x192x768` → `4x2x1`；`128x256x768` → `2x2x1` | `TestSmall(1.0, 0.0)` |
| 普通矩阵 · 2 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x128x768` → `4x2x1`；`256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` |
| 普通矩阵 · 2 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x128x768` → `2x1x1`, `2x4x1`, `4x2x1`；`256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` |

固定 16 的半波、首组 M480/N416/K224、全组 host 参数和例 90 的设备门禁详见 [grouped 的输入表及反例](E60016-gemm-test-shapes-and-fixtures.md#grouped-inputs)。

<a id="sweep-fixture"></a>

## 改变 tile 后，是换了输入还是换了验证合同

在同一 suite 内，只有先比较整个测试体才能把登记分成“同一个测试的输入变化”和“确实换了技术合同”。本次对齐时只允许替换 test case 名及显式的 tile/cluster 三元整数；其余源码、元素/布局、调度和 oracle 均须一致。源例 `SM50_device_hgemm_nn` 中，`ThreadblockShape=8×32×8, WarpShape=8×16×8` 与 `ThreadblockShape=16×32×8, WarpShape=16×16×8` 仍运行同一类验证。若实测试还改了 dtype、epilogue、预期错误、scale vector 或 warp/CTA 参与协议，就不是这项等价关系。

<a id="detail-31"></a>

## 同一个 mainloop 的 epilogue 可选哪些调度

| 稠密性 | 精度范围 | 参与 SM | 策略 |
| --- | --- | --- | --- |
| Dense | Legacy & Narrow Precision | 1SM | `TmaWarpSpecialized1Sm`, `NoSmemWarpSpecialized1Sm` |
| Dense | Legacy & Narrow Precision | 2SM | `TmaWarpSpecialized2Sm`, `NoSmemWarpSpecialized2Sm` |
| Sparse | Legacy | 1SM | `TmaWarpSpecialized1Sm`, `NoSmemWarpSpecialized1Sm` |
| Sparse | Legacy | 2SM | `TmaWarpSpecialized2Sm`, `NoSmemWarpSpecialized2Sm` |
| Sparse | Narrow Precision (nvf4) | 1SM | `TmaWarpSpecialized1SmNvf4` |
| Sparse | Narrow Precision (nvf4) | 2SM | `TmaWarpSpecialized2SmNvf4` |
| Sparse | Narrow Precision (mxf4) | 1SM | `TmaWarpSpecialized1SmMxf4` |
| Sparse | Narrow Precision (mxf4) | 2SM | `TmaWarpSpecialized2SmMxf4` |
| Sparse | Narrow Precision (mxf8f6f4) | 1SM | `TmaWarpSpecialized1SmMxf8f6f4` |
| Sparse | Narrow Precision (mxf8f6f4) | 2SM | `TmaWarpSpecialized2SmMxf8f6f4` |

<a id="per-sm"></a>

## 2SM 的完整 tile 如何换算每 SM 的回写形状

这张 epilogue 表中的 1SM 例保持原 M/N/K；2SM 只把 M 平分给两个 SM，N 与 K 保持原值。例如完整 (256,192,K) 对应每 SM (128,192,K)。逐原行检查这个关系再规划每 SM 的回写，不能把三个维度同时减半。

<a id="layers"></a>

## 实际要改的是 Device、Kernel 还是 collective

Device adapter 管宿主接口，Kernel 组合 mainloop、epilogue 与调度；Collective 负责协作计算/搬运；Tiled MMA/Copy 与 Atom 分别负责线程映射和最小运算单元。修改 scale 读取与更改返回对象不在同一层。

<a id="detail-34"></a>

| 原配置/层级 | 允许的搭配或接口 |
| --- | --- |
| Device | `cutlass::gemm::device::GemmUniversalAdapter` |
| Kernel | `cutlass::gemm::kernel::GemmUniversal` |
| Collective | `cutlass::epilogue::collective::DefaultEpilogue`, `cutlass::epilogue::collective::Epilogue`, `cutlass::gemm::collective::CollectiveMma` |
| Tiled (MMA and Copy) | `cute::TiledCopy`, `cute::TiledMma`, `cute::copy`, `cute::gemm` |
| Atom | `cute::Copy_Atom`, `cute::Mma_Atom` |

<a id="legacy-testbed"></a>

## 历史版 Gemm 单测期待 true 时，核函数一定跑过吗

固定 CUTLASS 的 TestAllGemmBasic 用对齐量构造 M/N 小尺寸和接近 512 的非整块尺寸，K 同时测试一次对齐量及一个超过流水深度的尺寸，alpha=1、beta=2。只有启用串行 split-K 的 Gemm 才跑多于一个 slice。进入 run 后先查共享内存是否足够，资源不足可以直接返回 true；初始化失败还会记录 GoogleTest 的失败状态。因此即使最外层布尔为真，仍要核测试框架状态、是否执行到 gemm_op 与参考输出。带显式 stride 参数的 TestAllGemm 调 Basic，无参重载的 Basic 路径另受 NDEBUG 控制。[按类型、算子与 tile 查 GEMM 单测](E60016-gemm-test-shapes-and-fixtures.md)

<a id="detail-36"></a>

## SM90 测试中 ElementOut=float 到底写出什么

同一 FP16 NHWC 系列，fprop 传给 epilogue 的 C=half、对齐8元素，D=float、对齐4元素。dgrad 把两个槽显式写成 half、各对齐8；块内 ElementOut=float 没有消费者。两例 Acc=half、Compute=float，四个槽须分开。单纯替换 dgrad 的局部标量别名不能改变 D 类型。

<a id="detail-37"></a>

CUTLASS `e8ecfad7` 的 `64×64×64` fprop 首个用例指定 `cluster=1×1×1`；dgrad 首个指定 `2×1×1`，第二个指定 `1×1×1`。

<a id="detail-38"></a>

## 相同卷积测试体能否跨 CUTLASS 修订使用动态 cluster 的结论

不能。`e8ecfad7` 版 `TestAllConv` 接收 `preferred`/`fallback` `dim3` 并写入 `KernelHardwareInfo`，而 `df18f5e4` 版同名驱动只收 `alpha`/`beta`/`epsilon`；`df18f5e4` 与 `f3fde583` 的同一 SM90 dgrad 测试源 blob 相同，但 testbed 不同。测试驱动不同时，须分别核对输出与参考。

<a id="detail-39"></a>

例如 `e8ecfad7` 的 SM100 int8 2D fprop 将 cluster 的 M、N 留动态（`K=1`），用例传 `preferred=(2,4,1)`、`fallback=(2,2,1)`；按 `df18f5e4` 的签名这 5 个实参无法绑定，且该 SM100 用例文件并未出现在 `df18f5e4` 锁版中。

<a id="detail-40"></a>

## 按卷积方向、输入与写回选择实际存在的 3.x 测试

先选操作方向和主循环的 A/B，再看独立 epilogue 的计算类型、C/D、元素对齐与测试调用。表中每对 tile/cluster 均来自同一测试体。自动 stage 会先扣除该 epilogue 的 shared-storage 大小。TestAllConv 的未传实参沿该版驱动默认值；动态 preferred/fallback cluster、额外 α/β 和误差限分别列在实际调用中。重复 typedef 本身不会改变最终进入 adapter 的参数。

<a id="detail-41"></a>

| 目标 / op | A 与 B、累加 | epilogue 的计算、C / D | tile 与 cluster（配对） | 调度、融合与运行调用 |
| --- | --- | --- | --- | --- |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D bfloat16_t/TensorNDHWC/128/sizeof_bits<bfloat16_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D bfloat16_t/TensorNDHWC/128/sizeof_bits<bfloat16_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，PerColLinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNDHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNDHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D bfloat16_t/TensorNHWC/128/sizeof_bits<bfloat16_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D bfloat16_t/TensorNHWC/128/sizeof_bits<bfloat16_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，PerColLinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；B float_e4m3_t, TensorNHWC, 对齐 16/sizeof(float_e4m3_t)；累加 float | 计算 float；C float_e4m3_t/TensorNHWC/128/sizeof_bits<float_e4m3_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,4,1)) |
| Sm100 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D float/TensorNWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D half_t/TensorNWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128 / bits(half_t)，D half_t/TensorNWC/128 / bits(half_t) | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128 / bits(half_t)，D half_t/TensorNWC/128 / bits(half_t) | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128 / bits(half_t)，D half_t/TensorNWC/128 / bits(half_t) | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128 / bits(half_t)，D half_t/TensorNWC/128 / bits(half_t) | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNDHWC, 对齐 16/sizeof(float)；B float, TensorNDHWC, 对齐 16/sizeof(float)；累加 float | 计算 float；C float/TensorNDHWC/128/sizeof_bits<float>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (64,64,(32)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A float, TensorNDHWC, 对齐 4；B float, TensorNDHWC, 对齐 4；累加 float | 计算 float；C float/TensorNDHWC/4，D float/TensorNDHWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<float,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNDHWC, 对齐 4；B float, TensorNDHWC, 对齐 4；累加 float | 计算 float；C float/TensorNDHWC/4，D float/TensorNDHWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,float,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNDHWC, 对齐 4；B float, TensorNDHWC, 对齐 4；累加 float | 计算 float；C float/TensorNDHWC/4，D float/TensorNDHWC/4 | (128,64,(32)) / (1,1,1)、(128,64,(32)) / (1,2,1)、(256,64,(32)) / (2,1,1)、(256,64,(32)) / (2,2,1)、(64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A float, TensorNDHWC, 对齐 4；B float, TensorNDHWC, 对齐 4；累加 float | 计算 float；C float/TensorNDHWC/4，D float/TensorNDHWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNHWC, 对齐 16/sizeof(float)；B float, TensorNHWC, 对齐 16/sizeof(float)；累加 float | 计算 float；C float/TensorNHWC/128/sizeof_bits<float>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (64,64,(32)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A float, TensorNHWC, 对齐 4；B float, TensorNHWC, 对齐 4；累加 float | 计算 float；C float/TensorNHWC/4，D float/TensorNHWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<float,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNHWC, 对齐 4；B float, TensorNHWC, 对齐 4；累加 float | 计算 float；C float/TensorNHWC/4，D float/TensorNHWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,float,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNHWC, 对齐 4；B float, TensorNHWC, 对齐 4；累加 float | 计算 float；C float/TensorNHWC/4，D float/TensorNHWC/4 | (128,64,(32)) / (1,1,1)、(128,64,(32)) / (1,2,1)、(256,64,(32)) / (2,1,1)、(256,64,(32)) / (2,2,1)、(64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A float, TensorNHWC, 对齐 4；B float, TensorNHWC, 对齐 4；累加 float | 计算 float；C float/TensorNHWC/4，D float/TensorNHWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNWC, 对齐 16/sizeof(float)；B float, TensorNWC, 对齐 16/sizeof(float)；累加 float | 计算 float；C float/TensorNWC/128/sizeof_bits<float>::value，D float/TensorNWC/128/sizeof_bits<float>::value | (64,64,(32)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A float, TensorNWC, 对齐 4；B float, TensorNWC, 对齐 4；累加 float | 计算 float；C float/TensorNWC/4，D float/TensorNWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<float,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNWC, 对齐 4；B float, TensorNWC, 对齐 4；累加 float | 计算 float；C float/TensorNWC/4，D float/TensorNWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,float,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A float, TensorNWC, 对齐 4；B float, TensorNWC, 对齐 4；累加 float | 计算 float；C float/TensorNWC/4，D float/TensorNWC/4 | (128,64,(32)) / (1,1,1)、(128,64,(32)) / (1,2,1)、(256,64,(32)) / (2,1,1)、(256,64,(32)) / (2,2,1)、(64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A float, TensorNWC, 对齐 4；B float, TensorNWC, 对齐 4；累加 float | 计算 float；C float/TensorNWC/4，D float/TensorNWC/4 | (64,64,(32)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 16/sizeof(half_t)；B half_t, TensorNDHWC, 对齐 16/sizeof(half_t)；累加 float | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 16/sizeof(half_t)；B half_t, TensorNDHWC, 对齐 16/sizeof(half_t)；累加 float | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，PerColResAddPerColBiasEltAct<ReLu,half_t,float,float,half_t>；测试() |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU_taylor,half_t,float,half_t>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<LeakyReLU,half_t,float,half_t>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ScaledHardSwish,half_t,float,half_t>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,4,1)) |
| Sm100 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNDHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 16/sizeof(half_t)；B half_t, TensorNHWC, 对齐 16/sizeof(half_t)；累加 float | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU_taylor,half_t,float,half_t>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D half_t/TensorNHWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 16/sizeof(half_t)；B half_t, TensorNWC, 对齐 16/sizeof(half_t)；累加 float | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D float/TensorNWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D float/TensorNWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D float/TensorNWC/128/sizeof_bits<float>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D half_t/TensorNWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D half_t/TensorNWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU_taylor,half_t,float,half_t>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D half_t/TensorNWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,half_t,float,half_t>；测试(2.0,1.0) |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D half_t/TensorNWC/128/sizeof_bits<half_t>::value | (128,64,(64)) / (1,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D half_t/TensorNWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D half_t/TensorNWC/128/sizeof_bits<half_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<int32_t,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU_taylor,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<LeakyReLU,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,int32_t,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ScaledHardSwish,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<SiLu,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，PerColLinCombPerColBiasEltAct<ReLu,int32_t,float,float>；测试() |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，PerColResAddPerColBiasEltAct<ReLu,int32_t,float,float,int8_t>；测试() |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNDHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNDHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<int32_t,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU_taylor,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,int32_t,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<SiLu,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，PerColLinCombPerColBiasEltAct<ReLu,int32_t,float,float>；测试() |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNHWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNHWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBias<int32_t,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<GELU_taylor,int32_t,float,float>；测试(2.0f,1.0f,0.05f) |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<ReLu,int32_t,float,float>；测试(2.0,1.0) |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，LinCombPerColBiasEltAct<SiLu,int32_t,float,float>；测试(2.0f,1.0f,0.005f) |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，PerColLinCombPerColBiasEltAct<ReLu,int32_t,float,float>；测试() |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(256,64,(64)) / (2,1,1)、(256,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试() |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 float；C int8_t/TensorNWC/128/sizeof_bits<int8_t>::value，D int32_t/TensorNWC/128/sizeof_bits<int32_t>::value | (64,64,(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(2.0,1.0) |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D float/TensorKCSRT/128/sizeof_bits<float>::value | (128,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D float/TensorKCSRT/128/sizeof_bits<float>::value | (256,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized2Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D float/TensorKCSRT/128/sizeof_bits<float>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D float/TensorKCSRT/128/sizeof_bits<float>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D half_t/TensorKCSRT/128/sizeof_bits<half_t>::value | (128,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D half_t/TensorKCSRT/128/sizeof_bits<half_t>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试(2.0,1.0) |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D half_t/TensorKCSRT/128/sizeof_bits<half_t>::value | (256,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized2Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D half_t/TensorKCSRT/128/sizeof_bits<half_t>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D half_t/TensorKCSRT/128/sizeof_bits<half_t>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/128/sizeof_bits<half_t>::value，D half_t/TensorKCSRT/128/sizeof_bits<half_t>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,4,1)) |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D float/TensorKCSR/128/sizeof_bits<float>::value | (128,(64),(64)) / (1,1,1)、(64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D float/TensorKCSR/128/sizeof_bits<float>::value | (256,(64),(64)) / (2,1,1)、(256,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized2Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D float/TensorKCSR/128/sizeof_bits<float>::value | (128,(64),(64)) / (1,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D float/TensorKCSR/128/sizeof_bits<float>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D half_t/TensorKCSR/128/sizeof_bits<half_t>::value | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D half_t/TensorKCSR/128/sizeof_bits<half_t>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试(2.0,1.0) |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D half_t/TensorKCSR/128/sizeof_bits<half_t>::value | (256,(64),(64)) / (2,1,1)、(256,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized2Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D half_t/TensorKCSR/128/sizeof_bits<half_t>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D half_t/TensorKCSR/128/sizeof_bits<half_t>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/128/sizeof_bits<half_t>::value，D half_t/TensorKCSR/128/sizeof_bits<half_t>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,4,1)) |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D float/TensorKCS/128/sizeof_bits<float>::value | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D float/TensorKCS/128/sizeof_bits<float>::value | (256,(64),(64)) / (2,1,1)、(256,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized2Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D float/TensorKCS/128/sizeof_bits<float>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D float/TensorKCS/128/sizeof_bits<float>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D half_t/TensorKCS/128/sizeof_bits<half_t>::value | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D half_t/TensorKCS/128/sizeof_bits<half_t>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized1Sm，默认；测试(2.0,1.0) |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D half_t/TensorKCS/128/sizeof_bits<half_t>::value | (256,(64),(64)) / (2,1,1)、(256,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized2Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D half_t/TensorKCS/128/sizeof_bits<half_t>::value | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized1Sm，默认；测试() |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D half_t/TensorKCS/128/sizeof_bits<half_t>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,2,1)) |
| Sm100 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/128/sizeof_bits<half_t>::value，D half_t/TensorKCS/128/sizeof_bits<half_t>::value | (64,(64),(64)) / decltype(makeshape(int(0),int(0),Int<1){})) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::collective::EpilogueScheduleAuto，默认；测试(1.0,0.0,0.0f,dim3(2,4,1),dim3(2,4,1)) |
| Sm90 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNDHWC/8，D half_t/TensorNDHWC/8 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kDgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/8，D half_t/TensorNDHWC/8 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNHWC/8，D half_t/TensorNHWC/8 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kDgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/8，D half_t/TensorNHWC/8 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNWC/8，D half_t/TensorNWC/8 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kDgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/8，D half_t/TensorNWC/8 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A float, TensorNDHWC, 对齐 4；B float, TensorNDHWC, 对齐 4；累加 float | 计算 float；C float/TensorNDHWC/4，D float/TensorNDHWC/4 | (128,64,(32)) / (1,1,1)、(128,64,(32)) / (1,2,1)、(128,64,(32)) / (2,1,1)、(128,64,(32)) / (2,2,1)、(64,64,(32)) / (1,1,1)、(64,64,(32)) / (1,2,1)、(64,64,(32)) / (2,1,1)、(64,64,(32)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A float, TensorNHWC, 对齐 4；B float, TensorNHWC, 对齐 4；累加 float | 计算 float；C float/TensorNHWC/4，D float/TensorNHWC/4 | (128,64,(32)) / (1,1,1)、(128,64,(32)) / (1,2,1)、(128,64,(32)) / (2,1,1)、(128,64,(32)) / (2,2,1)、(64,64,(32)) / (1,1,1)、(64,64,(32)) / (1,2,1)、(64,64,(32)) / (2,1,1)、(64,64,(32)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试()、测试(1.0,1.0) |
| Sm90 / kFprop | A float, TensorNWC, 对齐 4；B float, TensorNWC, 对齐 4；累加 float | 计算 float；C float/TensorNWC/4，D float/TensorNWC/4 | (128,64,(32)) / (1,1,1)、(128,64,(32)) / (1,2,1)、(128,64,(32)) / (2,1,1)、(128,64,(32)) / (2,2,1)、(64,64,(32)) / (1,1,1)、(64,64,(32)) / (1,2,1)、(64,64,(32)) / (2,1,1)、(64,64,(32)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNDHWC/128/sizeof_bits<half_t>::value，D float/TensorNDHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试()、测试(1.0,1.0) |
| Sm90 / kFprop | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNHWC/128/sizeof_bits<half_t>::value，D float/TensorNHWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试()、测试(1.0,1.0) |
| Sm90 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D float/TensorNWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorNWC/128/sizeof_bits<half_t>::value，D float/TensorNWC/128/sizeof_bits<float>::value | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNDHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 int32_t；C int8_t/TensorNDHWC/16，D int32_t/TensorNDHWC/4 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNHWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 int32_t；C int8_t/TensorNHWC/16，D int32_t/TensorNHWC/4 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kFprop | A int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；B int8_t, TensorNWC, 对齐 16/sizeof(int8_t)；累加 int32_t | 计算 int32_t；C int8_t/TensorNWC/16，D int32_t/TensorNWC/4 | (128,64,(64)) / (1,1,1)、(128,64,(64)) / (1,2,1)、(128,64,(64)) / (2,1,1)、(128,64,(64)) / (2,2,1)、(64,64,(64)) / (1,1,1)、(64,64,(64)) / (1,2,1)、(64,64,(64)) / (2,1,1)、(64,64,(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSRT/8，D half_t/TensorKCSRT/8 | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1)、(128,(64),(64)) / (2,1,1)、(128,(64),(64)) / (2,2,1)、(64,(64),(64)) / (1,1,1)、(64,(64),(64)) / (1,2,1)、(64,(64),(64)) / (2,1,1)、(64,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/8，D half_t/TensorKCSRT/8 | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1)、(128,(64),(64)) / (2,1,1)、(128,(64),(64)) / (2,2,1)、(64,(64),(64)) / (1,2,1)、(64,(64),(64)) / (2,1,1)、(64,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNDHWC, 对齐 8；B half_t, TensorNDHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSRT/8，D half_t/TensorKCSRT/8 | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCSR/8，D half_t/TensorKCSR/8 | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1)、(128,(64),(64)) / (2,1,1)、(128,(64),(64)) / (2,2,1)、(64,(64),(64)) / (1,1,1)、(64,(64),(64)) / (1,2,1)、(64,(64),(64)) / (2,1,1)、(64,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/8，D half_t/TensorKCSR/8 | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1)、(128,(64),(64)) / (2,1,1)、(128,(64),(64)) / (2,2,1)、(64,(64),(64)) / (1,2,1)、(64,(64),(64)) / (2,1,1)、(64,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNHWC, 对齐 8；B half_t, TensorNHWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCSR/8，D half_t/TensorKCSR/8 | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 float | 计算 float；C half_t/TensorKCS/8，D half_t/TensorKCS/8 | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1)、(128,(64),(64)) / (2,1,1)、(128,(64),(64)) / (2,2,1)、(64,(64),(64)) / (1,1,1)、(64,(64),(64)) / (1,2,1)、(64,(64),(64)) / (2,1,1)、(64,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/8，D half_t/TensorKCS/8 | (128,(64),(64)) / (1,1,1)、(128,(64),(64)) / (1,2,1)、(128,(64),(64)) / (2,1,1)、(128,(64),(64)) / (2,2,1)、(64,(64),(64)) / (1,2,1)、(64,(64),(64)) / (2,1,1)、(64,(64),(64)) / (2,2,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::NoSmemWarpSpecialized，默认；测试() |
| Sm90 / kWgrad | A half_t, TensorNWC, 对齐 8；B half_t, TensorNWC, 对齐 8；累加 half_t | 计算 float；C half_t/TensorKCS/8，D half_t/TensorKCS/8 | (64,(64),(64)) / (1,1,1) | 按 epilogue SharedStorage 扣除后自动计算，KernelScheduleAuto/epilogue::TmaWarpSpecialized，默认；测试() |

<a id="detail-42"></a>

## 两个 CollectiveBuilder 在同一单测里各自决定什么

mainloop 决定乘数、对齐、MMA tile 和 stage。epilogue 另给计算类型、C/D 格式与对齐、融合和写回 schedule。最终 kernel 还会选择问题 shape 表示和可选 scheduler。按具体 case 检查三层输入及运行实参，可以区分一个局部类型声明和真正交给 adapter 的类型。[按目标、精度与 epilogue 查实际测试输入](#detail-41)

<a id="detail-43"></a>

## 测试是在核 warp、CTA，还是完整 device 运算

先看终端传给 Testbed 或 device TestAll 系列的对象。warp 级与 threadblock 级分别限制 fragment 或网格，device 层还检查数学布局和 epilogue。按实际消费者找对应输入。[测试驱动的输入与实际 tile](E60016-gemm-test-shapes-and-fixtures.md)

<a id="detail-44"></a>

## 什么时候关联类型只传递输入，什么时候必须重做选择

若当前类的声明直接把某个已给模板参数或其同一关联成员转成内部名字，替换内部拼法不会选择另一个 atom。先回该类真正的模板实参和后续消费位置；涉及 conditional、element 位宽变换、scale 类型、布局重排或另一个 builder 时要单独检验。SM90 dgrad 中未消费的 ElementOut=float 与 epilogue 实际 C/D 的半精度是一个可比较的例子。

<a id="detail-45"></a>

## Arguments、Params 和 grid 分别由谁决定

GemmUniversalAdapter 作为宿主句柄把 Arguments 转成 kernel Params，处理可实现性、workspace 与初始化。GemmUniversal 组合 ProblemShape、mainloop、epilogue、scheduler，决定 grid、warp 分工、遍历次序和分片。重用 adapter 时需为变化的指针和形状更新参数；最后核实际 run 状态。题中的静态形状能成为模板信息，动态 extent 来自宿主实参。

<a id="detail-46"></a>

## EVT 的能力标记决定运行时一定要读 C 吗

FusionOperation 及其派生描述输出/计算类型、source、scalar、row/column bias、激活、辅助写回及 scale 支持。基类布尔值为 false 或类型 void，派生设置能力。block-scaled 输出还需 SFVecSize、scale dtype/layout 与输出，和 A/B 的输入 scale 不同。是否发起 C 的加载最终还需看被选 visitor 和 beta。

<a id="detail-47"></a>

## TreeVisitor 与有共享子表达式的图怎样求值

Sm90TreeVisitor 由子节点先求 fragment，再向上交给 NodeOp。begin 初始化、visit 每 fragment 求值、end 执行归约/收尾；参数、SharedStorage 与回调在 op tuple 中逐项对应。topological visitor 以 EdgeTuple 引用前面的节点结果，能表示 DAG。多子节点共享中间结果时 EdgeTuple 的拓扑顺序必须让每个输入的生产者先出现。

<a id="detail-48"></a>

## 何时可以跳过 beta×C，同时仍保留 bias

AccFetch 返回累加器，SrcFetch 返回已加载的 C fragment；C 类型 void 时该源不可读。ScalarBroadcast 可经指针/批 stride 取缩放，row/column broadcast 按其 stride 复用。计算节点将选定输入转换成计算类型后执行 ComputeFn。beta*C+Z 的特化在允许跳过 C 时仍要求 Z 的完整计算，不能一起删掉 alpha*acc 或 bias。

<a id="detail-49"></a>

## 辅助输出、标量 amax 和行归约怎样写回

AuxStore 先保留/转换 fragment，分级路径寄存器→SMEM→TMA store，Stages=0 特化直接全局写；传回给父节点的 fragment 和侧输出分开。标量 amax 可在 fragment 归约后 atomic 合并，行列向量还可能经 warp shuffle、跨 warp shared reduction；swap-shuffle 的适用布局需核实际线程分布。跨 CTA 的原例还选 atomic 或 workspace；需最终归并的路径由末个 CTA 写出结果。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60012-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## DefaultGemmConfiguration 的三级 tile

按算子类、架构和 A/B/C/累加元素的完整参数匹配特化。相同 Sm80 和 int32 累加对应多个指令形状，需要继续区分有符号、无符号和输入位宽。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60012-type-selections.tsv)

## 相关条目

[布局、形状和访问的编译失败](E60013-compile-time-layout-predicates.md) · [按 trait 定位实际关联类型与特化](E60017-cutlass-traits-and-specializations.md) · [CUTLASS 构建目标、候选与注册](../cuda-cpp/E50017-cutlass-kernel-registration-and-targets.md)
