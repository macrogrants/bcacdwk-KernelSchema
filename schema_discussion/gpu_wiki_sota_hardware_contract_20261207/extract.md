# Extract P1 的设备与实现栈取证

新建提取运行沿已有入口工作。`--source` 使用描述文件中的 `scope` 数组，可列出所选目录内的任务约定、设备说明与作业记录。Runner 将这些文件、候选入口、host 与本次来源目录冻结到 source_root。两个角色另有本次冻结的 DOC2，其中给出了已确认 B300 的 SM103、TMA、TMEM 与配对 UMMA 示例。Wiki 目录菜单提示有哪些资料入口，菜单本身不能确认某题实际设备。若另一个型号需要详细卡档，可将已有匹配材料随 scope 提供。[来源解析](../../schema_extract/tools/inputs.py) · [材料装配](../../schema_extract/tools/prompts.py) · [Supervisor 手册](../../schema_extract/README.md)

`--id` 本就固定所选题整包，包含实际存在的 candidate、host、精度材料、选择清单和作业报告。本次另收录小文件 `kernel_wiki/IMPORT.json`，要求 catalog 的批次、所选路径与导入记录自己的 batch 一致。缺失、不可解析或无关的可选导入记录不参与选择。当前 18 题均在其声明的 AKA 批次内，hardware_label 为 L20D (B300)。本地自定义来源另依自己的固定 scope / 实物证据。已批准运行继续绑定原 source / rules / checkpoint；新来源或新语义由新 run 使用。[18 题的生产入口与材料对照](extract_catalog.json)

按实际 `resolve_request` 产生的清单逐题核对候选文件的 SHA-256。12 题的 SELECTION.candidate_files / candidate_tree 与 ncu/result.json 中的 source_files / formal_candidate_tree 一致，environment.nvcc 记载 V13.1.115。4 题的 ACCEPTANCE.source_bridges.paired 与所选文件逐一比较 delivery / measured SHA-256，相同作业的 jobs.paired.nvcc 记载相同版本。KDA raw 与 sparse paged latent 混合精度题能核对当前候选文件和 CUDA 构建入口，其包内记录没有这次 nvcc 的版本回显，填 nvcc。对应的当前真实交付已用普通 Template CLI 完整验证。[包内字段与作业](extract_catalog.json) · [22 根的实际改动与 CLI 检查](data.md)

## 写作、独立审阅与维护

P1 允许从固定来源登记 Device、Architecture、Execution、整张具名 Feature、Stack.Language、Stack.Toolchain、原有条件化的 Stack.Template 和 Wiki。角色逐项区分任务已确认的选择、绑定本候选的实物记录、卡上公共能力和实现实际选路。Python 包装内嵌 CUDA 时，Language 来自设备端 CUDA C++；CuTe DSL 则沿实际计算体与 cute.compile 取证。任务已选栈遇到相反材料时，角色定位双方来源并交任务方裁定。缺型号不从 sm 目标、菜单目录或相邻题借用；有编译器名时直接填名，版本缺口写进回执。Sota 保留两库根，META_DATA.Source 与 Golden_reference.Source 继续按实际入口绑定。[P1 角色页](../../schema_extract/prompt/phases/01_contract.md)

阶段仍走只读的 skip-hardware 检查和 P1 局部检查。P1 按冻结的 DOC2 校验已填硬件结构、文本预算、Wiki 根、目录和配对模板。精确的 starter 空项列入 `hardware_gaps`，使双方可以对照原件解释实际缺项，有材料的遗漏应退修。非空代码或目录本身不能自动证明其语义，型号、候选、作业与版本的对应关系由独立 reviewer 查证。[检查实现](../../schema_extract/tools/artifacts.py) · [独立审阅](../../schema_extract/REVIEW.md)

