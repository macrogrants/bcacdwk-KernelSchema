# R2B　叶目录导航、七项正文与交付校验

第三轮只需无答案题 audit2b_round3_questions.md、冻结版 Wiki 与给定的 README 地址。测试与答案边界保存在本审计目录。正式树保留读者所需的论证、数据和自包含样例。

| R1B 项 | 正式落点及具体改动 | R2 实际验证 |
| --- | --- | --- |
| 1　report 身份 | E40006#identities 和同页 resources/limits/dimensions/clock/distribution/settings。增加 24 行 E40006-campaign-actions.tsv，完整 campaign、文件名、SHA、核、原 range/action、寄存器实例与原指标。表内所有短键可逆，区分三次 campaign 中各自的两个 00、两个 01；10 个 G 身份独立。B/ns 与 cycle/s 保留原 action 和缺值。 | NCU 2025.4.1 SDK 重解 24 个原始报告，和 R1 已存字段逐字节相等。另取 10 个 G 报告，从同一 action 复算或逐列复核 1,420 个显示值，覆盖几何、资源、占用、三个配置键、18 次 copy 的三项流量/时间、15 组时钟、28 组分布。见 audit2b_redecoded.tsv、audit2b_report_checks.py/.out。 |
| 2　NVFP4 输出 | E50032#nvfp4-output/#lse-output。普通 Tensor 与 FP4Tensor，分配、复用的 data/SF dtype、逻辑宽与 padded 行数及起始行。两入口的四条中间态记录在 guards.tsv 改为拆包或分配后断言，并标明另两条用重赋值后变量的检查。E50003-predicates.tsv 第 124–127 行改为带显式括号的外部分支。LSE 独立列四态、别名、元素 stride 与测试精度。 | 执行固定版的 FP4Tensor、条件分支及 checker；复核两入口的自动分配、复用 125/128 与 126/256、宽 63、裸 Tensor 与越界拒绝，见 audit2b_host.out。独立执行原 LSE 分支与返回，抓取实际调用末三个参数，使用真实 CPU torch Tensor、记录器代替设备调用。两个入口 × 普通 FP16 / NVFP4 × 新建/复用 × 四种 LSE 状态共 32 个组合，另核 T=4 的两个起点，见 audit2b_lse.py/.out。未宣称 FP4 与 LSE 联合 GPU 数值。 |
| 3　cascade 原位 | E50003#fi-trace-merge-state-in-place-h32-d128。给出返回 None、全假或混合 mask、原 FP32 S 与 BF16 临时副本的差别；按 mask[pos] 的实际地址举 stride=2 的安全宿主对照。 | 检查 Python、C++、CUDA 三层固定源码。原 Python 包装配 CPU 等式替身与同 storage 连读对照，看到两行 V=3.328125 / 2，FP32 S=1.5849624872207642 / 0；BF16 原 S 两行保留 0，stride-2 逻辑 [真,假] 连读为 [真,真]。原样复算输出 audit2b_mutation.out。 |
| 4　backward 稀疏 | E70008#sm103-backward-sparse 和原有 #sm90-backward-shapes。定长 BF16 128/128 的 SM90/103 分支、160/256 稀疏块、单双 CTA、SK 向块与偶数块补齐、dK/dV 每缓冲字节、确定性元数据、导入前开关及选择/编译环境各有对应条件。 | 从固定上游 AST 执行 SM90/103 selector、K 对齐、稀疏大小归一化以及确定性 guard，36 组配置、3 个缺字段反例与 1 个齐备正例。该阶段是 host 检查。见 audit2b_sparse.py/.out。 |
| 5　scale 跨 K 原子 | E60001#scale-padding、examples/layout/README.md#run 及已有 scale_layout.py。保留既有调用和默认输出，增加 K/batches，可对 K64/80/128 的有效与物理数据和跨批、跨原子偏移。 | 用固定 CUTLASS 原生头与 nvcc 13.1.115 在 host 执行，核 K=64/80/96/128、M/N=128/256、L2。全部 282,624 次逻辑坐标访问的有序散列在 CuTe 实现和本地 Python 小例相同，并检查每批 stride、两批 filter_zeros/实际容积及各 CLI 输入。见 audit2b_scale_native.cu/.out、audit2b_scale_check.py/.out。 |
| 6　FP32 跨 GPU | E80004#multimem-fp32-order 与 examples/disassembly/README.md#multimem-fp32。ld_reduce 取回和、red 就地、st 广播、普通本地输出 VA 与多播成员 VA。保留小型标量入口与可照做的离线正反组装。 | 对冻结包里的 PTX 样例核 PTX 8.7 / ptxas 12.8.93 / sm90，8.8 / 12.9.86 / sm103a，9.1 / 13.1.115 / sm103a。六次成功组装；三次 release 诊断和退出 255。各组合 acquire 相比 relaxed 多 0x30 CCTL.IVALL。见 audit2b_ptx.py/.out。 |
| 7　判胜和有效样本 | E40019#comparison-basis/#synthetic-mma。按读者解报告补应用/单核窗优先次序、方向、严格 1% 门槛、INVALID、无共同量、0/0 风险及应用 grid 的原作者摘要。2026.1 叶给实际 GEMM、合成 MMA 正控和两版 collector 的不同直达。 | 固定原工具 CLI 上构造反向趋势、仅时长、0/1、0/0 四例。见 audit2b_compare.out、audit1b_compare.py。Wiki 只用自写最小数例、阈值与结果，读者无需内部工具。 |

