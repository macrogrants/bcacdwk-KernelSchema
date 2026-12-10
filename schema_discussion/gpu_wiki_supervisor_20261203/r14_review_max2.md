# R14 第二份独立评审

**暂缓按原样放行，修正两处即可进入 R15。** 四个入口、卡页的规格与实测分栏、独立吞吐与依赖延迟的并列写法，以及按同一次 launch 复算 NCU 的深度，都适合批量转写。批量发题前要修两处。其一，ATH 正式接口今天仍能返回 R13 清单以外的有用实测。其二，从现有 CUDA 算子移植到两个公开例子时，照样章接好 scale 仍可能得到错误的 D。两处都已有原件，可以直接修订和复读。这些补正不需要增加目录、等待新 GPU 或重做前十三轮。[R02 获批方案](r02_修订方案.md) · [R14 读者入口](r14_sample/gpu_wiki/README.md)

## 批量转写前的两项修订

### P0 · 把 ATH 继续可查的记录接回分母

我在 `athanor@4b36474c3b9525e96d13427d5a241792c306bb60` 用普通的编程问题查询，拿返回的实名逐个 `get`。下面三个键的 `found` 都为真，`confidence` 都为 `measured`。逐一查 R06 精确回执、R13 A 上游表和 R13 B 的 ATH 表，三张表均无这三个键。[R06 精确回执](r06_a_exact.tsv) · [A 的上游去向](r13_a_upstream.tsv.gz) · [B 的逐 UID 去向](r13_b_ath.tsv.gz)

| 正式查询参数，接在 `bash b300kb/tools/query.sh` 后 | 本轮新增的 `c:compute_units_ext/` 后缀 | 对读者的实际意义 |
|---|---|---|
| `search 'DFMA FFMA paired coexist throughput' --kind cell --limit 6` | `1696571b` | 实际返回对象是 HFMA2 和 FFMA 共存。HFMA2 一侧有 8 个独立累加器，三个活跃 warp 位于调度器 0。该侧单跑与共存的 `cyc_per_unit` 为 8.6274 和 12.3764，比值约 1.435。搜索词中的 DFMA 不能替代返回的操作码。 |
| `search 'HFMA2 packed predication halfwarp all-independent' --kind cell --limit 6` | `38bcb409`、`f6ec7879` | 原件分别来自 chain、sched 两个 phase，实际均为满 warp。二者给出相同的 7.757 op/cyc/SM 和 15.514 elem/cyc/SM。保留两个来源位置与试验目的，核实测量身份后再决定合并。 |

仅并入本次三个回执，固定版本的已实名下限就从 **4,842 升到 4,845**。若以 R06 的正式总额 6,219 计，尚未实名至多 1,374。这是新的已见下限，另外的键还需按正式返回核对。先把这三行交给 `microbench/nvidia/B300/instructions.md#units-hfma2` 的负责人，记录原条件、单位、引用和处置，并同步两侧清单。将旧差额标成“此前请求未具名”。R15 在相关族按已披露的指令、依赖形态、调度器布置与共存组合问实际问题，逐个接收新回执。没有正式分页的族保留官方总数、已获得键、已问条件和待维护者补充的边界。剩余差额不妨碍转写已经取得的知识。[32 族的旧基线](r06_a_cell_families.tsv) · [正式拟段](r13_a_sections.tsv.gz)

### P0 · 给移植者一组能发现输出错误的对照

