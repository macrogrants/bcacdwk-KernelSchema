# E40013　FlashAttention 的前向、反向与变长周期

匹配 FlashAttention 时同时给 SQ 与 SK、Q/KV 头数、head dimension、causal、paged、split 和方向。反向、split-KV 的中间结果与最终合并可在不同 launch；表中数字只属所列 ordinal。不同 SQ/SK 即使同为 attention 也会访问不同数量的分数元素。

CycleScope 的 B300 SXM6 AC 参考，NCU 2026.1.1.0。每次取所有 SM 的 active cycles 最大值，三个重复报告中位与范围。grid/block/cluster 的三元组照采集保留，时钟以 kHz 给出。逐案 Session 未提供。

[CycleScope 作者与数据许可](CycleScope-LICENSE.txt)

<a id="cases-1"></a>

## bwd

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-bwd-bf16-1c-c05"></a>FAF-BWD-BF16-1C-C05 | B=1, SQ=256, SK=1408, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，disable_2cta=true，cta_group=1 | 44 · `11x16x1/512x1x1/0x0x0` | 41,178（40,731–41,531） | 1,919,094 |
| <a id="faf-bwd-bf16-1c-s01"></a>FAF-BWD-BF16-1C-S01 | B=2, SQ=640, SK=768, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，disable_2cta=true，cta_group=1 | 44 · `6x16x2/512x1x1/0x0x0` | 63,306（62,888–63,612） | 1,862,143 |
| <a id="faf-bwd-bf16-1c-s05"></a>FAF-BWD-BF16-1C-S05 | B=2, SQ=128, SK=768, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，disable_2cta=true，cta_group=1 | 44 · `6x16x2/512x1x1/0x0x0` | 32,625（32,416–33,196） | 1,936,823 |
| <a id="faf-bwd-bf16-2c-c04"></a>FAF-BWD-BF16-2C-C04 | B=1, SQ=256, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，cta_group=2 | 44 · `10x16x1/512x1x1/2x1x1` | 40,863（40,495–41,427） | 1,934,385 |
| <a id="faf-bwd-bf16-2c-c05"></a>FAF-BWD-BF16-2C-C05 | B=1, SQ=384, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，cta_group=2 | 44 · `10x16x1/512x1x1/2x1x1` | 47,713（47,653–47,857） | 1,916,636 |
| <a id="faf-bwd-hd192-2c-c04"></a>FAF-BWD-HD192-2C-C04 | B=1, SQ=256, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=192，cta_group=2 | 44 · `10x16x1/512x1x1/2x1x1` | 40,821（40,238–41,092） | 1,930,171 |
| <a id="faf-bwd-hd192-2c-c05"></a>FAF-BWD-HD192-2C-C05 | B=1, SQ=384, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=192，cta_group=2 | 44 · `10x16x1/512x1x1/2x1x1` | 47,427（47,113–47,731） | 1,910,543 |
| <a id="faf-bwd-hd256-dkdv-c04"></a>FAF-BWD-HD256-DKDV-C04 | B=1, SQ=256, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=256，cta_group=2，登记 main=dkdv | 44 · `10x16x1/512x1x1/2x1x1` | 40,470（40,236–40,647） | 1,930,857 |
| <a id="faf-bwd-hd256-dkdv-c05"></a>FAF-BWD-HD256-DKDV-C05 | B=1, SQ=384, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=256，cta_group=2，登记 main=dkdv | 44 · `10x16x1/512x1x1/2x1x1` | 47,617（47,175–47,987） | 1,887,599 |
| <a id="faf-bwd-hd256-dq-c04"></a>FAF-BWD-HD256-DQ-C04 | B=1, SQ=256, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=256，cta_group=2 | 44 · `10x16x1/512x1x1/2x1x1` | 40,639（40,047–40,707） | 1,933,060 |
| <a id="faf-bwd-hd256-dq-c05"></a>FAF-BWD-HD256-DQ-C05 | B=1, SQ=384, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=256，cta_group=2 | 44 · `10x16x1/512x1x1/2x1x1` | 47,372（46,890–47,853） | 1,912,875 |

