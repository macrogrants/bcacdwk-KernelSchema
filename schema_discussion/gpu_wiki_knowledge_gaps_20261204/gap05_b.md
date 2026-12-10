# R05B　NCU 原报告、指标与跨工具窗口

9 张工单对应 Q01–Q13、V01–V04，以及并入的 A10/A11、M08、B12–B14。新增 [E40017 校准分母](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40017-calibration-denominators-and-metric-scope.md#calibration)、[E40018 六份 A4500 action](../../gpu_wiki/profile/nsight-compute/nvidia-sm86/2023.3.0.0/E40018-rtx-a4500-sobel-transpose-and-double3-actions.md#samples)、[E40019 自测](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40019-workload-preconditions-and-profiler-windows.md#workload-preconditions)。三个 TSV 为 34 个校准/解释行、6 个厂商 action、60 个精选自测摘要行。总计 27 个正式文件，其中新建 10 个，包含 1 个 Python 3 标准库算例。每个工单分别给出处与未能复原的条件。[九工单签收](gap05_b_orders.tsv) · [开始前文件指纹](gap05_b_before.tsv) · [交付文件指纹](gap05_b_files.tsv)

## 从固定证据得到的补写与纠错

- H100 内部固定 cutex 二进制为 2025.1.1.0 build 35528883，读取用 2025.4.1.0，真实 raw 不含重复列。八个 SDK-only breakdown 名、原 action tensor elapsed 57.9798617%、active 和 PC 原样本缺项均能定位。对另一个解析器用合成输入检验，给同一 PC 两条值可出现 SASS=3、line=8、coverage=1；重复宽列与长行覆盖层级不同。dump 的条目数也可能包含错误值，导出的对外摘要还可能截断。[原反例与附表逆查](gap05_b_checks.txt)
- ATH 开发层的词表、JSON 和正式 verb 回执各依其源。记录只写 NCU 2026.1；GPU1 报告原名 B300/GB110、nvidia-smi L20D/CC8.9 与设备属性 10/3 分开记。GPU2 两种最终窗的 BF16 warp mma.sync 同样有 93.78 / 93.74% tensor active，不能改归 tcgen05 专有。三份快照共 60 行，保留缺值。18 个工况、19/0/1、K2 前置失败、GPU1 FFMA 两个时钟未配对的参考值、层归一化的 3 读 1 写、atomic 正确性不判界和两次独立时间均给可复算条件。
- A4500 六份 NVIDIA 示例逐个读同一个 range/action 的 12 个原 metric（6×12=72）和 Session；盒内报告原 producer 2023.3.0.0 build 33266684，命令路径 2023.3.1。原厂既有手册的四张 RTX 2080 Ti 图单独读像素。其中 L2 的 L1/TEX Store 行还显示 52,947 Sector Misses to Device，按单项算的 99.37% 与图中 Hit Rate 99.41% 并列，不猜原报告/采样 pass。厂商 SDK 场景、厂商手册、公开 GB300 研究均与内部原件分别署明。
- 旧工具分片在额外深读时，补了 DeepGEMM-for-sail 两个 launch 累加周期却仅保留末条时间，以及 NCU/ACU 的 active/elapsed、读带宽/整体吞吐、sector/request 区别。FlashInfer 的形状 definition、写入清空过的 PM 事件缓冲和 AMD CK 的逻辑 bytes / 平均 ms 属不同测量。旧 B200 CuTe 与 forward 的两窗保留原数；历史 eGPU 表没有未插桩基线或 producer，不给其补分母。有原值的均已先补在 Wiki。
- 34 份已获公共 B300 报告中有 18 个不同文件名，最后校验按 **34 个内容 SHA** 关联固定 Session 与原记录后，实导 34 份、得 28 对 DRAM 与 0 份所列六个 hazard/two tensor 键。basename-only join 会覆盖不同 campaign。外部后续只为 B300 的新实物，不给这份 ATH 历史摘要补 build。[复核脚本](gap05_b_verify.py)

## 分片、权属与可重跑检查

[87 行源与回执](gap05_b_sources.tsv)列固定 blob/原件或已由正式 verb 返回的 SHA、适用位置与落点。按旧 661 项工具轴坐标保留全量对账；其中 28 个标作「原工具源码已定位、逐模式待处理」的坐标回到固定 blob 与上下文，补 5、既有 23，另 4 个相关历史坐标分开列。其余 629 保留原处置，不以本轮题目宣布逐项复读。两个历史章在原账区间以外的正文另由章节与行号签收。FlashInfer 的 trace/dump/test、新增 CK profiler、ATH backend 四个未实现 verb，以及已有 Nvidia SDK 与截图均有独立来源行。[661 个旧坐标及本轮处置](gap05_b_old_tool_scope.tsv)

运行 `python3 gap05_b_verify.py` 可根据本讨论环境的固定原件重做证明。Wiki 里的算例只需 `python3 examples/profiling/profile_denominators.py`（从 Wiki 根目录），三行输出不依赖外仓、SDK 或查询权限。正式跨链含 E10029↔E40018、E20007→E40017、E50012↔E40006。用实际 Markdown 渲染核对本轮 157 条本地链接；R4A 固定图、PDF 和 SDK 检查、R4B 全部 24 个旧工单也重新执行。未运行新 GPU profiling、未复制厂商示例原报告或原图，未接触 ATH KB 底层、证据、运行缓存或外部网络。[渲染链接](gap05_b_rendered_links.tsv) · [R4A 重验](gap05_b_r4a_check.json) · [R4B 重验](gap05_b_r4b_check.txt) · [缺件与 R6/R7 交接](gap05_b_limits.tsv)
