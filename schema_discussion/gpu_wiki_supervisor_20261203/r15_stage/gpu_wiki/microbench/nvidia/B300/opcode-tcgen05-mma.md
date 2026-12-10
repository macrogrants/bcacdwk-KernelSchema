# tcgen05 MMA 操作数与发射：按拼法选择计量窗口

先选 kind、group、A 的 SS/TS 来源、累加器及稀疏形态。单发等待测完成，多发只在最后等待可估发射节奏。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#tcgen05-mma) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 MMA 操作数与发射：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-d93751b662d0"></a>`tcgen05.mma.block_scale` · `UTCQMMA` | 实测 throughput 64.2 cyc/tile-mma [3 rows, 64.2-64.4] cyc/tile-mma | 原变体未单列测法 · 独立试验 f:tcgen05_mma/M131 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · 原变体未单列测法 · 独立试验 f:tcgen05_mma/M131 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · f:tcgen05_mma/M135 · clock64 · 重用小 SMEM tile、同 D 连发的 FP4 上限为 16294 MAC/cyc，不能作端到端 GEMM 实得 | `get i:tcgen05.mma.block_scale/merged` |
| <a id="v-f75953be05a5"></a>`tcgen05.mma.cta_group::1` · `UTCHMMA` | 实测 throughput 64.4 cyc/tile-mma [4 rows, 64.1-64.4] cyc/tile-mma | 原变体未单列测法 · 独立试验 f:tcgen05_mma/M131 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · 原变体未单列测法 · 独立试验 f:tcgen05_mma/M122 · random+host-ref (n_tf32, correction found on re-test) · TF32 需 K8、A/B 均 K-major，本次 16384/16384，和 BF16 K16 的配置不同 · f:tcgen05_mma/M131 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · 原变体未单列测法 · 独立试验 f:tcgen05_mma/M128 · clock64 · FP8 K32 约 64 cyc/mma，同 tile 周期容纳两倍于 BF16 K16 的 MAC · f:tcgen05_mma/M131 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | `get i:tcgen05.mma.cta_group::1/merged` |
| <a id="v-badde2f347dd"></a>`tcgen05.mma.cta_group::2` · `UTCHMMA.2CTA` | 判词 correctness pass | 原变体未单列测法 · 独立试验 f:tcgen05_mma/M113 · random+host-ref · group2 的 M256N128 随机双 CTA GEMM 输出 16384 项全部正确 · f:tcgen05_mma/M115 · hang reproduction · 双 CTA 都消费时 commit multicast 应选两端，普通 commit 只满足 leader | `get i:tcgen05.mma.cta_group::2/merged` · tensorcore.csv:16 |
| <a id="v-a9e4b1388423"></a>`tcgen05.mma.kind::i8` · `UTCIMMA` | 判词 availability blocked | 原变体未单列测法 · 独立试验 f:tcgen05_mma/M006 · ptxas reject across targets · CUDA13.2 的 sm_103a 与 sm_120a 拒 i8，sm_100a/110a 可生成 UTCIMMA | `get i:tcgen05.mma.kind::i8/merged` · tensorcore.csv:9 |
| <a id="v-faf2e8c867bf"></a>`tcgen05.mma.sp` · `UTCHMMA` | 实测 throughput 110.1 cyc/mma | 原变体未单列测法 · 独立试验 f:tcgen05_mma/M130 · clock64 (o7_sparse_lat) · 密集 K16 与稀疏逻辑 K32 平均 108.0/110.1 cyc/mma；另组依赖时延稀疏/密集 239/399 | `get i:tcgen05.mma.sp/merged` · tensorcore.csv:15 |
| <a id="v-4c618d00c26a"></a>`tcgen05.mma.ws` · `UTCHMMA.WS` | 实测 throughput 45411 cyc-per-256mma | 原变体未单列测法 · 独立试验 f:tcgen05_mma/M129 · ncu counter · M64N128K16、NMMA256，普通 396314 次 bank 读/39493 cyc，WS 331802/45411，减少读却更慢 | `get i:tcgen05.mma.ws/merged` · tensorcore.csv:14 |
| <a id="v-dc9a3fef4c27"></a>`tcgen05.mma` · `UTCHMMA` | 实测 latency (cyc) 334.6 cyc；实测 latency (cyc~1mma) 130.5 cyc/mma [2 rows, 129.5-130.5] cyc/mma；实测 note 64 cyc/tile；实测 resource-contention 1 serialize-ratio；判词 accumulator F32-only | 原变体未单列测法 · 独立试验 f:tcgen05_mma/M123 · clock64 dep-chain · 同 D 累加且每次提交等待的暖态依赖往返约 334.6 cyc，冷首个 733 · 原变体未单列测法 · 独立试验 f:tcgen05_mma/M132 · clock64 · 逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma；只在末尾等待的批量扫量另记，切勿合并 · 原变体未单列测法 · 独立试验 f:tcgen05_mma/M133 · clock64 cross-kind · 六种精度均约 64.1–64.4 cyc/个 M128N128 FP32 输出 tile；累加写带宽为解释假说 · 原变体未单列测法 · 独立试验 f:tcgen05_mma/M137 · clock64 span ratio · 两个 warp 向不同 D 发 MMA 相比单 warp 发双量，N64/N256 跨度比 1.02/1.01，表明共享每 SM 的 TC 执行资源 · 原变体未单列测法 · 独立试验 f:tcgen05_mma/M019 · sweep · 累加类型域为 [4,6)，所试 f16-kind 只有 F32 编码 1 可执行 · f:tcgen05_mma/M067 · sweep · sm_103a f16-kind 的 F16 累加格式被拒，所测合法累加只有 F32 | `get i:tcgen05.mma/merged` · tensorcore.csv:13、tensorcore.csv:17、tensorcore.csv:18 |

## tcgen05 MMA 操作数与发射：按拼法选择计量窗口 · 另一个原行给出的窗口与结果