<a id="cases-2"></a>

## bwd_features

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-bwd-causal-1c-c01"></a>FAF-BWD-CAUSAL-1C-C01 | B=1, SQ=128, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true，disable_2cta=true，cta_group=1 | 44 · `10x16x1/512x1x1/0x0x0` | 32,914（32,414–33,053） | 1,948,417 |
| <a id="faf-bwd-causal-1c-c05"></a>FAF-BWD-CAUSAL-1C-C05 | B=1, SQ=512, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true，disable_2cta=true，cta_group=1 | 44 · `10x16x1/512x1x1/0x0x0` | 45,223（44,897–45,572） | 1,885,428 |
| <a id="faf-bwd-causal-1c-r02"></a>FAF-BWD-CAUSAL-1C-R02 | B=2, SQ=3840, SK=1024, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true，disable_2cta=true，cta_group=1 | 44 · `8x16x2/512x1x1/0x0x0` | 79,244（78,942–79,737） | 1,881,018 |
| <a id="faf-bwd-causal-1c-s01"></a>FAF-BWD-CAUSAL-1C-S01 | B=2, SQ=2176, SK=896, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true，disable_2cta=true，cta_group=1 | 44 · `7x16x2/512x1x1/0x0x0` | 68,582（68,523–68,586） | 1,879,670 |
| <a id="faf-bwd-det-2c-c01"></a>FAF-BWD-DET-2C-C01 | B=1, SQ=128, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，deterministic=true，cta_group=2 | 56 · `160x1x1/512x1x1/2x1x1` | 52,165（51,348–52,608） | 1,971,055 |
| <a id="faf-bwd-det-2c-c06"></a>FAF-BWD-DET-2C-C06 | B=1, SQ=256, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，deterministic=true，cta_group=2 | 56 · `160x1x1/512x1x1/2x1x1` | 60,221（59,713–60,857） | 1,958,874 |
| <a id="faf-bwd-det-2c-c08"></a>FAF-BWD-DET-2C-C08 | B=1, SQ=640, SK=1408, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，deterministic=true，cta_group=2 | 56 · `192x1x1/512x1x1/2x1x1` | 90,573（90,559–92,686） | 1,901,452 |
| <a id="faf-bwd-det-2c-s05"></a>FAF-BWD-DET-2C-S05 | B=1, SQ=128, SK=1536, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，deterministic=true，cta_group=2 | 56 · `192x1x1/512x1x1/2x1x1` | 57,179（56,851–57,527） | 1,961,147 |
| <a id="faf-bwd-gqa-2c-c04"></a>FAF-BWD-GQA-2C-C04 | B=1, SQ=256, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，cta_group=2，pack_gqa=true | 44 · `10x16x1/512x1x1/2x1x1` | 40,822（40,395–40,892） | 1,928,922 |
| <a id="faf-bwd-gqa-2c-c05"></a>FAF-BWD-GQA-2C-C05 | B=1, SQ=384, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，cta_group=2，pack_gqa=true | 44 · `10x16x1/512x1x1/2x1x1` | 47,535（47,136–48,250） | 1,912,602 |
| <a id="faf-bwd-gqa-2c-c07"></a>FAF-BWD-GQA-2C-C07 | B=1, SQ=768, SK=1408, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，cta_group=2，pack_gqa=true | 44 · `12x16x1/512x1x1/2x1x1` | 68,755（68,013–69,046） | 1,850,843 |

<a id="cases-3"></a>

