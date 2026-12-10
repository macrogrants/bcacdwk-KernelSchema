# 目录与实例独立复核

发现并复测通过一处目标冲突。BF16 fused MoE 唯一节点曾限定 “SM100 device”，会排除当前的 B300 / CC 10.3。固定源码以计算能力主版本 10 分派，并按可见 SM 数减二。修订后的条件保留 148 SM、146 CTA、双 CTA cluster 和原输入限制，496 字符。正式检查器的 `--read-only --skip-hardware` 通过，Wiki 另验通过。[当前节点](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/root.yaml) · [编译与网格配置](../../kernel_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/candidate/solution.py) · [架构分派](../../kernel_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/candidate/launch.cu)

- 从 Git 跟踪清单重建分母。495 份 YAML 中，407 份属历史讨论，现行 88 份含 26 份直接绑定、36 份继承设计、25 份索引和一份算法片段。逐叶解析 202 个直填值和展开后的 490 个值，共指向 44 个真实目录。22 个 B300 root 展开为 57 份设计。23 个实际任务 root 版本各增一；与基线 `8449967c` 做结构差分，额外正文改动仅为上述设备条件。各算子的算法、参考入口与设计源码引用均一致。题库的 27 个 `.extraction` 文件均为既存 JSON 凭据。本地生成的 `.schema_workflow` 中有 47 份冻结 YAML，Git 跟踪数为零。
- 18 题的实现入口逐题落到该题目录，设计入口进入相应族。12 题的原始 `performance/ncu/result.json` 各自打印生产端 Nsight Compute 2025.4.1.0，与 E40002 中的同题十个 case 相合。其余六题及四个模板示例使用 SM103 方法目录。采集证据保留 L20D 原名。[原始 GEMM 报告](../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm/performance/ncu/result.json) · [采集平台与版本索引](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/README.md)
- 源码抽查区分 CUDA C++ 源与 CuTe DSL；QSA 环境实录为 CuTe DSL 4.6.1、cuda-python 13.1.1。独立 vector_add 的手写 Task 与环境记录指定 NVIDIA L20D、Triton 3.7.1，目录内有同版语言资料，root 与 tiled 的有效 Wiki 相同。starter 和两个合成正例保留通用入口与 Version 1。[QSA 环境](../../kernel_wiki/aka-four-problems-20261019/evidence/qsa_prefill/environment.json) · [vector_add 环境](../../schema_workflow/examples/vector_add/environment.json) · [Triton 语言资料](../../schema_workflow/examples/vector_add/triton_3_7_1_language.json)
- 在 `/var/tmp` 复制规则并将任务放于另一目录，二者及上级均无 `.git`，PATH 无 git。普通只读和 standalone 成功；移走宿主目录后，即使任务旁有同名目录也失败。直接 API 接受含空格、括号及中文的真实目录和仓内别名，拒绝 32 个非法输入，覆盖文件、修订、片段、变形路径、悬空、环及越界链接。模板正式 Wiki/固定参考专项最终 5 项与 35 个 subtest 通过。24 组正式只读 CLI 全部通过，其中 18 个提取任务按既有范围使用 `--skip-hardware` 并单验 Wiki，四套模板、vector_add 和 minimal 使用普通模式。未运行模型、GPU 或外部查询。[正式测试](../../schema_template/tools/tests/test_schema.py)

## 流程与特殊目录复现

修复前，独立的 CuTe C++ 模板库只写 `Wiki.Programming.Template` 会被成对校验拒绝，同时填写 `Stack.Template` 又被 P1 越权检查拒绝。`wiki_directory` 也能把已有的 `.git` 目录当成导航入口。已用临时 P1 事务和本地临时 checkout 分别复现。

修后，P1 的八个事务测试中，只有明确给出模板库身份和对应资料目录的一组通过。单侧字段、附带修改 Device / Architecture / Stack.Language / Stack.Toolchain、P2 改库均被拒。CuTe C++ 目录也已出现在隔离作者的真实导航清单。直接与有效路径进入 `.git` 的七种测试均被拒；四个含合法特殊字符或仓内别名的资料目录全部通过。在分离管理目录测试中，可读有效指针所指的 admin 与共享 objects 均被拒；指针欠读权限、内容为空或损坏、commondir 欠读权限时，普通 guides 均能解析。另将真实 vector_add 拷至仓外，以独立只读 CLI 复核了八种路径情形。[修前与修后原始结果](review_data_checks.json)

工具按语法、存在性及仓根边界判定路径。空工作目录也能满足这组机械条件，资料是否适用于所填字段由作者与审阅者核对。此次实际绑定未用这类目录。[校验边界](../../schema_template/README.md#校验边界)