## 目录首选和近邻

audit2b_directory_routes.tsv 列出 13 个定向叶索引回归的实际可见入口、正文锚、同目录竞争入口、跳数和无关正文数。audit2b_isolated_reads.tsv 是第二次核验，每题调用断网 chroot 的 cat 读取给定 README，由显示标签解出目标，实际再读一份正文并核锚；每个题项 1 跳、0 无关正文。CUDA C++ 的预置 LSE 与 cascade 分属不同题项，计算真实 GEMM 和寻找经典 MMA 正控也分别验证。R2 作者已经了解材料，成绩只计链接回归；新代理的初答和首次选择另在 R3 记录。

## 冻结、包和复核

- audit2b_path_sha256.tsv 按相对路径排序，385 个文件，含 54 个 README、221 篇有编号正文、84 张 TSV。SHA-256 为 7d18f08cf1b1b3f80f4e771e488cf21015844d97fdb6cca6f2c39ec2e7a2016a。audit2b_unified_delta.tsv 保留相对第一轮实物快照的全部修改。audit2b_changed_entities.tsv 列 B 的正式改动，包括与 A 共享的 CuTe C++ README。
- audit2b_wiki.tar.gz 只含 gpu_wiki 根下的正式文件，SHA-256 为 0e02a5747d640433c9c2411948b4bc4ceb0caaa6bfb8aef40f2dd87cdab3f1fe。再次解包出的树、隔离树和 W 逐路径 SHA 一致。隔离目录 /tmp/gpu-wiki-followup-r2-02wskdt3/gpu_wiki；命令入口 /tmp/gpu-wiki-followup-r2-02wskdt3/start 接受一个短 shell 命令，从 /gpu_wiki 开始。未挂载工作仓、用户 home、Git、/proc 或审查目录，使用独立网络命名空间。audit2b_freeze.json 记录本次路径和包摘要。
- audit2b_gfm.out 为隔离包的 GFM 解析结果。1,862 个本地链接、773 个显式锚点引用、384 个直接子项、13,873 个 Markdown 表分隔行或数据行通过。每个目录都有 README 且其所有直接子文件/子目录都能点开，全树从根可达。84 个 TSV 各行宽度一致，各自正文均可点击。未探测外部网站的当前状态。
- audit2b_examples.tsv/.out 由既有独立样例运行器在隔离副本路径读取样例并使用外部已安装的工具链执行。11 个 Python 程序、3 个 CUDA 源文件离线编译、5 个 PTX 单元组装，连同发布的 CSV/JSON/case、SASS 和 CPU 自检共 37 次检查。另有上述变参 scale 和 FP32 PTX 正反/跨版本测试。测试输出放在审计目录或临时目录；运行后的正式包 SHA 再核对。
- 入口程序本次未在 GPU 或多 GPU 上 launch，NCU 数值为重新解码已有实测 action，编译和 host 小例有各自标识。R3 的 8 个给目录技术问题已在 audit2b_round3_questions.md 冻结，SHA 见同名前缀 .sha256。A 的题与证据另存 audit2a_*。本轮未执行 git add/commit/reset/stash。