## fwd_dtype_hdim

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-fwd-bf16-1c-c03"></a>FAF-FWD-BF16-1C-C03 | B=2, SQ=1536, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，disable_2cta=true，cta_group=1 | 15 · `148x1x1/512x1x1/0x0x0` | 25,544（25,522–25,611） | 1,916,457 |
| <a id="faf-fwd-bf16-1c-c05"></a>FAF-FWD-BF16-1C-C05 | B=2, SQ=2048, SK=640, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，disable_2cta=true，cta_group=1 | 15 · `148x1x1/512x1x1/0x0x0` | 35,588（35,065–35,790） | 1,876,244 |
| <a id="faf-fwd-bf16-2c-c05"></a>FAF-FWD-BF16-2C-C05 | B=2, SQ=2304, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，cta_group=2 | 15 · `148x1x1/512x1x1/2x1x1` | 32,842（32,411–32,923） | 1,880,061 |
| <a id="faf-fwd-e5m2-1c-c04"></a>FAF-FWD-E5M2-1C-C04 | B=2, SQ=1920, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，e5m2，disable_2cta=true，cta_group=1 | 27 · `148x1x1/512x1x1/0x0x0` | 28,823（28,733–29,096） | 1,921,120 |
| <a id="faf-fwd-e5m2-2c-c05"></a>FAF-FWD-E5M2-2C-C05 | B=2, SQ=2304, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，e5m2，cta_group=2 | 27 · `148x1x1/512x1x1/2x1x1` | 30,188（30,044–30,314） | 1,914,110 |
| <a id="faf-fwd-fp16-1c-c04"></a>FAF-FWD-FP16-1C-C04 | B=2, SQ=1920, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，fp16，disable_2cta=true，cta_group=1 | 15 · `148x1x1/512x1x1/0x0x0` | 30,298（29,968–30,370） | 1,875,875 |
| <a id="faf-fwd-fp16-2c-c04"></a>FAF-FWD-FP16-2C-C04 | B=2, SQ=2048, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，fp16，cta_group=2 | 15 · `148x1x1/512x1x1/2x1x1` | 31,830（31,692–32,069） | 1,879,943 |
| <a id="faf-fwd-fp8-2c-c04"></a>FAF-FWD-FP8-2C-C04 | B=2, SQ=1920, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，e4m3，cta_group=2 | 27 · `148x1x1/512x1x1/2x1x1` | 30,198（30,184–30,201） | 1,921,618 |
| <a id="faf-fwd-hd192-1c-c05"></a>FAF-FWD-HD192-1C-C05 | B=2, SQ=2304, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=192，disable_2cta=true，cta_group=1 | 15 · `148x1x1/512x1x1/0x0x0` | 32,172（31,727–32,293） | 1,873,735 |
| <a id="faf-fwd-hd256-1c-c04"></a>FAF-FWD-HD256-1C-C04 | B=2, SQ=1920, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=256，disable_2cta=true，cta_group=1 | 15 · `148x1x1/512x1x1/0x0x0` | 30,957（30,956–32,276） | 1,899,054 |
| <a id="faf-fwd-hd64-1c-c03"></a>FAF-FWD-HD64-1C-C03 | B=2, SQ=1664, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=64，disable_2cta=true，cta_group=1 | 15 · `148x1x1/512x1x1/0x0x0` | 30,479（30,420–30,510） | 1,895,120 |
| <a id="faf-fwd-hd96-1c-c04"></a>FAF-FWD-HD96-1C-C04 | B=2, SQ=1920, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 hd=96，disable_2cta=true，cta_group=1 | 15 · `148x1x1/512x1x1/0x0x0` | 30,885（30,205–30,892） | 1,874,321 |

<a id="cases-4"></a>

## fwd_mods

