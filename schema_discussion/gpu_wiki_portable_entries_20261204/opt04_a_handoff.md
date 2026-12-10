# R04 A　访存、地址与 warp 发射的可执行对照

仓外候选增加三份自写程序。两层 README 给出从导出目录进入、选 SM、实编、看 SASS、CPU 校验与真机计时的方法。技术稿修改以 [R04 文件与 SHA](opt04_a_manifest.tsv) 为准，覆盖 12 篇硬件/微测、两个目录 README 与三个程序。examples 根索引交 B，正式树与 Git 均未写入。

## 怎样独立验收

| 入口 | 应能判断或复算的量 |
| --- | --- |
| E20002、E10001、examples/memory/pointer_chase.cu | 4 B/索引、固定种子随机单环、一个线程、L2 层级缓存提示、整环预热、七次分布、逐次终点。首个地址消费时钟与运行时零掩码，末次加载消费在第二次读钟前。CPU 能在第 N 步首次回到 0，也核对非整圈终点。区分默认 8 B 地址链十个内存工况（九个 LDG 加一个 4 B LDS 对照）和 1 GiB/4 B 索引 event 的四次记录。 |
| E21101、E21103、E20019、E10004、examples/memory/warp_addresses.py | 对齐基址、32 lanes × 16 B 的全局单 warp；K_same_half = 16/8/8，K_split_half = 16/16/8。十个 128 线程置换各 2048 B，整体去重、分四个 warp 求和、分十六个八线程组求和。另有一次 shared 标量读，每 lane 4 B，每 bank 不同 word 最大值分别为广播 1、未 padding 列读 32、padding 后 1。 |
| E20050、E20001、examples/instructions/warp_issue.cu | 满 warp 真 SHFL 数据依赖，用 1 warp/1 链、8 warp/1 链、8 warp/4 链分开 TLP 和 ILP 对照。每 warp 动态目标指令数 N=4100 或8196，单独一 CTA 在一个 SM。时钟窗含一开始的同步、回边、所有 lane 终点的比较和 CTA 归约。每组另有一次热身，五次取中位。E20001 的 31 cycles 是 CREDUX 依赖测试，1.70–1.71 warp-inst/clk/SM 是 QuACK 历史独立发射，r4 的 25,600,000 条/CTA 按最慢 CTA 周期归一。 |
| E20005、E20105、E20101/E20102 | nvbandwidth 10 个测试的 30 个格按实际矩阵行列、请求者和数据方向列回。常量缓存字段标出恰 U 条寄存器索引 LDC 的 gate。两份张量曲线及此缓存模型引用同导出的 CycleScope MIT 全文。 |

[检查程序](opt04_a_verify.py) · [运行状态、版本、cubin SHA 与逐行输出](opt04_a_verified.json) · [三种目标的反汇编节选](opt04_a_sass.txt)

核查时另开空临时目录，只放导出中的三个源文件及从 E20001 取出的 PTX。Python 以 `-I -B` 运行。两份 CUDA 在 nvcc 13.1.115、g++ 10.2.1 下编成 sm_80、sm_90、sm_103 六份 cubin；sm_80 的两份可执行文件也用 cuobjdump 核实际内嵌机器码。E20001 旧 PTX 以 sm_103a 重汇编，函数相对 PC 0x40 仍是 CREDUX.MAX.F32。CUDA 查询结果 count=0，两份真机入口均返回 77，没有新增设备周期、带宽或峰值。

三种 CPU 参数均通过（257/1031、1/9、65536/262145）；在本机标准库上对应最后下标 208、0、40917。零项、负步数、超出 uint32 各退出 2。SM80/90/103 的索引链回边均是 LDG 输出 R9、下一轮 IMAD.WIDE 以 R9 为索引，控制输出后读第二个 CS2R。SHFL 的两个特化均保留 1 条自依赖、4 条不同寄存器的自依赖和末尾 BAR.RED.POPC。程序使用一个 CTA，测得的是这个片段所实现的速率，和原作者 B300 r4 没有同操作或同运行关系。

