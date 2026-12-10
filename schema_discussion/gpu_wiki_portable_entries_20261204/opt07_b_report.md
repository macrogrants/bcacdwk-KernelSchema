# R07 宿主消费、合同与离线阅读

KernelSchema 根 README 原先在第 57 行解释 wiki / microbench，读者点不到本仓 GPU 资料。该行现在直接链接 `gpu_wiki/README.md`。这是本轮唯一宿主改动。正式 Wiki 由 A 安装；独立重算的 327 项路径、字节数、SHA-256 清单与 A 的最终清单逐字相同，清单 SHA-256 为 `a955a16c906aa0113fdd28f3179e6ad3501d723b72019eae0a3ef9f1ae617881`。用户已有的 schema_template/README.md、tools/rules/values.py、tools/tests/test_schema.py 按工作树现值进入集成测试，没修改这三份文件。提交仍由用户掌握。[仓库阅读入口](../../README.md) · [独立清单](opt07_b_installed.tsv) · [A 最终清单](opt07_a_final_sha256.tsv)

## 谁实际读取哪份材料

固定提交 `8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af` 有 340 个旧 Wiki 文件、31 个非根目录。整仓导出保留历史讨论与算子快照。宿主范围的 2,174 个路径含现行规范、代码、测试、示例、报告与内置算子等，另有 8,592 项已跟踪的历史讨论，其中两项为历史符号链接。扫描可读文本及链接目标，按旧全路径（含省略扩展名）、裸文件名、目录实词、Wiki 及平台名称检索，处理大小写、斜杠、编码斜杠、下划线与短横线、引号拆开的 join 组件、Markdown/HTML 文件名。通用目录词再以功能入口判读。[分范围计数](opt07_b_consumers.json) · [宿主命中行](opt07_b_consumer_hits.tsv) · [扫描方法](opt07_b_consumers.py)

| 对象 | 实读结果 |
| --- | --- |
| 根导航、Design、Optimize、Workflow | 宿主区旧限定文件路径和多级目录各 0 个。两个裸文件名均为 runner 把当前调用的提示写入 run 目录下的 `instructions.md`。Design 查 `kernel_wiki/catalog.json` 与 `schema_wiki` 近邻，再按匹配题取得本仓算子 README。用户也可用既有 `--reference` 提供技术资料。根 README 的 GPU Wiki 是新增的实际阅读入口。 |
| 发布的合同、模板和例题 | 现有模板里 L20D/SM103 等 Wiki 的 `pending` 标注具有自身语义，没有改成推断的硬件资料。Sota.Kernel 和 Sota.Schema 仍能落本仓算子与 Schema 索引。 |
| 已导入算子、归档研发及历史链接 | `kernel_wiki/tools/catalog.py list --origin AKA --json` 在只带本仓的导出中查出 20 项；`show fmha_bf16` 返回同一来源。它筛的是本地条目的作者来源。历史讨论、研究论文、冻结生成器广泛提到 AKA、ATH、GPU Wiki 或旧路径。被忽略的 `.schema_workflow/materials/bench-timing-semantics/source/atrex_bench/generate.py:58` 还有可克隆旧 wiki 的注释，是存档的上游 Bench 源码，用于追溯其计时语义。 |
| 远端服务 | Implement 的 Agate 评测走可选 extra `atrex-gateway-client`、正式 SDK、服务认证与真实设备。测试运行的是仓内 CLI 帮助、合同及文档读取路径；没有提交远端评测。本地 Wiki 的问答、查表、标准 Python 入口各自在隔离导出中完成。 |

现有 Git 树的 9 个字段由正在使用的 `local_repository_errors` 与 `git cat-file -t` 分别核对。例如 `KernelSchema@8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af:gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md` 是单卡文件；同一修订的 `gpu_wiki/programming/ptx`、`gpu_wiki/microbench/nvidia/B300` 是目录，`gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md` 是文章。用已存在的 NVIDIA 目录充作 Hardware、用缺失的文章充作 Profile，实际诊断分别拒绝目录和缺失路径。新 B300 卡档送入旧提交检查也确实失败。工作树中新落点见下表；未来发布 SHA 待用户提交后可传给相同脚本，再核真实 Git 树。[9 个实绑、反例和新落点](opt07_b_contracts.json) · [只读合同复验](opt07_b_contracts.py)

| 合同字段 | 本轮安装目标 |
| --- | --- |
| Wiki.Hardware | `gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md` |
| Wiki.Programming.Virtual_ISA | `gpu_wiki/programming/ptx` |
| Wiki.Microbench | `gpu_wiki/microbench/nvidia/b300` |
| Wiki.Profile | `gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md` |

## 两种导出与示例实跑

