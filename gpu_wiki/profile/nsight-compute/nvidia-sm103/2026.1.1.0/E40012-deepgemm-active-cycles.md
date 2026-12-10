# E40012　DeepGEMM 按形状、转置与 expert 数查周期

DeepGEMM 的 grouped masked 有每 expert 的有效 M，固定缓冲区的大 M 只给容量。比较 NN、NT、TN、FP8/FP4 或 einsum 时先定哪边转置、scale 粒度、专家数及真正参与的行。对同一输入以表列 ordinal 的 active.max 比较，多余 padding 的字节不计作有效 FLOP。

CycleScope 的 B300 SXM6 AC 参考，NCU 2026.1.1.0。每次取所有 SM 的 active cycles 最大值，三个重复报告中位与范围。grid/block/cluster 的三元组照采集保留，时钟以 kHz 给出。逐案 Session 未提供。

[CycleScope 作者与数据许可](CycleScope-LICENSE.txt)

<a id="cases-1"></a>

## einsum

这一组共同取 fn=einsum

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-bf16-einsum-bhd-hdr-bhr-c03"></a>DGF-BF16-EINSUM-BHD-HDR-BHR-C03 | einsum_dims=128×256×128×128，dtype=bf16，edtype=bf16，einsum=bhd,hdr->bhr | 5 · `148x1x1/256x1x1/0x0x0` | 11,467（11,447–11,503） | 1,974,566 |
| <a id="dgf-bf16-einsum-bhd-hdr-bhr-r04"></a>DGF-BF16-EINSUM-BHD-HDR-BHR-R04 | einsum_dims=6×104×1408×128，dtype=bf16，edtype=bf16，einsum=bhd,hdr->bhr | 5 · `148x1x1/256x1x1/0x0x0` | 16,020（15,957–16,256） | 1,958,169 |
| <a id="dgf-bf16-einsum-bhr-hdr-bhd-c05"></a>DGF-BF16-EINSUM-BHR-HDR-BHD-C05 | einsum_dims=128×256×240×128，dtype=bf16，edtype=bf16，einsum=bhr,hdr->bhd | 5 · `148x1x1/256x1x1/0x0x0` | 16,044（15,684–17,279） | 1,961,717 |
| <a id="dgf-bf16-einsum-bhr-hdr-bhd-r04"></a>DGF-BF16-EINSUM-BHR-HDR-BHD-R04 | einsum_dims=7×105×1280×128，dtype=bf16，edtype=bf16，einsum=bhr,hdr->bhd | 5 · `148x1x1/256x1x1/0x0x0` | 16,097（16,070–16,115） | 1,979,540 |
| <a id="dgf-bf16-einsum-bmk-bnk-mn-p01"></a>DGF-BF16-EINSUM-BMK-BNK-MN-P01 | einsum_dims=4×512×128×4096，dtype=bf16，edtype=bf16，einsum=bmk,bnk->mn | 8 · `148x1x1/128x1x1/0x0x0` | 13,652（13,547–14,444） | 1,963,303 |
| <a id="dgf-bf16-einsum-bmk-bnk-mn-t01"></a>DGF-BF16-EINSUM-BMK-BNK-MN-T01 | einsum_dims=4×512×128×12416，dtype=bf16，edtype=bf16，einsum=bmk,bnk->mn | 8 · `148x1x1/128x1x1/0x0x0` | 25,291（25,291–25,755） | 1,914,700 |
| <a id="dgf-fp8-einsum-bhd-bhr-hdr-c04"></a>DGF-FP8-EINSUM-BHD-BHR-HDR-C04 | einsum_dims=2816×5×640×1024，dtype=fp8，edtype=fp8，einsum=bhd,bhr->hdr | 83 · `148x1x1/256x1x1/2x1x1` | 27,592（27,407–27,646） | 1,893,924 |
| <a id="dgf-fp8-einsum-bhd-bhr-hdr-r03"></a>DGF-FP8-EINSUM-BHD-BHR-HDR-R03 | einsum_dims=1280×2×1792×1024，dtype=fp8，edtype=fp8，einsum=bhd,bhr->hdr | 83 · `148x1x1/256x1x1/2x1x1` | 17,830（17,827–18,319） | 1,933,629 |
| <a id="dgf-fp8-einsum-bhd-hdr-bhr-r01"></a>DGF-FP8-EINSUM-BHD-HDR-BHR-R01 | einsum_dims=5×10×6656×1024，dtype=fp8，edtype=fp8，einsum=bhd,hdr->bhr | 252 · `148x1x1/256x1x1/2x1x1` | 25,056（24,700–25,264） | 1,938,804 |
| <a id="dgf-fp8-einsum-bhr-hdr-bhd-c03"></a>DGF-FP8-EINSUM-BHR-HDR-BHD-C03 | einsum_dims=11×22×2176×1024，dtype=fp8，edtype=fp8，einsum=bhr,hdr->bhd | 480 · `148x1x1/256x1x1/0x0x0` | 20,343（20,304–20,440） | 1,924,859 |