只有当前 P1 写共享 Contract。后续阶段的字段保护和已审 raw 合并继续执行。维护仍需显式字段范围；可以指定整张 Feature 或 `CONTRACT.Hardware_specification.Feature.tcgen05.mma`，后者只授权一个含点的平面键。新规则对 Execution 的具名单项采用相同解释；旧规则保留原有维护路径解释。相邻键、新增 Stack 同级、标量下嵌对象和超出原维护上限的退修均受限。程序以冻结 DOC2 同次引入的 `rules.hardware.SOTA_ROOTS` 识别新语义；旧代仅开放该代原有写集。检查 executor 修复时还发现旧 checkpoint 重验缺少既有 `hardware_fields` 参数，已从本次原 rules_lock 传入对应权限。[维护范围](../../schema_extract/tools/maintenance.py) · [旧 checkpoint 复验](../../schema_extract/tools/executor_repairs.py)

## 离线回归

生产解析器、来源冻结、角色材料、提案、只读检查、批准和合入均通过正常入口执行，角色的回答用固定脚本产生。回执记录运行 ID、角色/会话范围、决定、固定来源证据与最后的 Contract。全过程在临时状态目录运行，仅使用本地文件与 CPU。[运行记录](extract_runs.json)

- 实际调用 `extract --id gdn_conv_mtp_bf16_state_bf16 --queue`，从正式 CLI 建立和冻结该题。脚本化 writer 与独立 reviewer 均引用同一候选树、逐文件摘要、内嵌 CUDA 计算体、load_inline 和该 NCU 作业的 nvcc 输出。P1 批准并合入 SM103、CUDA C++、nvcc 13.1.115，测试在 P2 前停止。[CLI 回执与原文摘录](extract_cli.json)
- 真实 `--id kda_raw_prefill_state_bf16` 从当前 catalog 取整包，P1 登记 B300、SM103、含 TMA/配对 UMMA 的 Feature、CUDA C++ 与 nvcc。两个所选节点经 P2 至 P5，P6 首次独立检查通过并发布。最终根保留已审整个硬件区，派生节点仍使用唯一的根 Contract。[端到端用例](../../schema_extract/tools/tests/test_stage_flow.py)
- 合成 `--source` 将明确的 B300 约定与同候选编译记录列为 scope 附件。Python 主机实际绑定内嵌 CUDA C++ 与独立 CuTe C++，构建记录含源码 SHA-256、nvcc 13.1.115 与不同的 torch_cuda 标签。冻结后修改原 scope，writer 和独立 reviewer 仍见原文件；两者 P1 完成/批准后再对单个带点 Feature 做维护修补与 verify。普通 source 与 Golden 仍各自绑定。[scope、维护与角色用例](../../schema_extract/tools/tests/test_prompt_materials.py)
- 另一个 `--source` 指定编译目标 sm_103a 和 CuTe DSL 编译包。第一次 writer 漏填栈，脚本化 reviewer 引用固定计算体退修；补齐 CuTe DSL 与 4.6.1 自带工具链后批准，仍保留实际设备、架构、Feature 的缺件。可移植 Python 标量实现另验完整 P1，未提供具体设备、执行层级、卡档或编译器时也能推进。[缺件与退修用例](../../schema_extract/tools/tests/test_prompt_materials.py)
- 新写集正例、旧规则写集、P2 后续冻结、带点维护键、旁路修改、越权嵌套、超长摘要和原子拒绝在阶段权限与产物用例中覆盖。未给设备的提取阶段允许保有硬件空项；完整普通 Plan 的验收另依通常的 Template 规则。[产物与权限用例](../../schema_extract/tools/tests/test_artifact_transactions.py)

阶段与输入、角色资料、来源缺口、协议等 55 项、134 个子测通过；维护回执/轮询 11 项、2 个子测通过；冻结执行器修复及快照 15 项、3 个子测通过。末次复跑字段/输入 33 项、56 个子测，角色材料 9 项、4 个子测，已保存稿的越权重验 1 项，均通过。[测试命令与退出结果](extract_checks.json)
