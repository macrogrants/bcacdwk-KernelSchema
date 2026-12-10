# 六份旧页与两个案例库的回源摘记

六页均为 2026-12-03 工作树未跟踪稿，未出现在 KernelSchema 基线 `ef24b7f7b793cc5954e1bc14d65620f6ee82119d`。下表摘要锁定本轮所读字节。旧页虽可能变动，事实可由下列独立原件复核。下文短路径前缀均**相对于该 commit**，`git show <commit>:<完整路径>` 可读。指明“工作树”的文件才使用当前字节。AKA 按 `bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`。KernelSchema 案例按原库/报告署名，仅收藏自写事实、字段和值。原件仍在其原路径，未重新分发源码、完整数据行、手册或日志。

| 输入 | 旧页与行 | 工作树 SHA-256 | 去向 |
| --- | --- | --- | --- |
| W01 | [wiki/hardware/L20D.md](../../../../../../wiki/hardware/L20D.md) 3–14、18–36 | `e5fcb572d708e89a15d5b4a4723e611c8dc0a2dd9d8db8e83973465813629952` | 保留 QSA、GEMM 作业所见资源。向量加的工作量按合同推导。缓存及 006 归各自记录。 |
| W02 | [wiki/hardware/B300.md](../../../../../../wiki/hardware/B300.md) 3–12 | `bf6efc56f74d2454ee08c439440f9ca9d9d179eef5a234f0b79cbaaf5bb947c8` | 保留架构分析及算术口径。SKU 峰值、SM 数与共享内存容量待对应规格。 |
| W03 | [wiki/programming/cuda-cpp/13.1.1/dependent-launch.md](../../../../../../wiki/programming/cuda-cpp/13.1.1/dependent-launch.md) 3–11、15–19 | `1236827c33d9e433131d30b5f1be9dc240b640f8afc85bca6fb25bd51d35927b` | 保留 CUDA 头的同步语义。SM120 的 A/scale 交接单列为案例摘要。 |
| W04 | [wiki/programming/cuda-cpp/cutlass-4.2.1/layout.md](../../../../../../wiki/programming/cuda-cpp/cutlass-4.2.1/layout.md) 3–21、23–25 | `b69134c15f9e95a80e0296931b8e50e283650f815e890c226da9aa6d5d86a644` | 保留坐标验算。4.2.1 C++ 头与运行 include 修订分别待核。 |
| W05 | [wiki/programming/cute-dsl/4.6.1/guarded-copy.md](../../../../../../wiki/programming/cute-dsl/4.6.1/guarded-copy.md) 3–15、19–27 | `cee558c048b1bb0c93cfad979cbe402ce2b1e90b32718c185cf3622311f37741` | 源码及同次版本、输入、验收可配对，通用 lowering 待证。 |
| W06 | [wiki/programming/triton/3.7.1/masked-tail.md](../../../../../../wiki/programming/triton/3.7.1/masked-tail.md) 3–15、17–38、42–46 | `887adb8a7863eafb0c88b06344d5d1973756de828805c10e447cd0ef4631a6ef` | 保留各次访存与尾块推导。表中 dispatch 用基线对象回读。 |

| 原件前缀 | 固定 Git 路径 |
| --- | --- |
| Q | `kernel_wiki/aka-four-problems-20261019/` |
| G | `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/` |
| V | `schema_workflow/examples/vector_add/` |
| K | `kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/` |
| S | `schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/` |

## W01 · L20D 的两份作业与一个缓存

