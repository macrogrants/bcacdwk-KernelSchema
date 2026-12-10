# 案例根文件与复验

18 个题库 root 和 4 个 CuTe DSL 案例 root 的 `Wiki.Sota.Kernel` 都是 `/KernelSchema/kernel_wiki`，`Wiki.Sota.Schema` 都是 `/KernelSchema/schema_wiki`。两库覆盖各算子类别，具体固定源码与正确性参考仍可从每份设计的 Source 找到。修改了 44 个直填值。生产解析器在 48 份题库设计与 9 份模板设计中核对了 114 个有效值。starter、minimal、review_eval 与独立 Triton vector_add 四个原有直填根的值原已正确，文件 SHA-256 与本轮开始时相等。[各根、继承节点及两项定位](data_effective.json)

## 硬件和实现栈

22 个真实 root 共用 NVIDIA B300、SM103 和同一组英文 Feature。ID 表示架构，固定候选在构建入口选用的通用、family 或 architecture-specific 编译目标按各自代码查询。下表给出六项摘要的判断边界。原始目标采集使用 L20D 等设备名，本批导入清单保存了用户的 L20D (B300) 标签。[导入清单](../../kernel_wiki/IMPORT.json) · [B300 板型、执行与存储](../../gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md)

| Feature | 设备边界 | 固定资料 |
| --- | --- | --- |
| `smem` | 同 cluster 的 peer 只能在拥有该共享内存的 CTA 驻留期间访问 | E10001 第 142 行 |
| `tmem` | TMEM 与 SMEM 是独立存储，group-2 的分配与释放各需两侧 CTA 各一个完整 warp 参与 | E10001 第 97、142 行，E80007 第 11、17 行 |
| `register` | 寄存器对线程私有，由 SM 的寄存器文件承载 | E10001 第 25、95 行 |
| `asynchronous_execution` | tcgen05.commit 通过 mbarrier 跟踪 tcgen05 MMA 完成，TMEM 读写分别使用 wait::ld 与 wait::st | E80007 第 3、29 行 |
| `tma` | 从全局读入 SMEM 的张量拷贝按 mbarrier 字节计数完成，反向存储使用 bulk group | E80003 第 11 行，E10001 第 85 行 |
| `tcgen05.mma` | 受支持的形状可以按单 CTA 或同 cluster 的成对 CTA 执行 UMMA，累加目标在 TMEM | E10001 第 45、142 行，E80001 第 19 行，E80007 第 47、72 行 |

每行资料均以仓内提交 `8449967cfccdfaff38993e7434d4f5291a0bb480` 的 blob 复核。每个机制的完整路径、行号、文件 SHA-256 和 YAML 原文见字段对照。[字段、固定源码与回执](data_fields.json)

18 题的选中实现均编译 CUDA C++。其中 12 份 NCU 记录的候选树、源文件哈希和环境与选中 arm 相同，另 4 份 paired 作业的 measured 与 delivery 逐文件一致。这 16 题的原作业记录均回显 nvcc 13.1.115。KDA raw prefill 与 paged latent MXFP8/NVFP4 的源码和构建入口可核对，包内缺少相应原作业的编译器数值版本，故两处写 `nvcc`。本轮复核了 18 个固定候选的 103 个文件。4 个模板的原栈分别核过固定 CuTe DSL 入口、匹配的运行源码包和本题 validate 回执中的 nvidia-cutlass-dsl 4.6.1。[逐题构建、设备代码与版本出处](data_fields.json)

## Execution 与修订

15 题有 56 个原始 Execution 摘要超过 100 字符。旧 CLI 在标点预处理后报告其中 55 个，GDN prefill 的 thread 原长 101，去句末句点恰为 100。本次逐项保留执行主体、组成、作用域、相关资源与必要的同步条件。设计正文仍保有具体工作分派与槽位大小。每份根保留原有 Execution 登记键与顺序，既有的各题执行层级差异也在。grouped masked 的短 thread 去掉一个既有句末句点，paged indexed 的缩短版 cluster 移除原有多余 YAML 引号，满足普通只读规范化。[56 项逐字对照和长度](data_execution.json) · [两项规范化记录](data_fields.json)

独立复查后，再逐项核过 56 条摘要的默认状态、参与范围和资源条件，在同一修订内细化了其中 15 条。masked GEMM 默认不发 cluster。其主核的 cluster 实验由 `FMGGM_MCAST` 控制，另一个双 SM 专核由 `FMGGM_FORCE1CTA` 控制是否编入，默认选路仍为单 CTA。专核启用还需要 `FMGGM_KERNEL=2sm`、N 是 256 的倍数和偶数个 SM。FMHA MXFP8、dense GEMM、FP8 fused MoE、dual-cache latent 等明确区分 tcgen05 路径的 TMEM 与寄存器分支，MLA 保留主核和 combine 的资源差异。每条补充的初稿、终稿、固定源码位置，以及修前图和根文件身份均有记录。[独立意见修订对照](data_review.json)

本轮对比基线取工作树进入本轮时的内容，已与调研阶段的全部直填 root 及 9 图 SHA-256 对账。22 个 root 均在各自本轮起始版本上递增一次。差异补丁收录这 22 份 YAML、四份案例说明和题库索引。对子节点和 dispatch 已逐文件核验，对原有题目、GPU Wiki 资料及题库旧回执也已检查跟踪文件差异。[本轮文本差异](data_diff.patch) · [修改前后哈希与版本](data_fields.json)

## 验证

从仓外调用 `schema_template/check_yaml.py`。18 个题库目录、4 个模板案例目录、vector_add 和 minimal 分别传入自己的 `dispatch.yaml --read-only`，24 次均返回 0、预览 0 个文件改变。review_eval 的 `base.yaml --standalone` 返回 0。逐目录退出码、完整输出和参数均已记录。本轮没有调用模型或 GPU。[25 次实跑](data_checks.json)

9 个模板图各用自己的原样本、注释和 step 配置重新分析。本轮前后的 DOT、事件与非 KernelSchema 元数据的全部 PNG chunks 相同。复验了每张图的新 source_manifest、source_sha256 和 effective_identity。5 张派生图的自身 YAML 哈希相同，来源链中的 root 哈希随本轮更新。[9 图对账](data_figures.json)