<a id="cases-2"></a>

## bf16_dense

这一组共同取 dtype=bf16

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-bf16-nn-c04"></a>DGF-BF16-NN-C04 | M=3968, N=3968, K=640，fn=bf16_nn | 8 · `148x1x1/256x1x1/0x0x0` | 35,975（35,498–36,127） | 1,850,891 |
| <a id="dgf-bf16-nn-c06"></a>DGF-BF16-NN-C06 | M=2816, N=2816, K=2560，fn=bf16_nn | 8 · `148x1x1/256x1x1/2x1x1` | 46,332（46,318–46,711） | 1,788,093 |
| <a id="dgf-bf16-nn-r03"></a>DGF-BF16-NN-R03 | M=1536, N=1536, K=2176，fn=bf16_nn | 8 · `148x1x1/256x1x1/2x1x1` | 16,563（16,249–16,832） | 1,863,194 |
| <a id="dgf-bf16-nt-accc-c04"></a>DGF-BF16-NT-ACCC-C04 | M=3840, N=3840, K=640，fn=bf16_accc | 8 · `148x1x1/256x1x1/2x1x1` | 29,859（29,822–30,143） | 1,841,327 |
| <a id="dgf-bf16-nt-accc-r05"></a>DGF-BF16-NT-ACCC-R05 | M=3072, N=3072, K=512，fn=bf16_accc | 8 · `148x1x1/256x1x1/2x1x1` | 16,914（16,853–17,142） | 1,890,542 |
| <a id="dgf-bf16-nt-c04"></a>DGF-BF16-NT-C04 | M=3712, N=3712, K=832，fn=bf16_nt | 7 · `148x1x1/256x1x1/0x0x0` | 33,173（32,801–33,313） | 1,843,101 |
| <a id="dgf-bf16-nt-r05"></a>DGF-BF16-NT-R05 | M=3072, N=3072, K=512，fn=bf16_nt | 7 · `148x1x1/256x1x1/2x1x1` | 16,442（16,320–16,558） | 1,892,026 |
| <a id="dgf-bf16-tn-c02"></a>DGF-BF16-TN-C02 | M=1664, N=1664, K=1344，fn=bf16_tn | 9 · `148x1x1/256x1x1/0x0x0` | 17,612（17,285–17,731） | 1,930,779 |
| <a id="dgf-bf16-tn-r05"></a>DGF-BF16-TN-R05 | M=2944, N=2944, K=576，fn=bf16_tn | 9 · `148x1x1/256x1x1/0x0x0` | 19,696（19,549–19,758） | 1,904,871 |
| <a id="dgf-bf16-tt-c02"></a>DGF-BF16-TT-C02 | M=1664, N=1664, K=1344，fn=bf16_tt | 8 · `148x1x1/256x1x1/0x0x0` | 15,418（15,383–15,475） | 1,909,072 |
| <a id="dgf-bf16-tt-r05"></a>DGF-BF16-TT-R05 | M=2944, N=2944, K=576，fn=bf16_tt | 8 · `148x1x1/256x1x1/0x0x0` | 19,524（19,407–19,653） | 1,905,023 |

<a id="cases-3"></a>

## fp8_dense

