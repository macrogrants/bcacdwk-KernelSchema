# Wiki 资料迁移：冻结记录

这是协调记录，不是 Wiki 正文。2026-12-03 经确认启动本计划；旧 `execution/round-01/` 不抵扣本轮，已有 Wiki 页仍需回源。仅收集、清洗与审稿，不做新测。岗位输入以此处前一轮冻结文件和[九轮计划](../../README.md)为准。

- AKA：`bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`（固定主线树，不切换工作分支）。
- Athanor：`4b36474c3b9525e96d13427d5a241792c306bb60`；以输出内身份字段归卡，不以目录名归卡。
- KernelSchema 基线：`ef24b7f7b793cc5954e1bc14d65620f6ee82119d`。历史作业与服务缓存分开，来源的访问权不等于可转载权。
- 每轮摘要算法：将该轮文件按仓库相对路径排序，各行取 `SHA256(文件字节) + 两个空格 + 路径 + LF`，再对全部行取 SHA-256。R8 另列各页摘要，供两位审稿人阅读同一版。

## 各轮交接

### R1 · 3 份文件

Athanor 的数据文件可用；CUDA 设备标签与作者平台标签分别保留，不裁为 L20D 或 B300 的额定规格。后轮取件按 R1-A 精读组逐一交代，微测采用 R1-B 的行标识，独立判别原输出、嵌入输出及摘要。 已与固定树逐项对上 340 个目录（含根）及 25 个 gitlink。

冻结摘要：`dffc73a08c020823a3addd173ec8e84a54cd236522769aa4846f0aa546a8b911`。

### R2 · 10 份文件

R1 的 15 组、31 个精读路径及原有页面由 R2-A 对账。R2-B 查到了本地配套件；其 DNS 失败的外网页不算在线取得。将 CuTe 4.6.1、CUDA/PTX/Binary Utilities 和 Nsight 的固定官方章节交 R3-B 从公开网络补取；未确证 SKU 不借邻卡规格。

冻结摘要：`44f5c5933a96a5f758b34258286109dbbe848ff1e61f7ccc6f4828cdaa6bf9bc`。

### R3 · 17 份文件

阶段一通过：AKA 树与各精读路径已有处置；Athanor 在 R1-B，NVIDIA 官方与多厂商编程原件在 R2-B/R3-B，第三方 clpeak 有固定来源的结果与配套测法。小范围留存，不再扩大抓取。L20D SKU 规格、若干同次条件与历史 SASS 无原件，阶段二必须显示降级，不能借邻卡填补。

冻结摘要：`14adf3022a36e21bb224da03568a9681db548550a34d106d373645687c149077`。

### R4 · 2 份文件

Hardware/Programming 采用 R4-A 条目与六份旧页的逐段处置；R4-B 对 Athanor 24 行与第三方 4 个读数已逐项转接。理论值、整算子性能和计数器解释各归其类。原始差分和冲突的 MMA 汇总不得合成单一可比数。

冻结摘要：`ae296edf0398d9861c944eeda1c83c1404700a4f8d56c49fa4ca7a3792ff92ce`。

### R5 · 2 份文件

数值以 R5-A 的原行裁定为准：MMA 的三段差分可在原条件下单列，作者汇总不是原行算术均值；第三方 clpeak 限同卡宽度对照，不据此做跨卡性能排名。R5-B 的 Kernel/Schema/Profile 候选分别对应实现、设计或指标定义，保留已有评测的例外与覆盖范围。

冻结摘要：`ea2af4d3b2e6aa42002d35dd2bd7551e465434e74d35fec787e6e231983da1aa`。

### R6 · 2 份文件

阶段二通过。采用 R6-B 的 39 个主题页及 1 个导读的准确路径和作者；内容、转载、缺证和冲突取舍依 R6-A，所有数字再受 R5-A 口径限制，以较保守者为准。跨页 ID 不等于独立佐证。R7-A 独写 Hardware/Profile，R7-B 独写 Programming；R8-A 独写 Microbench（24 行含 1 行设备身份），R8-B 独写 Sota 两支及静态导读。六份旧页原址回源修订。所有保留的原值、版本、例外应在正文写明，不以底稿代正文。

冻结摘要：`6c0ae836702e10b2059ad79b7ae24c6fae1c40aaf5a626f9db2b3b6b30a4efb4`。

### R7 · 25 份文件

Hardware 8 页、Programming 12 页、Profile 5 页均按送排路径落地。静态定位已核对；仅将指向 R8 送排目标的链接留待下一轮确认。六份旧页均在原址重新核源。

冻结摘要：`b4a1b2d843441effbc9625cb31bc6464946a303c282ece9e3b90786192ab7959`。

### R8 · 40 份文件

五类共 39 个主题页与 1 页导读，采用 R6-B 的全部预定路径；导读直链 39/39，仓内相对路径逐项存在。冻结如下，R9-A/B 均只审这同一版，不得边审边改。文件齐备与路径通过不是事实审查结论。

