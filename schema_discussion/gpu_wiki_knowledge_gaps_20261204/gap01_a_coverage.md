# R1A 原库、基线与分片交接

## 已固定的范围

| 范围 | 本轮重新取得的事实 | 明细 |
| --- | --- | --- |
| 用户 Wiki | KernelSchema `main@dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2`，标题 refined wiki and dispatch。自工作树读出的长度/哈希、提交 blob 读取的哈希、旧R09冻结哈希逐路径全部相同。328个文件，205个 E 正文，其中硬件21、微测90、NCU16、五栈78，另有50 README、58 TSV、14个示例源码或输入、1许可证。R1初核与交接前的 Wiki 工作树差异均为空。 | [328个当前对象](gap01_a_wiki.tsv)，[可重复检查](gap01_a_snapshot.py) |
| H1 AKA 正式与发布版本 | 对 `https://github.com/alibaba/atrex-kernel-agent.git` 只读 `git ls-remote --symref origin HEAD refs/heads/main 'refs/tags/*'`。远端 HEAD→main、远端 main、本地 HEAD 和本地 origin/main 四者均为 `e09aea9a1c888171d188559398e9d9ebe5b9eadf`。远端最高 v0.4.1→`7a7e3c9ad0c828ec3c61a9467533f6aa546d3210`，该 commit 在本机对象库可读，本地并无同名 tag。v0.4.1 到 main 六次提交、47文件，其差异为2,642增/352删行；无 gpu-wiki、gitlink 或 profiling helper 变更。gpu-measurement 文档变更为 gateway 返回 observed.sources 与本地同版本源码查询方式；不是新 GPU 观测。 | `git -C ~/atrex-kernel-agent diff --name-status 7a7e3c9a e09aea9a`；[当前项目分片](gap01_a_shards.tsv) |
| AKA 父锁 | 对每个父 commit 的原生树遍历 160000，对照该版本自己的 .gitmodules 后逐子查，不接受 worktree HEAD 替代其父锁。一级25，其中23个 reference-projects、2个 gpu-wiki 第三方；含主仓共72挂载、65唯一 commit、71 gitlink、187,661个原生 blob 位置。现查与旧R18在 mount/pin/blob数/child锁数逐个一致。root 本身仅1,636 blobs、25子锁。28个挂载从原仓对象库读取，44个从既有隔离胶囊内同锁对象读取，没有改动用户 checkout。 | [每个父锁、对象来源、状态及许可定位](gap01_a_mounts.tsv) |
| 例外 | 原 checkout 27个挂载与 pin 一致（含根）；8个挂载 HEAD 不同且有变更，37个挂载没有自己的本地 checkout。8个分别涉及 DeepGEMM/fmt、FlyDSL/tvm-ffi 下的 dlpack/libbacktrace、LeetCUDA、cuLA 下 cutlass/flash-linear-attention、flash-attention 下 cutlass、hggc-samples。工作区检查跳过更深层 gitlink，仅陈述每个独立工作树在自己层的状态。所有锁都能从现有对象取到。核 root/子仓注册表无 dangling 声明；扫描原目录的额外 .git 未发现新挂载。 | [挂载差异](gap01_a_mounts.tsv) · [额外物理仓](gap01_a_unregistered.tsv) |
| 未登记、内嵌与历史 | 原生目录名模式 3rd/third_party/vendor/nv_internal 等重新走树，得到23个内嵌目录，对应23份旧账的子树 OID 全相同。跨仓同一 tree/blob 仍保留多个父来源，独立上游版本未知时使用父 commit+subtree。例：DeepGEMM `third-party/tilelang_ops` 与 KernelWiki PR-304 资料 3文件共享 `52f2590e…`；FlashInfer 内嵌 TensorRT-LLM 的多播指令头有独立 SPDX。未登记线索也包括未以依赖目录命名的图片、旧 docs 和源码中的 URL/测试替身。AKA 迁移前 `ebce3d754c46287d8008352c0a012b12f4f0651c:gpu-wiki/docs` 实有446个文件，现树硬件 records 31（含 index）、算子 records 852（含 index）。 | [内嵌树](gap01_a_embedded.tsv) · [重扫脚本](gap01_a_embedded.py) |
| 只存在引用或替身 | 例如 FlashInfer `0cb2bc9b:tests/test_artifacts.py:50,69–77,87` 的 sm100f cubin 名来自 mock HTML，配套 `flashinfer/artifacts.py:58–66` 是 remotely listed artifacts 解析器；名字可证明测试解析式，拿不到原件不能给 PC 或性能。KernelWiki 嵌入的 PR-29732 声称用 T4，但 Test Result 截断。接口、标签、工作预设及提供实测记录之间需逐项区别。 | [A04、A15](gap01_a_questions.tsv) |

## 读者问题与工单

