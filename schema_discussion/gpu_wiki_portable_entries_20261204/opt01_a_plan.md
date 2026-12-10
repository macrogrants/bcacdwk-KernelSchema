# 第 1 轮 A · 编号、目录导航和宿主调用面

## 已有基线

用户在 `main` 提交了 `8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af`（`dispatch.yaml and gpu_wiki`）。父提交为 `2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9`，Wiki 子树为 `e4510879b5a4407c1c18398757cc1684bfe45838`。父提交中没有 `gpu_wiki/`。本次核对从子树读出 340 个普通文件 blob，以相同相对路径与上一轮清单、工作区文件逐个比较 SHA-256，三方相同。清单自身 SHA-256 为 `9f2d8818090e721e8bf38c5f233a0729ea37fd1f692ba4495058c5d10e72ee60`。工作区原有未提交修改由用户一并提交，其提交还改动 6,044 个目录外路径（按不检测重命名计数）。核验时仓库干净。本轮 A 只读 Git。

- [提交、范围和查询记录](opt01_a_facts.json)
- [340 页的 SHA、行数、标题、显式锚点和代码块](opt01_a_inventory.tsv)
- [读取固定 Git 对象并在同版工作树运行 rg 的脚本](opt01_a_inventory.py)

## 读者面对的体量

| 区域 | 正文文件 | 原始字节 | 显式锚点 |
|---|---:|---:|---:|
| 根目录导航 | 1 | 9,041 | 4 |
| 设备规格 | 21 | 574,091 | 1,328 |
| 微测 | 176 | 2,831,816 | 9,565 |
| Nsight | 16 | 578,219 | 1,020 |
| CUDA C++ | 51 | 9,919,246 | 28,425 |
| CuTe C++ | 45 | 7,531,019 | 19,464 |
| CuTe DSL | 19 | 3,026,219 | 8,558 |
| PTX | 10 | 668,594 | 1,874 |
| SASS | 1 | 70,506 | 268 |

目前 32 个目录只有根有 README。B300 微测占一个目录的 160 文件，包含 66 个 `probe-*`、31 个 `opcode-*` 与 29 个 `model-*`。CuTe C++ 的 `view-and-access-bindings.md` 达 1,166,908 B、3,328 锚点，开头以后全是三级标题。八个最大文件各自超过 512 KiB。前一轮实际渲染的 3,916 个内部链接和 12,586 个外链是迁移前的检查基数。70,506 对“原文件、显式 id”均唯一，有 104 个 id 字符串出现在多个文件。把所有旧锚按裸 id 汇总会误连卡档的 `memory`、`execution-limits` 等。 [R18 渲染记录](../gpu_wiki_supervisor_20261203/r18_b_最终渲染.tsv)

## 目录、编号与分合

保留读者熟悉的四个一级领域，硬件按厂商和卡，微测按厂商、卡，Nsight 按工具、架构、报告版本，编程按五个实现层。本文拟用全库唯一的形式 `E10001-b300.md`。同一领域跨目录移动保留 E 号。新条目领取范围内下一个未用号码，排序、补文或改题名不会重编。一个条目保有一个主文件和明确起点。网址片段、源码行、显微测量行和一次 NCU action 继续用局部锚点或原始键。原始 `UID`、`case`、commit、物理行与表中坐标保留。

| 编号段（建议冻结时采用） | 归属 | 举例 |
|---|---|---|
| E10000–19999 | 设备规格 | E10001 B300 全卡档 |
| E20000–39999 | 设备微测、独立探针及有标识的报告模型 | E20001 B300 warp 归约，E20002 指针链 |
| E40000–49999 | 剖析及采集 | E40001 Moral 一次 BF16 launch，E40002 L20D case 窗 |
| E50000–59999 / E60000–69999 / E70000–79999 | CUDA C++ / CuTe C++ / CuTe DSL | 三种编程合同分别查 |
| E80000–89999 / E90000–99999 | PTX / SASS | 指令形式与同一 cubin 的机器指令 |