历史 CUDA 的数学合同是 `D = cast_BF16(alpha × dot + C)`，C 可省略，也可与 D 共用存储。例 89 的 epilogue 接 `alpha × dot + beta × C`，默认 `alpha=1, beta=0`。CuTe DSL 4.4.0 此例的 `c_tensor` 是输出，调用没有加数 C 或 alpha。样章的 C++ 转接段写到 K32 拆 K16 和 scale 重编码即结束。DSL 页第 23 行称参考使用“两侧解码后的乘积”，固定原件实际从另存的逻辑 `a_ref/b_ref/sfa_ref/sfb_ref` 计算。示例另将输入转换至设备表示，最后将 kernel 的输出转回 FP32 核对。当前生成器使用可表示的小整数，改输入或编码后，读者需要说明自己的参考是从逻辑原值还是从实际编码重建。[CUDA 接口与手算题](r14_sample/gpu_wiki/programming/cuda-cpp/b300-mxfp4-gemm.md#reference-check) · [例 89 默认参数](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L229-L255) · [例 89 host epilogue](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L449-L466) · [DSL 参考与输出实参](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2812-L2869)

我将页内点积为 28 的 A/B 复制到人工选择的 `M=129,N=128,K=256`，多出的 K 填零。用冻结提交 `448ab852` 下的 `problem/reference.py` 在 CPU 运行，全部 129×128 个 BF16 输出均通过，包括尾行。省略 alpha 和 C 得 28，只给 alpha=0.5 得 14，再令 C 与初值为 1 的 D 共用存储得 **15**，三次均写回 D、返回 `None`。在第三种输入上，例 89 要接 alpha=0.5、beta=1。DSL 的纯 GEMM 若要复用这个 ABI，需要实现相应 epilogue，并保留最终转换的位置。例 89 通过自身 host reference 也只说明其所选 epilogue 通过。

建议把这个三结果对照写进两个移植入口，并从 CUDA 页给出最短的正常调用路径。原有权读者可用 `problem/input.py::make` 造人工输入，在各自副本上调用参考和候选的 `Model.forward`，保留 C/D 别名，按 `metadata.json` 的绝对、相对容差和允许差异比例比整个 D。正文应写出冻结入口先验的 `M≥1、N%128=0、K%64=0` 和 native 分支另需的 `cc_major≥10、K%256=0`。原来的单行 K=64 解码题仍可独立用来抓半字节顺序错误。验修时请一名读者走到真实入口，说明三种预期值、哪个条件影响 native 分派以及哪一步仍需真机。我的实证到 CPU oracle，当前 `cuInit(0)` 返回 100。[CUDA 实现与证书定位](r14_sample/gpu_wiki/programming/cuda-cpp/b300-mxfp4-gemm.md#dispatch) · [CuTe C++ 布局](r14_sample/gpu_wiki/programming/cute-cpp/b300-blockscaled-gemm-layout.md#scale-layout) · [DSL 主机谓词](r14_sample/gpu_wiki/programming/cute-dsl/b300-blockscaled-gemm.md#input-contract)

## 从根目录到原件的四条读者路线

| 实际走法 | 独立复核和可作的判断 |
|---|---|
| 按卡 → 身份／资源 → 历史 launch，再从报告回卡 | Moral 原报告的设备属性核到 B300 SXM6 AC、CC 10.3、148 SM，三项 PCI 标识在 580.105.08 Appendix A 配成完整板型。历史 L20D 的 extended device 加同一份历史 subsystem 没有完整匹配，保留 OEM 未定。公开机同一 CSV 给默认 49,152 B/block、opt-in 232,448 B/block、233,472 B/SM，实际选 block 还要核函数资源。另重取 4169750 Oct25 第 5 页，HGX 单 GPU FP4 dense 为 14 PFLOPS、八卡为 108，均摊为 13.5。抽到非首页的能效，独立用功耗表同栏重算为 1.919/1.925 TFLOPS/W。[身份与资源](r14_sample/gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md#execution-limits) · [原件定位](r14_sample/gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md#moral-source) · [厂商原表](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |
| 按指令 → CREDUX → H100 对照；从访存回卡 | 正式 `get f:warp_reduction/M030` 与 `get i:redux.sync.max.f32/merged` 核到 1 CTA×32 线程、依赖链、clock64 多次取最小，31 cyc。QuACK 固定表给 B300 独立热循环 1.70–1.71 warp-inst/clk/SM，217–218 是寄存器输入 B/clk/SM。H100 首版 L24、42–43 给四 SHFL 与 shared 读／写混合约 120／122 total useful B/clk/SM。回查访存时读到 ATH 的 32 KiB 指针链 48.3 cyc/load，以及 gpu004 的 1 GiB、百万步、七次中位 346.230021 ns/load。两份原件无同窗时钟可作换算。[B300 归约](r14_sample/gpu_wiki/microbench/nvidia/B300/warp-collectives.md#credux-max-f32) · [H100 首版](https://github.com/Dao-AILab/quack/blob/0dbc1ac12ba3df8a951ba3adb0aa5dbd230e7f03/AI/gpu_pipe_microbench_notes.md#L24-L46) · [指针链](r14_sample/gpu_wiki/microbench/nvidia/B300/memory.md#pointer-chase) |
| 按编程 → 布局 → PTX → 同一函数 SASS，再回原实现 | 实跑 C++ 主机例得 SFA 512、SFB 1024。干净锁版例 89 经 nvcc/ptxas 13.1.115 重新构建，103a 与 103f cubin 摘要分别以 `013a901c`、`5bedcfb5` 开头，与样章吻合。103a 两个完整函数各有 8 对静态位置，首相对偏移分别为 0xc080、0xf380。generic 103 在 16 个不同的 PTX 行被拒。DSL 4.4.0 cu13 主机谓词实跑得 `True False False False`；另核其归档，VS32/M128 的 103a cubin 前缀 `92620c7c`、首 UTCOMMA 为 0x2370，103f 与 generic 日志均在 atom 处被拒。可以据此选编译目标；目标卡数值正确性仍需该实现自己的输出。[PTX 命令](r14_sample/gpu_wiki/programming/ptx/b300-blockscaled-mma.md#build-target) · [函数核查](r14_sample/gpu_wiki/programming/sass/b300-blockscaled-mma.md#same-cubin) · [DSL 构建边界](r14_sample/gpu_wiki/programming/cute-dsl/b300-blockscaled-gemm.md#compile-target) |
| 按工具 → 真实 launch → 代码／微测 → 所需的下一项计数 | 我从 Moral 发布包核 SHA，以 2025.4.1.0 导入采集器 2025.4.0.0 的 00、01、03、04 和一份 LDGSTS 原报告。均只有一个 action，各自的 ID/context/stream 都是 0/1/7，须同时保留报告身份。原单位 byte、byte、ns 逐行复算得 1,307.584、1,527.785、4,891.405、4,174.923 和 3,113.710 GB/s。8192³ 的宽 tile 用时 771.648→557.536 µs，独立 graph 计时也为 761.378→564.107 µs，适合在此形状优先试宽 tile。4096³ 报告只差 256 ns，读量反增，应看重复计时及波动。LDGSTS 的 PC 0x100055df970 在本 action 回到作者第 20 行，三个整核指标均无 PC correlation。历史私有表在同一冻结候选的 case 0 五窗各 1 条、case 2 五窗各 2 条，逐行与窗内求和均匹配 JSON。三个 DRAM/SM 诊断键确实缺失，应以原实现、输入、缓存协议和一次匹配 launch 补同窗计数。[BF16 诊断](r14_sample/gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot) · [PC 回到源行](r14_sample/gpu_wiki/programming/sass/b300-blockscaled-mma.md#report-source) · [内部缺项](r14_sample/gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#missing-metrics) |

## 可随 R15 各批改进

- **P1，优先保留影响选择的原件。** 将可读的一行结论放在长命令前，例如 8192³ 优先试宽 tile，而 4096³ 的较小时间差还要看复测。诊断步骤先列目标卡可查询的精确指标名、版本、过滤的 NVTX 范围和预期 launch 数。私有页当前核查程序只打印每窗匹配条数，可指明原有权读者在哪一行查看本机算出的单窗 µs。对外正文沿用原包定位、自写人工输入与获准摘要。公开的 Moral 数据和 ATH 原授权读数在入口写明受众，以免把包含内部读数的混合页当作整页可转载。原始私有输入、时间、部署标识、整表、报告和未明权利的附件按原件范围处理。[内部核对逻辑](r14_sample/gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch) · [逐资产判定](r12_a_licenses.tsv)
- **P1，先验已有锚的遗漏。** 本次渲染遍历实得 14 页、59 个显式 id、112 个本地链接，其中 108 个带片段，全部可达。R13 规划 57 个技术页址，A、B 各有 675、191 个拟锚。样章的 13 个技术页命中 A 的 35 个、B 的 15 个，其余 9 个 id 用于根目录导航或样章附段。一个已出现的 `#one-launch` 就接收了 9 份原 GEMM 报告的 R13 路由，样章实际展开 4 份。抽到样章之外的 06、07 两份公开原件，32768×512×4096 的设备时长为 193,408 和 121,792 ns，对应 graph 均值为 183.684 和 115.253 µs。R15 将该条件的技术结论写到对应可读行，再回填两份报告，不必复制每个相同的设备属性。类似地，已有的 `#mma-issue` 单段接收了 A 侧 10,974 个来源位置，必须核每种工况及每个合并主行。链接通过和正文落地应分别报数。[A 逐行绑定](r13_a_records.tsv.gz) · [B 报告去向](r13_b_profile.tsv.gz) · [公开 BF16 入口](r14_sample/gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#one-launch)

## 最终验收与仲裁依据

1. **R15 逐批交正文和去向。** H1 按 72 个仓位、65 个修订、187,661 个 blob 位置和 71 个 gitlink 验来源范围，再按每条独立知识验内容。H2 同表列固定版本的正式分母、已具名 UID 并集、部分返回、42 条待复核带及每族剩余差额，复测中新增的键加入同一批。H3 按 65 个来源登记、200 个已路由事实与原缺口双向查；他卡沿 H1 既有有用资料保留原卡和方法。不同轴分别计数。48 个已有算子的输入、实现、构建、正确性或 profile 按已有证据给出，缺哪一项就记哪一项。被排除前端中的 CUDA 或 `@cute.jit` 要核所属来源，确有独立准入原件才可另行取证。[H1 与 H3 交接](r13_b.md) · [H2 逐 UID](r13_b_ath.tsv.gz) · [逐项更正](r13_b_final_rulings.tsv)
2. **R16–17 从两端核实每条处置。** 对可用原事实追到正式页的具体表行或段落，逐项对条件、数字、单位／分母、原机／版本和最短来源。合并要可逆查唯一主行，且命题、精度、方向、窗口、状态与受众相容。相同值来自不同试验时保留各自身份。排除、确实受限、部分返回、尚缺原件分别记录原因、影响及下一入口。每批留下待写余额，期末仍有用、已获准且未写或未有效并入的余额须为 **0**。尚可继续查的新回执不能凭旧清单签收。受限项不扩散原件，也不扣住同资产内可以自述的其他知识。[R02 覆盖口径](r02_修订方案.md) · [R13 来源与条件](r13_a_upstream.tsv.gz)
3. **R18 两名新人各自从四个入口做题。** 在打开原件前，各自留下“到哪段、答案和条件、会采取哪一步”。随后盲抽另一个族、非方阵、已拒构建或只有判词的条目、异卡来源、授权缺项各类中的实际问题，双向回查原件。卡页能分清 SKU 与 CC、额定与实机；微测能说清独立链、依赖链、packed 分母和工作集；编程能用最小例查正常调用入口，说明手中证据究竟达到主机谓词、编译、历史真机验收中的哪一步，有可运行环境的步骤要实际执行；NCU 能锁住报告／action／kernel，在同窗读单位、复算并选择下一步。同卡同版本仍须有同模块才可将源行／SASS／动态采样相连。记通过、需澄清或与原件不符及证据；会导致错算、错选硬件、混窗或越权的题回原页改，再由另一读者复读。全量去向表与这两份独立读后记录均交仲裁。[A 侧既有正反题](r13_a_acceptance.tsv) · [编程与 Profile 逆查题](r12_b_questions.tsv)

**给主管和第三位仲裁。** 建议采纳现有结构与 NCU 样章深度。先验修“4,842 之外的正式实测能否入账”和“同输入 28／14／15 能否分清三种接口”两题，再按同一深度发 R15 批次。最后一批的签收依据是正式 Wiki 的逐事实去向和两份独立复读记录。
