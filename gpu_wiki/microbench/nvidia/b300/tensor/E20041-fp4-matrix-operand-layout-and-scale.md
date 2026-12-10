# E20041 FP4 MMA 操作数布局

FP4 A/B 的 K-major 8×32 INTER 核心以两个半字节组成一字节，字节和高低半位由元素偏移除二与取低位决定。一项 16,384 输出的端到端比对全部一致；重现时还须选 block16/32 的 scale 布局。

**块 scale 和 packed 操作数怎样在参与线程中放置并验证？**

<a id="scale-read-and-fp4-rates"></a>

## scale-factor 读的共跑对照及等周期的两种 MMA

正确性预检对拍 16384/16384 项，max_err=0。共跑时受测 warp 的工作固定、无轮询，施压 warp 运行到受测 warp 结束。加入读 scale 的 block-scaled MMA 后，tcgen05.ld 单跑 23.25、共跑 24.09 cyc/unit。对另一条 FFMA 也做同样的对照，11.76→11.84 cyc/unit。归一化比为 (24.09/23.25)/(11.84/11.76) ≈ 1.029。该次 SF 约占 8 列，累加器 128 列；发起端含轮询，约 99.75 cyc/MMA。这对数据只界定该负载下的额外拖慢。

另一组同一 harness 以纯 for 循环发 MMA，无轮询。A=B=1.5、SF 指数为 0，用首个输出和逐项错误数验载荷。FP4 `mxf4nvf4.block_scale.block16` 的 M128N128K64 得 D₀=64×2.25=144、bad=0、64.00 cyc/MMA、16384.3 MAC/cyc/SM；FP8 E4M3 `f8f6f4` 的 M128N128K32 得 D₀=72、bad=0、64.00 cyc/MMA、8191.4 MAC/cyc/SM。两条 MMA 耗时相同，K 翻倍使每条的 MAC 数翻倍。独立轮询试验每 4 或 16 条插一次 shared volatile 读，(99.75−64)×4≈143 或 (71.50−64)×16=120 cyc/次，差分包含控制和发起间隙。

<a id="operand-layout"></a>

## operand layout

| 结果 | 判定方法 |
| --- | --- |
| A/B 均以 FP4 的 K-major、8×32 元素 INTER 核心打包，字节与半字节由元素偏移除二/取低位得到，16384 输出全对 | 纯CUDA重实现+cute比对+端到端MMA |
| 早期 SW128 必需的判断被复核纠正，误用 BF16 的 8×8 粒度才引起 K 配对别名 | 负对照，端到端 MMA 反证 |
| FP4 INTER 的描述符地址按 16B 编码，字节跨度 LBO=(MN/8)×128、SBO=128，layout=0 | 端到端 MMA |
| 相同 16B chunk 随元素位宽对应不同 K 跨度，FP4 需其自身布局原子 | 负对照，转录诊断 + 端到端反证 |
| NVFP4 block16 的 scale 依 MN%32、MN/32、K 块分别定 datapath、列、字节，四个分区复制时 16384 全对，只写一个分区仅 25% | 端到端 MMA + 负对照 · [4 warp] |
| M128N128 的 NVF4/MXF4 编码各为 0x08200480/0x08a00480，差异在 bit23，两个 SF ID 来自 TMEM 地址高位 | 与规格/库对照，vendor lib一次性比对 + 端到端 MMA · [M128N128] |
| BF16 B 的 MN-major SW128 在 N64–512、K16–128 所试组合中，SBO=N，N>64 时 LBO=0x40 否则 0，layout=2 | 与规格/库对照，vendor lib make_umma_desc<MN>，跨配置比对 |
| 端到端示例的原生 NVFP4 路线用 K64 INTER、四 warp 复制 scale、idesc 0x08200480，再发 group1 block16 MMA | 端到端 MMA · [K=64, 4 warp] |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| fp4 operand layout | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a] |
| fp4 operand layout | FP4 的 M128N128K64 以独立随机 scale 验证，16384/16384。 [16384/16384, 0] |
| fp4 operand layout | 两份 CUDA 布局实现与端到端测试相连，FP4 INTER 逐元素对照、描述符及 UE4M3 位型均已核过。 [0] |
| fp4 operand layout | 对齐 FP4 A/B 在 SMEM 的布局、SF 的 TMEM 地址及 block-scale 描述符。 |

