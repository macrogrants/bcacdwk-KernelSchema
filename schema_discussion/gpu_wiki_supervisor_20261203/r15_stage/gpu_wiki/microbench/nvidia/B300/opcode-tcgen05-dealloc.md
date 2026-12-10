# tcgen05 dealloc：按拼法选择计量窗口

按实际 allocation 的 group 和所有者配对释放，再验证后继申请；独立的 relinquish 有自己的作用。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#tcgen05-dealloc) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 dealloc：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-f646a556239d"></a>`tcgen05.dealloc` | 实测 latency 206 cyc；判词 mandatory yes；判词 zeroing cta-exit | 原变体未单列测法 · 独立试验 f:tcgen05_dealloc/M021 · clock64 (d2b, d13) · 32–512 列间释放时延基本不变，支持仅作位图记账的解释 · f:tcgen05_dealloc/M048 · clock64 (d2b, d13b, d2c) · 稳态释放一组为 206/208/217 cyc（最小/均值/最大），另一组为 205，单 warp 另一构建为 224/224/228 · 原变体未单列测法 · 独立试验 f:tcgen05_dealloc/M044 · run (d7_cross_kernel) · 缺释放的错误可持续到进程结束；正常释放而省 relinquish 未出现该错误 · 原变体未单列测法 · 独立试验 f:tcgen05_dealloc/M024 · random round-trip (d20, d7b, v9) · 同 CTA 重用、CTA 退出、kernel 退出三种生命周期的清理行为应分别记录 | `get i:tcgen05.dealloc/merged` · sync_async.csv:36、sync_async.csv:37、sync_async.csv:38 |

