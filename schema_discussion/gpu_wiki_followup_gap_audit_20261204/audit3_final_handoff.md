# R3 最终冻结与整树核验

正式 gpu_wiki、重新读取的 tar 成员、最终独立解包树和 path/SHA 清单逐一核同。385 个文件，相对 R2 变更 20 个已有文件，无新增/删除。独立 R3B 再生成的 path/SHA TSV 与统一清单逐字节相等。

| 交付物 | 字节或检查结果 |
| --- | --- |
| [逐文件清单](audit3_final_path_sha256.tsv) | 385 行相对路径和 SHA-256，清单 SHA-256 为 f4f40cfb580975de960c0520e746f7e12181bcdbeef8eb56f61b5352d5a07a3c |
| [可携带的正式 Wiki](audit3_final_wiki.tar.gz) | 1,208,932 B，SHA-256 为 dd924f5d717558f82578b6f67e8567129e6c93db1f23f2095f0ec0eb36f050d3。tar 仅含 gpu_wiki 下面的正式文件。 |
| [R2 → R3 路径差量](audit3_final_delta.tsv) | 共 20 个路径，分别列出上轮、末轮 SHA。R2 原包、清单和证据全数重新验 hash 通过。 |
| [断网只读的复读入口](audit3_final_freeze.json) | /tmp/gpu-wiki-followup-r3-final-z52vfr3e/start 接受一条短 shell 命令。从 /gpu_wiki 启动，网络命名空间独立、wiki bind 挂载只读。实试创建文件返回 Read-only file system。隔离环境无工作目录、home、Git 或审计稿。宿主只读树为 /tmp/gpu-wiki-followup-r3-final-z52vfr3e/gpu_wiki。 |

GFM 渲染 275 个 Markdown 文件，其中 54 个 README、221 篇编号正文，检查本地 href 1,897 项、明确指向页内锚 812 项以及表分隔/数据行 13,882 行。384 个直接子项均可从所在目录 README 点击；整树 385 个文件由根可达。84 个 TSV 的列数稳定且与所属正文相连。81 个外部链接只统计，未逐站请求。针对 30 条已知道正确入口的问题，从最终只读网络隔离环境实际读取给定叶 README，再按可见标签打开锚所在正文，每项读取一篇正文，无关正文 0。这 30 条属于回归；独立读者修前盲答仍按其原记录计。[结构结果](audit3_final_gfm.out) · [30 条实际文件读取](audit3_final_isolated_routes.tsv)

独立目录上的示例检查共 37 次，运行了 11 份 Python 程序、发布的 CSV/JSON 与 case，构建 3 份 CUDA 和 5 份 PTX，核对机器指令及 pointer-chase CPU 自检。另外尝试 TMEM x8 的 sm_103f、sm_103 和 7 寄存器列表四种变体；对 FP32 多播的 3 版编译器 × acquire/relaxed/release 做九次组装，保留三次预期的拒绝。另核四种 K、两个批次共 282,624 次 CuTe 布局坐标，以及 34 份 NCU 原 action 上的 1,420 个表内字段。[示例记录](audit3_final_examples.tsv) · [TMEM 变体](audit3_final_tmem_variants.out) · [多播](audit3_final_ptx.out) · [布局](audit3_final_scale.out) · [报告](audit3_final_report_checks.out)

本次最后补正 E40019#synthetic-mma。对固定 4b36474c 的实际内核及其调用条件复核，128 线程 CTA 的四个 warp 各自执行热循环，单条 MMA 是一个 warp 的集体指令。C 的工作量为 378,880,000 个 warp 级 MMA × 4,096 FLOP。它是具名 BF16 合成负载的程序工作量。原 NCU 的测次没有重跑，相关源码、host、组装及设备实测边界各见对应条目。[参与者及工作量复核](audit3_final_mma_warps.txt) · [原版 NCU 与参数分支](audit3_final_new_checks.out)