这一组共同取 dtype=fp8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-fp8-nn-c04"></a>DGF-FP8-NN-C04 | M=4352, N=4352, K=768，fn=fp8_nn | 71 · `148x1x1/256x1x1/2x1x1` | 32,537（32,386–32,787） | 1,870,489 |
| <a id="dgf-fp8-nn-r03"></a>DGF-FP8-NN-R03 | M=1792, N=1792, K=2944，fn=fp8_nn | 71 · `148x1x1/256x1x1/2x1x1` | 19,112（18,950–19,126） | 1,880,125 |
| <a id="dgf-fp8-nt-accc-c04"></a>DGF-FP8-NT-ACCC-C04 | M=4224, N=4224, K=768，fn=fp8_accc | 71 · `148x1x1/256x1x1/0x0x0` | 29,958（29,786–30,202） | 1,884,919 |
| <a id="dgf-fp8-nt-accc-r03"></a>DGF-FP8-NT-ACCC-R03 | M=1792, N=1792, K=2944，fn=fp8_accc | 71 · `148x1x1/256x1x1/2x1x1` | 17,927（17,719–18,144） | 1,897,773 |
| <a id="dgf-fp8-nt-c02"></a>DGF-FP8-NT-C02 | M=2176, N=2176, K=1664，fn=fp8_nt | 70 · `148x1x1/256x1x1/0x0x0` | 18,334（18,248–18,710） | 1,904,321 |
| <a id="dgf-fp8-nt-c04"></a>DGF-FP8-NT-C04 | M=4352, N=4352, K=768，fn=fp8_nt | 70 · `148x1x1/256x1x1/2x1x1` | 32,595（32,142–33,095） | 1,871,701 |
| <a id="dgf-fp8-skiphead-c04"></a>DGF-FP8-SKIPHEAD-C04 | M=4352, N=4352, K=768，fn=skiphead | 66 · `148x1x1/256x1x1/2x1x1` | 32,461（32,419–32,757） | 1,845,375 |
| <a id="dgf-fp8-skiphead-r03"></a>DGF-FP8-SKIPHEAD-R03 | M=1792, N=1792, K=2944，fn=skiphead | 66 · `148x1x1/256x1x1/2x1x1` | 17,537（17,245–17,637） | 1,902,598 |
| <a id="dgf-fp8-tn-c03"></a>DGF-FP8-TN-C03 | M=2688, N=2688, K=1152，fn=fp8_tn | 72 · `148x1x1/256x1x1/0x0x0` | 20,853（20,602–21,027） | 1,903,141 |
| <a id="dgf-fp8-tn-c04"></a>DGF-FP8-TN-C04 | M=4224, N=4224, K=640，fn=fp8_tn | 72 · `148x1x1/256x1x1/0x0x0` | 29,789（29,556–29,856） | 1,893,687 |
| <a id="dgf-fp8-tt-c04"></a>DGF-FP8-TT-C04 | M=5760, N=5760, K=384，fn=fp8_tt | 71 · `148x1x1/256x1x1/0x0x0` | 35,378（35,175–35,482） | 1,890,997 |

<a id="cases-4"></a>

## fp8fp4_dense