分别使用 `/下载 副本/KernelSchema` 与 `/仅 Wiki/gpu_wiki`。前者从 Git 只读归档取出整个基线工作树，替换正式 Wiki、根 README 和三份用户现有文件。后者只放正式 Wiki。两者的父目录内各只有该导出件。进程在不同 chroot 与 Linux 新网络命名空间内运行，没有 `.git`、原 home、兄弟仓或原临时证据目录。连接文档保留的测试地址返回 `ENETUNREACH`。GFM 解析器、合同测试用 PyYAML 作为测试工具挂入；读者 Python 命令加 `-I -S` 排除 site 包和 PYTHONPATH。[隔离环境](opt07_b_sandbox.sh) · [实际阅读核验](opt07_b_tree.py)

- 两份导出用 cmark-gfm 渲染所有 255 个 Markdown。50 个实际目录的索引覆盖 326 个直属对象，仅沿 README 链可达 327/327 个文件。205 个 E 号各有唯一正文，1,227 处本地链接、3,022 个显式锚与 1,568 张 GFM 表通过；每个链接实际显示文本、目标文件和片段均存在。整仓还从根 README 进入 GPU Wiki，并从其他五个仓内 CLI 的 `--help` 进入各自入口。[整仓结果](opt07_b_host.json) · [仅 Wiki 结果](opt07_b_single.json)
- 57 张 TSV 共 13,425 行，独立 CSV reader 核对每一行的列数。按 E20101 的 `f16 / group 1 / smem / M32 / K16 / ws / N128` 选到唯一一行 44.0 cycles，属性为已发布的模型字段。10 条示例命令从对应叶目录执行，包括同一 action 的 `1307.584 GB/s`、五窗 `3.5 µs`、SFB `1,024 B`、反汇编摘录的 `0xb0`、quantized GEMM 的写回、FMHA、MoE、warp 地址、分类器默认及 JSON 输入。每个输出均作值检查。[命令与原输出](opt07_b_single.json)
- 单独的 SDK 运行同样切断网络，同时以空目录挂到用户 home、用只含导出示例与工具所需输出的临时目录运行。CUDA 13.1.115 重组教学 PTX 后同一函数偏移为 `0xb0`；两份 CUDA 例编成可执行文件和 cubin，核到 `LDG.E`、`SHFL.BFLY`。CPU 指针环 65,536 个节点、262,145 跳终点 40,917；本机两个设备入口都给出驱动不可用、设备数零、退出码 77。Nsight Compute 2025.4.1 随 SDK 的 Sobel 样例给出 5 个非零 PC，选中 PC 的 long-scoreboard 占 `274/372 = 73.7%`。本轮没有重采 GPU 周期。[工具与设备输出](opt07_b_sdk.log) · [复跑命令](opt07_b_sdk.sh)
- 166 项现有模板与 agent 测试通过，包括 Design/Optimize 的文档访问、已返回正文的证据和交付保护。模板 2 项 fixture 会调用 git init、commit、clone 或 update-index，按本轮不写 Git 的要求未启动。上述基于真实用户提交的正反例另行检查本地仓库路径规则。[现有用例结果](opt07_b_tests.log) · [测试选择](opt07_b_tests.py)

## 读者可能遇到的来源语句

扫描整份发布件的 Markdown、TSV、代码（含注释）、PTX/SASS、CSV/JSON 和许可。共 17 处外链、6 个实际 URL，分别为 NVIDIA 产品规格、两篇论文、CC BY 4.0、NCU Report Interface 与 PTX ISA 规范。CycleScope 的 MIT 全文在本库，E40004 的 Atrex Kernel Agent 文字是分类器谓词的作者归属。8 个 Python 例的所有非标准库 import 只有 `ncu_action.py` 读自备二进制报告时才加载的 `ncu_report`。Agate 锁频、设备性能计数权限、报告的 `ldgsts.cu:20` 和 toolkit 的 `cuda_occupancy.h` 分别是采集条件、报告内源行或工具算法位置。全文件未检出必须克隆/登录私有仓的操作，SDK 只在选择相应的二进制输入或编译时使用。[逐个命中](opt07_b_reader_hits.tsv) · [文件类型与程序导入](opt07_b_reader.json)

交 A 后已复核的原句包括 B200 卡档“具体方向和变体见原 syntax”、六卡“整数原表另核 TOPS”、MI300X INT8 的“见原行”、两篇测法 30 行的“see source for mixed-class exception or sharing”、三处 FlashAttention 的“算法级比较回原输入”，以及 CE 的“分别回原 wrapper 与构造”。B300 对 FP4 布局的转介现直连本库；浮点与整数软件参数的单位、SM100 拷贝的方向和完成条件、单 opcode 的独立发射与混合试验、带权 mean 分母均可在导出件中核实。A 同轮恢复 E20009 饱和形式的汇编准入边界。最终版在两种导出及关键词复筛中均通过。[13 个实际修订的落点与说明](opt07_a_revisions.tsv) · [发布件扫描](opt07_b_reader_scan.py)