实际落号以 R02 一张分配表为准。文件拆开时，主问题沿用主号，独立新问题另领号。几页合并时保留每个旧问法的可直达小节。在本次未有对外 E 号的基线上，优先以技术关系分组后一次落号。未来公开号若合并，在现有 README 给旧号指向新锚，保留号段票据，不必维持旧目录副本。附录源码可沿用所属条目号做文件前缀，多条目共用时在 README 列使用方。

- 一卡一份具体可绑定的卡档。B300 的身份、执行限制、精度分母、HBM、机内互联仍由同一文件导航。`device-query` 单独回答具名实例、设备属性和启动实测，卡档按问题双向直达原数和单位。
- 24 个 `model-tensor-*` 页恰由两个量（`tensor.pipe` 与 `tensor.completion`）、六种 kind、两个 CTA group 形成。优先并成两份不同观测量的对照，分别约 84 KB 和 117 KB；各自按 kind、group、A 来源与 N 定位。如呈现较重，可保留主入口与按真实 kind 归并的一组具体数据文件。原著的发布模型、零值、占位、未登记、实测标签逐列搬运，不能给每个点添加“实机”身份。
- 35 个 `probe-compute-units-ext-*` 共 314,255 B。把 DFMA/DMUL/DADD、FP32 ALU、半精度、转换、特殊函数、位操作、载入等可比较族各并成技术条目。保留各探针依赖链/独立链、活动 warp、调度器、掩码、计数分母与失败条件。单页特大且问题明确可独立。11 个 `opcode-tcgen05-*` 则可按分配与释放、数据进出、MMA、提交与完成生命周期组织，不能混同不同完成条件。
- 对 `view-and-access-bindings`，先按布局/步幅、分块分区、地址与访问宽度、模板选择的实际判定分开。原文“调度、目标与后端”的单段跨第 991–2491 行，再按相应的已具名 primitive、trait、builder 或 operator 家族划分索引。`communication-source-inputs` 重复出现同名“通信端点、请求与连接”等 H3，必需看其实际函数、调用端点与输入，不能只按标题字符串归并。
- 对 `attention-and-gemm-dispatch` 等，保留在正文能直接回答的 backend、形状、scale、cache ABI 和写回分歧，把原始长表送到对应技术问题的数据附节。每份原文件的定性段落、表头、资料性质、单位、可执行引用和负结果都有落点。避免用“第 1–N 分册”、固定行数、hash、旧文件名或一证据行一页替代题名。

根 README 保留按手中问题直达具体条目的表，另列卡、测量、工具、五栈与源码目录。每个实际目录（含根、单子目录中间层、代码目录和数据子目录）生成随内容维护的 `README.md`。父页显式链接每个直接子目录的 `child/README.md`。叶页每个本层正文/代码/数据文件至少一行，能用 `rg` 查到 ID、主题、重要字面拼写和条件。单卡单页目录可只写一行。高频路径由上层页额外直达，不要求读者逐层钻入。大目录按真实问题分表，首屏保留选择条件和快捷锚。Markdown 链接使用相对文件路径及稳定显式片段，网络、站内搜索、JS 或目录列表均不作为阅读前提。

## 八条真实查询和 README 行的写法

表中编号和短文件名是排程样例。旧坐标均从基线实际页取得。最终目录索引应使用相同密度的条件、关键词和可点击的目标，正文链接位置由迁移表确定。