- **QSA Prefill 作业。** 2026-10-21 13:30–13:31 UTC，`dv_17b5efef6a3b` 的设备字段为 NVIDIA L20D、CC 10.3、148 SM。Torch 2.9.0+cu130、Triton 3.7.1、nvidia-cutlass-dsl 4.6.1。计时边界为 QSA attention 加输出门控。`Q/validation-20261021/results/qsa_prefill.job.json:2,11,40`、`qsa_prefill/summary.json:2–7` 与同级 `qsa_prefill/profile.json:4–16,23`。该作业可用于按可见 SM 估算分块。SKU 额定 SM 数与分区未明。[采集原件](../../../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/profile.json)
- **分组 GEMM 作业。** 2026-10-29 03:34–03:35 UTC，NCU 2025.4.1.0、目标 10.3a。形状 0 的 5 个 launch 为 `umma_gemm<0>`，可见 L2 为 132644864 B，warp 为 32，cluster/cooperative launch 属性各为 1。该实例的动态共享内存为 232448 B/CTA，driver 另列 1024 B/CTA。容量、启动属性和每块分配是不同字段。S01 还可比较同一构建不同实例。出处为 `G/performance/ncu/result.json:19–26,49–85,730–755`、`0.csv:4–10` 的字段名、单位和 ID 0..4。[原始表](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/0.csv)
- **合同、缓存与执行记录。** `V/task.md:3–11`、`V/eval/reference.py:7` 给连续 FP32 向量加法，每个元素读取两个输入、写一个输出，算法量为 N 次加法、12N B。独立 CTA 可写不相交区间。11 月 22 日的 `V/environment.json:2–31` 标为缓存，报告 148 SM、`total_memory_mb=274113` 和探测时包版本，只能带缓存身份引用。另一个 006 作业的七例通过及实际环境，在固定 `schema_discussion/standalone_modules_20261122/EXECUTION.md:282–292,300` 有作者归档，归程序案例。AKA `skills/atrex-aka-light/SKILL.md:97–99,114` 的平台名只是逻辑目标。以上资料均不能补证长期峰值或 FTZ。[合同](../../../../../../schema_workflow/examples/vector_add/task.md) · [归档执行记录](../../../../../../schema_discussion/standalone_modules_20261122/EXECUTION.md)

## W02 · B300 的峰值分母