这一组共同取 dtype=fp8fp4

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-fp8fp4-nn-c04"></a>DGF-FP8FP4-NN-C04 | M=4352, N=4352, K=768，fn=fp8fp4_nn | 116 · `148x1x1/256x1x1/2x1x1` | 32,252（32,242–32,620） | 1,851,401 |
| <a id="dgf-fp8fp4-nn-c06"></a>DGF-FP8FP4-NN-C06 | M=3456, N=3456, K=3200，fn=fp8fp4_nn | 116 · `148x1x1/256x1x1/0x0x0` | 54,896（54,301–55,556） | 1,817,832 |
| <a id="dgf-fp8fp4-nn-r03"></a>DGF-FP8FP4-NN-R03 | M=1792, N=1792, K=2944，fn=fp8fp4_nn | 116 · `148x1x1/256x1x1/2x1x1` | 19,137（19,136–19,238） | 1,883,970 |
| <a id="dgf-fp8fp4-nt-c04"></a>DGF-FP8FP4-NT-C04 | M=4608, N=4608, K=640，fn=fp8fp4_nt | 106 · `148x1x1/256x1x1/2x1x1` | 35,591（35,232–35,627） | 1,886,085 |
| <a id="dgf-fp8fp4-nt-c06"></a>DGF-FP8FP4-NT-C06 | M=3712, N=3712, K=2432，fn=fp8fp4_nt | 106 · `148x1x1/256x1x1/0x0x0` | 52,636（52,270–52,825） | 1,854,315 |
| <a id="dgf-fp8fp4-nt-s03"></a>DGF-FP8FP4-NT-S03 | M=2304, N=2304, K=1792，fn=fp8fp4_nt | 106 · `148x1x1/256x1x1/2x1x1` | 17,567（17,386–18,152） | 1,897,048 |
| <a id="dgf-fp8fp4-tn-c02"></a>DGF-FP8FP4-TN-C02 | M=3328, N=3328, K=384，fn=fp8fp4_tn | 117 · `148x1x1/256x1x1/2x1x1` | 21,975（21,771–22,358） | 1,937,658 |
| <a id="dgf-fp8fp4-tn-c05"></a>DGF-FP8FP4-TN-C05 | M=4480, N=4480, K=768，fn=fp8fp4_tn | 117 · `148x1x1/256x1x1/0x0x0` | 42,438（42,311–42,573） | 1,875,916 |
| <a id="dgf-fp8fp4-tn-c07"></a>DGF-FP8FP4-TN-C07 | M=4864, N=4864, K=1536，fn=fp8fp4_tn | 117 · `148x1x1/256x1x1/2x1x1` | 56,680（56,584–56,777） | 1,830,902 |
| <a id="dgf-fp8fp4-tt-c04"></a>DGF-FP8FP4-TT-C04 | M=5760, N=5760, K=384，fn=fp8fp4_tt | 107 · `148x1x1/256x1x1/0x0x0` | 35,241（34,944–35,348） | 1,895,724 |
| <a id="dgf-fp8fp4-tt-s05"></a>DGF-FP8FP4-TT-S05 | M=3968, N=3968, K=256，fn=fp8fp4_tt | 107 · `148x1x1/256x1x1/0x0x0` | 17,282（17,199–17,483） | 1,937,815 |

<a id="cases-5"></a>

## hc_prenorm

这一组共同取 fn=hc，dtype=bf16

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-hc-prenorm-p01"></a>DGF-HC-PRENORM-P01 | M=512, N=32, K=35392，num_splits=148 | 13 · `1184x1x1/256x1x1/0x0x0` | 46,324（46,309–46,696） | 1,926,883 |
| <a id="dgf-hc-prenorm-v01"></a>DGF-HC-PRENORM-V01 | M=448, N=32, K=34304，num_splits=148 | 13 · `1036x1x1/256x1x1/0x0x0` | 40,637（40,095–40,737） | 1,932,786 |
| <a id="dgf-hc-prenorm-v02"></a>DGF-HC-PRENORM-V02 | M=1024, N=32, K=34304，num_splits=148 | 13 · `2368x1x1/256x1x1/0x0x0` | 88,564（88,214–89,812） | 1,917,436 |
| <a id="dgf-hc-prenorm-v03"></a>DGF-HC-PRENORM-V03 | M=256, N=16, K=34304，num_splits=148 | 13 · `592x1x1/256x1x1/0x0x0` | 22,251（22,082–22,926） | 1,948,169 |
| <a id="dgf-hc-prenorm-v04"></a>DGF-HC-PRENORM-V04 | M=448, N=32, K=65536，num_splits=148 | 13 · `1036x1x1/256x1x1/0x0x0` | 48,799（48,630–48,930） | 1,921,705 |

<a id="cases-6"></a>