这一组共同取 disable_2cta=true，cta_group=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-fwd-blocksparse-1c-c04"></a>FAF-FWD-BLOCKSPARSE-1C-C04 | B=2, SQ=1920, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 blocksparse=true（未传稀疏掩码） | 15 · `148x1x1/512x1x1/0x0x0` | 31,304（30,714–32,161） | 1,887,568 |
| <a id="faf-fwd-blocksparse-1c-c07"></a>FAF-FWD-BLOCKSPARSE-1C-C07 | B=2, SQ=2304, SK=1024, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 blocksparse=true（未传稀疏掩码） | 15 · `148x1x1/512x1x1/0x0x0` | 50,913（50,285–51,052） | 1,828,843 |
| <a id="faf-fwd-blocksparse-1c-r05"></a>FAF-FWD-BLOCKSPARSE-1C-R05 | B=2, SQ=1792, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，登记 blocksparse=true（未传稀疏掩码） | 15 · `148x1x1/512x1x1/0x0x0` | 26,076（25,862–26,329） | 1,909,021 |
| <a id="faf-fwd-descale-1c-c03"></a>FAF-FWD-DESCALE-1C-C03 | B=2, SQ=1664, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，e4m3，descale=true | 31 · `148x1x1/512x1x1/0x0x0` | 28,767（28,436–29,189） | 1,926,996 |
| <a id="faf-fwd-descale-1c-r05"></a>FAF-FWD-DESCALE-1C-R05 | B=2, SQ=1792, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，e4m3，descale=true | 31 · `148x1x1/512x1x1/0x0x0` | 24,233（24,204–24,264） | 1,931,647 |
| <a id="faf-fwd-scoremod-1c-c04"></a>FAF-FWD-SCOREMOD-1C-C04 | B=2, SQ=1664, SK=128, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，score_mod=true | 15 · `148x1x1/512x1x1/0x0x0` | 34,782（34,732–34,937） | 1,935,540 |
| <a id="faf-fwd-scoremod-1c-c07"></a>FAF-FWD-SCOREMOD-1C-C07 | B=2, SQ=1792, SK=256, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，score_mod=true | 15 · `148x1x1/512x1x1/0x0x0` | 95,799（94,443–96,407） | 1,945,515 |
| <a id="faf-fwd-scoremod-1c-s01"></a>FAF-FWD-SCOREMOD-1C-S01 | B=2, SQ=2560, SK=128, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，score_mod=true | 15 · `148x1x1/512x1x1/0x0x0` | 47,304（46,959–47,605） | 1,917,942 |
| <a id="faf-fwd-softcap-1c-c01"></a>FAF-FWD-SOFTCAP-1C-C01 | B=2, SQ=1536, SK=128, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，softcap=30.0 | 15 · `148x1x1/512x1x1/0x0x0` | 34,864（34,682–34,965） | 1,936,578 |
| <a id="faf-fwd-softcap-1c-c06"></a>FAF-FWD-SOFTCAP-1C-C06 | B=2, SQ=2432, SK=128, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，softcap=30.0 | 15 · `148x1x1/512x1x1/0x0x0` | 47,599（46,837–47,676） | 1,920,670 |
| <a id="faf-fwd-softcap-1c-c07"></a>FAF-FWD-SOFTCAP-1C-C07 | B=2, SQ=1792, SK=256, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，softcap=30.0 | 15 · `148x1x1/512x1x1/0x0x0` | 93,695（93,293–93,919） | 1,945,958 |

<a id="cases-5"></a>

## fwd_mask

