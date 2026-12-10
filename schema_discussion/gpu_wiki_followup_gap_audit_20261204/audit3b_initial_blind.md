# 第三轮 B 的初次独立查找与盲答

题面先于目录阅读，SHA 见同目录 initial_questions；H10 预写的全版名没有此目录，目录真实名字是版本族 2026.1。B 题随后才开纯题面。此前未开作者交接、证据包、研究源或 A 的答案。按相对给定 README 的单向边计数，页面内 find/锚点不加跳；第二条分支另计。全文范围只查过所属 2025.4.0.0 叶一次。extra 是触及但对所问题无可用证据的正文数；同页无关长段可用 find 跳过。

## 从 microbench/nvidia/b300/ 独立开始的自拟题

|题|起点后选择；第一正文；跳数|能否回答及答案|extra / 搜索|
|---|---|---|---|
|H1|按 E 号表中的“随机指针与索引链”→E20002；1|是。8 B 指针、单线程、默认缓存、16,384 loads，8 MiB/64 MiB 为 292.09/293.30 cyc/load。另有 2 MiB、4 KiB stride、.cg 预热、128 hops 的链 320.7 cyc/load 但仅作者摘要；1 GiB 默认指针 797.51 cyc/load，另一台 4 B 环 346.230 ns/load。缺并发带宽。|0 / 无|
|H2|算术与 warp→算术 README→E20001 CREDUX；2|是。同页 SHFL.BFLY 对 shfl.sync.bfly.b32，单 warp 1×32、clock64 串行、重复取最小 53 cyc，不是五层树的 161。shuffle 走寄存器，shared 的 bank 是另一条访问路径。两级入口的 E20001 链名均只写归约/CREDUX，必须猜正文有 shuffle。|0 / 无|
|H3|“TMEM 读写与等待”→E20006；1|是。32x32b 每次 wait::ld 的依赖链 x1/x32/x128 = 38/53/101 cyc；x32 并非 1216。另一 x128 545.81 cyc 有寄存器压力与旁路工作。|0 / 无|
|H4|“histogram、atomicAdd 或 RED”→E20020 争用曲线；1|是。每地址 C=1/32/128/全部同址 = 912/517/256/1.48 Gatom/s；具体 atomic 类型、launch 和边界缺，不能替本 warpgroup 算准确吞吐。使用返回值有另外的 532.7 cyc 单线程链。|0 / 无|
|H5|“tcgen05 每发等待、连续 MMA”→E20003 mma-issue；1|是。BF16 M128N128K16、同 D 每发 commit/wait 冷态 733，256 发热态均摊 334.6 cyc，末尾等一次约 65.5 cyc/MMA；它含末次等待，也不是孤立 issuer 指令耗时。|0 / 无|
|H6|“shared 的 bank 与向量读写”→E20019；1|是。32 lane、b32、4 B 对齐，一个 LDS，stride=1/32：0/31 个额外 bank conflicts，1/32 路；所有 lane 同址读一个 word 可广播，stride=32 是同 bank 的 32 个不同 word。向量另算。|0 / 无|

自拟 B300 6/6 第一正文含可答证据，5/6 一跳，1/6 两跳，0/6 依赖全树 grep，0 篇无关正文。H2 的链接面缺原助记符，是能找到但靠猜的一题。

## 其他目录自拟题

|题|给定起点；第一正文；其他页/步数|答案与条件|extra / 搜索|
|---|---|---|---|
|H7|programming/ptx → E80003；1|是。global→shared 的 TMA bulk complete_tx::bytes 给本 stage 的 mbarrier 记字节，消费者等对阶段；shared→global 用 bulk_group。普通 per-thread cp.async 才由发起线程 commit/wait_group，再作跨线程交接。只说“等 bulk group”不足。|0 / 无|
|H8|programming/cute-dsl → E70002（仅相关），看同页 TSV 后返目录选 E70003；各正文距起点 1，TSV 距起点 2|E70002 的 partition rank/stride 条件不足。E70003 的 predicated-tail 是可实施实例：先 row_is_valid，非整列用 identity tensor 取目的坐标再做列谓词；Hadamard direct tail-store 用 CopyUniversalOp，行/列 mask 不能混同 multicast CTA 掩码。入口没出现“尾块谓词”用于这篇，路径有摩擦。|1 个仅布局/准入的正文及其 TSV / 无|
|H9|2025.4.0.0 → E40006#scheduler（缺完整名），次查 E40004，再搜索本版本目录定位 E40003；回 2026.1 E40017 对照 issue 名|eligible 与 issue 分查；两项 34 份 action 均缺，stall 采样也未留。完整名为 smsp__warps_eligible.avg.per_cycle_active 和 smsp__issue_active.avg.pct_of_peak_sustained_active，后者用活跃周期，不能用 occupancy 还原或分配 barrier 原因。第一篇未给全名/命令；次篇给 barrier ratio；issue 名在另版本，需再 query 本 collector。|1 个 E40004 对完整名无增益 / 仅本版本范围 grep，未全库 grep|
|H10|2026.1.0.0 路径不存在，看到相邻版本目录→2026.1 README→E40017，校正目录后一跳|是。GB110 = CC10.3。两 collector 37166530/37634170；11 基名×4 rollup×11 后缀=484 个带单位、说明的可查询定义。历史 GELU issue 66.9% 仅知 2026.1、分母 active；2026.1.1.0 的 500 个 case 是另套 active.max，版本相容也不能当同 action。|0 / 无|

