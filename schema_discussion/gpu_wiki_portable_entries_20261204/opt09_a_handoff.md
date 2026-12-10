# R09 A 实物交接

A-I01 至 A-I05、B01、B08、B09 共八组已落实。初始依据为 R07 的 327 文件清单（SHA-256 `a955a16c906aa0113fdd28f3179e6ad3501d723b72019eae0a3ef9f1ae617881`）及 R08 两份工单。R08 冷读初答及其哈希原样保留。交付落在 KernelSchema/gpu_wiki；对应仓外工作树逐文件同值。Git 索引、引用与其余宿主程序均未写入。

[八组工单的前后含义与验收](opt09_a_work_orders.tsv) · [A 所写 29 个实体的双版本 SHA](opt09_a_changes.tsv) · [实体差异](opt09_a_changes.diff.gz) · [32 项链接及残句的逐项替换](opt09_a_link_repairs.tsv)。链接表含五篇与 B 共管的文章、九处定点替换，由 B 上树后逐字验证两树。既有锚保留；E60002 的新 type-selections 段由 A 同步了 B 对实际表格的说明。H100 运行说明里也出现了与 AMD 两页相同的私有包装参数和纯连字号，按同一工单清理。

## 真实工况与计时口径

E40002 原数据位于本交付仓 `kernel_wiki/aka-cuda-operators-20261030/operators/**/performance/ncu`。按 CSV 的 Push/Pop 范围和 capture 编号分组，以 launch ID 唯一性、kernel 名、单位行和整数 `gpu__time_duration.sum` 确认每一行；再与相应 result 的核函数、时长、kernel_counts、samples_us、kernel_sum_us 对照。全部 1,900 次时长与 1,000 个窗及 200 个中位值相符，浮点字段按 1e−8 µs 容差。输入按对应 `problem/shape_cases.json` 的 input_kwargs 投影，排除无实参含义的 provenance 注释。20 个算子的 init_kwargs 全为空。真表 SHA-256 为 `6f6969b87f5a60bac62143637ef59e007ff67841a9d265a6073d3377bcb1deec`；仅含算子、工况实参、每窗 launch 数、五个逐项 ns、总和与中位数。

`nvfp4_fused_moe` case 7 的原 CSV 哈希为 `44bad4bf2a87ab451277e81df086b5248abc1c11130218cdfc4a548e69f3ba7a`，35 个 launch 复得 133.152 µs。`mxfp4_gemm` case 0 五窗各一次，复得 9.920 µs。E40002 给出同一 B300 action 的字节/时长作为可算带宽的独立对照。L20D 的逐窗表给出真实时间，缺失的同窗 DRAM 字节与 SM 实际吞吐保留为空缺。

[200 组原件 SHA 与逐窗交叉核验](opt09_a_capture_checks.tsv) · [从本仓原件重建/复查数据表的脚本](opt09_a_captures.py)。可从任意目录以 `python3 opt09_a_captures.py <数据表路径> --check` 复核。发布的查询入口仅依赖 Wiki 自身及 Python 标准库。

## 独立运行边界与版本

将 W 的文件复制至隔离目录，在新的 user、mount、network namespace 中以空 /home、空 /tmp 运行，无可路由网络，仅有 lo。给 nvcc 提供 CUTLASS e8ecfad7 的公开 include 目录，读取报告则用已安装 NCU SDK 自带的 Sobel 样例。全部 200 个 `--case` 入口返回的五窗与中位数均已核对；保留人工 3.5 µs 控制及原有 B300 算例。Sobel 同一 reason 读出 372 样本、五个非零 PC。CuTe 的 (2,3):(1,4) 正控通过，改为 stride (1,2) 后仅 cosize 和末坐标两个断言失败。无 CuTe 的标准库枚举得到六个逻辑点及 10/6 两种跨度。MI355X 的 16×128 映射遍历 2,048 个坐标，得到逐行全排列及逐点逆变换。MI308X 的两个 LDS 百分数来自原记录，分别保留每条 LDS 指令和 GPU 时间两个不同分母。

[隔离运行结果](opt09_a_isolation.json) · [四种形态、七个目标的 28 个编译与反汇编结果](opt09_a_ptx.tsv) · [隔离审计程序与 PTX 原输入](opt09_a_static_probes.tar.gz)。本轮只重汇编、编译宿主断言、运行 CPU 计算和离线读报告。没有 AMD/NVIDIA 设备节点，未产生新设备耗时或新 ROCm trace。

[导航审计](opt09_a_navigation.json) 对本岗初冻时的 328 个文件、50 份目录索引、205 篇主文和各级全部 327 个直属目标进行了渲染检查，两个 Markdown 渲染器对目录一致。A 的冻结签表覆盖 29 个实体，后续 B 的域内补查以主管最终合并签表为准。两位 R08 冷读者均已收到封结通知，由主管安排复验。

## 独立冷读后的 MI300X 补验

R08 A 的回验在 E21501 找到一个解码库变量内误留的反引号。带旧串的 ATT 调用经 bash -n 退出 2。现已将其改为使用 DECODER_DIR 与 APP 的完整、逐路径引用的原生 rocprofv3 命令，和 JOB 配置、COUNTERS 事件定义、Python 脚本或 PID 分列。原指南给出的 `--att-library-path "$DECODER_DIR"` 可对回 e09aea9a 版本 profiling 指南，第 69–70 行。新页的 SHA-256 为 `0875f3e6206cfab02353ba615152af312c139be332caca39a7dcdc59c5e20a7c`。

对 255 个 Markdown 的所有代码块进行解析，24 个 shell 块与该页 9 个内联参数例全部通过 bash -n。用 shell 函数收集原生程序可见的 argv，包含空格的库目录与程序名均为单独一项，选项和程序之间有独立的双连字符。两份实体字节相同，29 份 A 变更清单的 SHA-256 为 `6b14feb514505d691aff49dbd3eaa2bceebe40f445ad6ad430775ba7a6245b21`。此次覆盖 shell 语法与参数传递，本机未运行 ROCm 采集。

[逐块位置、摘要与 bash -n 状态](opt09_a_shell_blocks.tsv) · [检查程序](opt09_a_shell_check.py)