冻结摘要：`907343499990a4aaf75a3a19afccc6d395b5adbf7cfc0b9c640253a6cdc6582c`。

R9 共读的页面及随页材料（SHA-256）：

```text
e575a84586468ef5e23b7abc58039678d3b51ad8592d88977f2618686c4e85eb  wiki/README.md
3527ec5d55185d08ce2b5fe6ac674491cbcec931c487317efd4d758082caec86  wiki/hardware/Apple-M1-Pro.md
655b3e8fc1e43390da4439a6d40b209a5dc9c2b861bdd958da5d01946806dada  wiki/hardware/B200.md
f16e015904e9a09cebbd1e8ed8e82c4028030c8143dd81584c7b74a0f0bbe035  wiki/hardware/B300.md
63295d28f4674948e2ff1c1454c65f4bfc3dc9911e982e396fc5456e6e9f9f20  wiki/hardware/GeForce-RTX-5060.md
ce61ca9c508a40a5aaf8a19c2b97b4c206617c2523945baf929a8c4ddd7e63a3  wiki/hardware/L20D.md
5357e172ace192901d76ef03217a6bd0347f9ee36e9f9c8f39f43514d68d042e  wiki/hardware/MI308X.md
b4b2f4ffb5c290a10b6d9976124a0a17b2bd18070277a17db549ba091252db90  wiki/hardware/MI355X.md
1d67f74ec56b087bb587b32483a0270d1ed92033ab85744a276e0de7ed14d817  wiki/hardware/athanor-grid-20260812.md
b778286dc3761cc4bcda66b2422ba4134cb0309c795e3e3437abd03df7d2624d  wiki/microbench/Apple-M1-Pro/opencl-global-read.md
014458796c66be6f01686b3c9b7feccb0cd6f8598afb8e44895143a717c8a34b  wiki/microbench/GeForce-RTX-5060/opencl-global-read.md
1501dc748a1d8a347993821921c043f52ae103c4f905056e83a20012feddf153  wiki/microbench/athanor-runs/async-and-burst.md
d2e41e40f569b74d7c5c797a24bc8d555fd2b50753dfe37be319bffd125359e7  wiki/microbench/athanor-runs/grid-sched-20260812.md
a434a7439e9697723abc15dd55d1c6157f930cd0368132de885912ffbc89c0f0  wiki/microbench/athanor-runs/reads-and-cache.md
211361715a4224b9fd06a483059c1537629f3edac11ac28c38e63af644994761  wiki/microbench/methods/effective-bandwidth.md
5922043d6652569c33ab852860aca34ee64c35208a043df79de427b597e8c124  wiki/microbench/methods/timing-windows.md
935648b43a05b5c1c510e7a5442bfa98f7cdfeb30b9200a0e5051e69b45b8b23  wiki/profile/acu/2.2/cache-hit-windows.md
2d154378fe3326e011fc35da65ee5bd7943fc352595cc79353364a1061eea464  wiki/profile/atrex-timeline/1.0/cuda-writer.md
5f6b8a43e5ee2e8f79a2401be3622255f76b5af8aebd8757099c458e73baa129  wiki/profile/nsight-compute/2025.4.1/memory-throughput.md
50c374d262b334177b851e385069b9661b07cb23518d105bd21f28aed18c0480  wiki/profile/nsight-compute/2025.4.1/warp-sampling-and-occupancy.md
934c0e4b091c775c78079bb3e8b42088391f29c6d03a0e1e54963036239d9e6a  wiki/profile/rocprofv3/aka-bf5557a/dispatch.md
0f911fa34f157f08b72f723dccb9403cc8397266abd55c6d810670351f3fb5d3  wiki/programming/cuda-cpp/13.1.1/dependent-launch.md
e8f3f50261017730be66e364db7ed02117f41fb76b6e2dcddf1d9ea40d35dffa  wiki/programming/cuda-cpp/13.1.1/resources-and-build.md
eb666528284142a4745d1b93c49bf09aa11935253fc52eea2f7ec962505f7eab  wiki/programming/cuda-cpp/cutlass-4.2.1/layout.md
1601975e243b45a200a3bb89b7518e308d46069f4d69c2d70d958e7f19d10569  wiki/programming/cute-dsl/4.6.1/guarded-copy.md
51ebb3c5e4b089f8a1094671bbbf664a98ff9064a49c58a215dfbe6a860b02e8  wiki/programming/cute-dsl/4.6.1/tiled-mma.md
c732f972a8027334fbba4f8bc3398465438f1f01ba4473bddef2691472235f88  wiki/programming/flydsl/0.3.4/layout-copy-lds.md
0df3edbb85ee7946f9b7714ecde97ce274e9e0ec61861fd52e4aea62dc726aa3  wiki/programming/gluon/3.7.1/wmma-layout.md
8cd474fc9df0b46aa0ffc59050ff5c838e4187ff9b4d8507724bc7a1aa8dadf8  wiki/programming/ptx/8.8-9.0/tcgen05-forms.md
c0290ab3ddb296e23d3e35922eb73f3ae921963172308fbbbecdd4761c628756  wiki/programming/ptx/9.5/targets-and-tmem.md
ee83599e4452d80016970f37cdf8b12c76789f37e5ae86814707a7026be84bb2  wiki/programming/triton-for-sail/43b5295/aiu-lowering.md
519fbe31eac151eb0ffafea7bf782d39ccc3b5bc37d15c3be293027634875050  wiki/programming/triton/3.7.1/dot.md
736d253e4ae080b2da8f6df81140b4ce73e812ea883d87d7def8396716c49a14  wiki/programming/triton/3.7.1/masked-tail.md
315a634a7c933d67d14c60a29aea3f9cae4ba0311eb539cc1af7d95660bdec33  wiki/sota/kernel/flydsl-intermediates.md
178a2fe6faf0e2ec0b557aa03d984a4a3f54a3ac12b637023a4a2b7edb1488a5  wiki/sota/kernel/paged-latent-split-kv.md
b79ea1cdcf05a74d0103672bcc9b4917dc3627d6bddcb132baf2ea792ddf65bd  wiki/sota/kernel/qsa-prefill.md
1ec7acdd17cae87a78e525e82e2fb40c8167e6bd937727edbaf6062325931d38  wiki/sota/kernel/sm120-parallelism-and-handoff.md
c469de60e394e3d72de49073c9024f392bea9ad319bb84673d7db535541680da  wiki/sota/kernel/triton-causal-attention.md
3872c05cb4c0e3953777eef79e1f81f464b009d2a075294b8c630cbb2178a160  wiki/sota/schema/fp8-scaled-grouped-gemm.md
b02fa67b02420362579d69437d9f10c5ae271334007dd37f5028ee6740f1054c  wiki/sota/schema/vector-add-tail.md
```