| 需解决的问题 | 条件及可搜索的原词 | 基线正文和直达锚 | 预计入口 |
|---|---|---|---|
| B300 单块能请求多少 shared | Moral SXM6 AC，`default`、`opt-in`、`per-SM`；49,152 / 232,448 / 233,472 B | `hardware/nvidia/B300_hardware_datasheet.md#execution-limits` → `device-query.md#details-execution-limits` | `E10001-b300.md#execution-limits` |
| 归约依赖延迟、持续吞吐分别取哪一组 | B300，`CREDUX.MAX.F32`，单 warp 依赖 31 cyc；QuACK SM103a r4 独立 1.70–1.71 warp-inst/clk/SM | `microbench/nvidia/B300/warp-collectives.md#credux-max-f32` | `E20001-warp-reductions.md#credux-max-f32` |
| 从一个 case 配准 Nsight 单次 launch | L20D，NCU 2025.4.1.0，`aka_capture_0`，`gpu__time_duration.sum`，ns 与 µs | `profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch` | `E40002-l20d-capture-windows.md#launch` |
| CUDA C++ 历史 MXFP4 的写回值 | 人工 M129 N128 K256，alpha、别名 C，16,512 个 BF16 分别 28/14/15 | `programming/cuda-cpp/b300-mxfp4-gemm.md#epilogue-oracle` | `E50001-mxfp4-epilogue.md#epilogue-oracle` |
| CuTe C++ 的 SFA/SFB 如何实际映射 | CUTLASS 例 89，M128 N256 K64 L1，UE4M3，VS16，物理 512/1,024 | `programming/cute-cpp/b300-blockscaled-gemm-layout.md#scale-layout` | `E60001-blockscaled-layout.md#scale-layout` |
| CuTe DSL 怎么独立构造正确性参考 | CUTLASS DSL 4.4.0，独立 A/B 和 scale，FP32 点积，旧 C，BF16 舍入 | `programming/cute-dsl/b300-blockscaled-gemm.md#reference-inputs` | `E70001-blockscaled-reference.md#reference-inputs` |
| PTX K96 的 scale 数 | `tcgen05.mma`，`block32` 与 `block16`，M×3/3×N 与 M×6/6×N | `programming/ptx/b300-blockscaled-mma.md#scale-vector` | `E80001-blockscaled-mma.md#scale-vector` |
| 同一函数的 SASS 位置如何配对 | 同一 `sm_103a` cubin、完整符号摘要、相对 PC、`UTCOMMA.BLOCK16` | `programming/sass/b300-blockscaled-mma.md#same-cubin` | `E90001-blockscaled-disassembly.md#same-cubin` |

另留公开 Moral 的 `2025.4.0.0/b300-bf16-gemm.md#one-launch` 和 CycleScope 2026.1.1.0 七套、500 个窗口的独立路线，使读者能判断报告版本。地址链同时列出 `void**` 随机单环、8 B 元素、`clock64` 与另一组 32 位索引环、CUDA event 的差异。三条路线可从卡、报告版本、指令或术语任一方向进入。

## 调用方和迁移权限

固定提交的 `git ls-tree -r --name-only` 确定 2,174 个仓内路径的范围。范围含所有主协议、工具、测试、根 README、`kernel_wiki`、`schema_wiki`、`report` 和 `pyproject.toml`。另查讨论索引、三个冻结讨论树和被忽略的运行材料。`rg` 在同版实树检索 `gpu[_ -]wiki`、所有 339 个非根旧相对路径和这些文件的 basename。前两项为零，第三项只命中 `schema_{design,optimize}/tools/runner.py:693` 为任务暂存的 `instructions.md`。不存在需要逐页扫改的宿主页名。仓库目录结构、每个 SHA 及对应搜索记录可在[固定范围与实测结果](opt01_a_facts.json)复核。