这一组共同取 disable_2cta=true，cta_group=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-fwd-causal-1c-c01"></a>FAF-FWD-CAUSAL-1C-C01 | B=2, SQ=1536, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true | 15 · `192x1x1/512x1x1/0x0x0` | 22,251（22,171–22,251） | 1,953,202 |
| <a id="faf-fwd-causal-1c-c02"></a>FAF-FWD-CAUSAL-1C-C02 | B=2, SQ=1664, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true | 15 · `208x1x1/512x1x1/0x0x0` | 22,909（22,897–23,221） | 1,947,026 |
| <a id="faf-fwd-causal-1c-c05"></a>FAF-FWD-CAUSAL-1C-C05 | B=3, SQ=3328, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true | 15 · `624x1x1/512x1x1/0x0x0` | 51,963（51,717–51,998） | 1,911,870 |
| <a id="faf-fwd-causal-1c-c06"></a>FAF-FWD-CAUSAL-1C-C06 | B=2, SQ=2304, SK=1152, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，causal=true | 15 · `288x1x1/512x1x1/0x0x0` | 35,184（35,172–35,608） | 1,892,818 |
| <a id="faf-fwd-sink-1c-c01"></a>FAF-FWD-SINK-1C-C01 | B=2, SQ=1536, SK=256, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，sink=true | 19 · `148x1x1/512x1x1/0x0x0` | 21,102（20,956–21,755） | 1,934,552 |
| <a id="faf-fwd-sink-1c-c03"></a>FAF-FWD-SINK-1C-C03 | B=2, SQ=1536, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，sink=true | 19 · `148x1x1/512x1x1/0x0x0` | 25,566（25,193–25,727） | 1,915,181 |
| <a id="faf-fwd-sink-1c-c05"></a>FAF-FWD-SINK-1C-C05 | B=2, SQ=2048, SK=640, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，sink=true | 19 · `148x1x1/512x1x1/0x0x0` | 35,559（35,188–35,640） | 1,860,937 |
| <a id="faf-fwd-sink-1c-c06"></a>FAF-FWD-SINK-1C-C06 | B=2, SQ=1664, SK=1280, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，sink=true | 19 · `148x1x1/512x1x1/0x0x0` | 59,964（59,926–59,998） | 1,837,788 |
| <a id="faf-fwd-window-1c-c05"></a>FAF-FWD-WINDOW-1C-C05 | B=2, SQ=2304, SK=1536, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，window_size=64×0 | 15 · `288x1x1/512x1x1/0x0x0` | 27,958（27,623–28,167） | 1,932,956 |
| <a id="faf-fwd-window-1c-r03"></a>FAF-FWD-WINDOW-1C-R03 | B=1, SQ=2432, SK=5760, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，window_size=64×0 | 15 · `152x1x1/512x1x1/0x0x0` | 26,860（26,728–26,881） | 1,939,002 |
| <a id="faf-fwd-window-1c-r04"></a>FAF-FWD-WINDOW-1C-R04 | B=3, SQ=3328, SK=23040, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，window_size=64×0 | 15 · `624x1x1/512x1x1/0x0x0` | 61,560（61,364–61,822） | 1,901,654 |
| <a id="faf-fwd-window-1c-r05"></a>FAF-FWD-WINDOW-1C-R05 | B=3, SQ=3328, SK=1408, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，window_size=64×0 | 15 · `624x1x1/512x1x1/0x0x0` | 56,271（56,107–56,711） | 1,912,080 |

<a id="cases-6"></a>

## fwd_sched

这一组共同取 causal=true，disable_2cta=true，cta_group=1，clc=true

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-fwd-clc-1c-p01"></a>FAF-FWD-CLC-1C-P01 | B=1, SQ=3072, SK=4096, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `48x4x1/512x1x1/0x0x0` | 142,381（132,896–142,595） | 1,871,512 |
| <a id="faf-fwd-clc-1c-p02"></a>FAF-FWD-CLC-1C-P02 | B=1, SQ=6144, SK=4096, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `96x4x1/512x1x1/0x0x0` | 140,327（137,903–142,639） | 1,860,468 |
| <a id="faf-fwd-clc-1c-p05"></a>FAF-FWD-CLC-1C-P05 | B=1, SQ=2560, SK=4096, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `40x4x1/512x1x1/0x0x0` | 107,577（103,799–111,651） | 1,850,177 |

<a id="cases-7"></a>

## fwd_gqa

