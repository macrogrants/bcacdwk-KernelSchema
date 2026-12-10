# R5-B · 算子实现、设计分派与性能指标

R2、R3、R4 的文件摘要已按交接算法复核，均与冻结记录一致。下列候选给出拟刊判断和主页面，Sota 两支归 R8-B，Profile 归 R7-A。取件和留存归原岗位。本单只增自写分析、原表字段定位及静态验算。[冻结记录](handoff.md) · [R4-A 转类 T03–T07](R4-A.md) · [R4-B 整算子与指标](R4-B.md)

## 固定原件与披露范围

| 定位 | 版本、路径与归属 |
| --- | --- |
| K、G、S | KernelSchema `ef24b7f7b793cc5954e1bc14d65620f6ee82119d`。K = `kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/`。G = `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/`。S = `schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/`。K 的来源标签为 REFERENCE，G 为 AKA，S 为 KernelSchema 设计。下文的路径和行号按此提交回读，尤其是 S 的 `dispatch.md`、root v5、wide v2。只摘事实，案例内个别上游许可不覆盖整包。 |
| Q、V | 同一 KernelSchema 提交。Q = `kernel_wiki/aka-four-problems-20261019/`，V = `schema_workflow/examples/vector_add/`。Q 的 `validation-20261021/results/qsa_prefill/` 是同次报告目录。V 只取设计原件与可定位的历史范围。[前岗选件及六份旧页对应表](sources/R2-A/cases.md) |
| AKA | Atrex Kernel Agent / Alibaba Group，`bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`。A04 等沿用 R2-A 表中的固定路径与 blob，字段均在该提交。第三方迁移卡保留原案归属，只引事实。自有程序的已留选段及 Apache 2.0、NOTICE 归 R2-A。VeloQ 移植件只述聚合规则。[路径、blob、署名索引](R2-A.md) · [已留选段](sources/R2-A/aka.md) |
| Athanor | `4b36474c3b9525e96d13427d5a241792c306bb60`，下文路径从 `b300kb/` 起。采用 Athanor 作者记录的采集边界，许可未明，只引字段与定位。[原行索引](R1-B.md) |
| 发行件 | NVIDIA Nsight Compute 随包手册 2025.4.1 及同版 sections，R2-B 原件 NP、NM、NW；R3-B 定版在线归档 NCU、PDL 和 Triton TR-K 的取件日为 2026-12-03。NVIDIA 手册用自写释义。TR-K 署 OpenAI kernel team，算法归 Tri Dao。如随页节选，沿用 R3-B 已留切片与 Triton MIT 署名。[R2-B 修订和散列](sources/R2-B/originals.tsv) · [R3-B 修订、路径和截取行](sources/R3-B/originals.tsv) · [Triton 许可](sources/R3-B/LICENSE-triton.txt) |

## Sota.Kernel

### 稀疏 paged attention 的拆分与归并

R5B-K01 至 K03 同页 `wiki/sota/kernel/paged-latent-split-kv.md`。适用原案为 NVIDIA Blackwell、L20D/SM103 目标、PyTorch 调 CUDA C++ 扩展。输入 Q/out 为连续 BF16、D=512，物理 head 数是 32 的倍数。主、可选副索引表的总槽宽记为 L，B×S 为请求行数。入口返回调用方的 out 和新 LSE。设备的 SM 数和每 SM 共享内存由实现查询。验收中的工具补丁版本未给出。[入口与 host 分派](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/candidate/launch.cu) · K/`candidate/solution.py:11–27,42–46`、`candidate/launch.cu:82–109,137–156,190,214–224`

