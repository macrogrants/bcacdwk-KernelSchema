# E60005　Hopper GMMA 的 SS、RS 与累加片段

SM90a 的 M64 GMMA 由 128 个线程参与。SS 让 A、B 各用一个 64 位 shared descriptor；RS 的 A 改成每 lane 四个 uint32_t，B 保持 descriptor。部分 RS 特化限定 A 为 K-major，直接转型 shared 指针不能生成这四个寄存器字。

适用条件为 CuTe C++，SM90a 具体 GMMA atom；寄存器单位与每 lane 分开。

<a id="contract"></a>

## 输入和验证

每 lane 有 N/2 个输出元素。F32/S32 各需 N/2 个 32 位字，F16 两项打包只需 N/4；N=16→24 时 F32 是 8→12，F16 是 4→6。稀疏源另需 metadata，异步 GMMA 还要满足 fence、commit 与 wait 的访问次序。

<a id="detail-2"></a>

## WGMMA 的四个 warp 都执行到同一条指令，是否等于 M=128

warpgroup 是 4×32=128 个线程；WGMMA 的 M/N/K 由指令变体给定，常见 M=64。SS 从 shared descriptor 读取 A/B，RS 的 A 由寄存器给出，用于转换或复用的情况。mma.sync 的寄存器 fragment 能由 ldmatrix 或其他合法方式构造。必须按实际形状和布局比较，不能从人数推 M 或宣告 SS 更快。

<a id="detail-3"></a>

## SM90 DSL 的 WGMMA、TMA 和 PipelineTmaAsync 怎么连接

先以 atom 的 MNK、major 和合适的 SMEM swizzle 构建 WGMMA，选 SS/RS 输入。TMA tensor 的 basis stride 代表多维坐标对 tensor map 的推进，不能把它当任意单一字节增量。分开选普通 load、multicast load、S2G store 及 reduce；每个 mask 要与实际 cluster 相关轴匹配。PipelineTmaAsync 按 full transaction bytes 与 empty arrival 交接，最后一轮需正确 drain。

<a id="ss-rs"></a>

## A 的 shared descriptor 可以直接替换成寄存器指针吗

不能把相同元素的不同来源当成同一 ABI。对固定 CUTLASS 的四份 SM90 GMMA 头（常规/扩展、稠密/稀疏），逐条核对到 2,112 个 M=64 atom。SS 的 A 和 B 各传一个 uint64_t shared descriptor。RS 的 B 仍用一个 descriptor，A 改为每个参与 lane 的四个 uint32_t 寄存器。需把 A 按该 atom 的线程/值映射分片；指针的低 32 位不是四项数据。部分 RS 模板还显式要求 A 为 K-major。

<a id="accumulator"></a>

## N 由 16 改成 24 后，每 lane 要增加几个累加器

一个 warpgroup 有 128 个 lane。M=64 时，每个 lane 覆盖 64N/128 = N/2 个逻辑输出元素。F32 累加器需要 N/2 个 float，S32 使用 N/2 个 uint32_t 接口字，F16 把两个半精度结果打包，一个 lane 只需 N/4 个 uint32_t。N=16→24 分别从 8→12 或 4→6。这是 atom 调用的 ABI，不是 kernel 的 registers/thread；后者还包含地址、指令临时量和分配粒度。

<a id="sparsity"></a>

## 既有稠密调用改成稀疏时还缺哪项输入

稀疏 atom 增加一个 uint32_t 的 E metadata 寄存器；SS/RS 与累加器的数量关系仍按上两段。切换不只是把 K 改大，还要准备符合该变体要求的压缩数据和元数据。

<a id="detail-7"></a>

实际 N 和排列组合依该 atom。给一个实测得到的 kernel 名时，先核真正实例的输入、主序和稀疏元数据，再用 N 推寄存器数。

<a id="warp-control"></a>

## 同一套公式能拿来算 SM80 warp MMA 吗

SM80 的 SM80_16x8x16_F32F16F16F32_TN 是另一个作用域。其每个 lane 的 A/B 分别是 4/2 个 uint32_t，C 和 D 分别是 4 个 float；D 是独立目的寄存器。32 个 lane 合计 128 个输出，正好是 16×8。把 SM90 的 128-lane 和 D=void 套到这里，两处都会算错。

<a id="host-check"></a>

## 在编译前检验一项源码 ABI

以下断言只解析固定公开头，不执行设备指令。N=24 的 SM90 稀疏 S8×U8 SS 有 12 个累加器字，A/B 各一个 64 位 descriptor，E 是一个 32 位字。