### R9 · 2 份文件

九轮、十八个岗位完结，R8 冻结稿状态：待修订，不作发布验收通过。R9-B 的覆盖与文件审通过，R9-A 的事实审查有四处实质退修；两份审单不互相抵消。不得将 Athanor MMA 原读数解释为四个独立累加器的批长依据；须限定 PTX 9.5 TMEM 布局及多次分配顺序、NCU All/Not Issued 的同批样本分母，以及 PDL 放行与消费者读可见性。详见 [事实审单](R9-A.md) 和 [覆盖审单](R9-B.md)。不改旧冻结稿。修订及新版独立复审须另行排期，无须新测或重新普查全部来源。

冻结摘要：`7f9c139d123a499491ef573c78a104050f40a0d974d74276f716c88b48ecc697`。

## 修订版交接

**修订冻结集通过本次发布复审。** 文库与命名独立裁决为「通过」，覆盖全部 40 个文件的命名、落页和导航。技术事实独立裁决为「通过」，覆盖 R9-A 的 MMA 计时、TMEM 布局与分配次序、NCU 采样分母、PDL 交接四项，以及 R9-B 的 ASYNC 取样线程、三处案例直链和相关正文转述。两份裁决对应下列同一摘要。上节 R9 对 R8 冻结版的退修判定仍属原版记录。[文库与命名裁决](closeout/navigation.md) · [技术事实裁决](closeout/facts.md)

仓库旧根 `wiki/` 已迁至 `gpu_wiki/`。R8 的 39 个主题中，38 个沿用根下相对页名，旧 `wiki/hardware/B300.md` 合入 `gpu_wiki/hardware/L20D.md#full-card-scenario`。导读直达现行 38 个主题，硬件 7、编程 12、微测 7、Sota 7（Kernel 5、Schema 2）、Profile 5。另计 1 份导读和 1 份 R8 后新增的隔离来源附件。项目归页名为 L20D，来源中的 B300 设备或平台标签、文件名及引文保持原拼写。作业可见的 148 SM、第三方全卡分析的 160 SM、八卡稠密 FP32 总量 600 ÷ 8 = 75 TFLOP/s/卡各随其证据。[现行 Wiki 导读](../../../../gpu_wiki/README.md) · [旧 B300 页的现行落点](../../../../gpu_wiki/hardware/L20D.md#full-card-scenario)

L20D 规范页链接原名原文的 `B300_hardware_datasheet.md`。事实审单指出，原表把 `tcgen05.alloc` 的目标限为 `sm_103a`，又从位宽推断 FP4 吞吐的硬上限为 BF16 的四倍。受审正文均未采用这两项断言。附件仅供追溯，不另计卡或主题，整表未经 SKU 规格认证。[来源附件](../../../../gpu_wiki/hardware/B300_hardware_datasheet.md) · [事实审单的附件核对](closeout/facts.md)

从仓库根运行 `LC_ALL=C find gpu_wiki -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum` 可重建 40 行清单。清单含末行 LF，SHA-256 为 `a586afd0141c4180414edcdbb705a9400e8a48f3bb77b95f7ef78c2cf0750260`。[逐文件清单](closeout/manifest.sha256)