## kgrouped

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-kg-bf16-tn-c01"></a>DGF-KG-BF16-TN-C01 | groups=1, M=1152, N=4096, 每组K=128，fn=kg_bf16，dtype=bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 13,572（13,315–14,065） | 1,974,623 |
| <a id="dgf-kg-bf16-tn-c07"></a>DGF-KG-BF16-TN-C07 | groups=2, M=1664, N=4096, 每组K=2432，fn=kg_bf16，dtype=bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 91,450（90,719–91,565） | 1,703,802 |
| <a id="dgf-kg-bf16-tn-r01"></a>DGF-KG-BF16-TN-R01 | groups=2, M=2432, N=4096, 每组K=896，fn=kg_bf16，dtype=bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 60,619（60,235–61,173） | 1,781,144 |
| <a id="dgf-kg-bf16-tn-r03"></a>DGF-KG-BF16-TN-R03 | groups=1, M=1152, N=4096, 每组K=896，fn=kg_bf16，dtype=bf16 | 10 · `148x1x1/256x1x1/0x0x0` | 20,201（20,184–20,649） | 1,914,666 |
| <a id="dgf-kg-bf16-tn-r04"></a>DGF-KG-BF16-TN-R04 | groups=2, M=2432, N=4096, 每组K=3584，fn=kg_bf16，dtype=bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 162,438（162,026–163,544） | 1,755,704 |
| <a id="dgf-kg-bf16-tn-r05"></a>DGF-KG-BF16-TN-R05 | groups=2, M=2432, N=4096, 每组K=256，fn=kg_bf16，dtype=bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 47,367（47,085–48,777） | 1,869,578 |
| <a id="dgf-kg-fp8-tn-c08"></a>DGF-KG-FP8-TN-C08 | groups=3, M=2688, N=4096, 每组K=256，fn=kg，dtype=fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 84,634（83,852–85,959） | 1,906,482 |
| <a id="dgf-kg-fp8-tn-r01"></a>DGF-KG-FP8-TN-R01 | groups=3, M=2560, N=4096, 每组K=640，fn=kg，dtype=fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 84,719（84,690–84,789） | 1,869,765 |
| <a id="dgf-kg-fp8-tn-r04"></a>DGF-KG-FP8-TN-R04 | groups=3, M=2560, N=4096, 每组K=2560，fn=kg，dtype=fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 131,705（131,588–133,593） | 1,804,794 |
| <a id="dgf-kg-fp8-tn-r05"></a>DGF-KG-FP8-TN-R05 | groups=3, M=2560, N=4096, 每组K=128，fn=kg，dtype=fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 79,147（78,592–79,885） | 1,915,652 |

<a id="cases-7"></a>

## mgroup_contiguous

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-mgc-bf16-nn-c03"></a>DGF-MGC-BF16-NN-C03 | groups=2, 每组M=512, N=4096, K=1408，fn=mg_bf16_nn，dtype=bf16 | 72 · `148x1x1/256x1x1/2x1x1` | 21,961（21,906–22,106） | 1,880,741 |
| <a id="dgf-mgc-bf16-nn-c04"></a>DGF-MGC-BF16-NN-C04 | groups=3, 每组M=896, N=4096, K=704，fn=mg_bf16_nn，dtype=bf16 | 73 · `148x1x1/256x1x1/2x1x1` | 27,830（27,427–28,029） | 1,861,971 |
| <a id="dgf-mgc-bf16-nt-c01"></a>DGF-MGC-BF16-NT-C01 | groups=2, 每组M=384, N=4096, K=1024，fn=mg_bf16，dtype=bf16 | 71 · `148x1x1/256x1x1/2x1x1` | 19,164（19,111–19,198） | 1,930,993 |
| <a id="dgf-mgc-bf16-nt-c04"></a>DGF-MGC-BF16-NT-C04 | groups=4, 每组M=896, N=4096, K=512，fn=mg_bf16，dtype=bf16 | 73 · `148x1x1/256x1x1/2x1x1` | 33,063（33,026–33,128） | 1,861,626 |
| <a id="dgf-mgc-fp8-nn-c02"></a>DGF-MGC-FP8-NN-C02 | groups=3, 每组M=896, N=4096, K=384，fn=mg_c_nn，dtype=fp8 | 111 · `148x1x1/256x1x1/2x1x1` | 21,733（21,518–21,773） | 1,936,554 |
| <a id="dgf-mgc-fp8-nn-c04"></a>DGF-MGC-FP8-NN-C04 | groups=4, 每组M=896, N=4096, K=896，fn=mg_c_nn，dtype=fp8 | 131 · `148x1x1/256x1x1/2x1x1` | 31,859（31,823–32,008） | 1,869,762 |
| <a id="dgf-mgc-fp8-nt-c02"></a>DGF-MGC-FP8-NT-C02 | groups=2, 每组M=384, N=4096, K=2176，fn=mg_c，dtype=fp8 | 86 · `148x1x1/256x1x1/2x1x1` | 20,359（20,344–21,212） | 1,922,402 |
| <a id="dgf-mgc-fp8-nt-c04"></a>DGF-MGC-FP8-NT-C04 | groups=4, 每组M=896, N=4096, K=1024，fn=mg_c，dtype=fp8 | 126 · `148x1x1/256x1x1/2x1x1` | 32,085（31,734–32,274） | 1,858,925 |
| <a id="dgf-mgc-fp8fp4-nn-c02"></a>DGF-MGC-FP8FP4-NN-C02 | groups=3, 每组M=896, N=4096, K=384，fn=mg_c_fp8fp4_nn，dtype=fp8fp4 | 241 · `148x1x1/256x1x1/2x1x1` | 21,874（21,525–21,944） | 1,938,109 |
| <a id="dgf-mgc-fp8fp4-nn-r05"></a>DGF-MGC-FP8FP4-NN-R05 | groups=3, 每组M=896, N=4096, K=768，fn=mg_c_fp8fp4_nn，dtype=fp8fp4 | 241 · `148x1x1/256x1x1/2x1x1` | 24,329（24,246–25,065） | 1,905,238 |
| <a id="dgf-mgc-fp8fp4-nt-r05"></a>DGF-MGC-FP8FP4-NT-R05 | groups=3, 每组M=896, N=4096, K=768，fn=mg_c，dtype=fp8fp4 | 190 · `148x1x1/256x1x1/2x1x1` | 24,332（24,157–24,340） | 1,916,353 |

