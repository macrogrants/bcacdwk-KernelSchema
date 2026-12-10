# R08 B 独立冷读与溯源验收

固定交付物包含 327 文件，逐项大小与 SHA 均符合 opt07_a_final_sha256.tsv（a955a16c906aa0113fdd28f3179e6ad3501d723b72019eae0a3ef9f1ae617881）。闭卷初答先封存为 [opt08_b_initial.md](opt08_b_initial.md)，SHA256 3147d03cb670832712ecd984aacf12d2d66d7d9b7fadc3913f4e7c1c1ea0c82b。冻结后才打开科研原件、固定代码和父仓有权核验的报告。未读 R08 另一读者的答案。正式 Wiki、原始来源和 Git 未修改。

**14 题初判为 11 通过、2 疑义、1 技术错误。** 逐题走过的目录、数据行、改值结果和分母均在初答中。真正误开的无关 E 正文合计 0。Q14 的 E50028 是索引中看过并舍弃的一个候选，未打开。Q2 所述 2 次热身/5 次 P50 属 E21503 的另一个 GDN dispatch，不能回填记录 72.7% 的位压缩 mask 的历史测量参数。Q4 关于“当前 Wiki 仅能算人工题”的读法成立，溯源发现 Wiki 的原记录缺失说法错误。Q9、Q14 的疑义由原文件证实，因此按**历史事实与可执行合同**复判原14题，10通过、4项有技术/资料错误（Q4、9、13、14）。复判不覆盖冻结分数。独立的反例仍成立：整核加速不能导出单条指令周期，分配了静态 PC 不能推出动态 stall。同一 MoE 输入即便去掉一次舍入仍给同一结果，单个通过样本不能区分实现。

## 出版与离线入口

50 个目录均有 README。各下级目录、同号正文与 57 份 TSV 在其父/本目录 README 直接可达，205 个 E 正文标题均与文件编号一致。检查 Markdown 中直接书写的 1227 个本地链接/锚和首部显式 E 号目标，没有失效文件、找不到的锚或标签与目标文件 E 号不同。B03 是“存在但跳错接口”的反例。编号+英文 slug、卡厂/板型/主题、工具/SM/采集版便于导航。E50025 的 slug 与索引只写一般库调用和 workspace，已有 39 个 FlashInfer 接口锚包含 RoPE、sampling、量化，精确术语在叶目录标题下很难找到。E21503 的同一页混多组 MI308X 工况，段内需再固定具体算子。README 的 E3 空范围见 B09。

独立扫出 17 个 HTTPS 链接（6 个不同地址），即两篇论文及 CC BY、两份 NVIDIA 指南、一个规格 PDF。另有本地 CycleScope MIT 许可。它们提供具体归属/手册补充，已运行的程序未访问这些地址。本仓示例区由 8 Python、2 CUDA 源、1 PTX、1 SASS 摘录、1 CSV、1 JSON 组成，6 个子 README 明列进入路径和所需标准 SDK。发现原脚本残余的参数串及删链接后的孤立短句，见 B08、B09，无需重新引入私仓链接。文档注明“数据不够”的地方应区分原始来源、本仓可见数据、测量本身没有该 counter。B01 对三个层次造成实质混淆。

## 核对的原件、程序与测量

