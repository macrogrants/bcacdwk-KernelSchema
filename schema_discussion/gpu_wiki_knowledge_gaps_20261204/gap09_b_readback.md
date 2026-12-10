# R09 B · 修订前的独立回源结论

B 的 15 道初答从只读 Wiki 根索引实际进入，先封存后才接触 A、作者账、原仓或网络。初答 SHA256 为 672957adb6536536c65f45f3ec34c13a0897628ec936c368079bc696428e7b94。原树 381 个文件、221 篇 E 正文。下表四项交主管实修，其中一项涉及采集命令能否支持计算。其余抽查数字与窗口回源相符。[完整初答与下一步](gap09_b_initial.md) · [原答封存](gap09_b_initial.sha256)

| 题域 | B 独立接触的原物与复算 | 对 R08 的裁定 |
| --- | --- | --- |
| B01–03 NCU 发行版、汇总与规则 | 两个官方完整 deb 重新下载、验 SHA，分别解开并运行 collector。11 个基名各得 484 个全名，23 个校准全名均在。另查规则的三个 requests 基名，各包给132个派生名，含三个 .sum。两版 HighPipeUtilization 与四次 ATH get 分开查。 | 旧采集只有系列，方向波前可求冲突占比。冻结模板含读写冲突与 wavefront，缺计算规则路数的三个 requests；同窗模板补上才可直接复用。图有 TC、CC103 未入 TC 规则的结论成立。 |
| B04–05 两套 selftest、20 个公开单核工况 | 固定 ChewingOn JSON 全20个工况逐个比 launch_index、几何与附表。全20行都缺目标八项。GPU2 两份原 selftest 独立核身份、C/G/K2、默认与 deep 的 event/NCU。ATH 直接 get 复核 489064/642651442。 | 已吸收。MIO、short 的分母是发射周期，29.48658 是整核时间倍率。两份自测各19 PASS/1 INVALID。原采集 exact build 仍须旧 Session。 |
| B06–07 大 TMA、竞争与原 issuer | 同一 Apache JSON 与两份 MIT 协议的设备说明，现场算 8588754944 B。另经 ATH get 取原 scheduler threshold。B300 某PC=128.0，独立双warp试验129/255 cyc。 | 已吸收。不能查到同段持续写对多读 warp 数的阈值，也没有同一 FFMA 固定 issuer0/worker4 的密扫转折。 |
| B08–09 五栈宿主输入、静态准入与位置 | 固定 FlashMLA 函数在两轮时间线上实算 5/2.5/9。QuACK 固定源在宿主解析完整冒号和拒绝 ::1。CUDA13.1.115/GCC13 对 CUTLASS e8ecfad7 重新编译，只在宿主输出 AB/SF=4/7、6/7 和事务 49152/4608、65536/9216B。实际反汇编指定 cubin 013a901c… 并配原 PTX 23f58b9d…，两符号各八处，首0xc080/0xf380。另一留存产物 b86ab1ec… 同偏移另记。 | 已吸收。本机无 GPU；实际重新汇编、宿主 tuple 和静态截取均有边界。 |
| B10 INT8 规格与实测 | 重取厂商 PDF p5 同 SHA；官网动态 HTML 本轮不同 SHA，但 HGX 8卡 INT8 仍印3 POPS。原 Apache S8 逐 SM 503.814×148×2032.39/1e6=151.544087 TOPS。另读 MIT 提交4096252f，int8_mma 和 cuBLASLt 两条各约151 TOPS，无逐次时间、SM 数及频率。 | 已吸收。两种厂规 dense 分别153.5/187.5 TOPS；差异原因、原 ATH 持续率、逐核实际时钟仍缺。 |
| B11 两台卡及 H100 对照 | 六份 A4500 逐一读生产版、action 与真实字段；34 个不同 B300 内容（18个不同 basename），28 份有成对 DRAM、无一携带目标八项。H100 SDK + raw CSV + Session 单独核。 | B300 与 A4500 已吸收。H100 E40008 虽标 achieved 缺，却漏同报告 114SM、8×512×1、384线程/CTA、registers 和 shared 各限1 CTA/SM。理论18.75%见原字段，4096/114=35.9298 waves，动态196728+driver1024=197752B，allocated197760B。此条件下两个资源都限制理论驻留。 |
| B12 跨卡图与板型 | 从 ffpa-attn 3f960c61 再取并视读原图；8K H20Z self 四格吻合，16K 题 H200、文件名 h20z 冲突。论文 PDF p5 原行 H100 PCIe W4A16=4.6/3.8 TFLOP/s。 | 已吸收。方向、图/路径冲突和设备板型不互借。 |
| B13 旧 M40、AMD 分相 | 厂商白皮书 Table1 p15 读取1114MHz并核24×4×2。MI355X 原 CDNA4 章可重建 row6:48→16；同节还给四组互不重叠的16个 lane。 | E21504 保留 XOR，缺原章紧邻的 ds_read_b128 服务相位。lane0和12处于同相，0与4分属两相。E10018 另列 CDNA3 的分组。此项属内部微测方法，原章无该访问的硬件冲突计数。 |
| B14 NMS 与 CuTe 负例 | LeetCUDA 固定 a7d8838d 原 README、nms.py、nms.cu；2048与4096虽各自同keep，展示的三个最大索引各异。底层返回排序位置 i，缺 order_t[i] 映回。另有并发读取无序的 keep、拷回CPU并归集的代码。 | 冻结 E50028 只保留 keep 与时长，遗漏2048/4096两行能判定的集合差异。两个相同位置的框、不同分数即可分辨排序位置和原索引。原日志未给完整输出或每个错误因果。另两行的局部结果相同仍不足以证明全等。E60013 的布局、PIPE 原判与此独立。 |
| B15 PTX 归档与失败编译 | 回读12.8、13.1官方 ISA 的图锚；本机13.1.115 ptxas 实际组装同一输入：sm_103a/f八字通过，二者 SASS 有 x8、pack/expand；sm_103f 七字在 ld 实参0、st实参1拒绝，sm_103八字也被拒。 | 当前证据足以给静态准入、换址及少覆盖56列的反例；没有运行设备 load/store。 |