<a id="cases-8"></a>

## mgroup_masked

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-mgm-bf16-nt-c01"></a>DGF-MGM-BF16-NT-C01 | groups=3, 预期M=768, N=4096, K=512，fn=mgm_bf16，dtype=bf16 | 6 · `148x1x1/256x1x1/2x1x1` | 18,092（18,008–18,370） | 1,918,732 |
| <a id="dgf-mgm-bf16-nt-c04"></a>DGF-MGM-BF16-NT-C04 | groups=3, 预期M=896, N=4096, K=1152，fn=mgm_bf16，dtype=bf16 | 6 · `148x1x1/256x1x1/2x1x1` | 28,683（28,493–29,085） | 1,850,615 |
| <a id="dgf-mgm-bf16-nt-c06"></a>DGF-MGM-BF16-NT-C06 | groups=3, 预期M=896, N=4096, K=2304，fn=mgm_bf16，dtype=bf16 | 6 · `148x1x1/256x1x1/2x1x1` | 49,186（48,517–49,194） | 1,751,272 |
| <a id="dgf-mgm-bf16-nt-r04"></a>DGF-MGM-BF16-NT-R04 | groups=3, 预期M=768, N=4096, K=10496，fn=mgm_bf16，dtype=bf16 | 6 · `148x1x1/256x1x1/2x1x1` | 146,387（146,004–146,777） | 1,706,035 |
| <a id="dgf-mgm-bf16-nt-r05"></a>DGF-MGM-BF16-NT-R05 | groups=3, 预期M=768, N=4096, K=640，fn=mgm_bf16，dtype=bf16 | 6 · `148x1x1/256x1x1/2x1x1` | 19,071（19,012–19,311） | 1,899,776 |
| <a id="dgf-mgm-fp8-nt-c02"></a>DGF-MGM-FP8-NT-C02 | groups=2, 预期M=640, N=4096, K=1536，fn=mg_m，dtype=fp8 | 106 · `148x1x1/256x1x1/2x1x1` | 16,443（16,290–16,486） | 1,941,620 |
| <a id="dgf-mgm-fp8-nt-c04"></a>DGF-MGM-FP8-NT-C04 | groups=4, 预期M=1152, N=4096, K=768，fn=mg_m，dtype=fp8 | 182 · `148x1x1/256x1x1/2x1x1` | 28,502（28,131–28,598） | 1,892,025 |
| <a id="dgf-mgm-fp8-nt-c06"></a>DGF-MGM-FP8-NT-C06 | groups=4, 预期M=896, N=4096, K=3072，fn=mg_m，dtype=fp8 | 182 · `148x1x1/256x1x1/2x1x1` | 46,422（45,839–46,583） | 1,776,996 |
| <a id="dgf-mgm-fp8fp4-nt-c01"></a>DGF-MGM-FP8FP4-NT-C01 | groups=2, 预期M=384, N=4096, K=2176，fn=mg_m，dtype=fp8fp4 | 106 · `148x1x1/256x1x1/2x1x1` | 15,042（14,348–15,052） | 1,958,179 |
| <a id="dgf-mgm-fp8fp4-nt-c04"></a>DGF-MGM-FP8FP4-NT-C04 | groups=5, 预期M=1280, N=4096, K=1024，fn=mg_m，dtype=fp8fp4 | 220 · `148x1x1/256x1x1/2x1x1` | 39,751（39,585–40,233） | 1,841,347 |
| <a id="dgf-mgm-fp8fp4-nt-c05"></a>DGF-MGM-FP8FP4-NT-C05 | groups=6, 预期M=1664, N=4096, K=1024，fn=mg_m，dtype=fp8fp4 | 258 · `148x1x1/256x1x1/2x1x1` | 61,578（61,075–61,632） | 1,812,074 |

