# R09 B 修订、编译与全树冻结

发布树与移植树逐文件大小和 SHA256 相同，冻结清单 SHA256 为 `b39ed108fe9f69bb8ba4c388c28b47de6122be04427780f8945c395923575921`。相对 R07 的 `a955a16c…`，原有文件修改 70 个、新增 E40002 逐窗数据表 1 个，共 71 个逐项差异。B 参与其中 43 个，含跨岗共享正文。两位 R08 冷读者和主管均已收到这份实际装版的 SHA。[逐文件清单](opt09_final_sha256.tsv) · [逐项新旧 SHA](opt09_b_changes.tsv) · [相对原字节的统一 diff](opt09_b_changes.diff.gz)

| 题 | 正文和表的实际变更 | 可重跑的验收 |
| --- | --- | --- |
| B02 | E50031 的 562 行分开列翻译单元、特化内调用、宏、源文件与有序选择。旧 561 行均有新位置。FlashAttention 6f644f9e 两个 PyTorch ABI 源中的前向、combine 和反向分支一致。另两行精确归到 FlashInfer 0cb2bc9b 的 SM120 NVFP4 binding。 | 从固定函数体截取并编译 C++，在调用叶记录模板操作数。默认配置、禁两档 HDIM、禁两种差维共 2502 个结果逐个匹配已发布表。另跑 120 个 backward hdim 的架构/模式组合及 10 个 NVFP4 合法、非法尺寸。覆盖六个 combine 叶与 BF16 backward、force_split、SM90 的 V=256/512 各路。 |
| B03、B07 | 6 页 92 个 trace 锚各自对应同名可见标题、所调用的公开 Python 名称及真实参数、相邻轴与第一张字段表。区分 trace 输出字段、预分配缓冲/原位改写、返回对象；列普通/LLama3.1 RoPE、六种 MoE 路由与逐行温度/阈值。 | 92 个首表的字段名、shape、dtype 均逐个回对固定 JSON，参数顺序和名称回对固定 Python 函数。CPU 直接执行原初始化和 Python 包装，把原 reference 替代原生 GPU 后端。两个 FP8 入口均写预分配 out 并返回 None，fused 还改 residual。0-D 与 (1,) scale 经正规化，(2,) 被拒。两行同一 logits 的温度 1、2 给出 .880797、.731059。CUDA 侧核双 FP8 dispatch、实际 scale 除法及 CuTe E4M3 store。 |
| B04–B06 | 14 张旧表 869 个跨实现投影撤下，改成 469 行具名用例、特化及模板位置。旧行处置逐行留档。E60009 保留所有 74 对 STORE/LOAD，给两端位布局、参考方向和不同拷贝族的例外。SM100/SM103 特化分列。E60011、E60020 恢复 Shape/Count 与 A/B、SFA/SFB 两组位置。同步复核邻近四篇旧格式内嵌表，修正例 75 的 epilogue tile、损坏的 SM100 宏等。 | CUDA 13.1 对固定 CUTLASS e8ecfad7 的 74 对 TMEM 展开式、表内所有 SM80 直接声明以及 3 个 stripmined 映射编译 static_assert。误将 STORE 的源侧当自身 RefLayout 的反例按预期报错。分别实例化未经改写的例 67 与例 68 的 CollectiveMainloop，并核 C++ builder 的第四、七个实际参数。 |

[派发旧行去向](opt09_b_flash_coverage.tsv) · [2502 项控制流观测](opt09_b_dispatch_tests.tsv) · [表谓词与观测的逐例复核](opt09_b_dispatch_table_check.py) · [架构及 NVFP4 异常对照](opt09_b_arch_tests.tsv) · [92 个定义位置](opt09_b_trace_coverage.tsv) · [Python/CPU 复核](opt09_b_contracts.tsv) · [14 表逐行处置](opt09_b_type_coverage.tsv) · [nvcc 正负编译结果](opt09_b_compile.tsv)

全树 CMark-GFM 渲染得到 255 份 Markdown、205 个唯一 E 号、3023 个显式锚。50 个 README 的直接子项与第二渲染器逐项一致，327 个直属导航目标覆盖全部 328 文件，包括 58 个 TSV、14 个示例文件与一份许可证。1270 个本地链接均能找到目标；入口、数据表所在目录、同号主文和已写明的表行数另行核对。可选 HTTPS 链接共有 17 处、6 个 URL。[渲染与清单](opt09_b_validation.json) · [逐项导航](opt09_b_children.tsv) · [已渲染链接](opt09_b_links.tsv)

最终字节复制进无用户仓、仅 loopback、空 home 的隔离环境，重新渲染的各清单与正式目录一致。示例 27 项对照通过，两项 .cu 均编译可执行程序和 cubin 并做静态反汇编，标准 NCU SDK 能读取 Sobel 的 372 个停顿样本。本机无可见 CUDA 设备，三个设备执行均按设计退出 77，本岗没有重测 GPU 时长。FlashAttention 主机对照验证选择逻辑，运行配置里还包括用于触发映射边界的内部参数，不作可启动硬件形状清单。上述编译使用的外仓为只读；未写 Git。[隔离运行日志](opt09_b_offline.json) · [示例命令与返回](opt09_b_offline_controls.log)

本岗在 14 张类型表上保留能以具名主体、实参、输入与源码解释的内容，去除了单凭 stem 或仿赋值推断的旧索引碎片。其余领域的历史数据、源码依赖的发布边界和冷读题成绩由对应签表记录。本岗的运行证据止于所列源码、CPU 调用边界、可编译类型和公开 SDK。