<a id="published-layout-checks"></a>

## 哪些布局通过了逐元素检查

下表来自 B300、sm_103a、CUDA 13.2 的历史验证。布局检查枚举地址或位型，端到端检查另列实际送入 MMA 的数据和比对范围。

| 被验证的路径 | 输入、映射或检查范围 | 报告结果 |
| --- | --- | --- |
| SMEM 矩阵布局与描述符 | BF16 的 8×8、FP4 的 8×32 INTER 核心，swizzle 字节公式、LBO/SBO、FP4 打包、UE4M3 以及 B 操作数的 MN-major SW128 描述符 | 查双射，并用端到端 GEMM 验布局 |
| TMEM 数据与元数据 | tcgen05.ld 的 lane→cell、D 累加器读回、NVFP4 的 scale 位置与稀疏 2:4 的元数据位置 | 查单射，并用端到端 GEMM 验放置 |
| 低位解包 | u4、s4、u8 转 FP16 的 PRMT、LOP3、HFMA2 路径 | 约 160 万个元素逐位一致 |
| BF16 INTER | 实际执行 tcgen05.mma | 16,384/16,384 个输出一致，最大误差 0 |
| SW128 / SW64 / SW32 | 分别验证三种 swizzle 的 GEMM | 各对照 8,192 / 4,096 / 2,048 个输出，最大误差均为 0 |
| NVFP4 块缩放 | FP4 INTER、scale 放置和指令描述符，多组种子及负对照 | 正确配置下 16,384/16,384 个输出一致，最大误差 0 |
| 2:4 稀疏 MMA | 压缩 A 与 meta_loc 的放置，多组种子 | 16,384/16,384 个输出一致，最大误差 0 |

<a id="precision-and-packed-input"></a>

## 双 CTA 和 SM 子部件的模型与实测

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B300 | FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 13,500 TOPS，With 2:4 Sparsity = 18,000 TOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)，原表本行用 TOPS，同一历史比较表改用 TFLOPS，厂商单卡列 18/14 PFLOPS，平台 dense 108÷8=13.5。 Official DGX B300 system figures divided by 8 GPUs |