<a id="detail-10"></a>
<a id="detail-11"></a>
<a id="detail-12"></a>
<a id="detail-13"></a>
<a id="detail-14"></a>
<a id="detail-15"></a>

```cpp
using Hopper = cute::SM90::GMMA::SPARSE::GMMA_64x24x64_S32S8U8_SS_TN<>;
using Ampere = cute::SM80_16x8x16_F32F16F16F32_TN;
static_assert(std::extent_v<Hopper::ARegisters> == 1);
static_assert(std::extent_v<Hopper::ERegisters> == 1);
static_assert(std::extent_v<Hopper::CRegisters> == 12);
static_assert(std::extent_v<Ampere::DRegisters> == 4);
```

<a id="trait-layout"></a>

## 如何从 atom 的值布局得到 A/B/C 的不同分区

这组 2,112 个 SM90 traits 对同一个 M=64 warpgroup 采用 Shape_MNK=(64,N,K)、ThrID=128。B 在其共享描述符下使用 ABLayout<N,K>，累加器使用 CLayout_64xN。SS 的 A 使用 ABLayout<64,K>；RS 的 A 改为对应的 ALayout_64xK 去布置寄存器 fragment。稀疏形式还以 ELayout_64xK 给 E metadata 做独立映射。比如 N=24、K=64 的稀疏 S8×U8：B 布局的形状参数是 (24,64)，C 取 64×24，E 随 K=64。三者不能用同一个布局代替。先按此 traits 分片，再用上一段的每 lane 寄存器数核调用接口。

<a id="visitor-static-edges"></a>

## SM90 epilogue visitor：能否在运行时决定节点依赖

以下四节对应 SM90 epilogue 的 EVT（visitor）组合规则。在 `Sm90TopologicalVisitor` 中，节点到子节点的边表由类型 `EdgeTuple` 静态编码：将两节点按拓扑序记为 `0`、`1`（0 读片段，1 消费 0 并返回），边表写作 `cute::tuple<cute::seq<>, cute::seq<0>>`（节点 0 无子节点故为空）。将静态索引换成运行时 `int` 会触发 `is_static_v<EdgeTuple>` 编译断言，无法仅靠运行时检查绕过。

<a id="visitor-node-rank"></a>

## 三个依赖索引、两个节点，顶层 rank 如何计数

顶层每个子表描述一个节点的输入，`cute::rank(EdgeTuple{}) == sizeof...(Ops)`。对两个节点仅给一个子表，即使其中有两个索引，也会拒绝。顶层给两个子表才通过这道门。执行访问时按当前节点的子表取先前片段，所以排好拓扑序后另核各索引指向已产生的结果。最后一项作为主输出返回。

<a id="visitor-min-nodes"></a>

## 只有一个叶节点时怎么选 visitor

即使给单节点配好一个静态空子表，`sizeof...(Ops) > 1` 仍会拒绝这个 `Sm90TopologicalVisitor`。两个节点与静态的两个子表满足这里的三道基础门禁。纯叶操作可直接用相应操作的回调。选择融合的写回路径还应核每个操作的输入、输出类型和资源。

<a id="split-tree-aux"></a>

## 一个公共输入怎样同时写激活前 Aux 和激活后 D

在 `Sm90SplitTreeVisitor<InputTree, OutputTree, AuxOutTrees...>` 中，回调先用 accumulator 与当前 epilogue 坐标算出一份 `frg_input`，再把同一片段分别传给各个辅助树和主输出树。辅助树的访问依靠副作用输出，返回给上层的是主树的结果。令共享树给出的 Z 为 [−2, 3]，辅助树写 Z，主树取 ReLU，则 Aux=[−2, 3]、D=[0, 3]。若两者都是 [0, 3]，检查辅助存储是否接到了激活之后。
<a id="register-a-major"></a>

## 四个 32 位源寄存器能否沿 MN-major 供给 A

在这些可设 tnspA 的 SM90 RS atom 中，A 来自每 lane 的四个 32 位字，源码要求 tnspA 为 GMMA::Major::K。切换到 MN-major 即使元素总数和寄存器个数不变也会拒绝。SS 路径从共享内存描述符获得 A，应查它自己的元素类型和 selector。例：64×8×16 F16 的 RS 与 SS 可以从同一头对照。

<a id="selector-shape"></a>

## SM90 selector 的输入 tile 可否动态决定 M

