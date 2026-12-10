# GPU Wiki 移植版最终验收

两位原 R08 读者分别在修订后的 Wiki 上封存复答，再查固定源码、科研资料与测量原件。R08 的 A-I01 至 A-I05、B01 至 B09 均已复测关闭。两人分别对全部 328 个文件重算长度和 SHA256，正式目录、隔离副本、候选目录一致。作者保管的 [R09 冻结清单](opt09_final_sha256.tsv) 摘要为 **b39ed108fe9f69bb8ba4c388c28b47de6122be04427780f8945c395923575921**。

|读者|原先封存与发现|修订后独立回执|
|---|---|---|
|A|12 题，11 题能从原离线库取得所问的数值、条件或负例。stmatrix 题只能指出证据缺口。[初答](opt08_a_initial.tsv) · [问题与原证](opt08_a_report.md)|覆盖 PTX load/store 七个目标28种组合、CuTe 零散布局、B300 barrier 与指令率、20组报告集和不可重跑边界。[本仓复答](opt09_reader_a_answers.tsv) · [独立验收](opt09_reader_a_report.md)|
|B|14题初判11通过、2疑义、1技术错误，溯源后为10通过、4项资料或技术错误。[初答](opt08_b_initial.md) · [问题与原证](opt08_b_report.md)|原14题现14/14通过，另4项跨域复答。对92个 API 签名、74对 TMEM 对象和真实逐 launch 时长进行了全批校验。[本仓复答](opt09_reader_b_answers.tsv) · [独立验收](opt09_reader_b_report.md)|

50个 README 覆盖全部直接子项，205 个 E 正文、58 个同库数据表与14个本地示例输入/源文件均可从索引取得。两位读者确认 1270 个本地链接和 3023 个显式锚。L20D 的 20×10 工况可从本库读取 1900 个原始 launch 时长并复算 1000 窗，MoE case 7 的五窗中位数为 133.152 µs。五栈示例的 CPU 输出、CUDA/PTX 离线编译、反汇编以及自带的公开 NCU 报告读数均有实际回执。新 CuTe 表用469条具名用例替换869条原投影，原表的取舍逐项留在作者工作档。[A 的物理清单](opt09_reader_a_physical.tsv) · [B 的独立核验统计](opt09_reader_b_checks.json) · [旧 CuTe 投影处置](opt09_b_type_coverage.tsv)

本机没有可用于计时的目标 GPU 或 ROCm 采集环境。实测周期使用已注明采集条件的历史记录；CPU、静态编译与公开 SDK 的验证按其实际能力归档。17处外链均为论文、许可和官方资料，读者运行随书 Python 例无需外仓。两份原 R08 初答哈希原样保留，14组工单的具体改动由 R09 作者交接。[A 初答摘要](opt08_a_initial.sha256) · [B 初答摘要](opt08_b_initial.sha256) · [作者 A 交接](opt09_a_handoff.md) · [作者 B 交接](opt09_b_handoff.md)
