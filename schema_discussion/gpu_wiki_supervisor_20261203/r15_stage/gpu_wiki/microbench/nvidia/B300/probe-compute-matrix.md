# 标量与张量吞吐

比较计算单元时检查是否同一输入类型、相同算术计数和 SM 分母。独发吞吐与混发窗口分列。 [返回主题](memory.md#cross-references-cp-async-bulk-tensor-2d-utmaldg) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 测量工况

本表各工况的共同条件：格式=various；访问模式=saturation/peak。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-1f07a20728f1"></a>ld.global.v4(LDG.E.128)<br>L2-&gt;reg &#124; L2 &#124; load；源格未单列计时窗；综合矩阵，重引 global_ld/latency；L2 驻留 | 执行单元=LSU；探针族=global_ld/latency | bw_gbps=24600 GB/s；latency_cyc=293 cyc | `get c:compute_matrix/0d5d215b` |
| <a id="v-6115e5768659"></a>tcgen05.cp.128x256b(UTCCP.T.S.128)<br>SMEM-&gt;TMEM &#124; SMEM &#124; load；源格未单列计时窗；综合矩阵，重引 tcgen05_cp；受时延限制 | 执行单元=tcgen05-engine；探针族=tcgen05_cp | bw_gbps=6790 GB/s；latency_cyc=174 cyc | `get c:compute_matrix/1b714982` |
| <a id="v-c689da0499bb"></a>MUFU.SIN<br>RF-&gt;SFU &#124; RF &#124; load；源格未单列计时窗；综合矩阵，重引 compute_units | 执行单元=SFU(MUFU)；探针族=compute_units | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/2b22dc9c` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-7f31e54cca4b"></a>ld.shared.b32(LDS)<br>SMEM-&gt;reg &#124; SMEM &#124; load；源格未单列计时窗；综合矩阵，重引 smem_bank/dsmem/latency | 执行单元=LSU；探针族=smem_bank/dsmem/latency | latency_cyc=29 cyc | `get c:compute_matrix/5bf12bca` · [未报告字段](#missing-49c6817bd899) |
| <a id="v-1775774852dd"></a>st.global.v4(STG.E.128)<br>reg-&gt;DRAM &#124; reg &#124; store/rmw；源格未单列计时窗；综合矩阵，重引 global_ld | 执行单元=LSU；探针族=global_ld | bw_gbps=6220 GB/s | `get c:compute_matrix/5ee6fc4a` · [未报告字段](#missing-46b34e171309) |
| <a id="v-591968931062"></a>IMAD<br>RF-&gt;ALU &#124; RF &#124; load；源格未单列计时窗；综合矩阵，重引 compute_units | 执行单元=INT-ALU；探针族=compute_units | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/6038bfa2` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-298036ab3780"></a>FFMA<br>RF-&gt;ALU &#124; RF &#124; load；源格未单列计时窗；综合矩阵，重引 compute_units | 执行单元=FP32-ALU；探针族=compute_units | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/626aa33e` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-93352e87ef82"></a>cp.reduce.async.bulk.add.f32(UBLKRED)<br>SMEM-&gt;DRAM(reduce) &#124; SMEM &#124; store/rmw；源格未单列计时窗；综合矩阵，重引 atomic | 执行单元=TMA-engine；探针族=atomic | bw_gbps=5890 GB/s | `get c:compute_matrix/638fba21` · [未报告字段](#missing-46b34e171309) |
| <a id="v-8651bbcb3039"></a>cp.async.bulk.tensor.2d(UTMALDG)<br>DRAM-&gt;SMEM &#124; DRAM &#124; load；源格未单列计时窗；综合矩阵，重引 tma_bulk；接近平稳吞吐 | 执行单元=TMA-engine；探针族=tma_bulk | bw_gbps=6670 GB/s | `get c:compute_matrix/6548c792` · [未报告字段](#missing-46b34e171309) |
| <a id="v-b49716f67bb1"></a>ldmatrix(LDSM.16.M88)<br>SMEM-&gt;reg(matrix) &#124; SMEM &#124; load；源格未单列计时窗；综合矩阵，重引 smem_bank；涉及冲突/重放 | 执行单元=LSU；探针族=smem_bank | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/6ada2c20` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-0d3808a77911"></a>ld.shared::cluster<br>DSMEM peer-&gt;reg &#124; DSMEM peer &#124; load；源格未单列计时窗；综合矩阵，重引 dsmem | 执行单元=LSU；探针族=dsmem | latency_cyc=201 cyc | `get c:compute_matrix/97b8c500` · [未报告字段](#missing-49c6817bd899) |
| <a id="v-323f5240cb28"></a>ld.global(L1 hit)<br>L1-&gt;reg &#124; L1 &#124; load；源格未单列计时窗；综合矩阵，重引 latency | 执行单元=LSU；探针族=latency | latency_cyc=36 cyc | `get c:compute_matrix/98f6b36c` · [未报告字段](#missing-49c6817bd899) |
| <a id="v-98a2e0113358"></a>tcgen05.mma (A from TMEM)<br>TMEM-&gt;TC(A-from-TMEM) &#124; TMEM &#124; load；源格未单列计时窗；综合矩阵，重引 (ref facts) | 执行单元=TensorCore(MMA)；探针族=(ref facts) | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/a875e068` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-1249f8b886ec"></a>red.global.add.f32(REDG)<br>reg-&gt;L2/DRAM(RMW) &#124; reg &#124; store/rmw；源格未单列计时窗；综合矩阵，重引 atomic；接近平稳吞吐 | 执行单元=LSU；探针族=atomic | bw_gbps=2280 GB/s | `get c:compute_matrix/b4946390` · [未报告字段](#missing-46b34e171309) |
| <a id="v-61ced438a9fd"></a>tcgen05.mma (desc from SMEM)<br>SMEM-&gt;TC(A/B desc) &#124; SMEM &#124; load；源格未单列计时窗；综合矩阵，重引 (ref facts tensor TFLOPS) | 执行单元=TensorCore(MMA)；探针族=(ref facts tensor TFLOPS) | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/cfe932b0` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-06b54350844b"></a>cp.async.cg.shared.global(LDGSTS.E.128.BYPASS)<br>DRAM-&gt;SMEM &#124; DRAM &#124; load；源格未单列计时窗；综合矩阵，重引 cp_async | 执行单元=LSU(LDGSTS)；探针族=cp_async | bw_gbps=6180 GB/s | `get c:compute_matrix/d67ad0d4` · [未报告字段](#missing-46b34e171309) |
| <a id="v-90d7fea7e351"></a>tcgen05.ld.32x32b(LDTM.xN)<br>TMEM-&gt;reg &#124; TMEM &#124; load；源格未单列计时窗；综合矩阵，重引 tcgen05_ldst | 执行单元=tcgen05-engine；探针族=tcgen05_ldst | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/e6f04d24` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-8a0e2f9513f0"></a>tcgen05.st.32x32b(STTM)<br>reg-&gt;TMEM &#124; reg &#124; load；源格未单列计时窗；综合矩阵，重引 tcgen05_ldst | 执行单元=tcgen05-engine；探针族=tcgen05_ldst | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/e77b024c` · [未报告字段](#missing-b296bbc33e42) |
| <a id="v-5c496f6a31b7"></a>ld.global.v8(LDG.E.128 x2)<br>DRAM-&gt;reg &#124; DRAM &#124; load；源格未单列计时窗；综合矩阵，重引 global_ld/latency | 执行单元=LSU；探针族=global_ld/latency | bw_gbps=6730 GB/s；latency_cyc=665 cyc | `get c:compute_matrix/f66c5ffb` |
| <a id="v-26d67efb42af"></a>DADD/DFMA<br>RF-&gt;ALU &#124; RF &#124; load；源格未单列计时窗；综合矩阵，重引 compute_units | 执行单元=FP64-ALU；探针族=compute_units | 源格只有状态、执行旁证或探针返回量 | `get c:compute_matrix/ffa22689` · [未报告字段](#missing-b296bbc33e42) |

## 哪些字段在所选工况缺测

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-b296bbc33e42"></a>MUFU.SIN、IMAD、FFMA、ldmatrix(LDSM.16.M88)、tcgen05.mma (A from TMEM)、tcgen05.mma (desc from SMEM)、tcgen05.ld.32x32b(LDTM.xN)、tcgen05.st.32x32b(STTM)、DADD/DFMA | bw_gbps、latency_cyc 均为 null | 适用于在本页回引此行的 9 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-49c6817bd899"></a>ld.shared.b32(LDS)、ld.shared::cluster、ld.global(L1 hit) | bw_gbps 均为 null | 适用于在本页回引此行的 3 个具体工况；其余测量按各工况的原键和计时窗读取。 |
| <a id="missing-46b34e171309"></a>st.global.v4(STG.E.128)、cp.reduce.async.bulk.add.f32(UBLKRED)、cp.async.bulk.tensor.2d(UTMALDG)、red.global.add.f32(REDG)、cp.async.cg.shared.global(LDGSTS.E.128.BYPASS) | latency_cyc 均为 null | 适用于在本页回引此行的 5 个具体工况；其余测量按各工况的原键和计时窗读取。 |