| 变体 | 具名字段和原值 | 实际窗及限制 | 对应原记录 |
| --- | --- | --- | --- |
| <a id="v-98e1d52547e8"></a>`tcgen05.mma.block_scale` | throughput 64.2 cyc/tile-mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M131；clock64 per-kind, host-ref-verified idesc first；M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | `sources/instructions/tensorcore.csv:6` · `get i:tcgen05.mma.block_scale/merged` |
| <a id="v-d6df2acf329b"></a>`tcgen05.mma.block_scale` | throughput 64.4 cyc/tile-mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M131；clock64 per-kind, host-ref-verified idesc first；M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | `sources/instructions/tensorcore.csv:7` · `get i:tcgen05.mma.block_scale/merged` |
| <a id="v-d67b838bf848"></a>`tcgen05.mma.block_scale` | throughput 64.4 cyc/tile-mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M131；clock64 per-kind, host-ref-verified idesc first；M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限；f:tcgen05_mma/M135；clock64；重用小 SMEM tile、同 D 连发的 FP4 上限为 16294 MAC/cyc，不能作端到端 GEMM 实得 | `sources/instructions/tensorcore.csv:8` · `get i:tcgen05.mma.block_scale/merged` |
| <a id="v-af42156e5e2c"></a>`tcgen05.mma.cta_group::1` | throughput 64.4 cyc/tile-mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M131；clock64 per-kind, host-ref-verified idesc first；M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | `sources/instructions/tensorcore.csv:2` · `get i:tcgen05.mma.cta_group::1/merged` |
| <a id="v-29a036c5386a"></a>`tcgen05.mma.cta_group::1` | throughput 64.4 cyc/tile-mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M131；clock64 per-kind, host-ref-verified idesc first；M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | `sources/instructions/tensorcore.csv:3` · `get i:tcgen05.mma.cta_group::1/merged` |
| <a id="v-b6655313f78b"></a>`tcgen05.mma.cta_group::1` | throughput 64.4 cyc/tile-mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M122；random+host-ref (n_tf32, correction found on re-test)；TF32 需 K8、A/B 均 K-major，本次 16384/16384，和 BF16 K16 的配置不同；f:tcgen05_mma/M131；clock64 per-kind, host-ref-verified idesc first；M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | `sources/instructions/tensorcore.csv:4` · `get i:tcgen05.mma.cta_group::1/merged` |
| <a id="v-0f6fcce24c18"></a>`tcgen05.mma.cta_group::1` | throughput 64.1 cyc/tile-mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M128；clock64；FP8 K32 约 64 cyc/mma，同 tile 周期容纳两倍于 BF16 K16 的 MAC；f:tcgen05_mma/M131；clock64 per-kind, host-ref-verified idesc first；M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | `sources/instructions/tensorcore.csv:5` · `get i:tcgen05.mma.cta_group::1/merged` |
| <a id="v-c9cb901beb38"></a>`tcgen05.mma` | latency 334.6 cyc | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M123；clock64 dep-chain；同 D 累加且每次提交等待的暖态依赖往返约 334.6 cyc，冷首个 733 | `sources/instructions/tensorcore.csv:10` · `get i:tcgen05.mma/merged` |
| <a id="v-02a35b48855f"></a>`tcgen05.mma` | latency 130.5 cyc/mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M132；clock64；逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma；只在末尾等待的批量扫量另记，切勿合并 | `sources/instructions/tensorcore.csv:11` · `get i:tcgen05.mma/merged` |
| <a id="v-9bec8a11557a"></a>`tcgen05.mma` | latency 129.5 cyc/mma | 源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 f:tcgen05_mma/M132；clock64；逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma；只在末尾等待的批量扫量另记，切勿合并 | `sources/instructions/tensorcore.csv:12` · `get i:tcgen05.mma/merged` |

## tcgen05 MMA 操作数与发射：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-a24f2a829c08"></a>`mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p;`<br>M256N128, F16 inputs K16, F32 D, idesc 0x10200010 · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) | rc=255 · Instruction 'tcgen05.mma' not supported on .target 'sm_103'；Feature '.cta_group::2' not supported on .target 'sm_103'；Feature '.kind::f16' not supported on .target 'sm_103' · `64b925cf9bee9afd` | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.2CTA @0x0090；BRA.U.ANY @0x00c0 · `050bf13232528fd5` | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.2CTA @0x0090；BRA.U.ANY @0x00c0 · `96a3969a39e43cc1` |