| 消费方和坐标 | 真正依赖 | 适配动作 |
|---|---|---|
| `README.md:57,161`、`DESIGN_SCHEMA.md:29`、`IMPLEMENT_SCHEMA.md:19,40`、`OPTIMIZE_SCHEMA.md:47` | 通过 Wiki 查硬件、相对代价、编程、采集，借 Sota 查实现/设计 | 保持概念入口。现有根 README 没有旧 GPU Wiki 实体链接。如项目需要呈现新导航，可在已有资料入口增加一个新 README 链接，再用成品相对路径验证。 |
| `schema_docs/0.common.md:93–103`、`schema_docs/2.contract.hardware_specification.md:62–72,114–119` | 每类单个 `repository@ref:path`；Hardware 必须为具体设备文件，编程四层跟随选定栈，Microbench/Profile 各一个入口 | 卡档是可读、可绑定的完整设备文件。普通入口可绑目录含 README 或一份真实文件。目录/卡名可以集体重命名。把片段留给 Markdown，从正式叶的文件名中省略 `#...`。 |
| `schema_template/tools/rules/hardware.py:9`、`declarations.py:27–37`、`values.py:249,285,493–568`、`text_policy.py:62`、`yaml_format.py:78` | 映射结构、单值、Stack.Template 配对、硬件文件；本地按给定 Git commit 的 tree 检查 blob/tree | 生产路径为通用参数，未硬编码 Wiki 页。需要新旧版本时按实际发布仓库与各自真实 revision 绑定，不对已固定的旧修订全局换字符串。外仓未在当前 checkout 时，校验器不会替 Agent 下载或核对该仓内容。 |
| `schema_template/starter.yaml:23`、18 个 `schema_wiki/.../root.yaml`、四份 Template 示例、Workflow vector_add、两份 fixture | 基线 26 份 YAML 合计 164 个 Wiki 叶，114 个 null、50 个尖括号、0 个已绑定。含 L20D 或 Triton 的占位语义各自独立 | 不把未知 Wiki、原始设备身份或语言替换成 B300/CUDA。`EXTRACT_SCHEMA.md` 与 `schema_extract/prompt/phases/01_contract.md` 的硬件占位流程继续有效。预期路径不等于活跃引用。 [逐叶记录](opt01_a_wiki_bindings.tsv) |
| `schema_template/tools/tests/test_schema.py:402,415`，`schema_{design,optimize}/tools/tests`，`schema_workflow/tools/tests/test_workflow.py:764–770` | 现有测试自建仓库、设备文件、目录、缺项；Workflow 把入口作为材料 | 不给这些测试加`gpu_wiki`的存在前提。若改宿主合同，应复跑这类既有用例。`schema_workflow/README.md:23` 明示不抓 Wiki；`schema_design/tools/runner.py:887–926` 的发现对象是 Kernel Wiki catalog 与 Schema Wiki，不是本库加载器。 |
| `schema_discussion/README.md:3,7`、`wiki_migration_20261203`、`gpu_wiki_supervision_20261203`、`gpu_wiki_supervisor_20261203` | 上次工作树的原文、tar、SHA、验收脚本；`r18_b_最终清单.py` 有 `assert len(paths)==340` | 这些坐标是历史记录，保留原文和修订。新结果由本次讨论目录保存，复用旧检查逻辑时改为检查新布局。被忽略的 `.schema_workflow/materials/bench-timing-semantics/source/atrex_bench/generate.py:58` 只有外部 clone 的注释。 |

反方向有实质依赖。Wiki 内 `KernelSchema` 五处、三页，`kernel_wiki` 39 处、11 页。历史 Nsight 的 Python 块由仓根调用 `git show <rev>:kernel_wiki/...`，应改成从显式指定的原报告目录读取 `0.csv`、`2.csv` 与 `result.json`。示例正文同时列这些输入的角色、期望字段、单位和校验，提供人工输入时独立标识其来历。历史 L20D 的来源树、原始位置可用“原算子包、固定修订、包内相对路径、受众”记录，避免正文要求读者有邻接 checkout。`kernel-optimization.md` 中 `gpu-wiki/kernel_wiki/records/...` 是另一上游固定 URL 的真实路径；`python-fixture-and-oracle-conditions.md` 的 `/tmp/libcxx...` 是上游命令参数。一概字符串替换会毁掉证据。在源身份与归并映射暂存记录中列明具体情形。

## 链接与代码附录

