# R09 读者 B 复测回执

在空临时父目录单独复制 328 个 Wiki 文件。从根、卡/微测、五栈和 NCU 采集版 README 重做原先的14题，全部可以闭卷作答，误开的无关正文为0。另四个交叉题亦取得答案。先冻结 [18 项本仓复答](opt09_reader_b_answers.tsv)（SHA256 275d05748df14d4819f82f1c788e8233d5c3d0d3eba3d1a95f8b75d420767a68），再打开固定源码和测量原件。R08 的[14项原初答](opt08_b_initial.md)（SHA256 3147d03cb670832712ecd984aacf12d2d66d7d9b7fadc3913f4e7c1c1ea0c82b）经重算原样保留。当时 11 通过/2 疑义/1 错误，复查证明原14题中4项的资料或技术有错。本次复读与溯源均为14/14通过。该前后比较仅限同14道题。

|工单|从新 Wiki 实际取得的结果|复核方式|
|---|---|---|
|B01|NCU 2025.4.1.0→L20D 的本地 TSV 含实际输入、每窗按序的每个 launch 纳秒、五窗和与中位数。以程序读取 nvfp4_fused_moe case 7 得 133.152 µs，mxfp4_gemm case 0 得9.920 µs。人工A窗换输入另得4 µs。|逐个比 200 份原 CSV 的 NVTX capture、ID、原始 ns 与 20 个 result.json 的逐 launch、五窗、median。1900 个时长、1000 个窗、200 个 case 全相符，505 单窗、495 多窗；没有同窗 DRAM 字节或 PC stall 指标。20个 grouped-masked case 略去的 provenance 是源说明，固定两个 make 的张量构造均不使用此字段；实际输入设置逐个匹配。|
|B02|CUDA C++→E50031 可分清静态实例与派发、dtype 与 dv 的 else；FP16、dv=96 要 half,float,128，force 也能触发 split。|562 行各指向固定实际源码并能在标明位置找到具名调用。另直接截取 6f644f9e 的原 Hopper combine 函数，编宿主 C++ 模块只用记录类型/维度的叶，FP32/BF16 两标志 × dv=63/64/65/96 共16分支与本地 TSV 独立求值均符。再核两个 Hopper ABI 源、传统 forward 的 else、SM90 QK=64 的 V>256 / 64<V≤256 与 FlashInfer 的 SM120 D64/D128 小分支。|
|B03/B07|CUDA C++ 索引按 RoPE/TopK/量化可直达 E50025。普通原位 RoPE 写 q/k，返回 None；Llama3.1 有自己的三个频率参数。CuTe DSL 的两个 RMSNorm quant 说明原快照将 out 写成 BF16，实际示例预分配 FP8；fused 还更新 residual。softmax 可给每请求温度。|92个 fi-trace 的局部首表与各自固定 JSON 输入/输出集合 92/92 匹配，92/92 有可见标题且正文标明其原 fi_api。对真实公共 Python 定义做 AST 比较，92/92 的参数名、顺序、positional/keyword-only、默认值相同（实例方法按绑定后签名去 self）。抽核 0cb2bc9b 的原位返回、阈值多态、FP8 initializer、Cuda FP8 分派和 E4M3 DSL store。按接口查历史记录和实际 API 已能分开。[92 个签名及原代码位置](opt09_reader_b_api_signatures.tsv)|
|B04–B06|CuTe C++ 索引按 STORE、具体 SM80 atom、Hopper 例67/68到同号表。例67/68 的第4/7实参各自配 A/SFA、B/SFB；有无指针对应普通/分组。例中的两个 OutputTileShape 是位置不同的 shape/count。SM103 与 SM100 已分别给出。|14 张新表469个具名记录，543个固定源码位置逐一可寻。以 CUDA 13.1.115 + CUTLASS e8ecfad7 对74对真实 STORE/LOAD 编译370个静态断言，分别检查两端展开式、LOAD/STORE 反向及 RefLayout 所取成员。再核对例67/68的具体 CollectiveBuilder 及 SM80_16x8x8/16_F16F16F16F16_TN，在各自声明中读取 ALayout。原9个 SM10 错位标签已清除。|
|B08/B09|MI308X/MI355X 的公开 rocprofv3 命令声明了自备工作负载，LDS指令比和wall time分开。保留 GDN 的独立 P50 窗。根索引只写实际微测 E2 段，旧两个删链接残片已清除。|两处原应用域与 AMD 原字段同前轮固定源。无 ROCm/GPU，复核命令形态、程序占位、分母与实际证据边界。正式渲染的所有本地 href 均落到发行物，E号与文件一一对应。|

跨 A 的复测从 E80003 另写 PTX 8.8 m8n8.x1.b16，在 CUDA 13.1.115 以 sm_75、80、90、103a 测 load/store，8个正/负结果与该页一致。E60002 的 (2,3):(1,4) 可达偏移 0,1,4,5,8,9；将 stride 改2变为连续的0–5。E20110 的 87.78 cycles 在 CycleScope 8cc965b1 的公开 sources.json 449 行实为 blocked try_wait、扣三项偏置、两种完成合样，2,048 次/卡，两卡各88.36/87.24。E20019/E20050 的两种 SM 率依各自 warp、ILP、回写条件归属，没有把一张卡的吞吐充作另一项单指令延迟。

CUDA 13.1.115 下，教学 block16 的 sm_103 拒绝，sm_103f/103a 各有1个相对偏移 0xb0；完整例89同一锁定 cubin 哈希 013a901c…，两个 PTX/SASS 各8对8，首相对0xc080/0xf380。用 SDK 自带 Sobel 报告实取 PC 0x7ff17525d470 的 274/372 个本 reason 命中（73.7%）、SASS/PTX 与源第78行。CycleScope 500个 case 的 ordinal、发射几何、三项 active.max、SM kHz 与固定参考 TSV 全相同。新样例 CPU 输出仍能分出 BF16 路由/尾行；两个 .cu 编译、cuobjdump 和指针链自检（entries=19, steps=58, last=3）均通过，实机运行入口均退出77，环境没有可见 GPU，未重测设备周期。

本读者 Python/Mistune 独立解析50个目录、255 Markdown、205正文、3023个显式锚、1270个本地链接、58个数据TSV。每层目录都直接列本地子项。17个可选 HTTPS 仅为六个科研、许可或官方文档地址，运行本地例未点开外链。额外源码/报告只在封存后用于验证。未打开受限知识库存储树，未改正式 Wiki、原始材料或 Git。原14张 CuTe 表869条投影改为469条具名用例；旧资料的671项跨实现/缺主体投影撤下、124项按具名字段重新核、74项逐对还原，不能把两版行数当作一一对应。原投影记录保留在[逐项处置表](opt09_b_type_coverage.tsv)。

正式目录、孤立副本、候选目录逐文件算大小和 SHA，三份清单与作者冻结清单逐字节相等，均为 **b39ed108fe9f69bb8ba4c388c28b47de6122be04427780f8945c395923575921**，328 件。[本读者独立脚本](opt09_reader_b_verify.py) · [核验统计](opt09_reader_b_checks.json) · [作者保管的冻结清单](opt09_final_sha256.tsv)