这一组共同取 gqa=true，disable_2cta=true，cta_group=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-fwd-gqa-1c-c01"></a>FAF-FWD-GQA-1C-C01 | B=2, SQ=1536, SK=256, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 21,564（21,501–21,792） | 1,940,009 |
| <a id="faf-fwd-gqa-1c-c03"></a>FAF-FWD-GQA-1C-C03 | B=2, SQ=1664, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 30,639（29,972–31,039） | 1,897,024 |
| <a id="faf-fwd-gqa-1c-c05"></a>FAF-FWD-GQA-1C-C05 | B=2, SQ=2304, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 31,382（30,927–31,437） | 1,866,906 |
| <a id="faf-fwd-gqa-1c-c07"></a>FAF-FWD-GQA-1C-C07 | B=2, SQ=2304, SK=1024, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 50,006（49,980–50,597） | 1,837,580 |
| <a id="faf-fwd-gqa-1c-c10"></a>FAF-FWD-GQA-1C-C10 | B=6, SQ=5760, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 174,579（171,673–176,099） | 1,768,190 |
| <a id="faf-fwd-gqa-1c-r05"></a>FAF-FWD-GQA-1C-R05 | B=2, SQ=1792, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 25,875（25,843–26,019） | 1,910,607 |
| <a id="faf-fwd-gqa-nopack-c01"></a>FAF-FWD-GQA-NOPACK-C01 | B=2, SQ=1536, SK=256, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，pack_gqa=false | 15 · `148x1x1/512x1x1/0x0x0` | 21,794（21,645–21,845） | 1,937,303 |
| <a id="faf-fwd-gqa-nopack-c02"></a>FAF-FWD-GQA-NOPACK-C02 | B=2, SQ=1536, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，pack_gqa=false | 15 · `148x1x1/512x1x1/0x0x0` | 26,269（25,972–26,296） | 1,923,095 |
| <a id="faf-fwd-gqa-nopack-c03"></a>FAF-FWD-GQA-NOPACK-C03 | B=2, SQ=1920, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，pack_gqa=false | 15 · `148x1x1/512x1x1/0x0x0` | 27,499（27,327–27,516） | 1,896,243 |
| <a id="faf-fwd-gqa-nopack-c07"></a>FAF-FWD-GQA-NOPACK-C07 | B=3, SQ=2944, SK=640, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，pack_gqa=false | 15 · `148x1x1/512x1x1/0x0x0` | 63,659（63,099–63,914） | 1,822,619 |
| <a id="faf-fwd-gqa-nopack-s04"></a>FAF-FWD-GQA-NOPACK-S04 | B=2, SQ=2048, SK=3072, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，pack_gqa=false | 15 · `148x1x1/512x1x1/0x0x0` | 131,428（130,874–132,408） | 1,842,398 |

<a id="cases-8"></a>

## fwd_paged_splitkv

这一组共同取 disable_2cta=true，cta_group=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-fwd-paged-splitkv-p01"></a>FAF-FWD-PAGED-SPLITKV-P01 | B=1, SQ=16, SK=16384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0，paged=true，page_size=128 | 26 · `1x148x1/512x1x1/0x0x0` | 24,739（24,231–24,883） | 1,943,540 |
| <a id="faf-fwd-paged-splitkv-p02"></a>FAF-FWD-PAGED-SPLITKV-P02 | B=1, SQ=32, SK=16384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0，paged=true，page_size=128 | 26 · `1x148x1/512x1x1/0x0x0` | 23,608（23,499–23,935） | 1,947,692 |
| <a id="faf-fwd-paged-splitkv-p03"></a>FAF-FWD-PAGED-SPLITKV-P03 | B=1, SQ=16, SK=65536, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0，paged=true，page_size=128 | 26 · `1x148x1/512x1x1/0x0x0` | 51,692（50,138–52,302） | 1,867,141 |
| <a id="faf-fwd-paged-splitkv-p04"></a>FAF-FWD-PAGED-SPLITKV-P04 | B=1, SQ=32, SK=65536, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0，paged=true，page_size=128 | 26 · `1x148x1/512x1x1/0x0x0` | 52,113（50,875–52,140） | 1,871,576 |
| <a id="faf-fwd-paged-splitkv-p05"></a>FAF-FWD-PAGED-SPLITKV-P05 | B=1, SQ=8, SK=16384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0，paged=true，page_size=128 | 26 · `1x148x1/512x1x1/0x0x0` | 24,683（24,059–25,870） | 1,945,802 |
| <a id="faf-fwd-splitkv-p01"></a>FAF-FWD-SPLITKV-P01 | B=1, SQ=16, SK=16384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0 | 18 · `1x148x1/512x1x1/0x0x0` | 24,537（24,280–24,547） | 1,941,125 |
| <a id="faf-fwd-splitkv-p02"></a>FAF-FWD-SPLITKV-P02 | B=1, SQ=32, SK=16384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0 | 18 · `1x148x1/512x1x1/0x0x0` | 23,781（23,243–23,862） | 1,935,800 |
| <a id="faf-fwd-splitkv-p03"></a>FAF-FWD-SPLITKV-P03 | B=1, SQ=16, SK=65536, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0 | 18 · `1x148x1/512x1x1/0x0x0` | 52,832（50,890–53,607） | 1,858,520 |
| <a id="faf-fwd-splitkv-p04"></a>FAF-FWD-SPLITKV-P04 | B=1, SQ=32, SK=65536, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0 | 18 · `1x148x1/512x1x1/0x0x0` | 49,901（49,762–50,674） | 1,864,581 |
| <a id="faf-fwd-splitkv-p05"></a>FAF-FWD-SPLITKV-P05 | B=1, SQ=8, SK=16384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16，num_splits=0 | 18 · `1x148x1/512x1x1/0x0x0` | 22,691（22,399–23,316） | 1,937,679 |