## tcgen05 dealloc 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-5ddbc55f83da"></a>释放接收 TMEM 列地址和列数，不接受用于 alloc 返回槽的 shared::cta | 编译可接受性；compile | `get f:tcgen05_dealloc/M001` |
| <a id="v-4a615f010ef8"></a>group1/2 的 32 项汇编矩阵有 10 通过，各为 32–512 的五档二次幂列数 | 编译可接受性；compile matrix (a1_compile_matrix) | `get f:tcgen05_dealloc/M002` |
| <a id="v-25e80b385ef0"></a>必须写 sync.aligned 和 b32 | 编译可接受性；compile | `get f:tcgen05_dealloc/M003` |
| <a id="v-ce119a8e0074"></a>释放操作的地址空间由 TMEM 地址决定，加 shared::cta 会被拒 | 编译可接受性；compile | `get f:tcgen05_dealloc/M004` |
| <a id="v-25dc81e1cf57"></a>只支持与原申请精确匹配的地址与列数，多笔独立申请可任意顺序释放 | 运行返回/正确性；run (d5_matching, d5b_isolate) | `get f:tcgen05_dealloc/M012` |
| <a id="v-0fe823653e13"></a>不能只释放原块前半或后半 | 运行返回/正确性；run (d5) | `get f:tcgen05_dealloc/M013` |
| <a id="v-827718e142cc"></a>给块内偏移的地址不能匹配记录的起始边界 | 运行返回/正确性；run (d5) | `get f:tcgen05_dealloc/M014` |
| <a id="v-230bda8abcd9"></a>同 warp 各 lane 提供不同释放地址不满足 aligned 要求 | 运行返回/正确性；run · [32 lanes] | `get f:tcgen05_dealloc/M015` |
| <a id="v-d6ff899b2e90"></a>copy 与释放的竞速/同步对照校验和相同，限该组时序 | 随机输入/种子；random raced-vs-synced (d19_dealloc_vs_cp) · [32-lane] · 完成往返 | `get f:tcgen05_dealloc/M017` |
| <a id="v-f9bda7ad5f1c"></a>同 CTA 回收再用须重新初始化内容 | 随机输入/种子、逐元素/位对照；random round-trip (v9 sibling) | `get f:tcgen05_dealloc/M020` |
| <a id="v-11e4bbb3a7a6"></a>32–512 列间释放时延基本不变，支持仅作位图记账的解释 | clock64 计时；clock64 (d2b, d13) | `get f:tcgen05_dealloc/M021` |
| <a id="v-941af01f139e"></a>跨 kernel 的观测为新区域全零，不能代替调用者初始化 | 随机输入/种子、逐元素/位对照；random round-trip (d7b_data_persistence) | `get f:tcgen05_dealloc/M022` |
| <a id="v-9ecbfddb1bc9"></a>同 SM 在不同 CTA 生命周期中观察到初值清零 | 随机输入/种子、逐元素/位对照；random round-trip + smid handshake (d20_cross_cta_leak) · 完成往返 | `get f:tcgen05_dealloc/M023` |
| <a id="v-54c538c4eb2c"></a>同 CTA 重用、CTA 退出、kernel 退出三种生命周期的清理行为应分别记录 | 随机输入/种子、逐元素/位对照；random round-trip (d20, d7b, v9) · 完成往返 | `get f:tcgen05_dealloc/M024` |
| <a id="v-df676236c65b"></a>立即同宽再分配会优先复用刚释放的起始列 | 运行返回/正确性；run (d12) | `get f:tcgen05_dealloc/M025` |
| <a id="v-fbec7ba09f9c"></a>释放中间块后适配的小申请回填，邻区数据保持，过大的块不能塞入小洞 | 随机输入/种子、逐元素/位对照；random round-trip (d12b, 3 seed) · 完成往返 | `get f:tcgen05_dealloc/M026` |
| <a id="v-56aa4790e988"></a>同笔分配不允许重复释放 | 运行返回/正确性；run (d6_misuse, d5b) | `get f:tcgen05_dealloc/M027` |
| <a id="v-363c365f0b22"></a>彼此独立的分配可以颠倒释放顺序 | 运行返回/正确性；run (d11 MODE3/4) | `get f:tcgen05_dealloc/M028` |
| <a id="v-619c92979d48"></a>group1 由本 CTA 释放其本地列区 | 运行返回/正确性；run | `get f:tcgen05_dealloc/M029` |
| <a id="v-7b6057a91acc"></a>128/64 列的非对称申请及对应释放在两侧独立测试都正确 | 随机输入/种子、逐元素/位对照；random round-trip (d22, ) · [two CTAs] · 完成往返 | `get f:tcgen05_dealloc/M031` |
| <a id="v-194d4a7e9374"></a>两 CTA 的释放错开约 9.1 亿周期与同时释放都完成 | 随机输入/种子、逐元素/位对照；random round-trip (d9 MODE0/1, d9b) · [two CTAs] | `get f:tcgen05_dealloc/M032` |
| <a id="v-d975fa1d2949"></a>相邻 SM 的两个 CTA 均可从本地列0起用，地址值相同不表示存储共享 | 运行返回/正确性；run+smid (d9_smid_probe) | `get f:tcgen05_dealloc/M033` |
| <a id="v-1b21d663f428"></a>group1 alloc 配 group2 dealloc 在同 kernel 被拒 | 编译可接受性；compile | `get f:tcgen05_dealloc/M035` |
| <a id="v-e15d91d2d719"></a>完整 32 lane 执行同一释放的测例通过 | 运行返回/正确性；run (g2_lane_skip MODE0) · [32 lanes] | `get f:tcgen05_dealloc/M036` |
| <a id="v-2d3bf565d1f1"></a>在同一 warp 分歧执行释放会卡住，显式 syncwarp 的尝试也未修复 | 负对照；negative-control timeout (g2_lane_skip, exit=143) | `get f:tcgen05_dealloc/M037` |
| <a id="v-a1a53b4b3713"></a>供应库所用的经 CTA 同步再由选举 lane 执行的完整范式在特定 harness 通过，不能删去前置条件 | 运行返回/正确性；run (d18) · [32-lane] | `get f:tcgen05_dealloc/M038` |
| <a id="v-6da3cf3b21ba"></a>可在两笔独立释放之间交还许可，第二笔释放仍正常 | 随机输入/种子、逐元素/位对照；random round-trip (d21 MODE0/1/2) · 完成往返 | `get f:tcgen05_dealloc/M041` |
| <a id="v-679e796e9726"></a>未配对释放是否报告错误与编译器是否消除该路径有关，必须按所有权追踪配对 | 运行返回/正确性；run (d11 MODE0/MODE1) | `get f:tcgen05_dealloc/M043` |
| <a id="v-774cc580b7a2"></a>缺释放的错误可持续到进程结束；正常释放而省 relinquish 未出现该错误 | 运行返回/正确性；run (d7_cross_kernel) | `get f:tcgen05_dealloc/M044` |
| <a id="v-12295a2908e8"></a>释放后不可再读写该区域，硬件未保证用后释放得到诊断 | 随机输入/种子、逐元素/位对照；random round-trip (d23_write_after_dealloc) · 生命周期核验 | `get f:tcgen05_dealloc/M045` |
| <a id="v-ab6552fc9d84"></a>悬空引用在未同步的异步操作下可能导致无响应，应在释放前完成并停止引用 | 运行返回/正确性；run (d18, d23) · 生命周期核验 | `get f:tcgen05_dealloc/M046` |
| <a id="v-a60690179333"></a>不同块的申请与释放可同时前进，释放还会唤醒等资源的 warp | 运行返回/正确性；run (v19 sibling) | `get f:tcgen05_dealloc/M047` |
| <a id="v-5fd3d4837cf9"></a>零列在常量或运行期均不合法 | 编译可接受性、运行返回/正确性；compile+run (a1, d10b) · [nCols=0] | `get f:tcgen05_dealloc/M054` |
| <a id="v-96f6fadf08f1"></a>一些非标准寄存器列数会取整，必须在调用方仅传五个合法档 | 运行返回/正确性；run (d10b) | `get f:tcgen05_dealloc/M056` |
| <a id="v-fd356373c3ea"></a>释放地址必须来自仍存活的本地分配，错误地址可能缺乏诊断 | 运行返回/正确性；run (d6_d) · 生命周期核验 | `get f:tcgen05_dealloc/M057` |
| <a id="v-b1f6b9636302"></a>多种种子的分配/释放回归结果一致，八 CTA 的周期统计重复为 206/207/214 | 随机输入/种子、逐元素/位对照；random round-trip multi-seed · [8 CTAs] · 完成往返 | `get f:tcgen05_dealloc/M058` |

