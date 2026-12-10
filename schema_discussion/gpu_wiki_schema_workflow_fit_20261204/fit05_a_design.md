# R5 读者 A 的 Design 工作纸与实收

给定的输入选中 FA4 prefill 的 `root`。我在仓外三节点副本中将 root 递增至 v9，给 K、V 四槽环增加了具体的代际等待要求。隔离读者先收到工作纸、合同和原始计量摘件。当时我尚未打开本轮讨论或前几轮方案。[原始设计](../../schema_template/examples/fa4_prefill/root.yaml) · [选路条件](../../schema_template/examples/fa4_prefill/dispatch.yaml)

## 首次路线和冻结

1. 从仓根 `pwd`、`ls -a` 与 `rg --files -g AGENTS.md` 起，阅读首页、角色入口及仓库说明。首页“独立 Design / Implement / Optimize / Workflow”中首次见到“准备者可按具体问题选取适用原文并交付小文件”，既有独立 Design 入口和 Design 方法第 1 节都指向同一准备说明。角色方法允许沿给定 root 接续。读案例 README、dispatch 与 root，复查 DOC6 和模板修订、版本、检查、交付规则。[Design 方法](../../DESIGN_SCHEMA.md#1-接收-contract建立设计起点) · [实际选材入口](../../schema_design/README.md#从-gpu-wiki-准备普通资料)
2. GPU Wiki 首页进入 NVIDIA 卡目录和 CuTe DSL 目录。卡目录只找到 L20 等近似型号，不能用来推断 L20D 的资源。按问题切换到编程目录，比较 E70003 搬运完成、E70008 attention 语义与 E70013 槽重用。选通用适用 SM103/CuTe 的 E70013。固定提交表达 R 个 stage 的推进，例子只有两个 stage。当前目标为四槽，SDK 精确调用及编译仍要按 4.6.1 核验。[卡目录](../../gpu_wiki/hardware/nvidia/README.md) · [CuTe DSL 环形流水](../../gpu_wiki/programming/cute-dsl/E70013-warp-specialized-pipeline-stages.md#ring-phases)
3. 工具采集入口直接找到 L20D、NCU 2025.4.1.0 的 E40002。正式 README 演示 case 0。自然首个障碍是同一算子名下不同 case 有不同几何与 launch 数。用固定 blob 的复合键自行取 case 2。在同一提交重新看 E70013 和 E40002 的行号。没有从前轮报告取 E 号或答案。[采集口径](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch)
4. 临时工作目录 `/tmp/fit05_design_reader.HfNSDz`。首读及命令为 `baseline/first-route.md`，建包实参为 `baseline/build.py`，修改为 `baseline/worksheet.diff`。交接目录 `handoff/` 只含 `task.md`、`notes.md`、独立 `wiki.json` 和完整 `schema/*.yaml`。交接前分别冻结两个逐文件清单，`handoff.sha256` 自身 SHA-256 为 `e2bf91ae4d9eaffe20b02083f6dd23bc70008a22ac907b988941a9e6e43fbfec`，`baseline.sha256` 为 `cefcf63109b8474324cb544f98676318b826cf2f268a70474cca02e194c6d3b6`。只向接手者发送 handoff 路径。此后才查阅实施计划与生产变更。
5. 复现摘录时使用下列命令。完整原件保存在私人 baseline。交接件用 Python 标准库 csv 保留表中除 `capture_sums_ns`、`median_us` 外的全部列，注明这是原表选列。文件中同时记载原表、原表头、原行及双行投影的 SHA-256。代码事实仅用公共固定案例交叉核实，未把原 kernel 塞进 Coder 工作窗。

```sh
pin=dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2
w=/tmp/fit05_design_reader.HfNSDz
p=gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0
r=gpu_wiki/programming/cute-dsl/E70013-warp-specialized-pipeline-stages.md
m=$p/E40002-l20d-capture-medians.md
t=$p/E40002-l20d-capture-times.tsv
git show "$pin:$t" | rg -n '^fmha_fp8\s+2\s'
python3 -B schema_workflow/tools/wiki_excerpt.py --ref "$pin" \
  --lines "$r" 1 5 --lines "$r" 9 11 --lines "$r" 19 23 \
  --lines "$m" 1 7 --lines "$m" 55 59 \
  --lines "$t" 1 1 --lines "$t" 24 24 --out "$w/baseline/reproduce.json"
```

## 拿到的设计和数据

`total_q=96`，最大 K 为 512，`W=ceil(K/128)=4` 阻止切分。B=3 允许 flatten，小批次的 `C=3*ceil(96/16)=18` 未到 74 个 pair slot 的四波门槛，走 compact static、dual K/V。保留已有分工、数学和两侧 TMA contribution。把以下条件写在 root 最后一条 `REALIZATION.Require`，指向 `MAIN.Storage.keyring` 与 `MAIN.Storage.valuering`。两个流各管本流的 full/empty phase。每前进四个 channel-half 槽，期待的 phase 翻转。同一 d、n+2 复用 n 的 `(2*n+d)%4` 槽。K 的上代等待 QK 完成归还，V 的上代等待 PV 完成归还。leading CTA 的 MMA 按本代 TMA ready 读数。在 n=0,d=0 到 n=2,d=0 间可直接追到槽 0 的回绕。此处要求的是代际协议，E70013 示例里的 R=2 没有进入 schema 作为参数。固定案例源码中的独立两份 PipelineTmaUmma 与对应 QK/PV handles 提供了对照。[流水原文](../../gpu_wiki/programming/cute-dsl/E70013-warp-specialized-pipeline-stages.md#stages) · [固定案例入口](../../schema_template/examples/fa4_prefill/README.md)

默认 `/usr/local/bin/python3` 缺 PyYAML，首个检查为退出 2。改用已有 `/opt/venv/python3.13.12/bin/python3`，只读预览因 Item 列表排版返回 1，只规范化临时副本。随后 read-only 整目录检查通过。用案例 README 四轮、单工作、rescale=1 的参数做有限图检查，为 194 actions、700 edges、29 boundary skips、无环。只有 root 版本与上述 Require 的 diff。Contract 区原文字节 SHA 为 `4a714b9f01ad30a183d626f20602947b5f8cfa66662845c2090d7136d20cc4b0`，两个版本相同。pending 叶和 Golden_reference 均保留。dispatch 及其余两个节点逐字节相同。[模板检查与边界](../../schema_template/README.md#4-检查与处理反馈)

交接件只有 5,441 B，SHA-256 为 `159c8d397aef7c0683bb08ddd23f91d05114bfc888808ff64ec2e1e6237b17d1`。E70013、E40002 正文和 TSV 的每个原件/原行均从 Git blob 重取核验。TSV 文件为 `6f6969b87f5a60bac62143637ef59e007ff67841a9d265a6073d3377bcb1deec`，原行 24 为 `07af131c3632377f87de0fdfcd0a65e154b7ef489f0db38a464655920f114b8d`，保留原始列的投影为 `8955a5db9050e14c8cbbfc39e48bbdd609592c03eb5201d6ebfb4ae7786309d2`。两次预热，窗外恢复输入、驱逐 256 MiB，NCU cache-control all。每窗内的两次 launch 各取 GPU duration，相加后五窗为 **34,368、32,320、31,904、31,360、32,000 ns**，中位数 **32.000 µs**。五窗不等于对十个 launch 取中位。[原 TSV](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv)

历史 case 同为 16/1 头、D256、page64、causal、FP8、window_left=-1、无 sink。B=8，八个 Q 各长 1，KV 为 4097/8193/16385/32769 两遍，返回 LSE。当前 B=3 的 Q 和 KV 不同，应该写入并返回别名 BF16 out，只允许 out 的可观测修改，workspace 为 scratch。历史输入标 normal。当前 Contract 未保证此分布。正确性须按当前固定参考和两项容差检查，包括 alias。性能计量须按本 Task 的完整 standalone callable，另列当前 NCU 选出的 kernel 窗。历史行没给本候选数据、目标工具链实际生成指令或主机端开销。

## 冻结后查生产入口

对工作树已修改的 E70003，固定提交中 “producer 与 consumer 各自何时推进 index 和 phase” 位于第 89 行，工作树位于第 98 行。实际 CLI 两次选取对应正文，固定来源以 commit 记，工作树以 `worktree:相对名` 及字节摘要记（整件分别为 `e32b1431002a8c4dbe6a898f489cabec2c450395e298f622d4b6e7df8640231e`、`d7e2d5974a0afdcf59e6c7cb6a002d7b9909439b3f64b2ca1cf3eb34a7710d08`）。对仓内真实未跟踪 E10029 页，worktree 模式收 SHA `77f92c344c32001400763de88a61834a66fa4b864874d3cce8d84ef2db0936e3`。指定固定提交返回 2，该修订中无此文件。Design 的 host provenance 对上述两者分别给 `different_bytes` 和 `absent_from_commit`。仓外 worktree 摘件本身也不构成 commit 绑定。角色在 notes 可用 E 号、锚、行段、SHA。正式 DOC2 叶按任务方批准的单个 `repository@ref:path`，浏览用的 `#ring-phases` 及工作树摘要各有自己的位置。root 原入口保持 pending。[DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [作者提示](../../schema_design/prompt/design.md)

同一附件在实际 Implement `snapshot_reference` 的映射 SHA 为 `ea6dccc2fc8d1caa86d23c321ad81ea2c0c976adda6e024f5cd363e5094269a4`。另用支持的 vector_add 的固定 Task/schema/eval 走 Design 写作请求（到首次模型调用前）、Implement initialize/prompt、Optimize 的 `collect_references`，读取实际 manifest 与正文。四个试件的显式收件数如下。所有非空件三端 SHA 都和各自输入相等。单测 Python Model/Triton 栈守卫时，用 vector_add 的完整 eval 仅供穿过无关结构检查，把 FA4 schema 给实际 `initialize`，得到 `needs_input: Schema implementation stack cannot be expressed by this Python Model/Triton adapter`。该混合控制未进入 coder、评测或计时，不作为 FA4 的 eval 包。[Implement 宿主](../../schema_implement/implement_kernel.py) · [Optimize 收件](../../schema_optimize/tools/runner.py)

| 显式资料 | Design / Implement / Optimize 收件 | Design 全部固定文件 |
| --- | --- | --- |
| 无 | 0 / 0 / 0 | 58 |
| 原有 Triton 3.7.1 语言 JSON | 1 / 1 / 1 | 59 |
| 自足手写 ABI JSON | 1 / 1 / 1 | 59 |
| 本次独立工作纸的 Wiki JSON | 1 / 1 / 1 | 59 |

R5 发现，修前 Implement 的真实 coder 窗对全部资料写 “Match their device, stack or capture version, workload and units”，Optimize 也对任何 passage/table 无条件要求 measurement window。正常 Triton 语言文档和手写 ABI 资料没有这种计量对象。已由作者调整两个角色提示和 Optimize 方法，按判断分别核对原语版本/调用形式、布局 shape/stride、硬件配置，比较实测值时才核工作量、指标、单位及采集窗。修后用上表四组生成全新 Implement 实际请求、带空 cases 和 job=null 的 CPU 夹具反馈，以及直达第一次模型调用前的 Optimize 实际请求。两端实收仍为 0/1/1/1，当前条件句及方法正文进入实际工作窗。未调用模型、SDK、设备或网络。修前生产窗在 `post/{language,handwritten,no-reference,fit-worksheet}`，修后在 `post/after-{none,language,handwritten,case2}`。[Implement 提示](../../schema_implement/prompt/implement.md) · [Optimize 方法](../../OPTIMIZE_SCHEMA.md#1-接手设计判断反馈) · [Optimize 提示](../../schema_optimize/prompt/optimize.md)

修前另一项来源反例发生在 fork 上。摘录工具固定提交分支硬编码 `KernelSchema@{commit}:{name}`，每次只核本地 blob，未核这一仓库标识。正式模板规定短名 KernelSchema 只匹配 GitHub 的 bcacdwk/KernelSchema。实际调用模板的仓库识别函数，上游 origin 得 True，同名示例 fork 得 False，无 origin 也得 False。这次在可确认的上游 checkout 交付的附件已逐件核对。在 fork 自有提交上套该短名会把提交归错仓库。已交作者修复。**待修回测**为同文件的上游、同名 fork 和无 origin 三种提交来源，以及工作树无固定提交和普通资料可用性的回归。本项用例不要求联网确定远端是否已发布提交。[修前定位点所在脚本](../../schema_workflow/tools/wiki_excerpt.py) · [模板仓库标识规则](../../schema_template/README.md#4-检查与处理反馈)

截至本次片段结束，两项修后复验状态分别是普通语言/硬件/测量适用条件已通过真实请求复测，fork 来源身份待作者修后重跑。原始读者工作纸、证据包和 SHA 保持冻结。

## 最终签收

上述两个首读问题均已修复并独立复验。初始工作纸、接手说明和原始答复继续取自第一次冻结包。最终检查位于独立目录 `/tmp/fit05_a_final.oDPQZU`。`frozen.log` 对首次的两个清单逐项检查通过。[选材命令与来源表示](../../schema_design/README.md#从-gpu-wiki-准备普通资料)

**实际重做 FA4 交接。** 直接执行正式 README 的 shell 例子得到 case 0，中位数仍为 20.832 µs，示例新附件 SHA 为 `9174be399a7f6e19d17514f920c87ff7f61799ced7f7382e165536fc9d3d054a`。另在全新目录以首读时冻结的同一建包程序重做同样的 E70013、E40002 和 case 2 原始计量选列。最终 `rebuilt/handoff/wiki.json` 为 **5,402 B**，SHA-256 为 `80df1fc6a1c69ec29fcac3eff0b7618ef958cd575c0a1d2ee6f48a9830aeabe7`。旧包为 5,441 B，差额正是三条 `original` 去掉的 `KernelSchema@`。其余 JSON 数据完全相同，原文、行号、表头、十个原值和 SHA 均已和固定 Git blob 独立核对。五窗及 32.000 µs 的历史中位一致。所有四份 YAML 均与首轮冻结字节相同，root SHA 为 `29a052821a46ea39cb8f866aefecbe259b99e83ec1394ab190dcb3e5a1b152ff`。该节点仍保留原 Contract/Wiki pending，再次通过整目录与四轮有限图检查。[原表](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv) · [模板检查](../../schema_template/README.md#4-检查与处理反馈)

**独立复验 fork-only 提交。** 在已有仓外临时 Git 夹具只读运行与最终工具逐字节相同的真实 CLI，各自摘取无 origin、同名 fork、具官方 origin 三个不同的 HEAD。fork 的 `667c0b2e034fdfdfd088b87ca1e4739b07646bb2` 在真实上游 checkout 及同批官方 origin 夹具中均查无本地 commit 对象。每个附件的 `original` 都精确等于相应的完整 commit 与仓内文件名，逐行原文及 SHA 回读相符。输出不带仓库短名或 remote URL。三个不同工作树的当前改动均以 `worktree:行 [x].tsv` 固定原字节。仓库内真实未跟踪的 E10029 原文也能作为普通资料，经工作树模式摘取，最终附件 SHA 为 `5f800f8e6fc712d0780dec53d8914ea7268cf2ec980cbf8023388abf216c3711`。[摘取实现](../../schema_workflow/tools/wiki_excerpt.py)

**隔离作者实际看见的材料。** 独立复读原作者生成的十份完整 Design/Optimize `request.txt` 与 manifest 后，又从原资料重新创建九组新 Design、Implement、Optimize 窗口，各自核正文、逐文件摘要与原位置。Design 和 Optimize 在第一次模型调用前截取真实请求。Implement 走实际 initialize/prompt，所有组都使用受支持的 vector_add 数据与固定的 CPU 反馈夹具。三端都能收同名 fork、无 origin、具官方 origin、普通仓名、现有正式语言文件、新版/旧版 FA4 附件以及工作树摘件。每组各 1 件。无资料组各 0 件。[Design 宿主](../../schema_design/tools/runner.py) · [Implement 宿主](../../schema_implement/implement_kernel.py) · [Optimize 宿主](../../schema_optimize/tools/runner.py)

- 现有正式 Triton 语言文件和两种名称可定位的夹具得到 `verified` 和相应 `repository@commit:path`。同名 fork 与无 origin 夹具得到 `unusable_repository_identity`，都有本地 commit、path、blob 以及可读正文，记录没有 `repository` 或 `locator`。同名、相同文件内容都未使命名无据的材料获得上游署名。
- 一个实测细节是本机 `/tmp` 有不完整的 `.git` 标记，仓外生成的独立 JSON 的 host Git status 为 `unavailable`。我的首轮复验断言只考虑了 `not_in_repository`，因此中止。我检查了实际 manifest 后，按“该文件无可用的仓库定位，但快照的来源字节可核对”重新断言，再跑九组均通过。资料件内固定 Git 原件或 worktree 字节的身份与 host 对 JSON 容器的判定可以分别阅读。
- 角色提示现在说明何时可用仓库 locator，何时仅拥有本地匹配的字节。DOC2 仍按任务确认的绑定填写。API/布局资料可按相关的栈、调用形式或形状解释，采集单位与窗只在比较实测值时要求。临时包的来源身份和历史采样都没有进入本版 FA4 的实测反馈。[Design 提示](../../schema_design/prompt/design.md) · [Optimize 提示](../../schema_optimize/prompt/optimize.md) · [DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式)

最终证据清单 `/tmp/fit05_a_final.oDPQZU/final.sha256` 覆盖 70 项，其自身 SHA-256 为 `ff19efefa91d65b4f030260743d4b963da96c274e005ac035d59f57813cd7199`，逐项校验通过。复验限于本地 Git/字节及实际 CPU 作者工作窗，未验证远端提交发布状态、CuTe 4.6.1 编译、GPU 输出和本候选速度。