- **R5B-K01 · 改写 · 什么情况下沿稀疏列表拆分。** 令 C=ceil(L/64)。H=128 且 4BS≤nSM 时，一行分两个 64-head 组，其余取一组。TCGEN 路径要求 H≤128、L≥128 且 BS×组数×min(16,C)≥ceil(nSM/3)。未达到时走已选的 cfg64 或 cfg32 MMA。在 TCGEN 路径，split 上限由 C、16 和一波容纳的 CTA 数共同限定。在保持最浅最大深度的拆法中优先取最大的 C 的约数，无合适约数就取上限。拆得更细会增加每行的输出 partial 和 softmax 统计量，不能减少深度时还可能增加迟到的同伴。C 用列表槽宽计算，填充值会使实际有效 token 少于槽数。K/`candidate/launch.cu:190–220,253–305,324–332,386–392`。
- **R5B-K02 · 改写 · 哪些 partial 能在主核里归并。** 网格 BS×组数×splits≤nSM，且该模板的每 CTA 共享内存超过每 SM 容量一半；每 CTA 处理 64 个 head 时还要求 splits×512≥64×32，即至少 4 个 split。满足门时，每个 CTA 将自己负责归并的 head 的本地贡献留在共享内存，给同伴的 partial 写入全局，按同一行与 head 组发布、等待计数后归并。不满足则另起 combine。融合可省一次 launch 和本地贡献的一写一读，代价是等待最慢同伴，少量 split 还限制参与归并的 warp 数。共享内存不等式给出每 SM 至多一个 CTA；同伴能否及时驻留还依赖当时可用资源。K/`candidate/launch.cu:335–349,369–391`、`candidate/kernel_tcgen.cuh:121–136,532–576,604–615,638–646,680–709`。[设备端发布、等待与归并](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/candidate/kernel_tcgen.cuh)
- **R5B-K03 · 引用 · 性能门只通过 6/10。** 五个实现文件的 SHA-256 均与 2026-10-25 回执相符。fixed/domain/ABI 为 SM103 采样通过，shape 0、1、3、9 超出相对 production 的 1% 性能门并获人工例外。例如 shape 0 在 2032 MHz 的整次 forward 中，production 与 candidate 各 20 个样本，NCU 对发起的 GPU kernel 时长求和，中位为 19.488 与 33.040 µs。两种执行顺序 PCCP、CPPC 的候选/对照中位数比分别为 1.71523、1.68223。两侧各报告一个 kernel，差值无法归给归并子段。逐输出误差原表及最新题目绑定回执缺失。K/`performance/ACCEPTANCE.json:3–14,25–49,97–106,154–166,1286–1303`、`performance/SUMMARY.json:3–9,17–35,42–58`、`PRECISION.md:3–5`。[原验收与样本](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/performance/ACCEPTANCE.json)

### QSA prefill 的索引合并与输出门控

**R5B-K04 · 改写 · 哪些索引可以共用一次哈希插入。** 拟入 `wiki/sota/kernel/qsa-prefill.md`。L20D、CC 10.3、148 SM，PyTorch 2.9.0+cu130、Python CuTe DSL 4.6.1。固定输入为每行 2051 个选择槽和 1 个有效计数，连续 int32，24 个 Q head 共用两个 KV head。预处理每四个字为一组，先守住 CTA 与实际行边界，再验证有效列。若有效 token 的 `idx >> 2` 相同且页有效，将这几个 token 的位置掩码一起并入同一哈希项；混组或页检查失败时逐 token 重新检查、插入。规整输入可少做哈希探测，散索引还要付逐项探测的成本。地址式使用紧密行距，换带填充的行须重新核对。Q/`qsa_prefill/shape_train.json:9–15,144–150`、`qsa_prefill/input.py:446–448`，`qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/` 下 `operator.py:65–85,131–160`、`qsa_preprocess.py:145–174,183–198,218–247,294–324`。[预处理原件](../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_preprocess.py)

**R5B-K10 · 改写 · 合并门控时保留哪一步舍入。** 与 K04 同页、同一构建。主核排空 TMEM 中的 O，归一化后先按 BF16 舍入，用 FP32 乘 sigmoid(gate)，再转 BF16 写回原 out。这样可省去独立门控的一次中间结果写回与读取，同时保留合同规定的门控前舍入点。该 epilogue 对 gate/out 检查末维连续及外层步长的 16 B 兼容性。Q/`qsa_prefill/shape_train.json:147–150`、同一实现目录 `operator.py:59–70`、`qsa_kernel.py:601–644`。[门控与最终写回](../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_kernel.py)