## tcgen05 dealloc 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-2dc75873042e"></a>非法立即数和寄存器值分别在汇编或执行时暴露；取整例外见 M056 | 编译可接受性、运行返回/正确性；compile+run (d10b) | `get f:tcgen05_dealloc/M005` |
| <a id="v-7ee33ca11efd"></a>该 launch 合同为偶数 cluster，普通启动的测例失败 | 负对照；negative-control (alloc sibling F.5) | `get f:tcgen05_dealloc/M034` |
| <a id="v-59595ef3ef94"></a>多个 warp 同时操作同一释放的实验可通过；与单线程顺序重复释放的失败分开 | 随机输入/种子、逐元素/位对照；random round-trip (d8b, d8c) · [16 warps] · 完成往返 | `get f:tcgen05_dealloc/M039` |
| <a id="v-33fbc9012bc1"></a>已获取区可在交还许可前后释放，交还只限制后续申请 | 随机输入/种子、逐元素/位对照；random round-trip (d14 MODE0/3) | `get f:tcgen05_dealloc/M040` |
| <a id="v-69e69a3664fd"></a>交还许可后申请会失败 | 运行返回/正确性；run (d14 MODE1/2) | `get f:tcgen05_dealloc/M042` |
| <a id="v-81c2c442a73b"></a>受测 96/288 等非合法粒度或 1024 超界会被编译或执行检查拒绝 | 编译可接受性、运行返回/正确性；compile+run (a1, d10b) | `get f:tcgen05_dealloc/M055` |