固定 SS/RS 与稀疏 selector 均使用静态 rank-3 的 TileShape_MNK，M 须为 64 的倍数，RS 还要求寄存器 A 的 major 为 K。M=96 无法进入这些 selector 的合法实例；M=128 通过这道门后，还要核 N、K 与对应的数据类型。K 的步长取决于乘数和稀疏性。

<a id="selector-dtype"></a>

## 更换精度或稀疏性时怎样重算 K 粒度与 major

表的普通/稀疏 SS 和 RS 条件以 e8ecfad7 为准，普通 INT8 另与 37f3a01e 对照。选择器先按累加类型及 A、B 的有序类型对选分支，再据 N 的可整除宽度挑 atom；这里最小 N 步长均为 8，扩展形状宏会改变可选的较宽 atom。以普通 SS 为例，FP16×FP16→FP16 的 K=16 可通过 K 门，而 FP8×FP8→FP16 需 K 为 32 的倍数并要求 A/B K-major。RS 的寄存器 A 始终取 K-major，SS 的适用范围随类型变化。

<a id="detail-24"></a>

以静态 (M,N,K)=(128,64,32) 选普通 INT8→INT32：A、B 的有符号/无符号四种有序组合在两版 SS 和 RS 都要求 **A、B 同为 K-major**。37f3a01e 在 INT32 父分支检查 A、B 和 K%32；e8ecfad7 在相应类型叶分支检查。A=K、B=MN 会拒绝，即使叶中没有第二条 MajorB 断言。把 A 改为 MN 也会拒绝。稀疏 selector 另按表中 K%64 的行核算。用非对称的 uint8_t A、int8_t B 逐版实例化，两个版本的 SS 和 RS 都接受 K/K，相同 shape 改为 K/MN 都报 MajorB 断言。此项是主机模板编译结果。

<a id="detail-25"></a>