## 另给的作者题

8 题全从给定叶 README 开始。除 B03/B07 复合题外，均一跳到首文；第一正文均有可答证据，B01、B03、B07 要求的不同分支/报告另追。无全库搜索、无无关正文。

|题|实际首次落点与额外阅读|盲答|
|---|---|---|
|B01|2025.4.0.0→E40006#identities→同文 campaign-actions.tsv（两跳，首文给定位方法，表给本组实际数）|C3 的 01_tma_s2_bif16.ncu-rep，tma_benchmark_kernel，grid/block/cluster.x 148/128/0，16/16 寄存器请求/分配，读/写 17,226,168,832/5,159,936 B，5,688,960 ns，3028.907 GB/s；01_umma_2sm_n256_d256.ncu-rep，umma_2sm_m256n256k16_d256，2/128/2，54/56，17,431,200 ns，平均 2,019,462,981.414 cycle/s；sum 298,880,521,249.254 cycle/s；后者缺字节，前者缺 SM 时钟。共同 range/action 0/0。|
|B02|cuda-cpp→E50032#nvfp4-output；1|T4，data [4,8,64] 共 2048 B，scale [128,64] 占 8192 B；124+4=128 可，125+4=129 越界。无预置而指定 nvfp4 新分配，起点零返回包装；仅给 FP4Tensor 推 dtype，重包同 data/scale。Q E4M3FN、o_sf_scale 必给、vec None 或16、同设备。|
|B03|cuda-cpp→E50032#lse-output；返目录→E50003#fi-trace-merge-state-in-place-h32-d128；两篇各一跳|位置/头元素 stride 传 CUDA；return_lse=False 仅返回 out，原 FP32 LSE 可 NaN 预填、同步后对参考及 guard。cascade s 转 FP32 临时，原 BF16 不被写回；[::2] 逻辑 T,F,T，但原地址前三字节 T,F,F，只有第0行 V 更新，第1/2跳过。contiguous 后第0/2行才选中。|
|B04|cute-dsl→E70008#sm103-backward-sparse，同文 SM90 段；1|SM90 sparse 160×128 选 80×128，256×128 因 80 不整除改 64×128，factor 2/4；SM103 固定主 tile 128×128、sparse factor 2、仅 256×128 过尺寸，sparse 1 CTA。SM103 dense SK=385→4×128=512（偶数个 N 块），2CTA 开/关均为 2×1×512×128×4=524288 B 每个 dK/dV。deterministic sparse 缺 dq_write_order 无法过，另需 spt 等。|
|B05|cute-cpp→E60001#scale-padding；1|K96 6 组，单批 A/B 有效 768/1536 个、两批合计 1536/3072 个；UE4M3 各 1B，两个 K 原子，batch stride 1024/2048 B，两批分配 2048/4096 B；A(0,64,0)=512、B(128,64,0)=1536。地址 host 可核；不证明 GEMM 已运行。|
|B06|ptx→E80004#multimem-fp32-order；1|有效多播 VA 作 ld_reduce 源返回本线程寄存器，普通本地 dst 接结果；red 使每成员用同加数原位归约，st 广播同值，二者目的为多播 VA。FP32 add relaxed/acquire 均 LDGMC.E.ADD.F32.RN.STRONG.SYS，acquire 后跟 CCTL.IVALL，release 读组装错误。离线 SASS 不证明跨卡实际读写。|
|B07|2026.1→E40019#synthetic-mma；返同目录→E40017，随后同目录链接→2025.4.0.0 E40001；三正文距起点各1|st_mma 是经典 BF16 m16n8k16 → F32、4096 FLOP/warp 指令；GPU2 默认 C/G=93.78/24.75%，C 4 链/G 1 链，几何不同，20 次 event 均时与单 launch 分列，哨值非全矩阵校验。精确两个 collector build 仅词表，不能推自测 patch。另 2025.4.0.0 4096³ BF16 热启动、worker 前后 PASS，43549696+67417088 B/84864ns=1307.584 GB/s，真 GEMM 独立 session。|
|B08|2026.1→E40019#comparison-basis；1|250→275 GB/s 选择应用窗 +10%；80→92ns 时长多15%，若只两时长按速度改善定义 (80−92)/80=−15%，报告 slower，0/0 不能判正确；阈值严格 ±1%，无共同窗口 n/a，有失败检查 INVALID。|