## tcgen05 dealloc 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-75c6f42ac219"></a>核心 UTCATOMSWS.AND 一次清理分配位图，外围有软件包装 | SASS 静态检查；SASS | `get f:tcgen05_dealloc/M006` |
| <a id="v-10da7abba27e"></a>包装计算 32 列块数并核对宽度与边界两类位图，最后更新池记账 | SASS 静态检查；SASS | `get f:tcgen05_dealloc/M007` |
| <a id="v-18bcf999975f"></a>仅含释放而无分配的微型 kernel 会被 ptxas 特化，不能检验完整释放合同 | SASS 静态检查；SASS | `get f:tcgen05_dealloc/M009` |
| <a id="v-2e86bb8480df"></a>双 CTA 的申请有 2CTA 专用操作，而释放核心仍为每 CTA 的普通位图清除 | SASS 静态检查；SASS | `get f:tcgen05_dealloc/M010` |
| <a id="v-5d0ce38e2669"></a>地址单位为列，释放只读一字的 TMEM 地址 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:tcgen05_dealloc/M011` |

## tcgen05 dealloc 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-07e33c9b66a9"></a>约十余条 SASS，包装无睡眠重试或异步完成等待 | SASS 静态检查；SASS | `get f:tcgen05_dealloc/M008` |
| <a id="v-39a0a73d2254"></a>多档 STTM 数和等待设置的受控顺序测试均正确，不能当作 release 的 drain 保证 | 随机输入/种子、逐元素/位对照；random round-trip (d4) · [single-warp] | `get f:tcgen05_dealloc/M016` |
| <a id="v-9e41beaad835"></a>在途 MMA 的无保护时序有时碰巧正确，释放前须先完成；本组还出现等待不返回 | 运行前后计时、随机输入/种子、逐元素/位对照；random round-trip + timing (d18_dealloc_vs_mma) · [m64n128k16, 32-lane] · 完成往返 | `get f:tcgen05_dealloc/M018` |
| <a id="v-427e7c94c5ce"></a>dealloc 的包装不等待在途工作，用户显式放在之前的同步须分开计时 | SASS 静态检查、运行返回/正确性；SASS+run | `get f:tcgen05_dealloc/M050` |

## tcgen05 dealloc 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e5b70925fae4"></a>MMA 链从 157 增至 4189 cyc，而 dealloc 仍约 130–168 cyc，证明它不排空 MMA | clock64 计时、运行前后计时；differential clock64 timing (d24_mma_dealloc_timing) · 完成往返 | `get f:tcgen05_dealloc/M019` |
| <a id="v-99fbff6f1aa6"></a>稳态释放一组为 206/208/217 cyc（最小/均值/最大），另一组为 205，单 warp 另一构建为 224/224/228 | clock64 计时；clock64 (d2b, d13b, d2c) · [1-warp] | `get f:tcgen05_dealloc/M048` |
| <a id="v-947f85e26754"></a>group1 与 group2 释放核心相同，未见类似分配额外 45 cyc 的开销 | SASS 静态检查、clock64 计时；SASS+clock64 | `get f:tcgen05_dealloc/M049` |
| <a id="v-75eea20af1e7"></a>首次约 198 cyc，热态约 223，跨运行落在 198–231 | clock64 计时；clock64 (d13c) · 初次冷态 | `get f:tcgen05_dealloc/M051` |
| <a id="v-28f4ad1c8999"></a>同 SM 八 warp 多约 3 cyc，十六 warp 的竞争多约 17–22 | clock64 计时；clock64 (d2c) · [8 warps, 16 warps] | `get f:tcgen05_dealloc/M052` |
| <a id="v-41e72a9f71d8"></a>不同 SM 的 1–8 CTA 比较给 206/207/214 cyc，未见跨 SM 竞争 | clock64 计时；clock64 (d2d) · [8 CTA] | `get f:tcgen05_dealloc/M053` |