| 值与单位 | 适用范围 |
| --- | --- |
| 8.8（ptx129 同锚）把 i8 排除在 family 兼容集合，仅列 sm_100a、sm_101a，9.2 保留该限制，另记 sm_101a 改名 sm_110a 并列 sm_110a。 两版 i8 精确支持清单均未列 103a/f。  | tcgen05.mma…kind::i8 / .ws |
| 基础 redux 7.0、要求 sm_80+，8.6 加 .f32、.abs/.NaN，f32 语法只有 min/max，8.8 起在 sm_100f 可用。 相同 membermask、同助记符的 warp 内参与线程配合，有 NaN 选项时按具体条款。  | redux.sync.{min,max}.f32 / redux.sync.add.{u32,s32} |
| 四个 packed 操作从 ISA 8.6 起、目标 sm_100+。 fma 语法需显式 rounding 修饰符（如 .rn），其余三个可选，max 条的语法为 f32/f64 等已列变体，无 max.f32x2。  | {add,sub,mul,fma}.f32x2 |
| 不使用 block scale 的 f16、tf32、f8f6f4 可用 TMEM A 与 SMEM B，顺序为 .cta_group::1 或 ::2、.kind、.ashift、可选 A collector。 M 只许 128/256，默认 discard，.ashift 与 A collector 的 use/fill 非法，按实际 kind 的合法 M/K。 8.8 起 .ashift 随 sm_100f 家族（表 61）。  | tcgen05.mma.cta_group.kind.ashift{.collector_usage} |
| .ws 语法限定 .cta_group::1，B collector 是 b0–b3，语法没有 .ashift。 独立 shift 支持 sm_103a，语法栏为 tcgen05.shift.cta_group.down，示例的 .down 位于 .cta_group 之前，每个 32-byte 单元向下一行，除末行外，taddr lane 对齐 32。  | tcgen05.mma.ws，tcgen05.shift |
| MXF4 E2M1×UE8M0 用 .block32，mxf4nvf4 的 UE8M0 可 block32 或 block16，UE4M3 用 block16。 K=96 的 dense 形状在表 39 的非 .ws、group2、M=256 行，且限 sm_103a。  | .kind::mxf4，.kind::mxf4nvf4 |
| SMEM A/B 的 .kind::mxf4 与 mxf4nvf4 以两个 4-bit 元素装一个字节，无填充，TMEM A 的 packing 亦为两个元素/byte。 a-desc、b-desc 描述 SMEM，替换 A 为 a-tmem 指向 TMEM，scale-A/B-tmem 和 D 另给。  | SS (a-desc,b-desc)，TS ([a-tmem],b-desc) |
| global→shared::cta 或 shared::cluster 用 mbarrier::complete_tx::bytes，完成量为实际拷贝字节。 反向 shared::cta→global 用 bulk_group。 multicast 的 16-bit mask 以 cluster_ctarank 为位号，各目的 CTA 同一 dst 偏移。  | cp.async.bulk.tensor，.mbarrier::complete_tx::bytes，.bulk_group |
| ::1 给各目的 CTA 相同 shared offset 的 mbarrier 发信号，::2 按源 mbar 所处分组的 CTA rank 奇偶，在目标与其 peer 之间选对应 parity 的 barrier。  | .cta_group::1, .cta_group::2 |
| weak shared::cluster store 要求 destination 和 mbarrier 位于同 cluster 的同一 CTA，cluster 至少 2 CTA，完成按写入字节 complete-tx。 阶段完成同时要求 pending arrivals=0 和 tx-count=0，之后进入下一 phase。  | st.async.weak.shared::cluster，mbarrier phase |
| CC≥9.0，tensorMap 对齐 64 B，rank 1–5（有 interleave 至少 3），base 通常 16 B 对齐、strides 为 16 B 倍数且 <2^40。 16U4_ALIGN16B 例外需 base/strides 各 32 B、globalDim[0] 为 128 倍数、boxDim[0]=128，16U4_ALIGN8B 要求 globalDim[0] 为 2 倍数。  | cuTensorMapEncodeTiled |

