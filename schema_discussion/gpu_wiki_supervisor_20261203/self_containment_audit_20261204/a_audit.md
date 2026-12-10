# GPU Wiki 离线自包含审计 A

只交付 `gpu_wiki/` 时，读者能查到大量实值、单位、适用条件和未知项，也能在全部 340 页之间导航。单凭交付目录，读者无法还原若干被文字转交给“前期资料”的表项关系，或执行在正文中只写 `derive`、`cells` 的查询。仓库名命中与这两类问题分别计数。

## 范围与口径

逐文件枚举并扫描 `README.md`、21 份硬件文档、176 份微基准文档，共 198 页、21,214 行、零非 Markdown 资产。按指代与调用模式核对命中行、表格列、上下文、同族的域内入口及例外。下表的“步骤或条件外置”采用下文指明的六页白名单。语义判断覆盖已列模式和代表性实证，没有宣称逐个硬件字段、作者源码与任意使用目的均已完备。

| 分区 | Markdown | 剥 URL 后 AKA / ATH / 两者 / 并集页 | 有明确非网络外件或调用的页 | 其中主步骤或细项外置 | 仅需外源核证或重放 | 未见上述非网络依赖 |
|---|---:|---|---:|---:|---:|---:|
| README | 1 | 0 / 1 / 0 / 1 | 1 | 0 | 1 | 0 |
| hardware | 21 | 1 / 1 / 1 / 1 | 2 | 0 | 2 | 19 |
| microbench | 176 | 1 / 119 / 1 / 119 | 125 | 6 | 119 | 51 |
| 合计 | 198 | **2 / 121 / 2 / 121** | **128** | **6** | **122** | **70** |

逐页表包含角色、授权写法、首个查询行及证据类型。逐行索引仅存词法命中的短 token、行号和锚，不复制原受限记录。它覆盖 6,255 行候选，包括正文、表、代码和链接文字。源文件以 Wiki 为根。行标题、表中若有显式 ID 优先使用，198 页的生成定位锚均经渲染检查。[逐页索引](a_scope_pages.tsv) · [逐行定位](a_scope_localizers.tsv.gz)

全树 340 页的同口径命名数据为 AKA 类 20、ATH 类 128、交集 5、并集 143。分片内 `AKA` 2 页，`atrex-kernel-agent` 0 页，`ATH` 121 页，`athanor` 4 页，`b300kb` 115 页。同页可有多词。去掉显式 HTTP(S) URL 字符，保留 Markdown 源码其余字符，包括标签、片段、代码，大小写不敏感，前后仅以 ASCII 字母、数字、下划线判边界。简单搜“参考／参见／详见／回查／另见／另参”后直接跟五种名字的全树结果为 0。实际写法主要是授权查询句、命令和旧路径。[全树逐页行号及 SHA-256](a_all_pages.tsv)

## 四页缺少被指到的原始关系或复现条件，两页缺主查询的执行入口