## tcgen05 MMA 操作数与发射 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-ca26346dd375"></a>D 在 TMEM，A 可为 SMEM 描述符或 TMEM 地址，B 用 SMEM 描述符，谓词控制覆写/累加 | 编译可接受性、与规格/库对照；vendor lib source + ptxas accept | `get f:tcgen05_mma/M001` |
| <a id="v-6b20b78beb8b"></a>基本形态的普通 kind 与需 block_scale 的 MX kind 均按 group1/2 区分 | 编译可接受性；ptxas accept/reject | `get f:tcgen05_mma/M002` |
| <a id="v-bf7dbaabf219"></a>稀疏形态于 B 描述符和 idesc 之间多传 TMEM 元数据 | 编译可接受性；ptxas + runtime | `get f:tcgen05_mma/M003` |
| <a id="v-8f645549dd22"></a>WS 限 group1 和所列非 MX kind，必须指定 B 收集器及动作，可给零列掩码 | 编译可接受性；ptxas accept/reject | `get f:tcgen05_mma/M004` |
| <a id="v-7cc88c1e95f8"></a>WS 稀疏增加元数据，同样仅 group1 | 编译可接受性；ptxas + runtime | `get f:tcgen05_mma/M005` |
| <a id="v-04a8d347452c"></a>CUDA13.2 的 sm_103a 与 sm_120a 拒 i8，sm_100a/110a 可生成 UTCIMMA | 编译可接受性；ptxas reject across targets | `get f:tcgen05_mma/M006` |
| <a id="v-35315d7bd210"></a>块缩放允许普通/稀疏 MMA，WS 形态不接受 | 编译可接受性；ptxas reject | `get f:tcgen05_mma/M007` |
| <a id="v-af72aeeaf9a8"></a>F16/BF16/TF32 用 UTCHMMA，FP8 类用 UTCQMMA，原生 FP4 用 UTCOMMA，INT8 另限目标 | SASS 静态检查；cuobjdump -sass | `get f:tcgen05_mma/M009` |
| <a id="v-ccb3b6627211"></a>WS 和双 CTA 分别在 SASS 有 WS 与 2CTA 编码 | SASS 静态检查；cuobjdump -sass | `get f:tcgen05_mma/M010` |
| <a id="v-2cccb0284dda"></a>一个合法 MMA PTX 有一个核心 MMA SASS，外围守卫另算 | SASS 静态检查；cuobjdump -sass | `get f:tcgen05_mma/M011` |
| <a id="v-e5d35edc71df"></a>未做选举时编译器可按活动 lane 串行发 MMA，造成重复累加；正确单发用 leader 守卫 | SASS 静态检查；cuobjdump -sass · [32 lanes] | `get f:tcgen05_mma/M012` |
| <a id="v-df85c49677fb"></a>裸 MMA 前后未自动加入通用 fence 或线程屏障，跨线程完成靠显式同步 | SASS 静态检查；cuobjdump -sass · 完成往返 | `get f:tcgen05_mma/M013` |
| <a id="v-7c0a956da49a"></a>受测 inline asm 在 O0/O3 的 MMA 机器码相同 | SASS 静态检查；cuobjdump -sass diff | `get f:tcgen05_mma/M014` |
| <a id="v-6ed90eda35b8"></a>sm_103a 上三个版本 ptxas 的 72 条 F16 MMA 代码序列相同 | SASS 静态检查；cuobjdump -sass diff across toolchain versions | `get f:tcgen05_mma/M015` |
| <a id="v-6dd08be2623d"></a>SS/TS 由 A 操作数是 64 位描述符还是 32 位 TMEM 地址区分，不改 idesc | SASS 静态检查；SASS + source | `get f:tcgen05_mma/M062` |
| <a id="v-df70b35fe464"></a>此族报告 base/WS MMA 不接受 .ashift，与 shift 族报告的融合写法有冲突，需核 PTX 拼写、版本和操作数 | 编译可接受性；ptxas reject | `get f:tcgen05_mma/M105` |
| <a id="v-269da7a2475c"></a>WS 的双 CTA 被 ptxas 拒 | 编译可接受性；ptxas reject | `get f:tcgen05_mma/M117` |
| <a id="v-43590e6dc507"></a>按 kind 分派：F16 类/TF32/普通 FP8 有普通与 WS 的稀疏/密集版本，MX 类只普通/稀疏，sm_103a 的 i8 被拒 | 编译可接受性；ptxas accept/reject | `get f:tcgen05_mma/M119` |
| <a id="v-673dcd8cbbe1"></a>全部活动 lane 都发会导致每 lane 各发一遍、过度累加 | SASS 静态检查；SASS (see · [32 lanes] | `get f:tcgen05_mma/M142` |
| <a id="v-b5fa03a5f1b6"></a>WS group1、collector fill 的受测形式可在 enable_d 后再带配置立即数 0 | 编译可接受性；ptxas compile-legality | `get f:tcgen05_mma/M152` |
| <a id="v-5445727dc1eb"></a>sm_103a 的 block16/block32 需配 block_scale；CUDA≥12.9 的相应 scale_vec 分别为 4X/2X | 编译可接受性；ptxas compile-legality | `get f:tcgen05_mma/M153` |

## tcgen05 MMA 操作数与发射 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-0d3583757e03"></a>WS 的 group2 形式汇编失败 | 编译可接受性；ptxas reject | `get f:tcgen05_mma/M008` |
| <a id="v-a086e8a78f39"></a>A 格式在 [7,10)，所试 BF16 对照改错会报非法 | 参数扫量；sweep | `get f:tcgen05_mma/M021` |
| <a id="v-4b008447403c"></a>格式非法可运行时报错，而 major 或形状错配也可能只表现为数值错，须与参考对照 | 参数扫量；sweep classification | `get f:tcgen05_mma/M032` |
| <a id="v-645c1ea222fe"></a>[61,64) 选布局，须与实际 SMEM 排列一致，不匹配会错误或失败 | 参数扫量；sweep | `get f:tcgen05_mma/M047` |
| <a id="v-b5af342594c7"></a>不同 M 行的模式需遵守 TensorEAtom 轴；所试 block8 的简单交替失败，其余多档通过 | 负对照、参数扫量；block-size sweep + negative BS=8 | `get f:tcgen05_mma/M089` |
| <a id="v-f3871bb7ab26"></a>类型、尺寸下限、布局与物理缓冲错误有些显式失败、有些静默错，必须逐元素核对 | 方法类别见本行报告方法/试验名；cross-section classification | `get f:tcgen05_mma/M145` |

## tcgen05 MMA 操作数与发射 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-4a90e5bc8e51"></a>idesc 低两位存稀疏子标识 | 参数扫量；source + sweep | `get f:tcgen05_mma/M016` |
| <a id="v-96abf587d18d"></a>bit2 表示使用稀疏元数据，描述符与提供的元数据必须匹配 | 随机输入/种子、host/CPU 参考、参数扫量；random+host-ref sweep | `get f:tcgen05_mma/M017` |
| <a id="v-6b97c87ca26b"></a>bit3 整数饱和在浮点路径不可用 | 参数扫量；sweep | `get f:tcgen05_mma/M018` |
| <a id="v-178961a6e6e0"></a>累加类型域为 [4,6)，所试 f16-kind 只有 F32 编码 1 可执行 | 参数扫量；sweep | `get f:tcgen05_mma/M019` |
| <a id="v-f775e11e33b1"></a>基本配置的 bit6 扰动未改变结果 | 参数扫量；sweep | `get f:tcgen05_mma/M020` |
| <a id="v-e414a5a86e8a"></a>B 格式在 [10,13)，同样须与所试输入匹配 | 参数扫量；sweep | `get f:tcgen05_mma/M022` |
| <a id="v-fefe5cc9131f"></a>bit13 控 A 取负，可从整块乘积反号辨认 | 逐元素/位对照、参数扫量、运行返回/正确性；sweep + cell verify | `get f:tcgen05_mma/M023` |
| <a id="v-2f1766ead61e"></a>bit14 控 B 取负，两侧一同取负则恢复原乘积 | 参数扫量；sweep | `get f:tcgen05_mma/M024` |
| <a id="v-ae57c675d2f2"></a>bit15 选 A 的 K/MN major，与存储方法不符时大量元素错 | 参数扫量；sweep · [K=0] | `get f:tcgen05_mma/M025` |
| <a id="v-f620d146e1ba"></a>bit16 选 B 的 K/MN major，错配可静默产生近似按 K 平均的结果 | 参数扫量；sweep · [K=0] | `get f:tcgen05_mma/M026` |
| <a id="v-1f8419047f8b"></a>N 字段 [17,23) 用 N/8，须与实际输出和操作数覆盖范围一致 | 参数扫量；sweep · [N=64, N=256] | `get f:tcgen05_mma/M027` |
| <a id="v-917f64dae7e2"></a>普通形态的 bit23 改动未见效果；块缩放时该位另有含义 | 参数扫量；sweep | `get f:tcgen05_mma/M028` |
| <a id="v-dbc53231da53"></a>M 字段 [24,29) 用 M/16，低于所支持 M 或超过实际缓冲都不合法 | 参数扫量；sweep · [M=128, M=32] | `get f:tcgen05_mma/M029` |
| <a id="v-cf00f5f7632c"></a>普通形态 bit29 改动未见效果 | 参数扫量；sweep | `get f:tcgen05_mma/M030` |
| <a id="v-07c3fbd27379"></a>[30,32) 的 max_shift 在所试普通非卷积路径无影响 | 参数扫量；sweep | `get f:tcgen05_mma/M031` |
| <a id="v-e1c0c1efe0c9"></a>B major 配错所见输出形似 A 的行乘以 B 沿 K 的均值 | 逐元素/位对照、运行返回/正确性；cell verify | `get f:tcgen05_mma/M033` |
| <a id="v-e5b08279b9c9"></a>6/23/29 三个未用位的观测限于普通 idesc，勿用于 block-scale | 参数扫量；sweep | `get f:tcgen05_mma/M034` |
| <a id="v-a35e55e38064"></a>基本/稀疏/WS 共用主体字段，稀疏增加 flag/id，WS 使用 mask/max_shift | 方法类别见本行报告方法/试验名；cross-variant | `get f:tcgen05_mma/M035` |
| <a id="v-fc3a662b87b8"></a>INTER 的 LBO/SBO 按 16B 编码；给定 A64×16 为 1024/128B，B16×128 为 2048/128B | 随机输入/种子、host/CPU 参考；random+host-ref · [M=64, K=16, tile = 64, N=128] | `get f:tcgen05_mma/M036` |
| <a id="v-c75e24f6a7ec"></a>SMEM 起址 [0,14) 按 16B 块编码，低位偏移会被舍去 | 参数扫量；pointer-offset sweep | `get f:tcgen05_mma/M037` |
| <a id="v-677276c551af"></a>描述符 [14,16) 在测试路径扰动后结果一致 | 参数扫量；sweep | `get f:tcgen05_mma/M038` |
| <a id="v-d18c8e19f623"></a>[16,30) 是 LBO，所测 A/B 分别需 1024/2048B；单看 D00 会掩盖错误 | 参数扫量；sweep | `get f:tcgen05_mma/M039` |
| <a id="v-f7bf6416d901"></a>[30,32) 的保留位在本例无可见效果 | 参数扫量；sweep | `get f:tcgen05_mma/M040` |
| <a id="v-6eb6cd33708b"></a>[32,46) 是 SBO，此 tile 使用 128B，错配首先可在后续 M/N tile 暴露 | 参数扫量；sweep | `get f:tcgen05_mma/M041` |
| <a id="v-6b82877c5122"></a>INTER 下 version 的四种设置结果相同，供应库约定取 1 | 参数扫量；sweep | `get f:tcgen05_mma/M042` |
| <a id="v-8cce94a001c4"></a>[47,49) 的原文位域标注与 version 范围有重叠，保留未核，不外推编码 | 参数扫量；sweep | `get f:tcgen05_mma/M043` |
| <a id="v-5f6be2e49a8f"></a>[49,52) 为 base offset，INTER 对所试 0/1/2/4 无差异 | 参数扫量；sweep | `get f:tcgen05_mma/M044` |
| <a id="v-bf1820a674b4"></a>bit52 为 LBO 模式，在 INTER 的该组试验无可见作用 | 参数扫量；sweep | `get f:tcgen05_mma/M045` |
| <a id="v-2272392ec0d5"></a>[53,61) 的保留位在本例无影响 | 参数扫量；sweep | `get f:tcgen05_mma/M046` |
| <a id="v-a02da467fd2a"></a>本组多种保留/未使用位扰动仍通过，只代表所试 INTER 实现 | 参数扫量；sweep | `get f:tcgen05_mma/M048` |
| <a id="v-2baeb02bcd71"></a>B 的只读描述符错指 A 的区域虽可运行，输出数学值错误 | 逐元素/位对照、参数扫量、运行返回/正确性；sweep + cell verify | `get f:tcgen05_mma/M049` |
| <a id="v-57d990624d91"></a>BF16 INTER 将 8×8 核心按 K 块再 MN 块排列；块内 A 为 m,k、B 为 k,n，8192 项全对 | 随机输入/种子、逐元素/位对照、运行返回/正确性；random GEMM cell verify | `get f:tcgen05_mma/M050` |
| <a id="v-1bd5c1baa0fc"></a>16B 起址对齐来自描述符编码将地址右移四位 | 参数扫量；B1 sweep | `get f:tcgen05_mma/M051` |
| <a id="v-9c4f0f2d0f8a"></a>INTER/BASE32B/SW128/SW64/SW32 的 LT 分别为 0/1/2/4/6 | 参数扫量；sweep | `get f:tcgen05_mma/M052` |
| <a id="v-e0816f50db22"></a>BF16 三种 swizzle 均取字节地址右移七位，再取低 3/2/1 位异或到 bit4 起；BASE32B 异或到 bit5 起 | 方法类别见本行报告方法/试验名；+ hardware TMA dump reverse-engineer | `get f:tcgen05_mma/M053` |
| <a id="v-7c21685af7d5"></a>M128N64K64 BF16 的 SW128 可把八元素 chunk 编号与 row 低三位异或，8192 项全对 | 逐元素/位对照、运行返回/正确性；hand-swizzle + cell verify · [M128N64K64] | `get f:tcgen05_mma/M054` |
| <a id="v-8b8e53ad83e4"></a>SW64 K32 和 SW32 K16 的正确性分别 4096/4096、2048/2048 | 逐元素/位对照、运行返回/正确性；layout + cell verify | `get f:tcgen05_mma/M055` |
| <a id="v-ffbf8ce65325"></a>窄 swizzle 的 SBO 随宽度；B 的 MN-major SW128 通式 SBO=N，N&gt;64 时 LBO=0x40，详见 FP4 布局 M908 | 与规格/库对照；vendor lib make_umma_desc dump + 跨配置对拍 | `get f:tcgen05_mma/M056` |
| <a id="v-18cbbc9f3c70"></a>BASE32B 仅 MN-major，在普通 f16 主 B 操作数对照 0/8192，不能用它替代通用 SW128 | 逐元素/位对照、运行返回/正确性；cell verify + control | `get f:tcgen05_mma/M057` |
| <a id="v-8c0685e5bf17"></a>LT0/2/4/6 与各自物理布局匹配时通过，3/5/7 未列为供应库可用布局 | 逐元素/位对照、运行返回/正确性；cell verify | `get f:tcgen05_mma/M058` |
| <a id="v-2c51f697aa39"></a>swizzle 按字节和 16B chunk 定义，随元素位宽调整每块元素数 | 方法类别见本行报告方法/试验名；cross-validation | `get f:tcgen05_mma/M059` |
| <a id="v-c2ab2ec10a6c"></a>相同 XOR 通式可作 host 预排列，再普通 TMA 并在 MMA 解释为 SW64/SW32，全部通过 | 负对照、运行返回/正确性；negative-control + verify | `get f:tcgen05_mma/M060` |
| <a id="v-4289cd1ae12c"></a>A 用 tcgen05.cp 将 M128K16 BF16 搬入 TMEM，等 commit 后送 TS MMA，8192/8192 与 SS 吻合 | 随机输入/种子、host/CPU 参考；random+host-ref · 完成往返 | `get f:tcgen05_mma/M061` |
| <a id="v-b6fba922eead"></a>TMEM 供 A 时须 K-major，需要 MN-major 应由 SMEM 供 A | 参数扫量；source + sweep | `get f:tcgen05_mma/M063` |
| <a id="v-3baa050e12a4"></a>A 与 D 共用 512 列池，应按实际占用给两者分隔列区 | 逐元素/位对照、运行返回/正确性；cell verify | `get f:tcgen05_mma/M064` |
| <a id="v-6d0d9f3f3ab9"></a>A 的 SMEM 实际排列、描述符 major、idesc bit15 三者须一致，两种合法 major 均 8192/8192 | 逐元素/位对照、运行返回/正确性；cell verify | `get f:tcgen05_mma/M065` |
| <a id="v-6d976f8660c9"></a>TMEM 有 128 datapath×512 列，每列每行 32bit；M64N128 FP32 累加占 128 列 | 逐元素/位对照、参数扫量、运行返回/正确性；alloc-column sweep + cell verify · [m64n128, N=128, M=64] | `get f:tcgen05_mma/M066` |
| <a id="v-19d6b21441d1"></a>sm_103a f16-kind 的 F16 累加格式被拒，所测合法累加只有 F32 | 参数扫量；sweep | `get f:tcgen05_mma/M067` |
| <a id="v-e4998e01f0fd"></a>输出 tile 的列需求必须显式核对分配容量，结果暂时正确不能证明足额 | 参数扫量；alloc sweep · 生命周期核验 | `get f:tcgen05_mma/M068` |
| <a id="v-db2bb03ec3af"></a>每发 MMA 的 enable-input-d 决定覆盖还是读旧 D 累加 | 运行返回/正确性；phase verify | `get f:tcgen05_mma/M069` |
| <a id="v-eed0c63c2fdb"></a>32x32b.x8 的每 lane 八个结果寄存器顺序对应八个列 | 方法类别见本行报告方法/试验名；m/n-tag structured decode | `get f:tcgen05_mma/M070` |
| <a id="v-a13f8de591fd"></a>M64 普通输出每 warp 实用 16 行，四 warp 按 16 行步进 | 随机输入/种子；structured tag decode + random GEMM corroboration · [M=64] | `get f:tcgen05_mma/M071` |
| <a id="v-57e64be2c746"></a>M128 每 warp 用足 32 行，四 warp 分担 128 行 | 随机输入/种子；structured tag + random GEMM · [M=128, 32 lanes, 4 warps] | `get f:tcgen05_mma/M072` |
| <a id="v-1814fce7ab7e"></a>普通尾声的行由 warp 与每 warp 行数定位，列由八列步进及寄存器索引定位 | 运行返回/正确性；100%-correct GEMM | `get f:tcgen05_mma/M073` |
| <a id="v-ab0accb0f42c"></a>x8/x16/x32 改连续列数，不改 lane 对 datapath 的映射 | 方法类别见本行报告方法/试验名；st ramp→ld readback | `get f:tcgen05_mma/M074` |
| <a id="v-7056d4a1a8a2"></a>16 位 unpack 写配 pack 读可还原，普通写再 pack 读则把两个半字合到结果寄存器 | 逐元素/位对照；TMEM st→ld round-trip · [one lane] · 完成往返 | `get f:tcgen05_mma/M075` |
| <a id="v-78c5b808cc40"></a>稀疏与密集同样按 M 的基本输出布局读取 | 运行返回/正确性；I-section verify | `get f:tcgen05_mma/M076` |
| <a id="v-b6ba45c1fbd9"></a>WS 的 B 来自 SMEM，经 b0–b3 收集器复用，并要求显式收集器动作 | 随机输入/种子、host/CPU 参考；random+host-ref | `get f:tcgen05_mma/M077` |
| <a id="v-5f2ec82f2577"></a>WS M64 沿 N 劈成两半以占满 128 datapath，M128 用普通四 warp×32 行布局 | 方法类别见本行报告方法/试验名；h_ws_lanemap m/n-tag · [M=64, 32 lanes, M=128] | `get f:tcgen05_mma/M078` |
| <a id="v-8ad3a7d93b40"></a>用普通尾声读 WS M64 时后半 N 会读错，须按 WS 的 M 相关布局还原 | 逐元素/位对照、运行返回/正确性；cell verify · [N=128→, N=64→] | `get f:tcgen05_mma/M079` |
| <a id="v-8e74bffc51ab"></a>四个 B collector 独立，填 b0 不会令 b1 含同一块 | 负对照；f_ws mode6 negative | `get f:tcgen05_mma/M080` |
| <a id="v-9cb24a890d52"></a>fill 读 B 并执行，use 可重用已填 B；空收集器在所试形态退回描述符 | 方法类别见本行报告方法/试验名；f_ws mode3/mode4, | `get f:tcgen05_mma/M081` |
| <a id="v-fd851a7d0386"></a>N 最大 256 的 B tile 达 8KB，单 collector 至少能放这块；四个合计约 32KB 是推断 | 未明示；原记录未给 · [N=64/128/256] | `get f:tcgen05_mma/M082` |
| <a id="v-d28ecd7191c7"></a>已填 B 后的 use 对照表明不会再从 SMEM 读同一块 | 负对照；mode3 negative | `get f:tcgen05_mma/M083` |
| <a id="v-da97aa6ff1bb"></a>单次 MMA 难区分 fill/use/lastuse/discard 的长期效果，多次复用才体现状态 | 运行返回/正确性；single-mma verify | `get f:tcgen05_mma/M084` |
| <a id="v-270967bd66c4"></a>每四个逻辑 K 元素用一 nibble 存两个升序非零索引，保留位置 0/1 的编码是 4 | 随机输入/种子、host/CPU 参考、逐元素/位对照、运行返回/正确性；random+host-ref cell verify | `get f:tcgen05_mma/M085` |
| <a id="v-6214d10634c0"></a>稀疏元数据 E 在 TMEM，须与 D 分开，可由 store 或 copy 填充 | 方法类别见本行报告方法/试验名；layout | `get f:tcgen05_mma/M086` |
| <a id="v-fc29e3c574bc"></a>idesc 的 sparse_id 与 E 地址低位对应，bit2 表示启用稀疏 | 运行返回/正确性；source + verify | `get f:tcgen05_mma/M087` |
| <a id="v-6fe6b0ca382d"></a>压缩 A 的 K 减半，B 仍全 K，硬件按 E 恢复所选逻辑配对 | 运行返回/正确性；verify | `get f:tcgen05_mma/M088` |
| <a id="v-d06a0fd46263"></a>软件压缩器须保证每四个位置选对两个，多余非零不会自动检查 | 运行返回/正确性；verify | `get f:tcgen05_mma/M090` |
| <a id="v-5123f1890496"></a>WS 稀疏 group1 的实测形式带结尾配置 0，端到端 16384/16384 | 运行返回/正确性；verify | `get f:tcgen05_mma/M091` |
| <a id="v-1b1c85bf2123"></a>F16 E 的 datapath=(m%8)+8×(chunk/4)+16×(m/16)，nibble 位移=16×((m/8)%2)+4×(chunk%4)，逐位置随机 16384 全对 | 随机输入/种子；回原子 /measured_via | `get f:tcgen05_mma/M092` |
| <a id="v-0a151d224fcf"></a>误把每组 nibble 简单放 bit4g 仅 774/16384 正确，须用真实 E 布局 | 负对照；negative-control | `get f:tcgen05_mma/M093` |
| <a id="v-f689fe213cfb"></a>K32 E4M3+UE8M0 与 K64 E2M1 的 MX/NV 两种 scale 配置分别通过 16384、4096、4096 项 | 随机输入/种子、host/CPU 参考；random+host-ref | `get f:tcgen05_mma/M094` |
| <a id="v-778b1f1818e7"></a>SFA/SFB 都存独立 TMEM 列，PTX 操作数紧跟 idesc | 运行返回/正确性；source + verify | `get f:tcgen05_mma/M095` |
| <a id="v-54e19e93b4fc"></a>A/B 的指数 scale 合计 3 时输出逐项为未缩放的八倍，NVF4 改用 UE4M3 | 逐元素/位对照、运行返回/正确性；cell verify | `get f:tcgen05_mma/M096` |
| <a id="v-12ec1f962534"></a>NV 的 block16 对应 4X，MXF4 block32 对应 2X，MXF8F6F4 block32 对应 1X | 运行返回/正确性；source + verify | `get f:tcgen05_mma/M097` |
| <a id="v-84d74ab8bffa"></a>SF 标识由地址高两位选，bit23 分 UE8M0/UE4M3，bit31 涉及 K 大小 | 参数扫量；source + sweep | `get f:tcgen05_mma/M098` |
| <a id="v-8f4fff19f384"></a>块缩放两操作数都须 K-major，FP4 必须按每字节两元素的 layout 打包 | 逐元素/位对照、参数扫量、运行返回/正确性；sweep + cell verify | `get f:tcgen05_mma/M099` |
| <a id="v-080c090b36ee"></a>FP8 的 block_scale 可与结构稀疏同时使用，逻辑 K64 的 M128N32 测例 4096 全对 | 运行返回/正确性；verify · [M128N32] | `get f:tcgen05_mma/M100` |
| <a id="v-5026af8e0cca"></a>MXF8F6F4 每次 K32，MXF4/NVF4 每次 K64，错误 K 会给错误结果 | 运行返回/正确性；verify | `get f:tcgen05_mma/M101` |
| <a id="v-e0902d1c3955"></a>NVF4 block16 的一行四 K 段分别用同字四个 scale 字节，4096 项对齐，统一错误 scale 仅约 35 项对 | 方法类别见本行报告方法/试验名；per-K-block + uniform-ref control | `get f:tcgen05_mma/M102` |
| <a id="v-ffa7a5aa853f"></a>MXF8 的 scale 按 x%32 定 datapath、x/32 定字列，取 byte0 并复制到四个子分区，16384 全对 | 方法类别见本行报告方法/试验名；probe UMMA::tmem_sf_frg + per-row/N + uniform control | `get f:tcgen05_mma/M103` |
| <a id="v-0b2af6996611"></a>NVF4 的 (x,K块) 布局由 datapath=x%32、字列=x/32、字节=K块构成；只写一分区仅 25% 正确 | 随机输入/种子、负对照；回原子 /measured_via · [M128N128K64] | `get f:tcgen05_mma/M104` |
| <a id="v-79911167ddc9"></a>独立 shift.down 令每分区的行取得下一行值，行31/63/95/127 是边缘例外 | 方法类别见本行报告方法/试验名；structured tag (k_shift) | `get f:tcgen05_mma/M106` |
| <a id="v-d5771353772d"></a>A 放 TMEM 后先 MMA、独立下移、再累加 MMA 的卷积最小样例 16384 全对 | 随机输入/种子、host/CPU 参考；random+host-ref · [M128N128K16] | `get f:tcgen05_mma/M107` |
| <a id="v-5ec85c2820ab"></a>独立 shift 以 commit+mbarrier 完成，wait::st 在此序列不能代替 | 方法类别见本行报告方法/试验名；deadlock reproduction + fix · 完成往返 | `get f:tcgen05_mma/M108` |
| <a id="v-e8ce2e8d6a08"></a>卷积复用 WS collector，max_shift 字段作用限有相应数据流的配置 | 运行返回/正确性；verify | `get f:tcgen05_mma/M109` |
| <a id="v-1c113b99c13e"></a>小型单次 MMA 后立即读同处的四种同步方式各 200 次都正确，不能据此省略长链所需完成通知 | 运行返回/正确性；200-run correctness · [single sm] · 完成往返 | `get f:tcgen05_mma/M110` |
| <a id="v-5109ee8362fc"></a>以 commit 挂 mbarrier 并 wait 的标准方法 200/200 | 运行返回/正确性；verify · 完成往返 | `get f:tcgen05_mma/M111` |
| <a id="v-4b468f7f28f4"></a>共享缓冲重用、长流水的 WAR 风险需独立核验，单个小 MMA 未激发竞态 | 运行返回/正确性；verify | `get f:tcgen05_mma/M112` |
| <a id="v-c26c66107e33"></a>group2 的 M256N128 随机双 CTA GEMM 输出 16384 项全部正确 | 随机输入/种子、host/CPU 参考；random+host-ref · [M=256, M=128, N=128] | `get f:tcgen05_mma/M113` |
| <a id="v-bf9c45075a63"></a>group2 的 idesc N 填 cluster 合计值，每 CTA 的 N64 对应 cluster N128 | 运行返回/正确性；verify · [N = 2×, N=64, N=128] | `get f:tcgen05_mma/M114` |
| <a id="v-4bf053cb9629"></a>双 CTA 都消费时 commit multicast 应选两端，普通 commit 只满足 leader | 运行返回/正确性；hang reproduction · [2-CTA] | `get f:tcgen05_mma/M115` |
| <a id="v-12d1c596e276"></a>禁用输出 lane 的掩码 group2 需八寄存器，group1 用四个 | 与规格/库对照；A1/vendor lib | `get f:tcgen05_mma/M116` |
| <a id="v-a3c06b7d1a07"></a>正确 N-split 的双 CTA MMA 没有必然减半并行度；旧下降观测与单 CTA 持 full-N 耗尽 TMEM 的配法相关 | 未明示；原记录未给 · [2-CTA] | `get f:tcgen05_mma/M118` |
| <a id="v-e6864fe1ef9e"></a>F16 测到 M64/128、N8–128 的合法尺寸，M 下界及每个缓冲实际尺寸须验证 | 参数扫量；sweep · [M=64, N=8..128] | `get f:tcgen05_mma/M120` |
| <a id="v-8d3c56305e9d"></a>f16-kind 仅 F32 累加通过，不能给它套 FP16 累加的双倍速率 | 参数扫量；sweep | `get f:tcgen05_mma/M121` |
| <a id="v-bd9b9c544ea7"></a>TF32 需 K8、A/B 均 K-major，本次 16384/16384，和 BF16 K16 的配置不同 | 随机输入/种子、host/CPU 参考、运行返回/正确性；random+host-ref (n_tf32, correction found on re-test) · [K=8, K=16] | `get f:tcgen05_mma/M122` |
| <a id="v-0a27078fdab1"></a>每条逻辑 K 为 TF32/BF16/FP8/FP4 的 8/16/32/64，单位周期 MAC 相对 BF16 为 0.5/1/2/4 | clock64 计时；clock64 | `get f:tcgen05_mma/M134` |
| <a id="v-2b8b85a2cf75"></a>两个 warp 向不同 D 发 MMA 相比单 warp 发双量，N64/N256 跨度比 1.02/1.01，表明共享每 SM 的 TC 执行资源 | clock64 计时；clock64 span ratio · [2 warps, 1 warp, N=64, N=256] | `get f:tcgen05_mma/M137` |
| <a id="v-5007f845ab4f"></a>MMA 并发读取独立 D 区的 ld，所测 N64/256 的减速比均 1.00 | clock64 计时；clock64 | `get f:tcgen05_mma/M138` |
| <a id="v-aab474c52c61"></a>MMA 与异步 bulk TMA 并行的测例减速比 1.00 | clock64 计时；clock64 | `get f:tcgen05_mma/M139` |
| <a id="v-f2f253b6fac3"></a>MMA 与 mbarrier 并行减速约 1.02–1.03 | clock64 计时；clock64 | `get f:tcgen05_mma/M140` |
| <a id="v-4cd1d7ae1761"></a>某五参数版本运行后 D 为零，须按正式操作数与判别数据确认 | 方法类别见本行报告方法/试验名；moe | `get f:tcgen05_mma/M141` |
| <a id="v-49db728d649f"></a>单次选举后发一条 UTCHMMA 能运行，不能把特定 MoE 挂起归给所有 elect 路径 | 运行返回/正确性；verify | `get f:tcgen05_mma/M143` |
| <a id="v-6d43fad66983"></a>同 CTA 多 warp 同发的该组合出现卡住，需与 M137 的独立 D 条件分别回查 | 方法类别见本行报告方法/试验名；moe | `get f:tcgen05_mma/M144` |
| <a id="v-fb5eb52e649a"></a>base/sp 按 M64/M128 布局读取，ws/ws.sp 的 M64 需拆 N，不能互换尾声 | 方法类别见本行报告方法/试验名；lane decode + GEMM | `get f:tcgen05_mma/M146` |
| <a id="v-6be0d2703dc5"></a>2:4 稀疏与把未选位置置零后的密集参考一致，16384/16384 | 逐元素/位对照、运行返回/正确性；cell verify | `get f:tcgen05_mma/M147` |
| <a id="v-64099d1f84fb"></a>TS 表示 A 来自 TMEM，WS 另有 B collector 与特定 D 布局，两轴需分别建档 | 运行返回/正确性；verify | `get f:tcgen05_mma/M149` |
| <a id="v-f2c1e6197713"></a>WS.SP 单条同时处理 B 重用与压缩 A，拆成两种 MMA 顺序执行会改变数学运算 | 运行返回/正确性；verify | `get f:tcgen05_mma/M150` |
| <a id="v-ef87c8583486"></a>各部分用新的随机输入重新运行通过，作为复验覆盖说明 | 随机输入/种子、运行返回/正确性；multi-seed re-run | `get f:tcgen05_mma/M151` |

## tcgen05 MMA 操作数与发射 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e43d2af718da"></a>同 D 累加且每次提交等待的暖态依赖往返约 334.6 cyc，冷首个 733 | clock64 计时；clock64 dep-chain · [NMMA=256] · 显式依赖链、完成往返、初次冷态 | `get f:tcgen05_mma/M123` |
| <a id="v-a1616270330b"></a>NMMA=1/16/256 的每次平均约 539/87.6/65.5 cyc；用约 334/65 推估约五级可隐藏延迟 | clock64 计时、参数扫量；clock64 sweep | `get f:tcgen05_mma/M125` |
| <a id="v-25d84ee473fa"></a>冷/温依赖为 733/334 cyc，单次发起冷/持续为 539/65，约前 16 次热身 | clock64 计时；clock64 · 初次冷态 | `get f:tcgen05_mma/M126` |
| <a id="v-607cebb7804b"></a>密集 K16 与稀疏逻辑 K32 平均 108.0/110.1 cyc/mma；另组依赖时延稀疏/密集 239/399 | clock64 计时；clock64 (o7_sparse_lat) · 显式依赖链 | `get f:tcgen05_mma/M130` |
| <a id="v-20711a4241dc"></a>逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma；只在末尾等待的批量扫量另记，切勿合并 | clock64 计时；clock64 · [NMMA=64] · 完成往返 | `get f:tcgen05_mma/M132` |
| <a id="v-fd3d61684be9"></a>单次提交往返 QMMA 263–266、HMMA/OMMA 327–329 cyc，连续提交平均约 130 | clock64 计时；clock64 · 背靠背、完成往返 | `get f:tcgen05_mma/M136` |

## tcgen05 MMA 操作数与发射 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-0d3eee8758d5"></a>256 次连续发起后只等一次，约 65.5 cyc/mma，M128N128K16 为 524288 FLOP/次 | clock64 计时；clock64 · [NMMA=256, M128N128K16] | `get f:tcgen05_mma/M124` |
| <a id="v-ee8ba7f829c9"></a>该组 BF16 的 A-SMEM 与含 cp 的 A-TMEM 测得 107/99 cyc/mma，不外推到所有 SS/TS kernel | clock64 计时；clock64 | `get f:tcgen05_mma/M127` |
| <a id="v-565ec05d41bd"></a>FP8 K32 约 64 cyc/mma，同 tile 周期容纳两倍于 BF16 K16 的 MAC | clock64 计时；clock64 · 完成往返 | `get f:tcgen05_mma/M128` |
| <a id="v-d915cbbc9e51"></a>M64N128K16、NMMA256，普通 396314 次 bank 读/39493 cyc，WS 331802/45411，减少读却更慢 | NCU 计数器；ncu counter · [M64N128K16] | `get f:tcgen05_mma/M129` |
| <a id="v-46ec241b610d"></a>M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | clock64 计时、host/CPU 参考；clock64 per-kind, host-ref-verified idesc first · [M128N128, Klog=8, Klog=16, Klog=32, Klog=64] · 完成往返 | `get f:tcgen05_mma/M131` |
| <a id="v-18537ddecc8d"></a>六种精度均约 64.1–64.4 cyc/个 M128N128 FP32 输出 tile；累加写带宽为解释假说 | clock64 计时；clock64 cross-kind | `get f:tcgen05_mma/M133` |
| <a id="v-77a843ee5617"></a>重用小 SMEM tile、同 D 连发的 FP4 上限为 16294 MAC/cyc，不能作端到端 GEMM 实得 | clock64 计时；clock64 · 背靠背 | `get f:tcgen05_mma/M135` |
| <a id="v-28c9ad576f3d"></a>B 只使用一次的 WS 不能摊薄 collector 填充，所测 45411 对普通 39493 cyc | clock64 计时、NCU 计数器；ncu/clock64 | `get f:tcgen05_mma/M148` |

## tcgen05.mma.cta_group::2 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-933d96d8b14f"></a>`tcgen05.mma.cta_group::2` | 实有 group2 MMA 的独立实机实验；Moral M256N256K16 BF16 depth256 算上 commit/wait，前期资料 静态是另一具体 M256 F16 TS 形状。二者时间源不通用。 | `原字段复核；原字段复核；原字段复核` · `get i:tcgen05.mma.cta_group::2/merged` |