**历史技术参数**

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 8.8（ptx129 同锚）把 i8 排除在 family 兼容集合，仅列 sm_100a、sm_101a，9.2 保留该限制，另记 sm_101a 改名 sm_110a 并列 sm_110a。 两版 i8 精确支持清单均未列 103a/f。 | 广告单卡 INT8 TOPS 和 CC Tensor Core INT8 输入支持均无法给这一条 tcgen05 编译许可。 静态汇编错误、实验机实测要另立证据。 |
| 基础 redux 7.0、要求 sm_80+，8.6 加 .f32、.abs/.NaN，f32 语法只有 min/max，8.8 起在 sm_100f 可用。 相同 membermask、同助记符的 warp 内参与线程配合，有 NaN 选项时按具体条款。 | 未列 redux.sync.add.f32，吞吐 1.70–1.71 和真依赖 31 cyc 保持原实测条件。 PTX 不承诺 SASS 形态、时延或吞吐。 |
| 四个 packed 操作从 ISA 8.6 起、目标 sm_100+。 fma 语法需显式 rounding 修饰符（如 .rn），其余三个可选，max 条的语法为 f32/f64 等已列变体，无 max.f32x2。 | 手册支持的 sub 另列，此处未反汇编。 不能把类型支持换成 FFMA2 等一条 SASS 或任何实测速率。 |
| 不使用 block scale 的 f16、tf32、f8f6f4 可用 TMEM A 与 SMEM B，顺序为 .cta_group::1 或 ::2、.kind、.ashift、可选 A collector。 M 只许 128/256，默认 discard，.ashift 与 A collector 的 use/fill 非法，按实际 kind 的合法 M/K。 8.8 起 .ashift 随 sm_100f 家族（表 61）。 | M128N128K16 对应的 kind 需回看。 实际 PTX 拼写、是否正确移一次、SASS 对应 PC 各需同构建原件。 |
| .ws 语法限定 .cta_group::1，B collector 是 b0–b3，语法没有 .ashift。 独立 shift 支持 sm_103a，语法栏为 tcgen05.shift.cta_group.down，示例的 .down 位于 .cta_group 之前，每个 32-byte 单元向下一行，除末行外，taddr lane 对齐 32。 | 保留语法栏和例子的原顺序。 观测的 UTCSHIFT.DOWN 属其独立指令对象。 融合的 PC/cubin 未给。 |
| MXF4 E2M1×UE8M0 用 .block32，mxf4nvf4 的 UE8M0 可 block32 或 block16，UE4M3 用 block16。 K=96 的 dense 形状在表 39 的非 .ws、group2、M=256 行，且限 sm_103a。 | 按 K 与版本区分 .block32 与旧 .scale_vec::2X 的 target notes。 D 为 f32 的 blockscaled 类型与 的非 blockscaled 分开。 |
| SMEM A/B 的 .kind::mxf4 与 mxf4nvf4 以两个 4-bit 元素装一个字节，无填充，TMEM A 的 packing 亦为两个元素/byte。 a-desc、b-desc 描述 SMEM，替换 A 为 a-tmem 指向 TMEM，scale-A/B-tmem 和 D 另给。 | SS/TS 为本文按操作数记法，无独立官方 SS/TS TFLOPS。 吞吐、转置和布局跟具体 descriptor 及探针。 |
| global→shared::cta 或 shared::cluster 用 mbarrier::complete_tx::bytes，完成量为实际拷贝字节。 反向 shared::cta→global 用 bulk_group。 multicast 的 16-bit mask 以 cluster_ctarank 为位号，各目的 CTA 同一 dst 偏移。 | 描述功能上的送达集合，既未返回 DRAM 事务数，也不能把 mask 位数直接折为 HBM 读取节省。 |
| ::1 给各目的 CTA 相同 shared offset 的 mbarrier 发信号，::2 按源 mbar 所处分组的 CTA rank 奇偶，在目标与其 peer 之间选对应 parity 的 barrier。 | 需要核原例实际 .cta_group、mask、mbar 地址和源/目的 CTA。 多播同一输入不能推出 L2 命中或全板速率。 |
| weak shared::cluster store 要求 destination 和 mbarrier 位于同 cluster 的同一 CTA，cluster 至少 2 CTA，完成按写入字节 complete-tx。 阶段完成同时要求 pending arrivals=0 和 tx-count=0，之后进入下一 phase。 | 这条 store 可指向 peer，其目的 CTA 条件仅适用此 store，不能推广到所有 TMA load 变体的要求。 local/peer 的自相矛盾按 历史 更正。 |
| CC≥9.0，tensorMap 对齐 64 B，rank 1–5（有 interleave 至少 3），base 通常 16 B 对齐、strides 为 16 B 倍数且 <2^40。 16U4_ALIGN16B 例外需 base/strides 各 32 B、globalDim[0] 为 128 倍数、boxDim[0]=128，16U4_ALIGN8B 要求 globalDim[0] 为 2 倍数。 | 这些是具名 TensorMap 枚举的要求。 调用方选 packed-scalar 还是字节描述符应依其源码，不据类型名反推。 |

| 输入 | 每元素载荷 | 来源和条件 |
| --- | --- | --- |
| `fp8` | 1.0 B/elem | 每元素字节数 / fp8 · 据规格推导，逻辑 payload，scale、对齐及内存事务各自计。 |
| `int8` | 1.0 B/elem | 每元素字节数 / int8 · 据规格推导，逻辑 payload，scale、对齐及内存事务各自计。 |

[同段 shared 的不同读写路径](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#tma-vs-lsu)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [K96 的 block16 与 block32 scale 向量](../../../../programming/ptx/E80001-blockscaled-mma-operands.md#scale-vector) · [SFA、SFB 的三个地址检查](../../../../programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout)