|对象|独立核对及结果|
|---|---|
|卡、微测|Jarmusch 等 arXiv 2507.10789v2 PDF 的表 I/II 对应 GH100 PCIe 128/64 FP32/FP64 和 80 GB HBM2e，SXM 屋顶线重算 989.4/3.35。MI308X 位压缩 mask 的固定原记录确分 LDS 指令计数和 GPU 时间派生百分比。LeetCUDA a7d8838 的 kernels/sgemm/README.md:469–470 与 E21302 的非方形工况 23.87239/19.24333 ms、swizzle 2048/NOOP 一致。|
|CUDA C++|核历史 mxfp4_gemm/problem/reference.py:4–22 和 bf16_fused_moe/problem/reference.py:70–76 的 alpha/C、逐处 BF16 与原位写回，实际运行 mxfp4、fmha、moe 的 CPU 例。更改分数得两路 .2197265625、.6015625，BF16 y=.8203125。E50031、E50025 缺陷分别用 FlashAttention 6f644f9e、FlashInfer 0cb2bc9b 逐支/逐字段比回。|
|CuTe C++/DSL|例89 e8ecfad7 的 1SM/2SM mainloop 及 tile_atom_to_shape_SFA/B 在 examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu:134–151,385–386，随附地址枚举重得 512/1024 个物理 scale。QuACK 0735c7d4 的 quack/cross_entropy.py:752–757 实取有效 target 权重总和，两行权重换 2、1 得 1.02009026。DSL 4.4.0 固定编译日志证实 sm_103f 到 OpError 的前端白名单。C++ traits 尚有截断选择条件，典型74行及全批前筛列 B04–B06。|
|PTX/SASS|本机 CUDA 13.1.115 将完整教学 PTX 的 .target 与 -arch 同改作 sm_103/f/a，返回255/0/0，f/a 均为单条 0xb0。用完整例89的固定原 PTX 23f58b9d…与 cubin 013a901c…重新 cuobjdump、逐完整函数配对，两个 8 对8 的首偏移 0xc080 / 0xf380。另用裸 ptxas 默认参数重组原 PTX 产生不同 cubin SHA、同样首偏移，可说明为什么要锁同一构建。|
|工具与测窗|用本机公开 NCU 2025.4.1 Report Interface 读 Sobel，range/action 0/0，实取 372 个 long-scoreboard samples、5个 PC，0x7ff17525d470 得274/372、SASS I2F.U16、PTX 与源行 78。L20D 的20个 result.json 配全部200个原 CSV，以 CSV NVTX 窗分组并校验 ns/µs，1000窗与200个 median 全对齐、0差异。CycleScope 8cc965b1 的 full_gpu/reference.tsv 500个 case 与 E40010–16 的 ordinal、grid/block/cluster、active.max 三统计量、SM kHz 逐行对齐，500/500。另核 cases_triton.json 的实际 6465×96 和 runner 对 shape 的读取。换输入的人工五窗为6.5/4/1/3/5 µs，中位4。|
|可编译微测|两个 .cu 以 nvcc -O3 -std=c++17 -lineinfo -arch=sm_80 各编二进制与 cubin。指针链的静态核中两次读钟、1个循环 LDG，CPU 自检换 entries=19, steps=58 返回 last=3。发射例两个 kernel 合有5个静态 SHFL、4个读钟点。两个可执行的设备路径均按预期退出77，没有可见 GPU，未给历史或新增 GPU 运行成绩。标准库地址枚举、profiling 分类器、Python 工具亦已运行。|

## R09 修订与复测

[精确问题清单](opt08_b_findings.tsv)列 9 组，逐组给文件/行、固定原件、影响范围和复测题。[92个接口锚的原始字段对照](opt08_b_trace_anchor_audit.tsv)列出实际落点、先看到的表、为该接口多给或少给的字段。[CuTe 三列表的59组检索键](opt08_b_type_audit.tsv)列出具体 TSV 行。

- **B01。** 已有 200 个原始工况可复算，nvfp4_fused_moe case 7 的35个 launch 合出五窗，中位 **133.152 µs**。该源记录 NCU 2025.4.1.0，两次初始 warmup、每形状五次 warmed forward、每次窗外 replay 输入和逐窗 L2 驱逐，NCU cache control=all，申请最高时钟并采样。应依既有发布范围使这些条件和可共享的量值对读者可见，别把原报告说成缺数据。
- **B02–B03。** 动态 FlashAttention 派发的分支极性，以及 92 个 FlashInfer 锚中 17 个首表的 I/O，都会让调用者走错分支或读错写回对象。另6个 FP4/FP8 MoE 锚隐藏的 routing 身份有不同数学意义，I/O 同形检查不足。E50025 应使目录读者能从 RoPE、采样阈值及量化入口找到实际接口。
- **B04–B06。** 74 个 TMEM 条目丢 STORE 主体、不同 CUTLASS 成员或模板参数被拼成等式、3张表9处写错 SM10。14 表869行的碰撞筛查有59组检索键、373条不同值，其中有些只是不同的真实特化，修订应给出足以区分的完整键。不能用数字行数当作同样多条技术错误。
- **B07。** 快照把 quant 输出标作 BF16，固定实现和原测试 initializer 用 FP8 out。softmax 支持每行温度，min_p/top_k/top_p 支持每请求阈值。原 JSON 的 shape:null 不能一律翻作必须是标量。
- **B08–B09。** MI308X/MI355X 混入项目脚本选项，重复归因段落。根的 E3 空编号段和两处删链接残词可在同次修正。

结果适用于固定的 327 文件。五栈的代表样例可以运行，有硬件要求的项目按证据只核到主机/汇编/静态层。涉及大量 API 或 traits 的行表以及历史五窗入口仍未达到冷读者独立执行或复算的要求。后续复查应保留原初答，另记修后命中与简短负例。
