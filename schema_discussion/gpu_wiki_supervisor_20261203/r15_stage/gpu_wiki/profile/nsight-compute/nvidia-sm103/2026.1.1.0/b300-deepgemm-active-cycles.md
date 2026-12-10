# B300 deepgemm · 同一工作负载的活跃周期

稠密 GEMM 比 M/N/K；einsum 比下标关系及各维；grouped 还要比每 expert 的有效行数。只比较总元素数会掩盖空组和长尾。

本页按 [工况 manifest](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/cases_deepgemm.json) 的实际数值和原参考 ordinal 对齐。计数口径与原环境见 [active.max 的计量条件](../2025.4.0.0/b300-bf16-gemm.md#active-cycles)。

## einsum

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-bf16-einsum-bhd-hdr-bhr-c03"></a> [DGF-BF16-EINSUM-BHD-HDR-BHR-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L152) | bf16 128×256×128×128，einsum=bhd,hdr->bhr | 5 · `148x1x1/256x1x1/0x0x0` | 11,467（11,447–11,503） | 1,974,566 |
| <a id="dgf-bf16-einsum-bhd-hdr-bhr-r04"></a> [DGF-BF16-EINSUM-BHD-HDR-BHR-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L153) | bf16 6×104×1408×128，einsum=bhd,hdr->bhr | 5 · `148x1x1/256x1x1/0x0x0` | 16,020（15,957–16,256） | 1,958,169 |
| <a id="dgf-bf16-einsum-bhr-hdr-bhd-c05"></a> [DGF-BF16-EINSUM-BHR-HDR-BHD-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L154) | bf16 128×256×240×128，einsum=bhr,hdr->bhd | 5 · `148x1x1/256x1x1/0x0x0` | 16,044（15,684–17,279） | 1,961,717 |
| <a id="dgf-bf16-einsum-bhr-hdr-bhd-r04"></a> [DGF-BF16-EINSUM-BHR-HDR-BHD-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L155) | bf16 7×105×1280×128，einsum=bhr,hdr->bhd | 5 · `148x1x1/256x1x1/0x0x0` | 16,097（16,070–16,115） | 1,979,540 |
| <a id="dgf-bf16-einsum-bmk-bnk-mn-p01"></a> [DGF-BF16-EINSUM-BMK-BNK-MN-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L156) | bf16 4×512×128×4096，einsum=bmk,bnk->mn | 8 · `148x1x1/128x1x1/0x0x0` | 13,652（13,547–14,444） | 1,963,303 |
| <a id="dgf-bf16-einsum-bmk-bnk-mn-t01"></a> [DGF-BF16-EINSUM-BMK-BNK-MN-T01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L157) | bf16 4×512×128×12416，einsum=bmk,bnk->mn | 8 · `148x1x1/128x1x1/0x0x0` | 25,291（25,291–25,755） | 1,914,700 |
| <a id="dgf-fp8-einsum-bhd-bhr-hdr-c04"></a> [DGF-FP8-EINSUM-BHD-BHR-HDR-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L169) | fp8 2816×5×640×1024，einsum=bhd,bhr->hdr | 83 · `148x1x1/256x1x1/2x1x1` | 27,592（27,407–27,646） | 1,893,924 |
| <a id="dgf-fp8-einsum-bhd-bhr-hdr-r03"></a> [DGF-FP8-EINSUM-BHD-BHR-HDR-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L170) | fp8 1280×2×1792×1024，einsum=bhd,bhr->hdr | 83 · `148x1x1/256x1x1/2x1x1` | 17,830（17,827–18,319） | 1,933,629 |
| <a id="dgf-fp8-einsum-bhd-hdr-bhr-r01"></a> [DGF-FP8-EINSUM-BHD-HDR-BHR-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L171) | fp8 5×10×6656×1024，einsum=bhd,hdr->bhr | 252 · `148x1x1/256x1x1/2x1x1` | 25,056（24,700–25,264） | 1,938,804 |
| <a id="dgf-fp8-einsum-bhr-hdr-bhd-c03"></a> [DGF-FP8-EINSUM-BHR-HDR-BHD-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L172) | fp8 11×22×2176×1024，einsum=bhr,hdr->bhd | 480 · `148x1x1/256x1x1/0x0x0` | 20,343（20,304–20,440） | 1,924,859 |

## bf16_dense

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-bf16-nn-c04"></a> [DGF-BF16-NN-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L158) | bf16 3968×3968×640 | 8 · `148x1x1/256x1x1/0x0x0` | 35,975（35,498–36,127） | 1,850,891 |
| <a id="dgf-bf16-nn-c06"></a> [DGF-BF16-NN-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L159) | bf16 2816×2816×2560 | 8 · `148x1x1/256x1x1/2x1x1` | 46,332（46,318–46,711） | 1,788,093 |
| <a id="dgf-bf16-nn-r03"></a> [DGF-BF16-NN-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L160) | bf16 1536×1536×2176 | 8 · `148x1x1/256x1x1/2x1x1` | 16,563（16,249–16,832） | 1,863,194 |
| <a id="dgf-bf16-nt-accc-c04"></a> [DGF-BF16-NT-ACCC-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L161) | bf16 3840×3840×640 | 8 · `148x1x1/256x1x1/2x1x1` | 29,859（29,822–30,143） | 1,841,327 |
| <a id="dgf-bf16-nt-accc-r05"></a> [DGF-BF16-NT-ACCC-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L162) | bf16 3072×3072×512 | 8 · `148x1x1/256x1x1/2x1x1` | 16,914（16,853–17,142） | 1,890,542 |
| <a id="dgf-bf16-nt-c04"></a> [DGF-BF16-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L163) | bf16 3712×3712×832 | 7 · `148x1x1/256x1x1/0x0x0` | 33,173（32,801–33,313） | 1,843,101 |
| <a id="dgf-bf16-nt-r05"></a> [DGF-BF16-NT-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L164) | bf16 3072×3072×512 | 7 · `148x1x1/256x1x1/2x1x1` | 16,442（16,320–16,558） | 1,892,026 |
| <a id="dgf-bf16-tn-c02"></a> [DGF-BF16-TN-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L165) | bf16 1664×1664×1344 | 9 · `148x1x1/256x1x1/0x0x0` | 17,612（17,285–17,731） | 1,930,779 |
| <a id="dgf-bf16-tn-r05"></a> [DGF-BF16-TN-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L166) | bf16 2944×2944×576 | 9 · `148x1x1/256x1x1/0x0x0` | 19,696（19,549–19,758） | 1,904,871 |
| <a id="dgf-bf16-tt-c02"></a> [DGF-BF16-TT-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L167) | bf16 1664×1664×1344 | 8 · `148x1x1/256x1x1/0x0x0` | 15,418（15,383–15,475） | 1,909,072 |
| <a id="dgf-bf16-tt-r05"></a> [DGF-BF16-TT-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L168) | bf16 2944×2944×576 | 8 · `148x1x1/256x1x1/0x0x0` | 19,524（19,407–19,653） | 1,905,023 |

## fp8_dense

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-fp8-nn-c04"></a> [DGF-FP8-NN-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L173) | fp8 4352×4352×768 | 71 · `148x1x1/256x1x1/2x1x1` | 32,537（32,386–32,787） | 1,870,489 |
| <a id="dgf-fp8-nn-r03"></a> [DGF-FP8-NN-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L174) | fp8 1792×1792×2944 | 71 · `148x1x1/256x1x1/2x1x1` | 19,112（18,950–19,126） | 1,880,125 |
| <a id="dgf-fp8-nt-accc-c04"></a> [DGF-FP8-NT-ACCC-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L175) | fp8 4224×4224×768 | 71 · `148x1x1/256x1x1/0x0x0` | 29,958（29,786–30,202） | 1,884,919 |
| <a id="dgf-fp8-nt-accc-r03"></a> [DGF-FP8-NT-ACCC-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L176) | fp8 1792×1792×2944 | 71 · `148x1x1/256x1x1/2x1x1` | 17,927（17,719–18,144） | 1,897,773 |
| <a id="dgf-fp8-nt-c02"></a> [DGF-FP8-NT-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L177) | fp8 2176×2176×1664 | 70 · `148x1x1/256x1x1/0x0x0` | 18,334（18,248–18,710） | 1,904,321 |
| <a id="dgf-fp8-nt-c04"></a> [DGF-FP8-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L178) | fp8 4352×4352×768 | 70 · `148x1x1/256x1x1/2x1x1` | 32,595（32,142–33,095） | 1,871,701 |
| <a id="dgf-fp8-skiphead-c04"></a> [DGF-FP8-SKIPHEAD-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L179) | fp8 4352×4352×768 | 66 · `148x1x1/256x1x1/2x1x1` | 32,461（32,419–32,757） | 1,845,375 |
| <a id="dgf-fp8-skiphead-r03"></a> [DGF-FP8-SKIPHEAD-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L180) | fp8 1792×1792×2944 | 66 · `148x1x1/256x1x1/2x1x1` | 17,537（17,245–17,637） | 1,902,598 |
| <a id="dgf-fp8-tn-c03"></a> [DGF-FP8-TN-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L181) | fp8 2688×2688×1152 | 72 · `148x1x1/256x1x1/0x0x0` | 20,853（20,602–21,027） | 1,903,141 |
| <a id="dgf-fp8-tn-c04"></a> [DGF-FP8-TN-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L182) | fp8 4224×4224×640 | 72 · `148x1x1/256x1x1/0x0x0` | 29,789（29,556–29,856） | 1,893,687 |
| <a id="dgf-fp8-tt-c04"></a> [DGF-FP8-TT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L183) | fp8 5760×5760×384 | 71 · `148x1x1/256x1x1/0x0x0` | 35,378（35,175–35,482） | 1,890,997 |

## fp8fp4_dense

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-fp8fp4-nn-c04"></a> [DGF-FP8FP4-NN-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L184) | fp8fp4 4352×4352×768 | 116 · `148x1x1/256x1x1/2x1x1` | 32,252（32,242–32,620） | 1,851,401 |
| <a id="dgf-fp8fp4-nn-c06"></a> [DGF-FP8FP4-NN-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L185) | fp8fp4 3456×3456×3200 | 116 · `148x1x1/256x1x1/0x0x0` | 54,896（54,301–55,556） | 1,817,832 |
| <a id="dgf-fp8fp4-nn-r03"></a> [DGF-FP8FP4-NN-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L186) | fp8fp4 1792×1792×2944 | 116 · `148x1x1/256x1x1/2x1x1` | 19,137（19,136–19,238） | 1,883,970 |
| <a id="dgf-fp8fp4-nt-c04"></a> [DGF-FP8FP4-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L187) | fp8fp4 4608×4608×640 | 106 · `148x1x1/256x1x1/2x1x1` | 35,591（35,232–35,627） | 1,886,085 |
| <a id="dgf-fp8fp4-nt-c06"></a> [DGF-FP8FP4-NT-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L188) | fp8fp4 3712×3712×2432 | 106 · `148x1x1/256x1x1/0x0x0` | 52,636（52,270–52,825） | 1,854,315 |
| <a id="dgf-fp8fp4-nt-s03"></a> [DGF-FP8FP4-NT-S03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L189) | fp8fp4 2304×2304×1792 | 106 · `148x1x1/256x1x1/2x1x1` | 17,567（17,386–18,152） | 1,897,048 |
| <a id="dgf-fp8fp4-tn-c02"></a> [DGF-FP8FP4-TN-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L190) | fp8fp4 3328×3328×384 | 117 · `148x1x1/256x1x1/2x1x1` | 21,975（21,771–22,358） | 1,937,658 |
| <a id="dgf-fp8fp4-tn-c05"></a> [DGF-FP8FP4-TN-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L191) | fp8fp4 4480×4480×768 | 117 · `148x1x1/256x1x1/0x0x0` | 42,438（42,311–42,573） | 1,875,916 |
| <a id="dgf-fp8fp4-tn-c07"></a> [DGF-FP8FP4-TN-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L192) | fp8fp4 4864×4864×1536 | 117 · `148x1x1/256x1x1/2x1x1` | 56,680（56,584–56,777） | 1,830,902 |
| <a id="dgf-fp8fp4-tt-c04"></a> [DGF-FP8FP4-TT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L193) | fp8fp4 5760×5760×384 | 107 · `148x1x1/256x1x1/0x0x0` | 35,241（34,944–35,348） | 1,895,724 |
| <a id="dgf-fp8fp4-tt-s05"></a> [DGF-FP8FP4-TT-S05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L194) | fp8fp4 3968×3968×256 | 107 · `148x1x1/256x1x1/0x0x0` | 17,282（17,199–17,483） | 1,937,815 |

## hc_prenorm

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-hc-prenorm-p01"></a> [DGF-HC-PRENORM-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L195) | bf16 512×32×35392 | 13 · `1184x1x1/256x1x1/0x0x0` | 46,324（46,309–46,696） | 1,926,883 |
| <a id="dgf-hc-prenorm-v01"></a> [DGF-HC-PRENORM-V01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L196) | bf16 448×32×34304 | 13 · `1036x1x1/256x1x1/0x0x0` | 40,637（40,095–40,737） | 1,932,786 |
| <a id="dgf-hc-prenorm-v02"></a> [DGF-HC-PRENORM-V02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L197) | bf16 1024×32×34304 | 13 · `2368x1x1/256x1x1/0x0x0` | 88,564（88,214–89,812） | 1,917,436 |
| <a id="dgf-hc-prenorm-v03"></a> [DGF-HC-PRENORM-V03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L198) | bf16 256×16×34304 | 13 · `592x1x1/256x1x1/0x0x0` | 22,251（22,082–22,926） | 1,948,169 |
| <a id="dgf-hc-prenorm-v04"></a> [DGF-HC-PRENORM-V04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L199) | bf16 448×32×65536 | 13 · `1036x1x1/256x1x1/0x0x0` | 48,799（48,630–48,930） | 1,921,705 |

## kgrouped

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-kg-bf16-tn-c01"></a> [DGF-KG-BF16-TN-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L200) | bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 13,572（13,315–14,065） | 1,974,623 |
| <a id="dgf-kg-bf16-tn-c07"></a> [DGF-KG-BF16-TN-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L201) | bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 91,450（90,719–91,565） | 1,703,802 |
| <a id="dgf-kg-bf16-tn-r01"></a> [DGF-KG-BF16-TN-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L202) | bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 60,619（60,235–61,173） | 1,781,144 |
| <a id="dgf-kg-bf16-tn-r03"></a> [DGF-KG-BF16-TN-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L203) | bf16 | 10 · `148x1x1/256x1x1/0x0x0` | 20,201（20,184–20,649） | 1,914,666 |
| <a id="dgf-kg-bf16-tn-r04"></a> [DGF-KG-BF16-TN-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L204) | bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 162,438（162,026–163,544） | 1,755,704 |
| <a id="dgf-kg-bf16-tn-r05"></a> [DGF-KG-BF16-TN-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L205) | bf16 | 10 · `148x1x1/256x1x1/2x1x1` | 47,367（47,085–48,777） | 1,869,578 |
| <a id="dgf-kg-fp8-tn-c08"></a> [DGF-KG-FP8-TN-C08](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L206) | fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 84,634（83,852–85,959） | 1,906,482 |
| <a id="dgf-kg-fp8-tn-r01"></a> [DGF-KG-FP8-TN-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L207) | fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 84,719（84,690–84,789） | 1,869,765 |
| <a id="dgf-kg-fp8-tn-r04"></a> [DGF-KG-FP8-TN-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L208) | fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 131,705（131,588–133,593） | 1,804,794 |
| <a id="dgf-kg-fp8-tn-r05"></a> [DGF-KG-FP8-TN-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L209) | fp8 | 54 · `148x1x1/256x1x1/2x1x1` | 79,147（78,592–79,885） | 1,915,652 |

## mgroup_contiguous

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-mgc-bf16-nn-c03"></a> [DGF-MGC-BF16-NN-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L210) | bf16 2×512×4096×1408 | 72 · `148x1x1/256x1x1/2x1x1` | 21,961（21,906–22,106） | 1,880,741 |
| <a id="dgf-mgc-bf16-nn-c04"></a> [DGF-MGC-BF16-NN-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L211) | bf16 3×896×4096×704 | 73 · `148x1x1/256x1x1/2x1x1` | 27,830（27,427–28,029） | 1,861,971 |
| <a id="dgf-mgc-bf16-nt-c01"></a> [DGF-MGC-BF16-NT-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L212) | bf16 2×384×4096×1024 | 71 · `148x1x1/256x1x1/2x1x1` | 19,164（19,111–19,198） | 1,930,993 |
| <a id="dgf-mgc-bf16-nt-c04"></a> [DGF-MGC-BF16-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L213) | bf16 4×896×4096×512 | 73 · `148x1x1/256x1x1/2x1x1` | 33,063（33,026–33,128） | 1,861,626 |
| <a id="dgf-mgc-fp8-nn-c02"></a> [DGF-MGC-FP8-NN-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L214) | fp8 3×896×4096×384 | 111 · `148x1x1/256x1x1/2x1x1` | 21,733（21,518–21,773） | 1,936,554 |
| <a id="dgf-mgc-fp8-nn-c04"></a> [DGF-MGC-FP8-NN-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L215) | fp8 4×896×4096×896 | 131 · `148x1x1/256x1x1/2x1x1` | 31,859（31,823–32,008） | 1,869,762 |
| <a id="dgf-mgc-fp8-nt-c02"></a> [DGF-MGC-FP8-NT-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L216) | fp8 2×384×4096×2176 | 86 · `148x1x1/256x1x1/2x1x1` | 20,359（20,344–21,212） | 1,922,402 |
| <a id="dgf-mgc-fp8-nt-c04"></a> [DGF-MGC-FP8-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L217) | fp8 4×896×4096×1024 | 126 · `148x1x1/256x1x1/2x1x1` | 32,085（31,734–32,274） | 1,858,925 |
| <a id="dgf-mgc-fp8fp4-nn-c02"></a> [DGF-MGC-FP8FP4-NN-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L218) | fp8fp4 3×896×4096×384 | 241 · `148x1x1/256x1x1/2x1x1` | 21,874（21,525–21,944） | 1,938,109 |
| <a id="dgf-mgc-fp8fp4-nn-r05"></a> [DGF-MGC-FP8FP4-NN-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L219) | fp8fp4 3×896×4096×768 | 241 · `148x1x1/256x1x1/2x1x1` | 24,329（24,246–25,065） | 1,905,238 |
| <a id="dgf-mgc-fp8fp4-nt-r05"></a> [DGF-MGC-FP8FP4-NT-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L220) | fp8fp4 3×896×4096×768 | 190 · `148x1x1/256x1x1/2x1x1` | 24,332（24,157–24,340） | 1,916,353 |

## mgroup_masked

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-mgm-bf16-nt-c01"></a> [DGF-MGM-BF16-NT-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L221) | bf16 3×768×4096×512 | 6 · `148x1x1/256x1x1/2x1x1` | 18,092（18,008–18,370） | 1,918,732 |
| <a id="dgf-mgm-bf16-nt-c04"></a> [DGF-MGM-BF16-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L222) | bf16 3×896×4096×1152 | 6 · `148x1x1/256x1x1/2x1x1` | 28,683（28,493–29,085） | 1,850,615 |
| <a id="dgf-mgm-bf16-nt-c06"></a> [DGF-MGM-BF16-NT-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L223) | bf16 3×896×4096×2304 | 6 · `148x1x1/256x1x1/2x1x1` | 49,186（48,517–49,194） | 1,751,272 |
| <a id="dgf-mgm-bf16-nt-r04"></a> [DGF-MGM-BF16-NT-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L224) | bf16 3×768×4096×10496 | 6 · `148x1x1/256x1x1/2x1x1` | 146,387（146,004–146,777） | 1,706,035 |
| <a id="dgf-mgm-bf16-nt-r05"></a> [DGF-MGM-BF16-NT-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L225) | bf16 3×768×4096×640 | 6 · `148x1x1/256x1x1/2x1x1` | 19,071（19,012–19,311） | 1,899,776 |
| <a id="dgf-mgm-fp8-nt-c02"></a> [DGF-MGM-FP8-NT-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L226) | fp8 2×640×4096×1536 | 106 · `148x1x1/256x1x1/2x1x1` | 16,443（16,290–16,486） | 1,941,620 |
| <a id="dgf-mgm-fp8-nt-c04"></a> [DGF-MGM-FP8-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L227) | fp8 4×1152×4096×768 | 182 · `148x1x1/256x1x1/2x1x1` | 28,502（28,131–28,598） | 1,892,025 |
| <a id="dgf-mgm-fp8-nt-c06"></a> [DGF-MGM-FP8-NT-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L228) | fp8 4×896×4096×3072 | 182 · `148x1x1/256x1x1/2x1x1` | 46,422（45,839–46,583） | 1,776,996 |
| <a id="dgf-mgm-fp8fp4-nt-c01"></a> [DGF-MGM-FP8FP4-NT-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L229) | fp8fp4 2×384×4096×2176 | 106 · `148x1x1/256x1x1/2x1x1` | 15,042（14,348–15,052） | 1,958,179 |
| <a id="dgf-mgm-fp8fp4-nt-c04"></a> [DGF-MGM-FP8FP4-NT-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L230) | fp8fp4 5×1280×4096×1024 | 220 · `148x1x1/256x1x1/2x1x1` | 39,751（39,585–40,233） | 1,841,347 |
| <a id="dgf-mgm-fp8fp4-nt-c05"></a> [DGF-MGM-FP8FP4-NT-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L231) | fp8fp4 6×1664×4096×1024 | 258 · `148x1x1/256x1x1/2x1x1` | 61,578（61,075–61,632） | 1,812,074 |

## mqa_logits

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-mqa-logits-fp8-c01"></a> [DGF-MQA-LOGITS-FP8-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L232) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 12,094（12,004–12,925） | 1,975,303 |
| <a id="dgf-mqa-logits-fp8-c03"></a> [DGF-MQA-LOGITS-FP8-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L233) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 16,812（16,811–16,847） | 1,944,413 |
| <a id="dgf-mqa-logits-fp8-c05"></a> [DGF-MQA-LOGITS-FP8-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L234) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 59,268（59,114–59,454） | 1,837,932 |
| <a id="dgf-mqa-logits-fp8-c08"></a> [DGF-MQA-LOGITS-FP8-C08](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L235) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 168,998（168,803–169,205） | 1,828,835 |
| <a id="dgf-mqa-logits-fp8-r01"></a> [DGF-MQA-LOGITS-FP8-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L236) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 35,845（35,732–35,854） | 1,952,028 |
| <a id="dgf-mqa-logits-fp8fp4-c02"></a> [DGF-MQA-LOGITS-FP8FP4-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L237) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 13,787（13,752–13,856） | 1,929,161 |
| <a id="dgf-mqa-logits-fp8fp4-c04"></a> [DGF-MQA-LOGITS-FP8FP4-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L238) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 40,099（39,634–40,102） | 1,872,594 |
| <a id="dgf-mqa-logits-fp8fp4-c09"></a> [DGF-MQA-LOGITS-FP8FP4-C09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L239) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 122,376（122,283–122,421） | 1,930,262 |
| <a id="dgf-mqa-logits-fp8fp4-r03"></a> [DGF-MQA-LOGITS-FP8FP4-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L240) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 35,767（35,548–36,182） | 1,984,185 |
| <a id="dgf-mqa-logits-fp8fp4-r05"></a> [DGF-MQA-LOGITS-FP8FP4-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L241) | fp8 | 21 · `148x1x1/384x1x1/0x0x0` | 13,117（13,088–13,121） | 1,978,602 |

## paged_mqa_logits

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="dgf-paged-mqa-logits-fp8-p01"></a> [DGF-PAGED-MQA-LOGITS-FP8-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L242) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 47,168（45,590–47,518） | 1,863,022 |
| <a id="dgf-paged-mqa-logits-fp8-u01"></a> [DGF-PAGED-MQA-LOGITS-FP8-U01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L243) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 39,865（39,787–40,318） | 1,860,382 |
| <a id="dgf-paged-mqa-logits-fp8-u03"></a> [DGF-PAGED-MQA-LOGITS-FP8-U03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L244) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 16,597（16,419–16,623） | 1,952,607 |
| <a id="dgf-paged-mqa-logits-fp8-u04"></a> [DGF-PAGED-MQA-LOGITS-FP8-U04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L245) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 131,921（131,469–133,077） | 1,827,540 |
| <a id="dgf-paged-mqa-logits-fp8-u05"></a> [DGF-PAGED-MQA-LOGITS-FP8-U05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L246) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 17,986（17,919–18,052） | 1,943,662 |
| <a id="dgf-paged-mqa-logits-fp8fp4-p01"></a> [DGF-PAGED-MQA-LOGITS-FP8FP4-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L247) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 47,228（46,299–47,886） | 1,870,879 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u01"></a> [DGF-PAGED-MQA-LOGITS-FP8FP4-U01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L248) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 41,416（39,725–42,401） | 1,879,661 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u03"></a> [DGF-PAGED-MQA-LOGITS-FP8FP4-U03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L249) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 17,282（17,168–17,663） | 1,946,679 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u04"></a> [DGF-PAGED-MQA-LOGITS-FP8FP4-U04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L250) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 131,960（130,113–132,853） | 1,841,648 |
| <a id="dgf-paged-mqa-logits-fp8fp4-u05"></a> [DGF-PAGED-MQA-LOGITS-FP8FP4-U05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L251) | fp8 | 24 · `148x1x1/384x1x1/0x0x0` | 17,149（17,042–17,263） | 1,953,041 |

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
|---|---|---|---|---|---|
| `DGF-MGC-FP8-NN-C02` | 112 | 111 | False | True | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

[返回B300 deepgemm 专题](../2025.4.0.0/b300-bf16-gemm.md#active-cycles) · [GPU Wiki 目录](../../../../README.md)