AKA A01a `identity:6–11`、`facts.peak_compute:24–31`、`compute_units/unavailable:83–100`、`provenance:106–113`。第三方以 HGX 八卡 600 TFLOP/s 均分给出每卡 75 TFLOP/s（dense FP32 CUDA core），记录将 160 SM 标为分析值。若以此报告利用率，分子须为同口径有效 FP32 FLOP/s。稀疏/张量核有各自分母。B300 每 SM 共享内存一项为 null，不能从 L20D 的作业属性或 B200 卡补值。原卡与原测的层次分别见 A01a 与 W01。[字段节选](aka.md#a01a)

## W03 · CUDA C++ 的前后核依赖

**版本原件。** 直接核本地 NVIDIA CUDA Toolkit 13.1.1 发行包 `version.json` 的 `cuda.version=13.1.1`、`cuda_cudart.version=13.1.80`。发行件 `targets/x86_64-linux/include/driver_types.h:3882–3892,4063–4064`（SHA-256 `4b941abff6719854c5d57af986e09de67c7ec27600176a8033b0da6d4c039487`），`cuda_device_runtime_api.h:432–467`（`d3110e08d9dbe604058dfae1d5c54c58b9385ce54b32b941b79b850eadc4765f`）。同 stream 后一核设置 programmatic serialization 属性，运行时可尝试提前调度。前一核每 CTA 至少触发一次或退出，trigger 只放行调度。后核线程读依赖结果可用 `cudaGridDependencySynchronize()` 等直接前驱完成。能提前做多少工作取决于等待前的独立工作。NVIDIA 头仅记字段、语义和摘要。[Toolkit 13.1.1 发行入口](https://developer.nvidia.com/cuda-13-1-1-download-archive) · [13.1.1 Execution Control](https://docs.nvidia.com/cuda/archive/13.1.1/cuda-runtime-api/group__CUDART__EXECUTION.html)

**原案边界。** AKA X04 的 `payload.sections` 中，Whole-A PDL Handoff、Row-Chunk PDL Pipeline、C1 Wait-Cache 三节记述 RTX PRO 5000/4000、SM120 的尝试，作者仅注明本地 CUDA 13。整块 A 及 scale 完成才放行 C1。行级交接需让生产者的两份数据同时可见、消费者按行观察就绪。摘要未附原实现、时间线、同版本形状配对，不能把速度归给 PDL，也不能替案例补 13.1.1 补丁号。

## W04 · C++ CuTe 的坐标映射

AKA X05 的 `payload.sections`（Layout Basics）与 `payload.implementation.snippet` 给出二维 CuTe layout。按形状 (4,2)，坐标 (2,1) 在列主序 stride (1,4) 的偏移为 6 个元素，行主序 (2,1) 为 5，换 FP32 才分别为 24、20 B。含行尾填充的 (3,1) 在 (3,1) 处偏移 10，存储须覆盖 11 个元素。这是地址推导，原表未确定线程布局或拷贝宽度。KernelSchema `schema_docs/2.contract.hardware_specification.md:139–153` 指定 `NVIDIA/cutlass@f3fde58372d33e9a5650ba7b80fc48b3b49d40c8:media/docs/cpp/` 为 4.2.1 文档身份。精确定位为该提交的 `media/docs/cpp/cute/01_layout.md`、`03_tensor.md`、`include/cute/layout.hpp`。本岗三处固定仓对象库未见该 commit，取原 Layout 章时域名未解析。已装 FlashInfer 的捆绑头为 4.4.2。4.2.1 头字节与具体构建 include 均待定。[版本绑定记录](../../../../../../schema_docs/2.contract.hardware_specification.md) · [上游固定 Layout 章](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/01_layout.md)

## W05 · Python CuTe DSL 的整组读取

QSA 案例实际使用 nvidia-cutlass-dsl 4.6.1。由 `Q/qsa_prefill/shape_train.json:13–14,144–146`、`input.py:312–316,446–448` 得到每行 2051 个选择槽加一个计数的连续 int32 布局。基址 16 B 对齐时，组 (r,q) 的字节偏移为 `8208r+16q`，最后一组可合法读满四个字。计数列由后续有效性判断排除。若行距变为 2056 个字，行首应相距 8224 B，而固定设备算式仍用 8208，即使基址与列步长检查通过，也会读错行。[输入生成](../../../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/input.py)

实现位于 `Q/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/`。其中 `operator.py:38–39,71–78,137–150` 包装视图和编译。`qsa_preprocess.py:145–174,294–324` 先判 `e<br×513` 和 `grow<rows`，才按 packed 行距建四元素视图并 `autovec_copy`。W01 同次 `profile.json:274–278` 所列两源码 SHA-256 与基线实际文件相符（分别 `7974691ae477…`、`7dc7f3f54d19…`），`summary.json:2–7,37–48` 记四个固定形状、16/16 例通过。可写这组地址与边界条件。通用向量化规则和是否生成单条 128-bit 指令还缺发行实现及该构建汇编。[读取实现](../../../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_preprocess.py) · [验收摘要](../../../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/summary.json)

## W06 · Triton 的尾部掩码

`V/triton_3_7_1_language.json:8–36,69–94,98–116` 保有 Triton 3.7.1 的定版身份和 docstring，指向 `triton-lang/triton@f797708c0626e5f9840ca5b0a98790e2c7cb09ad:python/triton/language/core.py:2149–2191,2224–2261`，全文件 SHA-256 `373eebe68a4c1f6959c81ae6c382b65c5c2893d53274a205f5ff9bbb100fb31b` 由原归档记录。指针张量的 false mask 只禁止该条对应地址的 load/store，load 用显式 other 指定替代值。block pointer 的越界处理另取 boundary_check。旧页示例需要分别保护两读一写，本地另装 3.6.0 无法替 3.7.1 签名背书。[定版语言摘录](../../../../../../schema_workflow/examples/vector_add/triton_3_7_1_language.json) · [上游固定实现](https://github.com/triton-lang/triton/blob/f797708c0626e5f9840ca5b0a98790e2c7cb09ad/python/triton/language/core.py#L2149-L2191)

`V/task.md:3–11`、`V/schema/dispatch.md:5–12` 明定 513..1024 重叠区优先单 CTA 的 1024 元素 tile。1025 改为 5 个 256 元素 tile，最后一个仅索引 1024 有效。七例范围见 `V/eval/shapes.json`。该教学代码未与 006 候选字节相连。工作树删除了此 `dispatch.md`，新 `dispatch.yaml:1–8` 保留同一选路，`task.md:9` 又将 100/10 澄清为该 eager 路径传给 Triton 的毫秒预算。基线 `EXECUTION.md:292`（同 W01 的完整路径）也有此说明，保留选路和语义，不把预算解释成固定执行次数。[工作树设计入口](../../../../../../schema_workflow/examples/vector_add/schema/dispatch.yaml)

## K01 · 已有 Kernel 如何决定融合 split-KV 归并

**已有实现。** `K/candidate/solution.py:11–27,31–46` 的 `Model.forward` 调 C++ 扩展并回传原 out 和新 LSE。`K/candidate/launch.cu:137–155,190,222–224,253–305` 要求连续 BF16 Q/out、D=512、物理 H 为 32 的倍数。稀疏列表按 64 个槽估分块，`BS=B×S`。对 H=128 且 `4×BS≤nSM` 可用两个 64-head CTA 组。TCGEN 门另需 H≤128、总列表宽 listn≥128，且 `BS×组数×min(16,ceil(listn/64)) ≥ ceil(nSM/3)`。否则走 `cfg64/cfg32` MMA。多拆 split 可压缩每 CTA 的最大深度，也增加 partial 的写回与归并量。[主机选择](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/candidate/launch.cu)

**实现代价。** `launch.cu:370–391` 的融合门同时检查总 grid≤SM 数、64-head 时的归并线程覆盖、该几何的 shared 占用。`kernel_tcgen.cuh:121–137,532–574,604–611,638–643,680–709` 用 `2×SMEM<Heads> > smem_per_sm` 筛出每 SM 至多一 CTA 的情形，让同一行的同伴有机会一同驻留。融合路径按行发布 partial、等同伴并归并，另一条路径保留独立 combine。选中时省独立 kernel 及部分读回，代价是等待同伴、可用 merge 并行度受 split 数限制。源码的资源判断不足以给其他负载承诺并发进度。[设备归并](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/candidate/kernel_tcgen.cuh)

**历史验收。** 来源标签 REFERENCE，作者面向 L20D/SM103 的 CUDA C++，回执自限 SM103 采样。五文件实际摘要逐项对应 `K/performance/ACCEPTANCE.json:3–14`，例如 launch.cu 的 SHA-256 为 `ee7d8d38cfc0c23247430ba0ece1d067f67bd351a78e30f0a937f7383e6cdd15`。10 月 25 日 fixed/domain/ABI 记通过。NCU 与 production 的 kernel-sum 门槛只通过 **6/10**，shape **0、1、3、9** 保留人工性能例外。shape 0 取原 `performance.shapes["0"]` 的生产/候选各 20 次采样，中位分别为 19.488/33.04 µs，PCCP、CPPC 的候选/对照分别 1.71523、1.68223。摘要引用为整算子窗口，无法把这段差值分给融合门。定位为 `ACCEPTANCE.json:25–40,43–49,97–105,154–166,1286–1303`、`K/performance/SUMMARY.json:3–9,17–35,42–58`、`K/USER_ACCEPTANCE.md:3–5`。最新题目绑定回执仍缺，定位 `K/performance/SUMMARY.json:8`。逐输出误差原表也未随包，见 `K/PRECISION.md:3–5`。案例内 FlashInfer 许可只涉及相应上游材料，本摘记未搬实现。[原验收](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/performance/ACCEPTANCE.json) · [例外](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/USER_ACCEPTANCE.md)

## S01 · 已有 Schema 何时把 FP8 分组 GEMM 做宽

**两份完整设计。** `S/dispatch.md:7–26,29–42`、`S/root.yaml:7–25,49–50,320–324` 和 `S/wide.yaml:7–11,83–101,185–197,239–244`。每组按 `m_indptr` 切行，E4M3 payload 按 128-K 块乘 FP32 scale，结果写回 BF16。root 用持久 128×128 tile、K 块成对推进。wide 用 128×256 tile，分两个 128 列半块复用 32768 B swizzled staging。后一半要等前一半 TMA store 读完同一缓冲区。两份 `when` 在冻结域重叠，决定实际走向的是 host selector。[共享合同与 root](../../../../../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/root.yaml) · [wide](../../../../../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/wide.yaml)

**分派门。** `G/candidate/fp8gg_umma.cu::sched_policy:1539–1571,1588–1632` 计算非空组数 ne、每组按 128 行取整后的块数和 mtiles。宽路径先要 `n%256=0`、ne/nSM 均正。六个子门见基线 dispatch 第 13–20 行。例如 `kb=k/128≥32`、`mtiles×(n/256)≥4×nSM` 且 `mtiles≥4×ne` 足以进宽路径。已进宽路径且 `kb≤20`、`2×mtiles≥3×ne` 时升级 engine 2，将环深由 4 减至 3，腾出 65536 B 做整块单遍写回。engine 2 是 wide 的局部变体，直接 launch 失败置禁用位回 engine 1（1757–1762）。原设计的 `META_DATA.Source` 钉在 `KernelSchema@24d2b3d3ca9d4907c4e7efd9607cf78cfb1a52b2`。该处及本基线的 `G/candidate/` 字节相同。[selector 原码](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/candidate/fp8gg_umma.cu)

**实选与验证范围。** W01 同次 NCU。下表各取一行原报告来区分三种实例。各表第 4 行为列名、第 5 行为单位，第 6 行是首个 launch（ID 0），第 6–10 行均属于该 shape 的五次采集。最后一列是共享内存约束给出的每 SM 可驻留 block 上限，实际 achieved occupancy 另有口径。

| shape · 原件 | `Kernel Name` 中的实例 | `launch__shared_mem_per_block_dynamic`（B/block） | `launch__shared_mem_per_block_driver`（B/block） | `launch__occupancy_limit_shared_mem`（block） |
| --- | --- | ---: | ---: | ---: |
| 0 · [0.csv](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/0.csv) | `umma_gemm<(int)0>` | 232448 | 1024 | 1 |
| 2 · [2.csv](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/2.csv) | `umma_wide<(int)4, (int)32768, (int)0>` | 230400 | 1024 | 1 |
| 3 · [3.csv](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/3.csv) | `umma_wide<(int)3, (int)65536, (int)1>` | 214016 | 1024 | 1 |

`G/performance/ncu/result.json:49–56` 保留 shape 0 五次整核样本，中位约 108.704 µs。协议在 `G/performance/SUMMARY.json:28–40`，两次初始预热，每个形状五次正式 forward 采集。驱逐在捕获外，统计 kernel sum，production 对照来自独立作业。`G/performance/CERTIFIED_BEST.json:17–51,103` 和 `SUMMARY.json:3–9` 是实现的历史认证。设计字节另循 `S/.extraction/current.json:22–44,50–53` 记人工源复核、只读结构检查（跳过硬件）、旧 receipt 的范围。`schema_discussion/schema_audit_and_cleanup_20261119/reviews/gemm/REVIEW.md:57–68` 限定事件样本及外部比较器缺件，还给出后置乘 scale 的极值反例（两个正有限 scale 均为 2¹⁰⁰、payload 为零）。采样通过与结构检查都不能外推全域数值或新硬件驻留。[历史采集](../../../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/result.json) · [设计复核报告](../../../../../../schema_discussion/schema_audit_and_cleanup_20261119/reviews/gemm/REVIEW.md)

**版本差异。** 本案 `G/candidate`、所引 kernel 报告及 K01 原件在工作树与基线相同。基线 S 为 root v5、wide v2、`dispatch.md`（Git blob `09812de230b4b00ff46dbdc3d9df9ddc5fcfc83d`）。工作树改为 root v6、wide v3 与未跟踪的 `dispatch.yaml`，`.extraction/current.json` 也更新。工作树 root、wide、dispatch 三者 SHA-256 前 16 位依次为 `9495bd44575f86e1`、`119ffee47ee41312`、`dc473957e66abdd1`。其 `dispatch.yaml:1–18` 仍列两个完整设计及 engine 2 局部变体。回读基线以 `git show ef24b7f7b793cc5954e1bc14d65620f6ee82119d:schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/dispatch.md` 为准。[工作树 dispatch](../../../../../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/dispatch.yaml)