<a id="cases-9"></a>

## mqa_logits

这一组共同取 fn=mqa，dtype=fp8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-mqa-logits-fp8-c01"></a>DGF-MQA-LOGITS-FP8-C01 | SQ=184, SK=1664 | 21 · `148x1x1/384x1x1/0x0x0` | 12,094（12,004–12,925） | 1,975,303 |
| <a id="dgf-mqa-logits-fp8-c03"></a>DGF-MQA-LOGITS-FP8-C03 | SQ=216, SK=3328 | 21 · `148x1x1/384x1x1/0x0x0` | 16,812（16,811–16,847） | 1,944,413 |
| <a id="dgf-mqa-logits-fp8-c05"></a>DGF-MQA-LOGITS-FP8-C05 | SQ=2329, SK=1664 | 21 · `148x1x1/384x1x1/0x0x0` | 59,268（59,114–59,454） | 1,837,932 |
| <a id="dgf-mqa-logits-fp8-c08"></a>DGF-MQA-LOGITS-FP8-C08 | SQ=4096, SK=3328 | 21 · `148x1x1/384x1x1/0x0x0` | 168,998（168,803–169,205） | 1,828,835 |
| <a id="dgf-mqa-logits-fp8-r01"></a>DGF-MQA-LOGITS-FP8-R01 | SQ=142, SK=9088 | 21 · `148x1x1/384x1x1/0x0x0` | 35,845（35,732–35,854） | 1,952,028 |
| <a id="dgf-mqa-logits-fp8fp4-c02"></a>DGF-MQA-LOGITS-FP8FP4-C02 | SQ=282, SK=2176 | 21 · `148x1x1/384x1x1/0x0x0` | 13,787（13,752–13,856） | 1,929,161 |
| <a id="dgf-mqa-logits-fp8fp4-c04"></a>DGF-MQA-LOGITS-FP8FP4-C04 | SQ=1111, SK=2176 | 21 · `148x1x1/384x1x1/0x0x0` | 40,099（39,634–40,102） | 1,872,594 |
| <a id="dgf-mqa-logits-fp8fp4-c09"></a>DGF-MQA-LOGITS-FP8FP4-C09 | SQ=173, SK=35200 | 21 · `148x1x1/384x1x1/0x0x0` | 122,376（122,283–122,421） | 1,930,262 |
| <a id="dgf-mqa-logits-fp8fp4-r03"></a>DGF-MQA-LOGITS-FP8FP4-R03 | SQ=35, SK=9088 | 21 · `148x1x1/384x1x1/0x0x0` | 35,767（35,548–36,182） | 1,984,185 |
| <a id="dgf-mqa-logits-fp8fp4-r05"></a>DGF-MQA-LOGITS-FP8FP4-R05 | SQ=142, SK=2304 | 21 · `148x1x1/384x1x1/0x0x0` | 13,117（13,088–13,121） | 1,978,602 |