1. 从 R18 树先抽取每个文件的正文、完整 Markdown 表、围栏、`<details>`、引用定义、显式锚和真正渲染出来的链接。建立 `(旧页, 旧片段) → (新页, 新片段)`，另有无片段旧页的主入口。整表移动时连同输入、表头、来源、单位和状态词一起迁移。若拆表，检查拆后每段的上下文和行序。
2. 目标确定后，按链接在旧页的所有者解析相对路径，改成相对于新页的文件和片段。包括只含 `#fragment`、引用式链接、跨页锚、HTML `href`，以及将来代码附件的路径。文件合并导致同名锚冲突时，为其中一个选择有技术含义的限定词并在全图重写。保留原始来源 URL、Git blob 路径、源码/指令/查询键原文。无需发布旧路径跳转页。
3. 22 个实有代码围栏包含 Bash 8、C++ 7、Python 6、PTX 1。短命令紧邻操作上下文，保留 `CUDA/CuTe/PTX/SASS` 各层最小关键行。完整、可复用而需要复制运行的程序放 `code/` 或条目附近的一个代码子目录。为实际创建的目录写 README，列关联 E 号、文件、运行命令、输入、依赖版本、结果/单位、验证状态，并从正文直达源码。不要为每个文件加一层空目录。
4. 可直接利用例 89 的 `scale.cu`（SFA 512，SFB 1024）和同一符号/相对 PC 的 Python 解析器。程序接收显式输入路径。就地运行真实已有输入，人工 fixture 单列，缺 NCU/CUDA/设备的动作按实际可执行边界记载。教程命令用相对于当前示例的路径，ATH 等固定来源仍按原授权与原键查询。代码链接、同版输入的可用性和正文的具体结论需要各自查验。

## 四阶段、每阶段两轮

| 阶段/轮 | A | B | 主管验收点 |
|---|---|---|---|
| 1 / 01 盘点 | 用户提交、340 页以及仓内消费面 | 独立离线阅读、代码候选与演示 | R18 十六进制摘要、文件数量、范围、实际依赖与代码证据 |
| 1 / 02 冻结实施清单 | 原页/原片段归属、号段、合并/拆分与目录树 | 逐题复读样例，原材料/脚本输入、目录 README 样张和独立定位 | 每份原页有 owner、每个需迁移的链接有目标；主管一次锁定发布规则 |
| 2 / 03 条目主体 | 硬件、微测，细查 B300 的合并和观测类型 | Nsight 及五栈，先拆最大的实质问题，保留来源与表格 | 两个责任范围无文件并发写入，主号唯一，原锚坐标可追 |
| 2 / 04 内容交叉检查与修订 | 复读 B 的版本/行/实物对应，回修 A 的卡和测量 | 复读 A 的分母、装置与依赖链，回修 B 的重复标题与来源 | 每个原证据位置在新范围可解释；记录去重、修订与旧材料去向 |
| 3 / 05 附录和索引 | 硬件/微测脚本、对应层级 README | 剖析/编程脚本、对应层级 README | 至少通过可用的 CPU 输入/输出检查；可运行环境与受限输入分别注明 |
| 3 / 06 路径合流 | 统一映射驱动的内链重写，做根索引和脚本总入口 | 从发布副本验证 README、深链与代码路径并交叉核事实 | 每个实际目录 README、子目录和文件完整，正文无旧活动路径 |
| 4 / 07 独立验收 | 任意工作目录、无父库的全树渲染/链接/附件校验及回归 | 盲测上表八题，加两个不同 NCU 版本/另一厂商卡、核可达与答案 | 检查 70,506 个原坐标、340 个旧页入口和各自去向，记录新文档/链接实际分母 |
| 4 / 08 修正、终验 | 修复自己领域的问题，再跑对方失败用例 | 独立复核修正，留下确切未实测边界 | 同一发布快照下两份证据、根目录复制后可阅读、零死内链/重复文件内 ID；Git 提交由用户自行执行 |

R02 把无片段地址和每个显式 id 连同其归属交给后轮。最终离线校验图应包含 Markdown 与非 Markdown 代码资源；代码文件有实体，正文片段有真实定义，每级 README 有可循的入口。如规范整理导致局部 id 变化，保存对应表即可。盲测时记录题面、起点、实际点击、定位的原词/数值与证据类型，分别验证从根、从目录和由关键词/编号进入的路径。