| 固定 selector | 累加 | A × B | K tile 整除量 | 实际必须 K-major 的操作数 |
| --- | --- | --- | --- | --- |
| rs_op_selector | float | bfloat16_t × bfloat16_t | 16 | A |
| rs_op_selector | float | float_e4m3_t × float_e4m3_t | 32 | A、B |
| rs_op_selector | float | float_e4m3_t × float_e5m2_t | 32 | A、B |
| rs_op_selector | float | float_e5m2_t × float_e4m3_t | 32 | A、B |
| rs_op_selector | float | float_e5m2_t × float_e5m2_t | 32 | A、B |
| rs_op_selector | float | half_t × half_t | 16 | A |
| rs_op_selector | float | tfloat32_t × tfloat32_t | 8 | A、B |
| rs_op_selector | half_t | float_e4m3_t × float_e4m3_t | 32 | A、B |
| rs_op_selector | half_t | float_e4m3_t × float_e5m2_t | 32 | A、B |
| rs_op_selector | half_t | float_e5m2_t × float_e4m3_t | 32 | A、B |
| rs_op_selector | half_t | float_e5m2_t × float_e5m2_t | 32 | A、B |
| rs_op_selector | half_t | half_t × half_t | 16 | A |
| rs_op_selector | int32_t | int8_t × int8_t | 32 | A、B |
| rs_op_selector | int32_t | int8_t × uint8_t | 32 | A、B |
| rs_op_selector | int32_t | uint8_t × int8_t | 32 | A、B |
| rs_op_selector | int32_t | uint8_t × uint8_t | 32 | A、B |
| rs_op_selector_sparse | float | bfloat16_t × bfloat16_t | 32 | A |
| rs_op_selector_sparse | float | float_e4m3_t × float_e4m3_t | 64 | A、B |
| rs_op_selector_sparse | float | float_e4m3_t × float_e5m2_t | 64 | A、B |
| rs_op_selector_sparse | float | float_e5m2_t × float_e4m3_t | 64 | A、B |
| rs_op_selector_sparse | float | float_e5m2_t × float_e5m2_t | 64 | A、B |
| rs_op_selector_sparse | float | half_t × half_t | 32 | A |
| rs_op_selector_sparse | float | tfloat32_t × tfloat32_t | 16 | A、B |
| rs_op_selector_sparse | half_t | float_e4m3_t × float_e4m3_t | 64 | A、B |
| rs_op_selector_sparse | half_t | float_e4m3_t × float_e5m2_t | 64 | A、B |
| rs_op_selector_sparse | half_t | float_e5m2_t × float_e4m3_t | 64 | A、B |
| rs_op_selector_sparse | half_t | float_e5m2_t × float_e5m2_t | 64 | A、B |
| rs_op_selector_sparse | half_t | half_t × half_t | 32 | A |
| rs_op_selector_sparse | int32_t | int8_t × int8_t | 64 | A、B |
| rs_op_selector_sparse | int32_t | int8_t × uint8_t | 64 | A、B |
| rs_op_selector_sparse | int32_t | uint8_t × int8_t | 64 | A、B |
| rs_op_selector_sparse | int32_t | uint8_t × uint8_t | 64 | A、B |
| ss_op_selector | float | bfloat16_t × bfloat16_t | 16 | A/B 均不受此 K-major 限制 |
| ss_op_selector | float | float_e4m3_t × float_e4m3_t | 32 | A、B |
| ss_op_selector | float | float_e4m3_t × float_e5m2_t | 32 | A、B |
| ss_op_selector | float | float_e5m2_t × float_e4m3_t | 32 | A、B |
| ss_op_selector | float | float_e5m2_t × float_e5m2_t | 32 | A、B |
| ss_op_selector | float | half_t × half_t | 16 | A/B 均不受此 K-major 限制 |
| ss_op_selector | float | tfloat32_t × tfloat32_t | 8 | A、B |
| ss_op_selector | half_t | float_e4m3_t × float_e4m3_t | 32 | A、B |
| ss_op_selector | half_t | float_e4m3_t × float_e5m2_t | 32 | A、B |
| ss_op_selector | half_t | float_e5m2_t × float_e4m3_t | 32 | A、B |
| ss_op_selector | half_t | float_e5m2_t × float_e5m2_t | 32 | A、B |
| ss_op_selector | half_t | half_t × half_t | 16 | A/B 均不受此 K-major 限制 |
| ss_op_selector | int32_t | int8_t × int8_t | 32 | A、B |
| ss_op_selector | int32_t | int8_t × uint8_t | 32 | A、B |
| ss_op_selector | int32_t | uint8_t × int8_t | 32 | A、B |
| ss_op_selector | int32_t | uint8_t × uint8_t | 32 | A、B |
| ss_op_selector_sparse | float | bfloat16_t × bfloat16_t | 32 | A/B 均不受此 K-major 限制 |
| ss_op_selector_sparse | float | float_e4m3_t × float_e4m3_t | 64 | A、B |
| ss_op_selector_sparse | float | float_e4m3_t × float_e5m2_t | 64 | A、B |
| ss_op_selector_sparse | float | float_e5m2_t × float_e4m3_t | 64 | A、B |
| ss_op_selector_sparse | float | float_e5m2_t × float_e5m2_t | 64 | A、B |
| ss_op_selector_sparse | float | half_t × half_t | 32 | A/B 均不受此 K-major 限制 |
| ss_op_selector_sparse | float | tfloat32_t × tfloat32_t | 16 | A、B |
| ss_op_selector_sparse | half_t | float_e4m3_t × float_e4m3_t | 64 | A、B |
| ss_op_selector_sparse | half_t | float_e4m3_t × float_e5m2_t | 64 | A、B |
| ss_op_selector_sparse | half_t | float_e5m2_t × float_e4m3_t | 64 | A、B |
| ss_op_selector_sparse | half_t | float_e5m2_t × float_e5m2_t | 64 | A、B |
| ss_op_selector_sparse | half_t | half_t × half_t | 32 | A/B 均不受此 K-major 限制 |
| ss_op_selector_sparse | int32_t | int8_t × int8_t | 64 | A、B |
| ss_op_selector_sparse | int32_t | int8_t × uint8_t | 64 | A、B |
| ss_op_selector_sparse | int32_t | uint8_t × int8_t | 64 | A、B |
| ss_op_selector_sparse | int32_t | uint8_t × uint8_t | 64 | A、B |

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60005-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。以 group_gemm_sm90 的 ClusterShape 为例，is_fp8 由 sizeof(DTypeIn)==1 计算，满足时取 (2,2,1)，否则取 (2,1,1)。另一个例子是 sm100_builder 和 sm90_builder 的 GmemLayoutTagC，ElementC_ 为 void 时继承 D 的布局，否则用 C 的布局。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## SM90 GMMA 的两类 A 操作数映射

SS 共享描述符在 128 个线程上广播，RS 的 A 分片在寄存器中按 lane 与每线程元素索引展开。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60005-type-selections.tsv)

## 相关条目

[warp MMA 的输入和累加寄存器](E60004-warp-mma-register-fragments.md) · [Blackwell MMA 的 tile 和数据来源](E60006-blackwell-mma-shapes-and-source.md)
