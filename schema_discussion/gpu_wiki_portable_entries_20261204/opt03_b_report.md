# R03 B　Programming / Profile 独立稿

预览在 `~/gpu_wiki_portable_work_20261204/gpu_wiki/` 的 programming 与 profile。保留规划的 94 个 E 号和文件名，分布为 Nsight Compute 16、CUDA C++ 32、CuTe C++ 21、CuTe DSL 13、PTX 8、SASS 4。另有 54 份 TSV 与一份 CycleScope MIT 许可，导航必须依实际输出清单枚举。核对了输入快照的 142 个 SHA。本轮只在仓外生成预览，没有安装正式目录或写 Git。

## 读者现在能查什么

- E40009–E40016 给 CycleScope 2026.1.1.0 七套全部 500 个参考 case。独立检查逐行核了 50/100/100/100/50/50/50 个 ID、450 个非 cuBLAS 条目的精确输入和另 50 个 cuBLAS 输入，以及 launch ordinal、grid/block/cluster、active cycles 中位／范围、SM 时钟、每组共用的选项。只将运行器的实现路径收短成同名实现文件。在各套件页交待 SET/默认值、SQ/SK、shape_tag 与实跑轴的差别。逐案 Session 仍缺，不提供逐 PC 的结论。
- E40001、E40005 按 2025.4.0.0 两个不同的 Moral action 算出 1307.584、3113.710 十进制 GB/s。E40002 从公开可给的 20 组工况结构复算 505 单/495 多、1900 次启动，另给读者自备 capture/launch/ns 数据的标准库短程序；程序检测重复 launch、负数和错窗数。历史私有单窗原始时长没有回填。E40004 有全部 18 个诊断输出分支、24 个 metric 的精确 NCU 名、缺值处理和只有 C/D/E/H 抑制后备标签的反例。
- E50001/E60001/E70001 分开 K32 尺度、K64/256 形状分派、例 89 的 UE4M3 坐标，以及 DSL 的纯乘积。E50002 区分 BF16、FP16 对 sink 分母和 log2 LSE 的写回、return_lse、逐 token/head 的 E4M3 KV 未舍分母与先舍 BF16 的 PV；E50008 将 FlashMLA 的自然对数 LSE 和 sink 的顺序另列。E50004 明确三处 BF16 舍入、score 位置和两路 FP32 加回。E50015/16 区分 net v11 空 communicator/request、iflush、NIXL 请求准备时选流和 NCCL GIN 接收 CTA 的信号计数。
- E50026–28 的三张 TSV 与逐格提取表按全部非编辑列和原顺序相同：20 操作、1573 格、1541 时长、32 缺项，404 显式通过、16 带时长但失败、8 格有 keep。7 套周期与这些作者均值不共享设备、单位或采集口径。
- 专题数据包括 243 个 CUTLASS 生成与 manifest 实际结果、561 行 FlashAttention 特化和其编译门、500 条 FlashInfer 分支要求、77 个 NCCL 环境缺省和 150 个 PTX 包装器的准入枚举。静态模板选择另有按“字段＋值＋具名实现”归并的 14 张表，明确入口断言／抛错／真假的 26 张表；少量规则直接写在正文。E90003 所附 100 行区分软件模型分类、数值、单位及缺失字段。表项不能推断某个实例已经上板或同窗较快。
- E90001 分开单 CTA 教学探针 0xb0、例 89 两函数 0xc080/0xf380；E90002 分开报告中绝对 PC 和每个 metric 自己的 correlation IDs。R03 没有执行 GPU kernel 或宣称重采性能。

## 原坐标与核验

[成品与 SHA 清单](opt03_b_output.tsv)　[逐原页余额](opt03_b_page_balance.tsv)　[逐原锚真实接收或删去理由](opt03_b_mapping.tsv.gz)　[原物理区间](opt03_b_intervals.tsv.gz)　[跨分区链接](opt03_b_cross_domain.tsv)　[独立自检](opt03_b_verify.py)　[自检结果](opt03_b_verification.json)

142 个入口和 59,609 个显式锚有唯一记录。section 指有对应正文段或表，data 指具体落在本地查询数据，merge 是有同一问题的已接收节，fold 是局部实参／返回、测试设置、模板调用等只在具名规则层归并，remove 是单独移去的项目。fold 不声称逐一保留每一行临时变量值或逐调用核实完整程序行为。源区间账按旧页的物理行列接收起点，一个 Markdown 行可有多个有独立含义的锚。所有被账指向的本地成品锚都已验证；A 或根入口的 75 次原链接涉及 B 的 29 页、34 个非空目的片段，已逐个核存在。B→A 的 46 次非导航链接已对准 A 的 R03 实际落点。其他旧根链接交新导航。

六个讨论区的自写 CPU 小例在隔离 Python 下复跑了 FMHA、MoE、MXFP4、scale、NCU 分类和报告算术。R03 独立自检另从成品正文抽取用户自备 CSV 示例并实算五窗，同时测试重复 ID 失败。R04 的八份计划示例文件路径已保留；截至本轮静态验收，仓外 examples 尚未安装。另两站外链接只作选读的 PTX ISA 和 NCU 报告接口规范，正常查询不依赖外站。

## R04/R05 交接

请在独立工作目录按 18 道题盲读。除了核本文给出的成套计数，重点查模板/调用投影原坐标归并与确切实现的条件，检查代表性极端输入、同名不同版本、稀疏 metadata 的最低位、scale 在嵌套 layout 的物理容量、FMHA 与 FlashMLA 的底数、NCU correlation ID 类型及 case 共有默认值。成品中明确标成模型、静态编译、已上报、缺少报告的项仍各受相应证据约束。重跑生成会写 B 预览，R05 有人工更改后不要直接用 R03 生成器覆盖其改动。