[原始回执](gap09_b_originals.tsv) · [独立复验程序](gap09_b_source_check.py) · [两只 collector 的独立回执](gap09_b_sdk.tsv) · [collector 复验程序](gap09_b_sdk.py) · [原厂重取](gap09_b_vendor.tsv) · [两种 cubin、图读、MI355X、外援许可与 event](gap09_b_supp.tsv)

## 来源与余缺

72个挂载、65个 pin、742 个分片、187661个物理位置，历史446篇文档与851条正式记录，是各轮登记和筛查的分母。58份 R04/R05 工单、3个后补落点、R7六题在 R8 可逐条对账。R06 有346个分片保留“未另签新题”。ATH 通过正式只读 verb 的实名并集4941/6219，差额1278。R9 是原件、计算和可复用性的分层抽验。已登记的原物中仍查出 H100、NMS 和 AMD 原章的独立缺答。[物理来源](gap01_a_mounts.tsv) · [旧章与正式记录](gap02_b.md) · [ATH实名缺口](gap06_b.md) · [工单与筛查层](gap08_b.md)

ChewingOn 的方法和数据按 Apache-2.0 的使用条件；CycleScope 与 xzwgit 核 MIT 原物。厂商表只转述技术事实。FastPair 9d2a5c1e 的1623路径，嵌套依赖有自己的 LICENSE，没有覆盖实验结果的明示许可。只记录定位。B300 仍缺精确 2026.1 build/Session 与目标八字段同 action 的可公开原件，两类竞争转折也缺同工况实测。[外援逐题范围](gap08_b_boundaries.tsv) · [限用项](gap07_b_sources.tsv)

B 未修改正式 Wiki，无 Git 写操作。本单交接的是修订前独立回源；最终签字须另核主管发出的修后整树。