<a id="cases-9"></a>

## fwd_varlen

这一组共同登记 varlen=true，disable_2cta=true，cta_group=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-fwd-varlen-1c-c01"></a>FAF-FWD-VARLEN-1C-C01 | B=2, SQ=1536, SK=256, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 21,612（21,567–21,719） | 1,937,664 |
| <a id="faf-fwd-varlen-1c-c03"></a>FAF-FWD-VARLEN-1C-C03 | B=2, SQ=1664, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 30,297（30,274–30,438） | 1,907,517 |
| <a id="faf-fwd-varlen-1c-c05"></a>FAF-FWD-VARLEN-1C-C05 | B=2, SQ=2304, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 32,439（31,110–32,906） | 1,869,144 |
| <a id="faf-fwd-varlen-1c-c06"></a>FAF-FWD-VARLEN-1C-C06 | B=2, SQ=1920, SK=1024, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 51,998（51,510–52,091） | 1,839,270 |
| <a id="faf-fwd-varlen-1c-c07"></a>FAF-FWD-VARLEN-1C-C07 | B=2, SQ=2304, SK=1024, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 50,418（49,737–50,878） | 1,838,733 |
| <a id="faf-fwd-varlen-1c-c10"></a>FAF-FWD-VARLEN-1C-C10 | B=6, SQ=5760, SK=512, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 174,052（174,008–175,500） | 1,784,856 |
| <a id="faf-fwd-varlen-1c-r01"></a>FAF-FWD-VARLEN-1C-R01 | B=2, SQ=1792, SK=1408, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 65,128（64,990–66,274） | 1,842,777 |
| <a id="faf-fwd-varlen-1c-r05"></a>FAF-FWD-VARLEN-1C-R05 | B=2, SQ=1792, SK=384, Hq=16, Hkv=4, Dq=128, Dv=128，bf16 | 15 · `148x1x1/512x1x1/0x0x0` | 26,385（25,973–26,671） | 1,917,474 |

<a id="cases-10"></a>

## mla

