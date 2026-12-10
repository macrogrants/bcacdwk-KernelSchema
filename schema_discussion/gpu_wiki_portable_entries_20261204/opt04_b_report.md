# R04 B　五种编程栈与 NCU 的支持例

本轮在仓外候选 gpu_wiki 中安装 R02 的 8 个计划源码（7 个 Python 文件、1 个 PTX），另有 3 份小输入和 5 个 README。关联 12 页 R03 正文已接到可执行命令、数值或可达性边界。examples 根目录枚举了 A 的 memory、instructions 与 B 的四个子目录。完整的文件大小、变更前后 SHA 见产出表；本轮未将候选安装到真实工作树。[产出清单](opt04_b_output.tsv)

## 读者怎样独立检查

在完整导出的 gpu_wiki 中，运行 `python3 examples/operators/fmha_contract.py`、`python3 examples/operators/moe_rounding.py`、`python3 examples/operators/mxfp4_writeback.py`、`python3 examples/layout/scale_layout.py`、`python3 examples/profiling/ncu_classifier.py`、`python3 examples/profiling/ncu_action.py` 即可。反汇编文本配对可在 examples/disassembly 执行 `python3 sass_offsets.py blockscaled.ptx probe_excerpt.sass`，无需 CUDA。各子目录的 README 给出在本层执行的命令和相应的 E 号。读者自己的数据可以换入 JSON、五窗 CSV、同模块的 PTX/SASS 或 NCU 报告。报告 SDK 为可选项，只在读取二进制输入时导入。

隔离测试把四个候选子目录复制到带多个空格的临时路径。普通读者步骤以绝对 Python 解释器和 `-I -S -B` 运行，PATH 指向不存在的目录，HOME 指向新的空路径。测试涉及从其他当前目录进入脚本、原位更新、非方阵寻址、旧 C、非法 K 和分组长度、窗口数及重复行、NaN、负值、带单位的归一化、非 PC 类 metric、错误函数/CTA group 及拼合反汇编。最后额外启用本机 CUDA 13.1.115 重新汇编并从新 cubin 反汇编；与仓内两行教学摘录逐字相同。[隔离脚本](opt04_b_portability.py) · [运行记录](opt04_b_portability.log)

## 和真实入口、编译器及原报告交叉核对

| 对象 | R04 复核结果 | 可移交证据 |
| --- | --- | --- |
| E50002 FMHA | 原 PyTorch 2.10.0 CPU forward 的 BF16/FP16 入口无 sink 时均给 (4,1)，有零 sink 且只返回 out 时，原 FP32 LSE 仍被写成 1.5849624872207642。逐 token/head E4M3 原入口在第二个 V scale 取 1/2 时给 4/7；第二个 K=−0.5 时真正输出 3.5。另向签名传入 sink=7、causal=False 和 window=(0,0)，归一化仍以原固定设置得 4 且返回 None。 | [原入口与合成输入](opt04_b_originals.py) · [观测与各原文件 SHA](opt04_b_originals.log) |
| E50004 MoE | 正常原模型读取构造的 BF16 路由缓冲。一条路得 0.330078125，双路得 1.09375，均写原 y、返回 None。所有路由 ID 负数也会把旧 y 清成零。宿主例分别把 score 后移及省去 FC1 舍入，得 0.328125、0.33203125。 | 同上 |
| E50001/E70001 MXFP4 | A/B 两组独立 E2M1 payload、两个独立 FP32 scale 矩阵。原入口在 M129/N128/K256 下三次分别核完 16,512 个元素，得 28、14、15。只改 A 尾行、B 首行两处 scale 后原参考四角为 56、28、28、14。仓内另有非对称 2×3 标量对照，揭示 B 的 N 轴；明确该几何只验参考。 | 同上 |
| E60001 CuTe | 用实际 CUTLASS 的 Sm103BlockScaledConfig<16> 编译宿主 C++，逐个比较两侧全部 24,576 个逻辑坐标，物理容量为 512、1024 B。本次实际转换使 2⁻⁹、2⁻¹²、2⁹ 分别读回 0.001953125、0、448。读者无需该头库。 | [源码](opt04_b_layout.py) · [结果](opt04_b_layout.log) |
| E80001/E80002/E90001 PTX/SASS | CUDA 13.1.115 的人工 1CTA 模块得到一个 UTCOMMA.BLOCK16，位于函数相对偏移 0xb0。另对已知 SHA 的完整例 89 cubin 重新 cuobjdump，用同一程序读取其配对 PTX，两个完整符号分组各 8 处，首处分别为 0xc080/0xf380。论文或报告的绝对 PC 不与这些相对偏移混用。 | [完整例 89 的摘要与结果](opt04_b_sass.log) |
| E40004 分类器 | 按实际分类程序的输出，C、D、E、H 都抑制后备；G、K、M 能与 _mem 共存。D 的 15/16、C 的 sectors/requests=5/6、H 的 short scoreboard=2/3 均核。34 份 B300 报告抽得五个真实 key，独立正式脚本复算 6 个 A-high、3 个 K-medium、25 个空结果。 | [原谓词边界](opt04_b_originals.log) · [34 报告](opt04_b_sdk.log) |
| E40001/02/05/07/E90002 带宽、五窗与 PC | 用 NCU 2025.4.1.0 SDK 读取两份 2025.4.0.0 真实 B300 报告，均单 range/action，得 3113.710/1307.584 GB/s。LDGSTS 的绝对 PC 0x100055df970 查得 SASS、PTX、ldgsts.cu:20，原报告缺所问的 PC 采样。对照 SDK 随附 sobelFloat.ncu-rep 的同名 raw warp 指标有 140 个实例、5 个非零 PC、总计 372 个样本；最常见 PC 占该 reason 的 274/372。独立人工五窗中位 3.5 µs；历史 L20D 原时长没有拟造。 | [SDK 检验](opt04_b_sdk.py) · [原报告值](opt04_b_sdk.log) |
| E40009–16 周期数据 | 逐案回对公开 reference.tsv 的 500 个 case 身份、序号、grid/block/cluster、active.max 的中位与范围及 SM 时钟。7 套数量 50/100/100/100/50/50/50。随条目的英文 MIT 许可与原 LICENSE 的 SHA-256 都为 66baa6ffec3b6167d92aa115eceebfbe41afcad0bb7f094d11caf0f7c15ca0e4。E40009 提供作者和可选固定原表。 | [清单与字段核查器](opt04_b_inventory.py) · [结果](opt04_b_inventory.log) |

R05 和 R08 可在导出快照运行 `python3 opt04_b_portability.py "/path with spaces/gpu_wiki"`；该脚本只有一个参数，可在任何目录运行。若从别处启动，给出脚本自身的完整路径。将教学问题交给盲读者时，答案与编辑用源核脚本可留在讨论目录。E40002 原来内嵌的 CSV 示例改成真实仓内命令和输入，R03 的旧校验器以正则抽取该旧 Python 段；后续核查改跑现交付的正常入口。没有使用真实 GPU 执行这些算子或教学 PTX，本轮仅在 CPU 编程合同、SDK 离线阅读和静态工具链层级宣称复现。