K04、K10 共用作业 `dv_17b5efef6a3b` 的 `profile.json:4–19,23,29–30,274–278` 绑定源码。两侧各 16/16 例通过。四个固定 shape 每侧每 shape 各四次，按次合计 attention 加输出门控范围内的 GPU kernel 时长，先取中位再跨 shape 取几何均值，production 为 1821.472 µs、AKA 为 428.667 µs（取三位小数）。报告另有 eager 列。此比较同时更换预处理和主核，未隔离哈希、拷贝或门控的收益。两份 set 摘要覆盖相同四个形状，按同一报告引用。通用拷贝语义归 Programming，实际机器访存宽度缺该构建的 SASS。Q/`validation-20261021/analyze.py:30–45,54–85,92–99`、同次 `summary.json:5–50,87–195`。[历史样本与验收](../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/summary.json)

### 其他卡与栈

| 候选、拟入 Kernel 页 | 可用判断、范围与证据边界 | 原件定位 |
| --- | --- | --- |
| **R5B-K05 · 改写** `triton-causal-attention.md` | Triton 3.7.1 前向教程，完整 Q 块、FP16 因果路径。块号 t、块高 M 时，[0,tM) 的键对所有行可见；[tM,(t+1)M) 内每个 N 子块须做行列掩码。两段传递行最大值、归一化和、输出累加器，最后统一归一化。因果配置滤去 BLOCK_N>M，另需 BLOCK_N≤HEAD_DIM。省去前缀掩码后，靠后的 Q 块仍需扫更长前缀。发布版源码可证分解；卡型专属分派和加速比缺运行记录。 | OpenAI kernel team，Triton `f797708c0626e5f9840ca5b0a98790e2c7cb09ad:python/tutorials/06-fused-attention.py`，`_attn_fwd_inner:48–110`、配置与 epilogue 135–247、调用 516。见 [TR-K 原行切片](sources/R3-B/triton-causal-forward.py.txt) · [固定上游实现](https://github.com/triton-lang/triton/blob/f797708c0626e5f9840ca5b0a98790e2c7cb09ad/python/tutorials/06-fused-attention.py#L48-L110) |
| **R5B-K06 · 引用** `sm120-nvfp4-gemv.md` | RTX PRO 5000 / SM120，CUDA C++，M=1、NVFP4 输入、BF16 输出，每个 tile 32 列。N=5120 仅 160 个输出块，split-K=4 可把网格扩大到 640；N=17408 已有 544 块，拆后为 2176。并行化 K 需写 partial、再读出归并，N 已充分并行时这笔开销仍在。网格数是设计算术，源码所指的原实现与同形状计时未随卡交付，切换阈值待定。 | AKA A07a blob `9f1ec219fc1f` 的 `payload.sections`、`implementation.snippet`（在 payload 内），A07b `38c7503fdd1e` 的 `payload.observed/root_cause:59–60`。性能表与负例并回同一 NVFP4 案例。[固定路径](R2-A.md) · [A07 选件](sources/R2-A/aka.md#a07) |
| **R5B-K07 · 引用** `sm120-rmsnorm-pdl.md` | RTX PRO 5000/4000 / SM120，原作者只标本地 CUDA 13。整块 A 交接等量化 payload 和 scale 都完成再放行 C1；若改为逐行块重叠，必须由生产者发布两者、消费者在读该行前观察就绪，增加发布与等待。普通 PDL 仅允许后继提前做独立工作。原案缺实际逐行可见性协议、同形状时间线与隔离对照，重叠时长待定。 | AKA X04 `71b30ef9e68e` 的 `payload.sections` 中 Whole-A PDL Handoff、Row-Chunk PDL Pipeline、C1 Wait-Cache。W03 旧段并回此卡。CUDA 13.1.1 归档 §4.5 给接口语义，不能为原案补版本。[卡片路径](R2-A.md) · [CUDA PDL 定版章节](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-programming-guide/04-special-topics/programmatic-dependent-launch.html#api-description) |
| **R5B-K08 · 引用** `mi308x-attention-backward.md` | AMD CDNA3 MI308X/gfx942、FlyDSL。分成 dV/dK 两遍可以缩短各遍累加器的存活期，但两遍都需要 S=KQᵀ 和 softmax(S)。若无法保留这两份中间结果，重算会抵消 occupancy 的好处。作者报正确性通过、分两遍后整算子变慢；缺对应源码修订、shape、计时样本和实际驻留计数。保留计算量取舍，卡片的回退百分比和“已算力受限”不上结论。 | AKA A08a `c5a5f34c9a77`，`payload.attempted:47, observed/root_cause:56–57`，归属卡内 `evidence.raw.page_path` 的 MI308X attention backward 原案。[路径及摘记](sources/R2-A/aka.md#a08) |
| **R5B-K09 · 引用** `mi355x-chunk-gdn-lds.md` | AMD CDNA4 MI355X/gfx950、FlyDSL。原案的四段 BF16 LDS 以缓冲序号和 K 分段寻址；一个大 memref 加动态偏移的写法被报读写有误，作者给出四个独立定界视图。该例可提示检查双缓冲各段的地址和生存期。溢出、别名重排、对齐均是待核成因，缺当次 IR、版本、误差原行。gfx942 指南所用 wheel 不给此例定版。 | AKA A08b `7b410c3971a9`，`payload.attempted/root_cause/implementation.snippet:49,58,60`。P25 的 API 段归 R7-B，现象归本例。[路径及摘记](sources/R2-A/aka.md#a08) |

## Sota.Schema

### 分组 FP8 GEMM 的三种实际实例

R5B-S01 至 S04 同页 `wiki/sota/schema/fp8-scaled-grouped-gemm.md`。冻结设计自指 `KernelSchema@24d2b3d3ca9d4907c4e7efd9607cf78cfb1a52b2`。该提交与本轮基线的 G/`candidate/` 同为树 `9706c9feea1e64710d4f0e0fdc5dfb04e84a8cf9`。来源作业为 NVIDIA L20D、148 SM，目标 10.3a；PyTorch 2.9.0+cu130、nvcc 13.1.115、驱动 580.105.08、NCU CLI 2025.4.1.0。通用条件还包括有效 tensor map、足够的 opt-in 共享内存和该实现的单设备缓存约束。S/`.extraction/current.json:5–20`、`dispatch.md:7–11,24–27`，G/`performance/ncu/result.json:732–750`。[采集记录](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/result.json)

- **R5B-S01 · 改写 · 宽块改变哪一级复用。** `m_indptr` 按组切行，FP8 E4M3 的 K 块宽 128，A 使用逐行 scale，B 使用每 128×128 块的 scale，均为 FP32，结果写原 BF16 out。root 每项覆盖 128×128，两块 K 成对发射；wide 每项覆盖 128×256，同一份 A 服务两半输出列，每个 128-K 块单独发射，两列组分别用对应的 B scale。加宽会减少相同 M、N 下的工作项数，同时扩大每项 B 载入和输出暂存需求。两个 `when` 在冻结域重叠。S/`root.yaml:7–25,94–108,320–323`、`wide.yaml:7–40,83–101`、`dispatch.md:29–34`。入口 G/`candidate/solution.py:144–170,258–280` 区分 Blackwell 实现及另一架构回退。
- **R5B-S02 · 改写 · 短 K 怎样腾出整块写回空间。** wide 的 engine 1 将 128×256 BF16 输出分两半复用 32768 B。第二半覆盖缓冲前需等第一半的 TMA store 完成**读共享内存**；退出前另等未完成的 store。engine 2 将 A/B 环深 4→3，给输出留 65536 B，四个 16 KiB 象限一次提交，不再为同一 tile 的后半段等前半段释放。少一层预取可能降低遮蔽搬运延迟的能力。残行仍逐行谓词直写。它是 wide 的局部变体。S/`wide.yaml:185–197,239–242`、`dispatch.md:38–42`，G/`candidate/fp8gg_umma.cu:1316–1378,1707–1717,1757–1762`。[写回与 selector 原码](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/candidate/fp8gg_umma.cu)
- **R5B-S03 · 改写 · 怎么由组长预测实际 dispatch。** 来源 host 使用 `ne`（非空组数）、`mtiles=Σ ceil(rows_g/128)`、`I=mtiles×(N/256)` 和 `kb=K/128`。宽块先需 N 被 256 整除、ne 和 nSM 为正，再检查六组波数与组内复用门。命中 wide 后，kb≤20 且 2×mtiles≥3×ne 才选 engine 2；直接 launch 返回错误时该变体禁用，退到 engine 1。缓存未命中才取回组长，`m_indptr` 指针和尺寸相同而内容原位改变可使 host 选路陈旧。设备调度表仍读当前行界。具体门见 S/`dispatch.md:11–26`、G/`candidate/fp8gg_umma.cu::sched_policy:1539–1571,1588–1652`。下表按 G/`problem/input.py:53–68` 对 **group_sizes** 做前缀和，从 `problem/shape_cases.json:2–32,80–126,127–205` 代入门限，再回读各自的 CSV。

| shape | (kb, ne, mtiles, I)，nSM=148 | 选择依据 | 原表实例（模板参数） | 线程/CTA，动态共享内存 B/CTA |
| --- | --- | --- | --- | --- |
| 0 | (56, 7, 28, 448) | I<592，虽超过 2.5 波，kb>48，低波数门不适用 | `umma_gemm<0>` | 256，232448。[0.csv](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/0.csv) |
| 2 | (32, 12, 32, 384) | 32≤kb≤48，2I=768≥740，mtiles≥ne；kb>20 | `umma_wide<4,32768,0>` | 320，230400。[2.csv](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/2.csv) |
| 3 | (12, 24, 48, 768) | 8≤kb≤20，I≥592 且 mtiles≥2ne；再由 96≥72 进 engine 2 | `umma_wide<3,65536,1>` | 320，214016。[3.csv](../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/3.csv) |

三表第 4 行列名、第 5 行单位、第 6–10 行 launch ID 0..4，逐行可核 `Kernel Name`、`launch__block_size`、`launch__shared_mem_per_block_dynamic`。三表另列 driver 1024 B/block、共享内存约束上限 1 block/SM，见 R5B-P04。五次实例一致只验证此构建在这些输入上的选路。

- **R5B-S04 · 引用 · 哪些验收可随设计刊出。** 2026-10-29 采集在两次预热后每 shape 取五次完整 forward 的 GPU kernel sum，计时排除 CPU、编译和 copy-engine DMA。驱逐在采集外，NCU cache control 为 all，2032 MHz。shape 0 中位 108.704 µs，production 属独立作业；缺同一形状只切换写回或环深的成对数据。实现的 event 协议 fixed/domain 各十形状 full pass。YAML 则经人工源码复核和跳过硬件的结构检查，有限事件图覆盖整块、残块及无工作样本。G/`performance/ncu/result.json:19–28,49–56`、`performance/SUMMARY.json:28–54`、`performance/CERTIFIED_BEST.json:16–51,103`，S/`.extraction/current.json:22–53`，基线 `schema_discussion/schema_audit_and_cleanup_20261119/reviews/gemm/REVIEW.md:57–68`。[数值与结构检查边界](../../../../schema_discussion/schema_audit_and_cleanup_20261119/reviews/gemm/REVIEW.md)
- **R5B-S06 · 改写 · 哪些输入会使后置 scale 失效。** 与 S01 同页。将 scale 推迟到每个 K 块收尾，可避免显式生成反量化 A/B，却改变 FP32 的求值次序。取两个正有限 scale 均为 2¹⁰⁰、payload 全零，参考先分别反量化得到零；后置的 FP32 scale 乘积先溢出，再乘零可得 NaN。这是公式反例，未在 GPU 上复现。外部比较器的公式和相对基准缺件，现有 fixed/domain 采样不足以给正有限 scale 整域定界。S/`root.yaml:94–108`、`wide.yaml:12–40`、`dispatch.md:24–25`，基线 `schema_discussion/schema_audit_and_cleanup_20261119/reviews/gemm/REVIEW.md:63–66`。

**R5B-S05 · 改写 · 长度边界为什么需要显式优先级。** 拟入 `wiki/sota/schema/vector-add-tail.md`。V 的连续 FP32 向量加，设计目标 L20D、Triton 3.7.1。短方案用一 CTA 覆盖 1024 元素，长方案每 CTA 256 元素；513..1024 同时满足两个设计，固定 dispatch 选短，1025 改为 5 CTA，最后一个只读写索引 1024，两个 load 和一个 store 都需保护。n<1024 时短方案要屏蔽 tile 尾部元素，长方案以更多 CTA 暴露并行度。1024 是本设计分界，缺同长两路配对成绩。基线 V/`schema/dispatch.md:5–16`、`schema/root.yaml:52–59,79–92`、`schema/tiled.yaml:7–36`、`eval/shapes.json` 的 ID 0..6。006 在实际 L20D 上七例通过只归当次候选，归档未将教学示例源码字节绑定到它；不借它为两条分派计时。基线 `schema_discussion/standalone_modules_20261122/EXECUTION.md:282–292,300`。[冻结设计定位与版本差异](sources/R2-A/cases.md)

## Profile

### Nsight Compute 2025.4.1

R5B-P01 至 P05 为 NVIDIA 的同版指标解释，路径前缀 `wiki/profile/nsight-compute/2025.4.1/`。NP 行号取随包 `docs/ProfilingGuide/index.html`，其 SHA-256 已与 R2-B 核对。在线归档同标 v2025.4.1，网页排版与随包文件的散列各自保留。报告版本只随各自实例，G 作业的 CLI 标识是 2025.4.1.0。[随包索引 NP/NM/NW](sources/R2-B/originals.tsv) · [官方版本归档](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html)

| 候选、拟入页 | 指标、分母与判读 | 原件定位 |
| --- | --- | --- |
| **R5B-P01 · 改写** `memory-throughput.md` | AKA 的 `memory_sol_pct` 映射到 `gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed`。同一 launch 内，throughput 聚合取组成计数器所达峰值百分比的最大值，elapsed 按该单元全部经过周期，active 只按活跃周期。高 memory SOL 可能来自 cache 或存储流水线。看同层 breakdown、DRAM 吞吐百分比及字节，才能判别哪一层接近其口径的上限。`bound`、`weighted_sol_pct` 只能提示假设；重用或减少工作量会改变需求，1/SOL 推不出算法加速上界。 | NP §2.3.2，938–943、994–1004；同版 `sections/SpeedOfLight.section:23–28,148–156`。AKA `src/aka/evaluation/ncu_profile.py:81–93` 与 `src/aka/resources/skills/gpu-measurement/SKILL.md:36–41`、同目录 `references/requests.md:176–180`。skill 仅取这里的字段解释。[官方指标结构](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-structure) |
| **R5B-P02 · 改写** `memory-throughput.md` | Device Memory 的 Bytes 覆盖 L2 与设备内存之间的传输。取同一进程、同一 launch 的 `dram__bytes.sum`（实例合计 B），缺总数时两方向 B 必须齐全。除以同一 launch 的秒数得 B/s，原 B 除以 ns 得十进制 GB/s。算法逻辑字节、L2 sector 和 DRAM 字节分别有各自分子。G 的 0.csv 第 4 行有时长、缺 DRAM 字节列，连同无值的字段保留缺测。Athanor 的全局读表将 30 次 Event 中最快轮的逻辑 GB/s 和另一次 NCU 的字段并在一行，同样缺最快轮的物理字节。 | NP §2.11.5，3151–3177，955–959；NM `sections/MemoryWorkloadAnalysis.section:57–79` 明列 CC_103。AKA A04a `ncu_profile.py:32–80,94–126`。Athanor `sources/memory/results/global_ld.jsonl:1,3`，`evidence/scripts/memory/drive_global_ld.py:56–68`、`evidence/probes/memory/global_ld_bw.cu:105–119`。该族标签 B300，行内无当次卡名。[官方 Device Memory 表](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#device-memory) |
| **R5B-P03 · 改写** `warp-sampling.md` | 每 SM 按固定周期间隔随机取一个活跃 warp 的 PC 与调度状态。long scoreboard 表示等待 L1TEX 路径的数据依赖；同周期别的 warp 可以发射。`smsp__pcsamp_warps_issue_stalled_long_scoreboard_not_issued` 只计该调度器当周期未发射的这类样本。分子用满足两条件的样本数，分母标明同一 action 的全部样本或其中未发射样本。按 PC 汇总时保留未映射到源码和落在 cubin 外的样本；原因计数与 not-issued 标记可重叠。要区分缓存依赖、访存形态与 DRAM 压力，还需生产该值的指令、cache/DRAM 同范围观测。样本占比无法换算为 DRAM 等待周期。 | NP §2.4.8、§2.5.2，1971–1972、2014–2019、2039–2040、2510–2514；NW `sections/SourceCounters.section:179–195,469–472,563–566`。AKA A04b `src/aka/execution/profiling/nvidia/ncu_helpers/warp_stalls.py` 的 `aggregate:54–91`、`build_line_rows:102–127`、`_assert_reconciles:203–215`；VeloQ 移植只说明解析实现。[官方 Warp Sampling](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#warp-sampling) |
| **R5B-P04 · 改写** `occupancy.md` | `launch__occupancy_limit_shared_mem` 给此启动配置仅受共享内存约束时每 SM 能驻留多少 **block**。`sm__warps_active.avg.pct_of_peak_sustained_active` 是活跃周期中平均活跃 warp 相对可达上限的百分比。G 的 shape 0、2、3 三表均为 1 block，动态 B/block 有三种，均缺实测活跃 warp 指标。shape 0 的理论字段是 8 warp、12.50%，可核 256 线程÷32=8 warp。实际能否达到还取决于工作项分布与执行时的活跃 warp。方法也不能代替 MI308X 案例的 ROCm 计数。 | NP 的 Occupancy 与 Scheduler Statistics 386–397、Launch Metrics 1596–1597；同版 `sections/Occupancy.section:33–51`。实例引用 R5B-S03 三表第 4–10 行，形状 0 的理论列为 `sm__maximum_warps_avg_per_active_cycle`、`sm__maximum_warps_per_active_cycle_pct`。资源字段由 H04/H05 收，模板选路由 S03 收。[官方 Launch Metrics](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#launch-metrics) |
| **R5B-P05 · 改写** `replay-cache.md` | Kernel Replay 可把同一实例的指标分多趟采集，恢复写过的设备内存无法恢复硬件 cache 内容；默认每趟前清 cache。G 的 shape 0 记 `ncu_cache_control=all`、捕获外驱逐 268435456 B。0.csv 的五次 capture 各自只有 1 个 profiling pass、0 个 profiler warmup pass；整套协议在捕获前另有两次预热。区分采样重复、replay 和应用预热后，仍缺命中率与应用连续执行时的 cache 状态，无法判断相邻算子是否复用数据。 | NP §2.2.3、§2.6.3，412–419、2382–2386、2549–2554。G/`performance/ncu/0.csv:4–10` 的 `profiler__replayer_passes`、`profiler__replayer_passes_type_warmup`，`performance/ncu/result.json:19–28`、`performance/SUMMARY.json:28–40`。[官方 Cache Control](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#cache-control) |

### 其他工具与插桩

以下是固定采集实现或作者核对的解释。相应厂商按事件定版的手册、对应硬件的实际报告仍缺，只发布方法边界。A10a、A10b、A11a、X03 的可转载原段已由 R2-A 留存。[原段和归属](sources/R2-A/aka.md#a10a)

| 候选、拟入 Profile 页 | 可回答的问题与缺项 | 固定出处 |
| --- | --- | --- |
| **R5B-P06 · 引用** `rocprofv3/aka-bf5557a/dispatch.md` | AMD ROCm/rocprofv3 的 ATT 在此配置中选 CU 1、SE 掩码 0xf、SIMD 掩码 0xf，并限定 kernel/dispatch 迭代。一个 stats 文件只覆盖选中的跟踪范围；按文件大小择表还不足以锁定目标 dispatch。LDS 指令、资源阻塞、TCP 读/缺失分三次 PMC 采集。联读需各次输入、代码身份、dispatch 及该 gfx 的事件定义；缺任一侧就不能把它们当同次的分子分母。ROCm 7.2 仅见作者对 decoder 的注记，目录版本以固定适配脚本标识。 | AKA A10a，`src/aka/execution/profiling/amd/profile_kernel.sh:228–253,311–330`。 |
| **R5B-P07 · 引用** `acu/2.2/cache-hit-windows.md` | PPU ACU 2.2，KSD 的 `ksd__requests_hit_rate.pct` 配同 packet 同窗的 WS load/store 请求；KVD 的 `kvd__requests_hit_rate.pct` 配 LSU 请求。活动量须为正才能解释该窗的命中百分比。L2 仅有 `l2__requests_hit_rate.pct`，这里缺有效访问分母，空窗不能判为全命中或全未命中。卡型、厂商底层事件定义与同次样本未给。 | AKA A10b，`src/aka/execution/skills/ppu-acu-joint-profile/references/acu_collection.md:10–34,127–131,174–176`。 |
| **R5B-P08 · 引用** `acu/2.2/cache-hit-windows.md` | 各 PM 窗以 kernel 开始为原点；timeline schema 5 的正时长局部区间 [a,b) 的原点有偏移 δ∈[0,U]，U=kernelDurationNs−window_end_ns。对正长度的 PM 窗 [s,e)，存在重叠需 s<b+U 且 a<e；对每个允许偏移都重叠需 s<b 且 a+U<e。即便后一条件成立，设备全局计数仍不能独归该 writer。不同长度窗按同一 packet、同一指标以 Σ(值×时长)/Σ时长汇总；若要全程请求命中率，还缺命中数、请求总数。 | AKA A10c、X03，同上 skill 下 `references/timeline_contract.md:149–165`、`scripts/merge.py:321–355,685–717`。文档与实现合为一个判据。 |
| **R5B-P09 · 引用** `atrex-timeline/1.0/cuda-writer.md` | NVIDIA CUDA 插桩头的缓冲 ABI 1.0。选中的 writer 按 owner 和序号写 site、SMID、%globaltimer 时间；同一 writer 的成对站点可量两次记录之间的 ns。重复占槽、溢出会使记录缺失，差值包含插桩路径，不能给无插桩 kernel 的总时长或单条指令延迟。估计扰动需同工况的无插桩对照及 writer 覆盖。ABI 版本只标记录布局。 | AKA A11a，`src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh:22–23,108–120,139–172,192–216`。 |

## 同源、剔除与缺证

| 处置 ID | 决定及影响 |
| --- | --- |
| **R5B-D01 · 合并** | K01、S01、W01/W05 的旧页摘要和验收摘要各回到 K03、S03/S04、K04 的原表。X01 的重复说明与 X02 的实现仅解释同格式的端到端样本按 shape 取中位、ABBA 两侧分别汇总；这三案按各自 NCU/kernel sum 协议。X01/X02 不另建案例或性能观测。AKA `docs/measurement-records.md:114–128`、`src/aka/evaluation/native_abba.py::summarize:237–257`。[X01、X02 原段](sources/R2-A/aka.md#x01) |
| **R5B-D02 · 剔除** | MI300X/gfx942 的 A09a/b 指向同一 `se_level_zigzag.md`。按 A09a 的默认 8 路表达式，输入 0..7 映到 0,6,2,4,4,2,6,0，有重复、遗漏。A09b 的负载/提升表缺实跑映射与形状，无法支持这段调度；K05 只解释工作量来源。B200 A13a 以近似相同的结果推断实际 MMA，缺同构建 SASS；Hopper A15a 的目标 H20/H100/H200 与 H800 表头冲突，缺 shape、利用率分母和原报告。均剔除性能推断。分别见 AKA blob `3e942e46fac0` 的 `payload.implementation.snippet`、`00afb4ad06ec` 的 `payload.what`、`ebf355e075cd` 的 `payload.observed`、`f9f2a691f691` 的 `payload.problem.target/what`。[固定路径与旧页来源](R2-A.md) |
| **R5B-D03 · 剔除** | GPU measurement skill 的调用控制流、请求模板、重试、交接、泛泛调优建议及软件 README 操作段不入页。保留的具体指标映射归 P01/P02。R2-B 和 R3-B 的 Nsight 同版章节是同一厂商口径，A04 只是解析器；A10 与 resources 下的重复指南也不增加观测。R4 的 clpeak 两卡、Athanor 微测仍归 Microbench；这里只用 Athanor 的两次采集说明为何不能拼物理流量。 |

R6 可将 S03 三条实例作为一张自写字段表随 Schema 页，由 Profile 引用；K05 若留原代码片段，由该 Kernel 页带 MIT 许可。其余取自已注明版本的自写摘要，原报告、第三方卡片、手册及源码整件不随页搬运。工况样本缺失只搁置相应的性能或因果判断，设计条件与指标语义可分别落页。