这一组共同取 cta_group=2

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="faf-mla-causal-2c-c01"></a>FAF-MLA-CAUSAL-2C-C01 | B=1, SQ=640, SK=256, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，causal=true | 19 · `40x4x1/384x1x1/2x1x1` | 33,542（33,370–33,592） | 1,931,691 |
| <a id="faf-mla-causal-2c-c05"></a>FAF-MLA-CAUSAL-2C-C05 | B=1, SQ=1664, SK=384, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，causal=true | 19 · `104x4x1/384x1x1/2x1x1` | 44,373（44,333–45,667） | 1,927,727 |
| <a id="faf-mla-dense-2c-c04"></a>FAF-MLA-DENSE-2C-C04 | B=1, SQ=896, SK=384, Hq=16, Hkv=4, Dq=64, Dv=512，bf16 | 19 · `56x4x1/384x1x1/2x1x1` | 39,821（39,501–40,125） | 1,903,846 |
| <a id="faf-mla-dense-2c-r05"></a>FAF-MLA-DENSE-2C-R05 | B=1, SQ=1664, SK=256, Hq=16, Hkv=4, Dq=64, Dv=512，bf16 | 19 · `104x4x1/384x1x1/2x1x1` | 47,160（46,726–47,195） | 1,909,326 |
| <a id="faf-mla-paged-2c-c02"></a>FAF-MLA-PAGED-2C-C02 | B=1, SQ=640, SK=256, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，paged=true | 27 · `40x4x1/384x1x1/2x1x1` | 31,262（30,535–31,281） | 1,939,066 |
| <a id="faf-mla-paged-2c-c05"></a>FAF-MLA-PAGED-2C-C05 | B=1, SQ=1152, SK=384, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，paged=true | 27 · `72x4x1/384x1x1/2x1x1` | 41,746（40,799–42,020） | 1,900,462 |
| <a id="faf-mla-qv-2c-c02"></a>FAF-MLA-QV-2C-C02 | B=1, SQ=640, SK=384, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，pure_qv=true | 15 · `40x4x1/384x1x1/2x1x1` | 33,587（32,804–34,019） | 1,913,865 |
| <a id="faf-mla-qv-2c-c04"></a>FAF-MLA-QV-2C-C04 | B=1, SQ=1024, SK=384, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，pure_qv=true | 15 · `64x4x1/384x1x1/2x1x1` | 34,993（34,830–35,011） | 1,911,302 |
| <a id="faf-mla-topk-2c-c05"></a>FAF-MLA-TOPK-2C-C05 | B=1, SQ=256, SK=256, Hq=128, Hkv=1, Dq=64, Dv=512，bf16（manifest Hq/Hkv=16/4；topk MQA 改用 128/1），topk=128 | 43 · `512x1x1/512x1x1/2x1x1` | 40,924（40,475–41,026） | 1,920,604 |
| <a id="faf-mla-varlen-2c-c03"></a>FAF-MLA-VARLEN-2C-C03 | B=1, SQ=1024, SK=256, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，varlen=true | 27 · `264x1x1/384x1x1/2x1x1` | 33,362（33,285–33,414） | 1,939,327 |
| <a id="faf-mla-varlen-2c-s01"></a>FAF-MLA-VARLEN-2C-S01 | B=2, SQ=1792, SK=384, Hq=16, Hkv=4, Dq=64, Dv=512，bf16，varlen=true | 27 · `456x1x1/384x1x1/2x1x1` | 57,432（57,191–59,509） | 1,912,044 |

<a id="cases-11"></a>

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
| --- | --- | --- | --- | --- | --- |
| `FAF-FWD-SINK-1C-C01` | 20 | 19 | True | False | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

<a id="suite-inputs"></a>

## 形状轴、默认参数与测量器

张量按 `(B, SQ, SK, Hq, Hkv, Dq, Dv)` 构造（topk MLA 与 MLA 反向将 Q/KV 头数改为 128/1）；普通前向与反向均从最后两轴取头维。查表时需注意三类**登记字段与实际输入不一致**的情形：

- **头维与子核标签**：`FAF-BWD-HD192-2C-C04` 的 Q 实为 `(1, 256, 16, 128)`、K/V 为 `(1, 1280, 4, 128)`，登记的 `hd=192` 未参与张量构造；`HD256-DKDV` 与 `HD256-DQ` 的 `main` 字段也不决定反向子核，须以具体采集 ordinal 判读。
- **分页与 varlen 入口**：普通 fwd 仅在 `paged` 为真时传页表、有效 KV 长度并进变长入口，未分页时走稠密 Q/K/V；因此 `FAF-FWD-VARLEN-1C-C01` 虽登记 `varlen=true`，实际走稠密入口（`B=2`、每请求 `SQ=1536, SK=256`）。
- **稀疏掩码键名**：`FAF-FWD-BLOCKSPARSE-1C-R05` 登记的是 `blocksparse=true`，而运行器只在 `block_sparse` 为真时构造稀疏掩码，故该行未传入稀疏掩码。

## 相关条目

[参考 active.max 的实际测窗和序号](E40009-active-cycles-case-identity.md) · [选择 kernel、范围与重放方式](../2025.4.0.0/E40003-range-replay-and-kernel-filters.md)
