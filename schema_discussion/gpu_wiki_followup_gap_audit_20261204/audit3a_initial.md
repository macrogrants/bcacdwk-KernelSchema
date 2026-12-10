# 独立冷读 A 的初答（R3，不回填）

副本 `/tmp/gpu-wiki-followup-r2-02wskdt3/gpu_wiki`，在该目录同级 `start` 的 `unshare -Urn chroot` 中完成，无网络、原始仓或 Git。在 `/gpu_wiki` 下按发来的相对路径读给定 README。首次进入正文前已独立写下 S1…S8，再看仅有题面的 A01…A11。自拟题见同目录 `audit3a_initial_questions.md`（241360655249a3c6a45c4639fc25f6fa9a025ce393977abfd7f3fdf0a422a9fb）。作者题不是我生成的未见题。冷读沙盒全部文件相对 ./、按 C locale 排序、sha256sum 每项及其输出的 SHA 为 `d404d71a690b30d0c4c110cf2b74ebe617f491b0c8e131da9fa33269304a28ee`。

## 自拟题

起点均 `/gpu_wiki/microbench/nvidia/b300/README.md`。下表的层是从起点到首选正文看过几层 README（含起点）。相关/全答按首个正文整页能否独立给出带有证据限定的回答计，两段在同一文件仍只算一篇；无关正文是未提供题目所需具体证据、折返的文件。不把打开的索引及局部文字查找算作搜库。跨文件范围另记。初答是**冻结当时能诚实提供的回答**，不代表全部源材料已穷尽。

|题|首选正文/段及入口文字|层；相关/全答；无关；跨文件搜索|初答、再找和疑点|
|---|---|---|---|
|S1|E20017 `alignment`→`global-ld-conditions`，全局向量读写|1；是/否；1（E20046 的估算未给该格字节计数）；无|实机 DRAM→reg cold，连续 512 MiB、592×256、每线程 16 B、16 B 对齐，v4=6154.52 GB/s、16 sectors/request；另一次连续 512 MB、1184×256 的事件+NCU 是 4001/5682/5909 GB/s（32/64/128 bit）。须先问要标量还是向量及是否使用读回。首文未给所选格实传字节或完整计时边界。E20004 交代有效负载/整核 event 与一次 NCU launch 的 (DRAM read+write bytes)/GPU ns 两种口径；不凭前一读速推总线实传或 D2D copy。|
|S2|E20017 `global-ld-conditions`，全局向量读写|1；是/否；1（E20105 查 sector 未解实际请求的实测）；全 Wiki `rg -l` 一次无匹配|若满 32 lane、32 B 边界起、每 lane 4 B，理想覆盖按地址枚举，步长 4 B=4 sectors、步长 8 B=8，均交付 128 B；不是 DRAM 总线 transaction 或页内 NCU 实测。所见 scalar stride1 示例为 4 sectors/request，stride 1/2 另有 2334/1583 GB/s；v4 每 lane 16 B 是另一组，stride 1/2 为 16/32 sectors/request，不能代 scalar 的实测。还应指定起始地址、活动 lane、缓存命中/计数层。全库只搜了明确拼写，没证成全库没有对应计数。|
|S3|调度索引→E20016 `wave-step`、`grid-sched-conditions`，满波与尾波|2；是/是；0；无|148 SM，每 SM 2 CTA 时一波 296 槽。296 CTA、block128、动态 115712 B、2 CTA/SM、等工作量五次那格有 148 个 SM、顺序精确比例 0%、blockIdx/dispatch Spearman 0.20168。能知道驻留预算、所试 grid 分布和统计次序；没有下一个 block 的目的 SM/精确接替时刻保证。给定本核资源与 grid 才能判断实际低占用。|
|S4|E20004 `ldgsts-tma`，LDGSTS 与 TMA 流水|1；是/否；0；无|首文同卡 4 级、64 KiB 在途/SM，LDGSTS/TMA=7024.05/6961.02 GB/s，逻辑载荷/整核 CUDA event，3 批各 30 样本的中位取均值。LDGSTS 也异步。回看索引→E20032 `cp-async-legacy-variants`：1 GiB、4 stages、best-of-N 同步 LDG/STS、ca、cg、TMA 为 3589/5666/5744/5476 GB/s，LDG/STS 经寄存器。E20027 `bulk-tile-windows`：另在 32 线程、线程 0、32 KiB 单发，expect_tx 前至 try_wait 成功后同址/跨址=616/1516 cycles；这个窗含完成和等待，代码无实际消费 warp。区分目标是 copy 整核、能看见通知或消费者真实用数。
|S5|E20007 `fma-rn-f32`，FFMA 单链|1；是/是；0；无|FP32 fma.rn.f32→FFMA，展开单条结果喂下一条，4.06 cyc/op。独立累加的 op/cyc/SM 同另一实验，这个单链无法给出 TFLOP/s；需实际活跃 lane/warp/SM、频率、独立并发、每 FFMA 两 FLOP、时间窗。|
|S6|调度索引→E20034 `named-barrier-variants`，只到达与等待费用|2；是/是；0；无|bar.arrive 最多 256 参与者约 29 clk；256 参与者 bar.sync 立即数/默认约 38 clk，寄存器 count 约 50 clk。同一 CTA 可做生产 warp arrive + 消费 warp sync 各 32 人计 64 的握手，正文仅给此握手正确性。16 IDs 每 CTA，跨 CTA 不能用这个 bar；普通 shared flag 的忙等、内存次序及生产延时不在屏障数字内。先问同 CTA 还是同 cluster、实际采用什么协议。|
|S7|E20048 `matched-shapes`，整次 GEMM 的形状和时长|1；是/否；0；无|首篇有整核实机，单 SM MMA 无法折算整核用时。举实机 BF16 M64,N=K=8192，四次记录的中位 0.028400/0.025557/0.026157/0.025586 ms、302.47/336.11/328.40/335.72 TFLOP/s（2MNK）。回到索引 E20049 `ss-ts-peak`，再看 E20046：示例模型 148 SM × 1.902 GHz × 每 SM 每周期 MAC × 2；BF16 SS/TS 2290.0/2048.3 TFLOP/s 为计算上界（TS 假定 A 需先 cp），不是该 shape 时间。需先问精度、M/N/K、供数和时钟。|
|S8|E20023 `local-and-remote`→`dsmem-conditions`，簇内 shared 与多播|1；是/否；0；无全库，仅 B300 跨文件查距离/DSMEM 一次|同一 32-bit 依赖链本 CTA 38.01、peer 201.01 cyc/load；另一 clock64、blockDim1 环 29.00/198.96。只在同一 cluster、peer 仍驻留的 CTA，不能推任意两块；32 个 cluster2 摆在同 TPC 相邻偶/奇 SM 是独立放置观察。首文没有各物理距离的配对曲线；这是缺证据，不能据它声称距离无影响。按 B300 全子树拼写查找仍无命中，不能证明不存在其它措辞。|