[17 组逐题反查](gap01_a_questions.tsv)中，9 组新增候选（部分共用同一 E 的比较表），1 组确定的分支误清洗，1 组重复页面版本限定，1 组卡档识别证据有限，1 组需复读外援单卡规格并修残句，2 组同条件已答，2 组自报/支持标签尚无新增可发布的实测。真实图例提供五个此前没有具名本机入口的板卡 A40、L40、A2、Titan V、2080 Ti。可用一张比较页说明可读的相对性能，再按卡索引进入；卡数不等于需开设页面数。此处不将图读百分数升级为额定值。另以 H100 SXM5 700W 的两张版本对照图说明分母。关于 A100-SXM4-40GB 的 NCCL 资料只证明文档示例标注，本轮没取得该形态的实测日志。

新例包括真实实例化的 B300 1SM 与 2SM 的独立 AB/SF 级数、期望事务字节、QuACK 单测实际申请 SMEM 与 grid 范围、被“所有 slice 拒绝”遮去的早返回、sm_103/90 上同一个 FP16x8 多播载入与存储 SASS、NCU 对比把缺值算 +8 并吞掉重复键、同一PC源行/SASS分别计8与3。当前编程与 NCU 页虽有落点，独立读者无法从原条件得到这些结果。[实编和可控输入](gap01_a_probe.md)

## R2/R3 可执行的全量分片

[742个原生顶层分片](gap01_a_shards.tsv)覆盖全部72挂载，逐行分片主键是 `mount, pin, native_top`，blob 位置列相加回到187,661。对同一个 pin 只展开一次内容、回填所有挂载。文件存在属于发现边界，问题与实物可答性是另一张表。R2按以下方法在各自固定宿主路径用 `git ls-tree -r <pin>`、`git show <pin>:<path>` 取原物；遇到嵌入树直接用其父锁；数量以重复对象与逻辑“问题＋条件”分别计数。候选行带 `源版本/定位、对象、输入、输出、E#锚、处置、许可、负责人`。每个交接必须给未检分片和未获取原件的理由。

| 扫描队列 | A、B 的主责和交接 | 出口判法 |
| --- | --- | --- |
| 所有65个 pin 的设备和原始测量材料 | A 从每个 native_top 查 README、docs、PDF/PNG/SVG、notebook 实际输出、设备属性、环境、原始时间列、日志和报告。有具体设备输出或对照图时必核图像/表本体。A 已对多类文本做一次 SKU 关键词筛查，44条命中只作入口，不能代替图读。 | 优先创立有条件的读者卡问题；仅有兼容表/模型名保留 A03/A04/A15 类处置。本轮按对象发现同版本系列中的8种 CUTLASS 性能图物，直读其中5张；后续需核其余图及题意。对源码中格式为 C++/Python 的具名实机样例补扫。 |
| B300 指令、缓存、数据搬运和 CTA 资源 | A 用内部实验/机器结果和 H1 QuACK 的源行绑定发射率、延迟、实际请求路径、访存跨度/独立链/warp/时钟/批次；B 对 CUTLASS 例89/90、SM103 18份单测、CuTe DSL、FlashInfer、未登记 NV 内核核对实际实例、模板守卫、操作数、生成物与 SASS。 | 主机静态值与计时分两类。跨条件的重要对照（如独立SF缓冲与AB缓冲、整卡HBM及barrier计数字节）有各自问题与E。 |
| 其他卡/平台、五栈、诊断和 docs 里的技术债 | A 从剩余内部资料找硬件或微测。B 逐库看 tests/examples/tools/headers 中的证据、版本与文档对应，优先定位错误处置、实际可触发的条件、NCU 数据重放和归属。CUDA 语言边界只准五栈。每个原生顶层至少审一次是否能产出上述问题。 | 无关构建、第三方格式/序列化不列为GPU知识；相同条件的问答可合并，但回答不充分仍列缺；不以 AST 或文件数量代替覆盖。 |
| 根知识及历史446项、23个未登记内嵌树 | A 检历史卡档和记载数值、JSON 清洗前正文与现卡页。B 反查历史报告、实现/脚注、子树源码自己的许可；对于文件名相同但父版本不同的 CUTLASS 分别取物。核 `csrc/nv_internal` 独立许可和 `flashinfer/artifacts.py`、MANIFEST、patch 中的外部对象是否在本地固定树。 | 已有落点依旧解一道原始问题；摘要丢失完整限定或输入/返回是实质差距。外链/测试替身只作为线索；原件、许可、可比性各自裁定。 |
| R3 合并和优先级 | 每个 `mount+native_top` 带有效问题与新/同义/异版/错误/无用/缺件/权属等处置。A按用户问题消重，B用离线Wiki作答、追原件。图可合并为同一比较域，保留原卡/工况与版本栏。 | R4 优先有效卡/访存/微测，R5 五栈和 NCU。R6 彻查剩余分片与数据键。仅没有内部可用答案的 B300 问题进入 R7；按 [三阶段九轮计划](三阶段九轮计划.md) 回写并修后再验。 |

本轮没有把自报 SOTA、gitlink 个数、数千模板/AST 或移植时已压缩的 checksum 计入新增知识。R1没有校读本轮新外部资料；最高 release ref 的6次提交差别属于内部来源边界。R1扫描真实缺失的技术维度，尚未逐项覆盖每条源码的度量/输入条件，那是 R2/R3 的交接。