<a id="cases-10"></a>

## paged_mqa_logits

这一组共同取 fn=pmqa，dtype=fp8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="dgf-paged-mqa-logits-fp8-p01"></a>DGF-PAGED-MQA-LOGITS-FP8-P01 | seq_len=128, seq_len_kv=8192, block_kv=64，pmqa_api=fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 47,168（45,590–47,518） | 1,863,022 |
| <a id="dgf-paged-mqa-logits-fp8-u01"></a>DGF-PAGED-MQA-LOGITS-FP8-U01 | seq_len=160, seq_len_kv=5504, block_kv=64，pmqa_api=fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 39,865（39,787–40,318） | 1,860,382 |
| <a id="dgf-paged-mqa-logits-fp8-u03"></a>DGF-PAGED-MQA-LOGITS-FP8-U03 | seq_len=40, seq_len_kv=5504, block_kv=64，pmqa_api=fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 16,597（16,419–16,623） | 1,952,607 |
| <a id="dgf-paged-mqa-logits-fp8-u04"></a>DGF-PAGED-MQA-LOGITS-FP8-U04 | seq_len=160, seq_len_kv=22016, block_kv=64，pmqa_api=fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 131,921（131,469–133,077） | 1,827,540 |
| <a id="dgf-paged-mqa-logits-fp8-u05"></a>DGF-PAGED-MQA-LOGITS-FP8-U05 | seq_len=160, seq_len_kv=1408, block_kv=64，pmqa_api=fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 17,986（17,919–18,052） | 1,943,662 |
| <a id="dgf-paged-mqa-logits-fp8fp4-p01"></a>DGF-PAGED-MQA-LOGITS-FP8FP4-P01 | seq_len=128, seq_len_kv=8192, block_kv=64，pmqa_api=fp8_fp4 | 24 · `148x1x1/384x1x1/0x0x0` | 47,228（46,299–47,886） | 1,870,879 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u01"></a>DGF-PAGED-MQA-LOGITS-FP8FP4-U01 | seq_len=160, seq_len_kv=5376, block_kv=64，pmqa_api=fp8_fp4 | 24 · `148x1x1/384x1x1/0x0x0` | 41,416（39,725–42,401） | 1,879,661 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u03"></a>DGF-PAGED-MQA-LOGITS-FP8FP4-U03 | seq_len=40, seq_len_kv=5376, block_kv=64，pmqa_api=fp8_fp4 | 24 · `148x1x1/384x1x1/0x0x0` | 17,282（17,168–17,663） | 1,946,679 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u04"></a>DGF-PAGED-MQA-LOGITS-FP8FP4-U04 | seq_len=160, seq_len_kv=21504, block_kv=64，pmqa_api=fp8_fp4 | 24 · `148x1x1/384x1x1/0x0x0` | 131,960（130,113–132,853） | 1,841,648 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u05"></a>DGF-PAGED-MQA-LOGITS-FP8FP4-U05 | seq_len=160, seq_len_kv=1280, block_kv=64，pmqa_api=fp8_fp4 | 24 · `148x1x1/384x1x1/0x0x0` | 17,149（17,042–17,263） | 1,953,041 |

<a id="cases-11"></a>

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
| --- | --- | --- | --- | --- | --- |
| `DGF-MGC-FP8-NN-C02` | 112 | 111 | False | True | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

<a id="suite-inputs"></a>

## 形状轴、默认参数与测量器

按实际入口解读形状。paged MQA 的 (seq_len,seq_len_kv,block_kv) 分别为查询条目数、每条 KV 长度和 KV 块长；Q 张量的前两轴为 (seq_len,1)。pmqa_api 另选相应的 FP8/FP4 接口。非分页 MQA 只有前两项。K-grouped 的每组 K 与 M-grouped 的每组 M 含义不同。

## 相关条目

[参考 active.max 的实际测窗和序号](E40009-active-cycles-case-identity.md) · [选择 kernel、范围与重放方式](../2025.4.0.0/E40003-range-replay-and-kernel-filters.md)