## 作者题

默认起点同自拟题；A03 起点 B300/memory，A07 programming/cute-cpp，A08 microbench/t-head/ppu001，A09 microbench/nvidia/h100-pcie，A10 microbench/nvidia/b200，A11 B300/tensor。各从对应 README 行或锚点开始，均 1 层、0 篇无关正文、无全局/子树搜索；所有第一正文相关。单篇全答逐题计。

|题|首选及补读|单篇全答|冷读初答|
|---|---|---:|---|
|A01|E20020 `atomic-contention-curve`|是|C=32 得 517、全同址 1.48 Gatom/s（每秒十亿次原子，整组操作；C 是每地址线程数）。历史曲线无 dtype、launch、具体时间窗；独立 FP32 槽的 launch 无法回填。|
|A02|E20107 `control-branch`→同文 `synchronization-cta-release`→E20034 `named-barrier-assembly-targets`|否|BSYNC 重汇合，谓词开时 taken=0/1 对 envelope 13/16，fallthrough resolve 8/6、resolve 0/3 cycles。CTA 的 BAR.SYNC：16 中 8 晚到的 16.31 barrier、3.02 not_selected 是归因分量；16 都同时到达直接窗 84.19 cycles。服务起点相隔 2 cycles，ceil(start+14) 模型放行，5 cycles 为停顿归位距离。BAR.RED.POPC 计谓词、经 B2R.RESULT 回写寄存器，静态反汇编证。|
|A03|E20039 `constant-cache-conditions`→E20103 `constant-load-service`|否|64 KiB/16384 u32，4 B 对齐，1 lane 同址、4096 回，历史 ld.const/LDC(LDCU 族) 117.44、ld.global.nc/LDG.E.CONSTANT 155.81 cyc/load；没有逐 opcode 单独的 LDCU 常量计时。模型 pred_on=1 LDC/LDCU return_chain 2/4；return_interval 2，warp group 4，常规 issue/result/completion=0/1/1 是结构约定。|
|A04|E20043 `dynamic-shared-residency`→E10001 `execution-limits`|否|CC10.3、580.105.08、nvcc 13.2.51，每 SM 233472 B、每块 1024 B 预留。75 KiB 请求三块恰好，76 KiB 只余两块。1 KiB 步长的 occupancy API 每 SM 最大可驻留 CTA/函数，不是时序实测。默认/opt-in 49152/232448 B 每块，查默认并对函数 opt in，还要核静态/动态总量和其它资源。|
|A05|E20005 `peer-direction-matrix`→同文 `nvlink-p2p-conditions`|是|SM write [1][0] GPU1 发起、payload 1→0，717.387 GB/s，逐格 512 MiB、CUDA event、7 样本中位；逐格 sum 各自计时。另一组 GPU4↔6、两条 CE stream 各 16 MiB、共同窗，折合每向 451.97、两向合计 903.94 GB/s，无法分别还原两 stream。|
|A06|E20022 `tma-gather4-conditions`→E20027 `bulk-tile-windows` 作旁证|是|4×256=1024 B/gather，148 CTA、每 CTA 512 gathers、4 stages、random4/cold，原报 592.43 GB/s、496.4 cyc/gather4，具体时界未给。32 KiB 单次 bulk 完成 cycles 不能替换 gather 这些量，同址/跨址 616/1516 是另一条路径和窗口。|
|A07|E60021 `sm90-epilogue-schedule`|是|Auto 仅接受精确 fusion::LinearCombination 类型并落到 NoSmemWarpSpecialized；自定义融合不满足，row-major 不替代。显式 TMA 逐边检查 bits×元素对齐可被所需 128 bit 整除，FP16 C4=64 bit 失败，D16=256 bit 通过，继续加 D 不修 C，也不改变 Auto 融合判断。静态 builder 条件，非吞吐或某核已运行。|
|A08|E21601 `aiu-transfer`→E10021 `ppu0015-aiu`|否|128/16=8 warp=256 threads/CTA。128×64×2=16384 B 计一次 payload；热身一次、event 围 1000 个整 kernel（搬入 shared、wait/sync、解 swizzle 如适用再写回）。无时间无 GB/s。M890/tc02 的 AIU 有 2D/5D，实现及每 bank 组 1024 B、global 覆盖 64 B、128/256 B hint 都不给实测速率，不把 tc01 旧例迁到它。|
|A09|E21403 `dense-fp8-gemm`（直接跨目录）|是|2048×4096×8192，原印 H100 PCIe 0.759、5080 0.217 TFLOP/s，cuBLASLt FP8、100 次均值。仅 RTX5080 8192³ 图 11 写 4.710 ms，2MNK/t=233.44 TFLOP/s 与原印 0.233 相差约 1000。其它形状没有等精度时长，不统一改量纲。|
|A10|E21002 `decompression-inflight-chunks`→同文 `compressed-spmv`|是|64 KB 行 71.70 GB/s、深度2、饱和批512、对串行最大60.61×。100 MB、100 热身/1000 均值，方法节 85% 的每操作吞吐/峰值单操作吞吐与表注约 85% 峰值吞吐原述不同；饱和约5%边际增益，GB/s 输入/输出端未明。circuit5M 99.95% 稀疏、4.94 GFLOP/s/201.44 ms（10 热身、100 均值）；3.16× 是软件压缩表示对未压缩估算，缺逐矩阵配对基线与 DE 隔离时长。|
|A11|E20003 `mma-issue`→E20048 `matched-shapes`|否|BF16 M128N128K16 每发 commit/wait 冷 733、256 发热均 334.6 cyc；256 发仅末尾等约 65.5 cyc/MMA（组均发射节奏，非一次就绪）。每条 524288 FLOP。欲报 BF16 M64 整核需 E20048 的 64×8192×8192 同次完整调用中位，四个 ms 见 S7。|

冻结计数：首文相关 19/19；首篇全文自足 9/19（S3/S5/S6，A01/A05/A06/A07/A09/A10）；第一次就读给定目录直链的正文 17/19，另外 S3/S6 各经一个主题索引。无关正文 2 次，涉及 S1/S2。全 Wiki 跨文件搜索 1/19（S2）；另有 B300 子树一次 S8。S1/S2/S4/S7/S8 的单篇局限、Q2 的实测空缺以及未给实时时间/地址映射已显式保留。未与源或作者答案比对。