| 页及行 | 离线可答 | 必须另取的部分 |
|---|---|---|
| [probe-methods-instructions，第 289–293 行](../../../gpu_wiki/microbench/nvidia/B300/probe-methods-instructions.md#v-17e06474bdae) | 可读“测量量、张量核心、存储或同步”四类 | 五条不同原行重复“详见 前期资料 的 csv_facts”，未列各条具体索引。`csv_facts` 在 W 中仅命中这五行，也无同名文件。第 46、58、121 行另转交旧系统扫量的 crosswalk。 |
| [probe-methods-memory，第 11 行](../../../gpu_wiki/microbench/nvidia/B300/probe-methods-memory.md#v-b16f6f0b0ebd) · [probe-methods-warp-collectives，第 11 行](../../../gpu_wiki/microbench/nvidia/B300/probe-methods-warp-collectives.md#v-161d70fcc9a6) | 前者有独立 [atomic 测量](../../../gpu_wiki/microbench/nvidia/B300/probe-atomic.md#v-0935d194b534)，后者有 [DSMEM 测量](../../../gpu_wiki/microbench/nvidia/B300/probe-dsmem.md#v-46f4c3df13ab) | 三份 methods 文稿共 13 行写“系统参数扫量另参 前期资料 B 的 … cross_ref.md 对应 cells”。memory 第 11、27、39、50、61、72、93、104、116 行，warp 第 11 行，instructions 三行见上。有些关系已摘到 memory 163–166，旧表逐条交叉索引没有随目录交付。 |
| [reported-observations，第 3、5、11–52 行](../../../gpu_wiki/microbench/nvidia/B300/reported-observations.md#reported-compute-pr015) | 42 个 pending-review 观察保留设备标签、作者现象、量及状态。第 12 行可读到 KV 宽度对应的两项热时长 | “复现步骤和环境见各自 get 的 repro/hw_context”。本目录不提供这些原步骤和输入。作者归类为待验证，也不能据此推定另取原件便会复现。 |
| [derived-quantities，第 3、11、42 行](../../../gpu_wiki/microbench/nvidia/B300/derived-quantities.md#v-90bab1453ad2) | 第 11 行已给 HBM 结果，第 42 行已给特定寄存器、SMEM、线程配置的驻留数等 | 文中“每行可以使用所列 derive 命令回放”，实际给裸 `derive peak_bandwidth --level hbm` 等子命令。本页无 ATH、安装位置或授权提示。其他页解释 ATH wrapper，未附后端。 |
| [probe-aggregate-metrics，第 7、9–35 行](../../../gpu_wiki/microbench/nvidia/B300/probe-aggregate-metrics.md#family-28d4df8d1946) | 已给每列最大值、有效格数和分母，且说明各列不保证来自同一配置 | “可复验的正式查询”列写裸 `cells c:… --metric … --agg max`。单有 W 无正式查询程序，也没有可直接复读的原全集。本页同样未写 ATH 或授权。 |

这六页的限制分别落在原历史表项对应关系、原报重放条件、执行查询三个任务上。按已经公布的摘要、测值、模型结果提问，许多行仍可直接回答。`probe-methods-*` 的 13 行没有把整族数据从 Wiki 移走，缺的是旧行如何逐一接到原 cell。

## 非网络来源与复核条件

- **ATH 后端动作共 121 页**，其中 120 篇 B300 微基准、一份 B300 卡档。115 页出现字面脚本路径，117 页出现 `get` 加类型化 UID，2 页出现明确 `derive` 调用，1 页有 `cells c:`，1 页有 `verify --group`，各集合有交集。111 页给同一固定提交短号和 `bash b300kb/tools/query.sh get <原键>` 授权提示，另 5 页明示原授权，3 页只有“授权查询”等表头，最后 2 页是上表裸动词。57 页另列探针或驱动文件名。例 `probe-compute-units-ext-fmul` 第 9 行 `compute_units_ext.cu`、`drive_compute_units_ext.py` 不在 W 内，第 15–18 行仍有配置与读数。`opcode-cp-async-legacy` 第 13 行已写 1 GiB、4 stages、5744 GB/s，第 14、70 行对另一个 sweep 引用未打包的 `reconcile_report.md` 时也说清复测未再现。 [FMUL 工况](../../../gpu_wiki/microbench/nvidia/B300/probe-compute-units-ext-fmul.md#v-fde23176e3c8) · [cp.async 结果](../../../gpu_wiki/microbench/nvidia/B300/opcode-cp-async-legacy.md#v-a59b91901bba)
- **历史原包**。分片仅两页在 URL 之外给 `kernel_wiki/aka-cuda-operators-20261030/…`。B300 卡档第 189 行写固定 KernelSchema 提交、CSV、五次 capture 及字段名，标“需原授权”。第 198–211 行另以 `${ATHANOR_ROOT:?...}` 运行 ATH。`device-query` 第 617、1056–1062 行用相同外树记录支持历史 L20D 字段，第 617 行已写比对的三态及 OEM SKU 未定。README 第 62 行直接声明原包和 ATH 的原访问范围。 [卡档历史来源](../../../gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md#moral-source) · [卡档授权函数](../../../gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md#ath-lookup) · [PCI 比对](../../../gpu_wiki/microbench/nvidia/B300/device-query.md#v-e95cf60cc0e9) · [README](../../../gpu_wiki/README.md#by-tool)
- **CycleScope 与 FlashKDA**。`cycle-cyclescope` 第 56–60 行、`source-conditions` 第 102–104、157–159、165–166 行直写“原 $A 本地样本未发布”；`$A` 共两页 13 行。`model-sources-{execution,storage,umma}` 第 3 行说明登记达到字段级，原样本有私有位置，后文出现作者运行产物、checks、run-a/run-b 等。`flashkda-phase-budget` 第 3 行明确六份 NCU 输入未随固定树发布，仍给 phase 仪表数据。这里可离线读作者数值和状态；拟合底层样本与重放受发布范围限制。 [CycleScope 读数](../../../gpu_wiki/microbench/nvidia/B300/cycle-cyclescope.md#v-1bc64b7f6872) · [测量条件](../../../gpu_wiki/microbench/nvidia/B300/source-conditions.md#v-e84e47de91ca) · [字段登记](../../../gpu_wiki/microbench/nvidia/B300/model-sources-storage.md#v-6c2c508b8cc8) · [FlashKDA](../../../gpu_wiki/microbench/nvidia/B300/flashkda-phase-budget.md#v-afa08da8eb7a)
- **历史工具例**。MI300X 的旧命令第 488、491、492 等行使用相对 decoder 目录、`tools/input_att.yaml`、`profile.py`、`$KERNEL` 或用户 workload。本页解释选项及 ROCm/decoder 版本条件，需要原文件或由读者提供输入才能按例执行。B300 warp 页第 68–88 行有相反的可核样本，正文给全份 `probe.ptx` 和 ptxas/nvdisasm 调用，具备正常工具链即可独立复核静态指令。 [AMD 工具例](../../../gpu_wiki/hardware/amd/MI300X_hardware_datasheet.md#command-2718daa86b26f) · [完整静态探针](../../../gpu_wiki/microbench/nvidia/B300/warp-collectives.md#static-probe)

128 的精确构成是 121 页查询动作，外加 README、MI300X 卡档、`cycle-cyclescope`、3 张 `model-sources-*`、`flashkda-phase-budget` 共 7 页。这里特意不把一切公开上游在磁盘中的项目相对文件名计作“另有私库”。例如 Moral 的 `campaign-{1,2,3}/raw/memory_paths.csv` 在正文指明的公开 tar 中，网页重放需要该发布包；`reference-projects/…` 一类表格标签若有已摘取的合同及固定公开上游，也不单凭拼写纳入 128。分片 103 页有可点 HTTP(S)，作者所写 HTTP(S) 链接 2,818 次、2,192 个不同目标；其中 19 页、1,191 次指 ATREX 等命名上游，属于联网来源统计。范围内没有字面 `source_record`、`schema_discussion/`、`<repo>`、`collect/`、`~/`、`/home/` 命中。[Moral 公开包及其前缀](../../../gpu_wiki/microbench/nvidia/B300/memory.md#pointer-chase) · [具名软件配置](../../../gpu_wiki/hardware/t-head/PPU001_hardware_datasheet.md#v-9e6c1e524f03)

## 原材料未明、来源标记和额外的公开链接

- `instructions` 第 436 行明确 184 个历史位置中仅 178 条完整、1 条缺尾、5 条缺行首，提出完整回显要 ATH 维护者。第 503 行写 6,219 个原生对象中 4,909 个正式 UID 已识别，还有 1,310 个身份未定。11 页、42 行直写“原 unit 未列；下标为返回顺序，物理轴未列”。`calibrated-sweep-points` 第 11–17 行把七个旧 in-flight 点列为待核。`device-query` 第 747 行明示实际 UUID 等未公开。`microbench/t-head/PPU001/memory` 第 14、22 行明确原项目未发布相应数表。这些是有界的未知项，无从推定读者拿到任一外库便能补全。 [历史源行状态](../../../gpu_wiki/microbench/nvidia/B300/instructions.md#reading-ath-csv) · [UID 覆盖边界](../../../gpu_wiki/microbench/nvidia/B300/instructions.md#reading-ath-uid) · [未归属扫点](../../../gpu_wiki/microbench/nvidia/B300/calibrated-sweep-points.md#v-464e3b7e0fb9)
- “前期资料”全树只在 A 范围出现，13 页 43 行。除三张 methods，B200 卡档第 261、361 行保留“以真实包和 kernel 核生效路径”“占位代码移交 前期资料 查固定源”，有公开旧章 URL，域内没有给出这两行所指的具体示例实现。其他位置包括 `cycle-{cyclescope,ublkcp}`、`device-query`、`opcode-{atomics,mma-sync-ldmatrix,tcgen05-mma}`、`source-conditions`、`tensor-and-sm-models`、`warp-collectives`。例如 `cycle-ublkcp` 行 9–20 同时给了 W04/W05、工作集、服务周期、版本化链接及 JSON pointer，正文能回答该测值；`opcode-mma-sync-ldmatrix` 第 107、119 行同时写清 and/xor、satfinite 区别，另有原探针/UID。详见 `earlier_handoff` 行索引。 [B200 占位交接](../../../gpu_wiki/hardware/nvidia/B200_hardware_datasheet.md#v-64646e49605e) · [UBLKCP 读数与坐标](../../../gpu_wiki/microbench/nvidia/B300/cycle-ublkcp.md#v-4c2ae4fef47f)
- H100 访存页多行写“pattern 定义见原文 L7–32”，链接到公开的 QuACK，正文有测值及第 170 行的若干地址解释，完整线程序号到地址的置换规则仍需看该公开原文。`device-query`、`tensor-and-sm-models` 合计 31 行出现“数值及单位见原事实”，同一表格经抽查可见版本、位域、尺寸及合同，且给厂商来源，不能据这一套话认定整行没有答案。 [H100 映射解释](../../../gpu_wiki/microbench/nvidia/H100/memory.md#quack-warp-regions) · [B300 工具链及字段](../../../gpu_wiki/microbench/nvidia/B300/device-query.md)

## 全树链接及运行变量

全目录含 340 个 `.md`、31 个子目录、0 个其他普通文件及 0 个 symlink，含隐藏项。Markdown-it 4.0.0 用 CommonMark、表格、删除线及原生 HTML 渲染，解析结果中的 href/src/媒体资源。相对路径以每篇所在位置解析，URL 解码后要求终点在交付根内且存在，片段须命中 ID；检查覆盖同页/跨页片段、引用定义、软换行、嵌套表格及 `<details>`。Mistune 3.4.0 另行渲染，域内每个 `(来源页, 目标, 次数)` 完全一致。

- 域内 **3,916 次**，含片段 3,413 次，纯文件 503 次。无越根、死文件、缺片段、软链接逃逸。README 可通过这些链接抵达全部 340 页，没有未打包的 Markdown 引用资产。源码还有 60 个引用式链接定义。21 组疑似无定义引用经实读均为 `a[i][j]` 等矩阵、CUDA 地址或 C++ 下标。 [域内逐目标](a_all_local_routes.tsv) · [引用定义](a_all_reference_defs.tsv) · [候选下标](a_all_render_differences.tsv)
- 显式可点 HTTP(S) **12,586 次，11,470 个不同 href，241 页**。其中链接中带 `atrex-kernel-agent`、`athanor` 或 `b300kb` 的为 68 页、2,523 次，合计 2,239 个不同目标。未联网检查状态、访问权或内容。Mistune 的裸 URL 识别插件会给 9 页引文多自动生成 168 个 href，包括把 reStructuredText 尖括号转义或其后缀并进地址；因此使用 Markdown-it 未猜测裸 URL 的数字衡量实际编写的链接。 [显式联网目标](a_all_markdownit_http.tsv.gz) · [裸 URL 渲染差异](a_all_autolink_differences.tsv)
- 全树扫描 `$name`／`${name…}` 得 22 页、101 组页与名字组合、182 次。`ATHANOR_ROOT` 共四页，都交代原授权目录；`$A` 两页的原样本未发布，`$KERNEL` 是 AMD 旧命令未赋值的 workload。`$CUTLASS46` 两张编程页均交代指向特定外部 CUTLASS 提交。`programming/sass/b300-blockscaled-mma.md` 第 61 行直接用 `$study`，本页没有定义，同 Wiki 的 BF16 采集页第 21 行说明它是 Moral 公开包的解包根。表内 CUDA 寄存器 `$r0`、符号名 `$__internal_…`、JSON Schema `$ref`、项目构建或 ncu 旧命令摘录分别标注语境。 [全树变量清单](a_all_variable_context.tsv) · [SASS 报告片段](../../../gpu_wiki/programming/sass/b300-blockscaled-mma.md#report-source) · [原包路径定义](../../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md)

本审计以交付目录为逻辑根。未读取授权库原件、执行外部查询、改动正式 Wiki 或发起网络请求。