在本讨论目录复查。最后一个可选参数为固定 QuACK 0735c7d4 中 global_memory_coalescing.py 所在目录，只供编辑核原算法。没有该参数仍可按 R18 原工况、四份 gpu004 历史快照和 CPU 检查、实编校验读者工件。KernelSchema 读者仅需示例 README 所列导出文件与对应的标准工具，不需这些编辑资料。

```bash
python -B opt04_a_verify.py ~/gpu_wiki_portable_work_20261204/gpu_wiki /tmp/gpu-wiki-r04-a-MLOHqYAI
```

## R03 清理回归与 R05 独立检查

1. R03 opt03_a_publish.py 第 83 行用 `(?:key|line)=\S+` 清隐藏来源坐标，意外匹配实际字段 `sec/line=64/16`，且跨过中文分号吞掉 `streaming，8192`。在 198 个基线文件遍历所有 `line=` 和 `key=`。全部 60 个 `line=` 落在 H100 原 20 个计时/带宽印刷行（每工况两行，每行三对），还原为 E21103 的 10×3=30 个 sector/line 对。另 13 个 key= 均是来源 ID。R05 对每对值和每个 ms、GB/s 应独立从 R18 原行比对到同一个实际工况。按原 CPU 帮助函数逐一复算的 10×128 个槽、128 个别名槽及 9×32 个 warp 首址均吻合。全 warp 原报告另有 17 个计时工况，各自两个数字和新表同格复核。[逐命中清单](opt04_a_cleanup_matches.tsv)
2. R03 第 62 行把相邻的方括号一概解释成 Markdown 引用。去除实际已定义的引用名后，198 份输入共 69 个技术下标，9 种拼法。60 个矩阵下标/模板出现在 B300 方向说明、测试矩阵和来源摘要，E20005 如今以显式矩阵行列列全 30 格（16 个有效 memcpy、4 个 latency、10 个 diagonal N/A），E20024 也保留 host 对照行列。H100 的 `tile[lane][0]`、`tile[32][32]` 已还原。E20105 的 `c[0x3][R]` 恢复原计时窗限定。另六处原子 `desc[UR4][R2.64]` 是两个操作各三目标，R03 静态表专用支路已经保全。重用清理器时，来源坐标须限定于真实元数据字段，仅识别已定义的引用标签，在代码范围保留地址下标。本轮使用显式读者表，不再让文本清理器改写这些操作数。
3. 用 gpu004 固定版 f2b4f8fb 的 b300.measured.json 和三份 repeats 中的 measured 子对象直接读七个样本；四组 min/median/max 全部匹配。每样本是 3 次 kernel 的平均 ms，100 万 hops 恰使数值与 ns/load 相等。完整环校验在计时**之后**另发 kernel。CycleScope r2 只给摘要，协议 4 KiB/2 MiB/1 GiB 和固定 probe 8 KiB/2 MiB/2 GiB、不同 hops 是不同证据层，保 6.2% 超 5% 和缺 near/far。R05 应按原表独立复算并检查这些条件。
4. R03 有数个小节的题目错配到前一段。在 E21101、E21103 按实问题修正题目，显式锚名保持可解析。将后移的 26 条 fan-out/warp store 与 3 条 HBM/softmax 对照映射到其真实新节。R06 用 [29 项坐标增量](opt04_a_mapping_delta.tsv) 按 `old_path,old_fragment` 覆盖 R03 对应项；[38 项物理行增量](opt04_a_lines_delta.tsv) 则按 `old_path,source_line` 覆盖。原映射的键没有新增或删除。
5. 原 R03 校验器写清单前的只读断言已通过，覆盖 11,095 个映射、326 个真实 SASS 直方图、17 组已分类与相关工况检查、全部原冷读断言。该校验器后半会改写历史 R03 清单。当前阶段的 R04 文件身份和新增证据以本页的清单为准。R05 请独立从只含 Wiki 的路径读指针环、两个 K 图、CTA 置换和同工作量 SHFL 的分母。
