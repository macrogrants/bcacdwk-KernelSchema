# E40015　FlashMLA 的 split、latent 与预填充周期

FlashMLA 的 sparse decode 要匹配 head 数、KV 长度、top-k 和分片；dense prefill 与反向的序列维也要逐一相合。比较分片前后的整算子时需要加上 merge；表中每一行给选中 ordinal 的周期，同名 case 的不同阶段不能相加为一个 active.max。

CycleScope 的 B300 SXM6 AC 参考，NCU 2026.1.1.0。每次取所有 SM 的 active cycles 最大值，三个重复报告中位与范围。grid/block/cluster 的三元组照采集保留，时钟以 kHz 给出。逐案 Session 未提供。

[CycleScope 作者与数据许可](CycleScope-LICENSE.txt)

<a id="cases-1"></a>

## sparse_decode_h128

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="mlf-mldec-h128-nosplit-c01"></a>MLF-MLDEC-H128-NOSPLIT-C01 | B=74, Hq=128, Dqk=512, topk=512, KV长度=8192，FP8 KV，no_split=true | 10 · `2x74x1/512x1x1/2x1x1` | 29,729（29,582–29,812） | 1,932,058 |
| <a id="mlf-mldec-h128-nosplit-c03"></a>MLF-MLDEC-H128-NOSPLIT-C03 | B=122, Hq=128, Dqk=512, topk=128, KV长度=8192，FP8 KV，no_split=true | 10 · `2x122x1/512x1x1/2x1x1` | 28,747（28,432–29,266） | 1,958,495 |
| <a id="mlf-mldec-h128-nosplit-c04"></a>MLF-MLDEC-H128-NOSPLIT-C04 | B=74, Hq=128, Dqk=512, topk=2048, KV长度=8192，FP8 KV，no_split=true | 10 · `2x74x1/512x1x1/2x1x1` | 65,491（65,401–65,582） | 1,876,463 |
| <a id="mlf-mldec-h128-nosplit-p01"></a>MLF-MLDEC-H128-NOSPLIT-P01 | B=148, Hq=128, Dqk=512, topk=512, KV长度=8192，FP8 KV，no_split=true | 10 · `2x148x1/512x1x1/2x1x1` | 47,525（46,383–47,690） | 1,903,396 |
| <a id="mlf-mldec-h128-split-c01"></a>MLF-MLDEC-H128-SPLIT-C01 | B=1, Hq=128, Dqk=512, topk=1536, KV长度=8192，FP8 KV，no_split=false | 14 · `2x74x1/512x1x1/2x1x1` | 21,620（21,092–21,806） | 1,990,745 |
| <a id="mlf-mldec-h128-split-c02"></a>MLF-MLDEC-H128-SPLIT-C02 | B=1, Hq=128, Dqk=512, topk=3584, KV长度=8192，FP8 KV，no_split=false | 14 · `2x74x1/512x1x1/2x1x1` | 21,564（21,455–21,733） | 1,985,768 |
| <a id="mlf-mldec-h128-split-r01"></a>MLF-MLDEC-H128-SPLIT-R01 | B=5, Hq=128, Dqk=512, topk=1536, KV长度=8192，FP8 KV，no_split=false | 14 · `2x74x1/512x1x1/2x1x1` | 22,491（22,060–22,853） | 1,982,780 |
| <a id="mlf-mldec-h128-split-r04"></a>MLF-MLDEC-H128-SPLIT-R04 | B=5, Hq=128, Dqk=512, topk=6144, KV长度=8192，FP8 KV，no_split=false | 14 · `2x74x1/512x1x1/2x1x1` | 30,748（30,678–30,830） | 1,945,808 |

<a id="cases-2"></a>

## sparse_decode_h64

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="mlf-mldec-h64-nosplit-c03"></a>MLF-MLDEC-H64-NOSPLIT-C03 | B=148, Hq=64, Dqk=512, topk=128, KV长度=8192，FP8 KV，no_split=true | 10 · `1x148x1/384x1x1/0x0x0` | 20,772（20,688–21,555） | 1,972,390 |
| <a id="mlf-mldec-h64-nosplit-c05"></a>MLF-MLDEC-H64-NOSPLIT-C05 | B=311, Hq=64, Dqk=512, topk=128, KV长度=8192，FP8 KV，no_split=true | 10 · `1x311x1/384x1x1/0x0x0` | 53,178（52,402–53,463） | 1,946,025 |
| <a id="mlf-mldec-h64-nosplit-r01"></a>MLF-MLDEC-H64-NOSPLIT-R01 | B=173, Hq=64, Dqk=512, topk=512, KV长度=8192，FP8 KV，no_split=true | 10 · `1x173x1/384x1x1/0x0x0` | 69,195（68,714–69,243） | 1,934,687 |
| <a id="mlf-mldec-h64-nosplit-r05"></a>MLF-MLDEC-H64-NOSPLIT-R05 | B=173, Hq=64, Dqk=512, topk=128, KV长度=8192，FP8 KV，no_split=true | 10 · `1x173x1/384x1x1/0x0x0` | 36,862（36,580–37,130） | 1,958,655 |
| <a id="mlf-mldec-h64-split-c01"></a>MLF-MLDEC-H64-SPLIT-C01 | B=2, Hq=64, Dqk=512, topk=1024, KV长度=8192，FP8 KV，no_split=false | 14 · `1x148x1/384x1x1/0x0x0` | 21,714（20,935–21,876） | 2,007,738 |
| <a id="mlf-mldec-h64-split-c04"></a>MLF-MLDEC-H64-SPLIT-C04 | B=3, Hq=64, Dqk=512, topk=6656, KV长度=8192，FP8 KV，no_split=false | 14 · `1x148x1/384x1x1/0x0x0` | 27,257（27,212–27,272） | 1,978,825 |
| <a id="mlf-mldec-h64-split-k07"></a>MLF-MLDEC-H64-SPLIT-K07 | B=15, Hq=64, Dqk=512, topk=3584, KV长度=8192，FP8 KV，no_split=false | 14 · `1x148x1/384x1x1/0x0x0` | 38,523（38,469–38,970） | 1,953,705 |
| <a id="mlf-mldec-h64-split-r03"></a>MLF-MLDEC-H64-SPLIT-R03 | B=2, Hq=64, Dqk=512, topk=1536, KV长度=8192，FP8 KV，no_split=false | 14 · `1x148x1/384x1x1/0x0x0` | 21,404（21,005–21,434） | 2,002,639 |

<a id="cases-3"></a>

## dense_bwd

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="mlf-mldense-bwd-p01"></a>MLF-MLDENSE-BWD-P01 | B=1, SQ=731, SK=1536, Hq=16, Hkv=16, D=128，BF16，causal=true | 24 · `12x16x1/512x1x1/1x1x1` | 76,766（76,733–77,056） | 1,884,956 |
| <a id="mlf-mldense-bwd-t02"></a>MLF-MLDENSE-BWD-T02 | B=1, SQ=731, SK=3584, Hq=16, Hkv=16, D=128，BF16，causal=true | 24 · `28x16x1/512x1x1/1x1x1` | 123,572（122,998–124,418） | 1,838,346 |

<a id="cases-4"></a>

## dense_fwd

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="mlf-mldense-fwd-c05"></a>MLF-MLDENSE-FWD-C05 | B=2, SQ=1617, SK=512, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `7x16x2/512x1x1/1x1x1` | 47,225（47,134–47,416） | 1,894,837 |
| <a id="mlf-mldense-fwd-c06"></a>MLF-MLDENSE-FWD-C06 | B=2, SQ=1634, SK=768, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `7x16x2/512x1x1/1x1x1` | 58,288（57,578–58,794） | 1,866,717 |
| <a id="mlf-mldense-fwd-c07"></a>MLF-MLDENSE-FWD-C07 | B=2, SQ=1941, SK=768, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `8x16x2/512x1x1/1x1x1` | 57,510（57,416–58,808） | 1,849,107 |
| <a id="mlf-mldense-fwd-c08"></a>MLF-MLDENSE-FWD-C08 | B=2, SQ=2306, SK=768, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `10x16x2/512x1x1/1x1x1` | 83,147（82,375–83,363） | 1,866,790 |
| <a id="mlf-mldense-fwd-c09"></a>MLF-MLDENSE-FWD-C09 | B=3, SQ=3301, SK=512, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `13x16x3/512x1x1/1x1x1` | 107,521（107,345–107,922） | 1,867,252 |
| <a id="mlf-mldense-fwd-c10"></a>MLF-MLDENSE-FWD-C10 | B=4, SQ=3898, SK=512, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `16x16x4/512x1x1/1x1x1` | 150,833（149,675–151,359） | 1,858,241 |
| <a id="mlf-mldense-fwd-r01"></a>MLF-MLDENSE-FWD-R01 | B=2, SQ=1730, SK=1280, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `7x16x2/512x1x1/1x1x1` | 78,712（78,358–79,184） | 1,853,934 |
| <a id="mlf-mldense-fwd-r05"></a>MLF-MLDENSE-FWD-R05 | B=2, SQ=1730, SK=256, Hq=16, Hkv=4, D=128，BF16，causal=false | 8 · `7x16x2/512x1x1/1x1x1` | 37,111（36,648–37,129） | 1,922,042 |

<a id="cases-5"></a>

## norm_rope

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="mlf-mlnorm-rope-c01"></a>MLF-MLNORM-ROPE-C01 | SQ=148, Hq=64, Dqk=512, SK=8192, topk=128，BF16 | 18 · `148x1x1/512x1x1/1x1x1` | 21,810（21,430–21,933） | 1,973,338 |
| <a id="mlf-mlnorm-rope-c05"></a>MLF-MLNORM-ROPE-C05 | SQ=365, Hq=64, Dqk=512, SK=8192, topk=128，BF16 | 18 · `365x1x1/512x1x1/1x1x1` | 39,860（39,801–40,487） | 1,933,447 |
| <a id="mlf-mlnorm-rope-c06"></a>MLF-MLNORM-ROPE-C06 | SQ=505, Hq=64, Dqk=512, SK=8192, topk=128，BF16 | 18 · `505x1x1/512x1x1/1x1x1` | 52,062（51,261–52,729） | 1,921,946 |
| <a id="mlf-mlnorm-rope-c07"></a>MLF-MLNORM-ROPE-C07 | SQ=502, Hq=64, Dqk=512, SK=8192, topk=512，BF16 | 18 · `502x1x1/512x1x1/1x1x1` | 75,601（75,435–76,407） | 1,858,780 |
| <a id="mlf-mlnorm-rope-c08"></a>MLF-MLNORM-ROPE-C08 | SQ=967, Hq=64, Dqk=512, SK=8192, topk=128，BF16 | 18 · `967x1x1/512x1x1/1x1x1` | 89,250（87,959–89,641） | 1,914,634 |
| <a id="mlf-mlnorm-rope-r01"></a>MLF-MLNORM-ROPE-R01 | SQ=1244, Hq=64, Dqk=512, SK=8192, topk=128，BF16 | 18 · `1244x1x1/512x1x1/1x1x1` | 112,505（111,667–112,771） | 1,905,036 |
| <a id="mlf-mlnorm-rope-r03"></a>MLF-MLNORM-ROPE-R03 | SQ=311, Hq=64, Dqk=512, SK=8192, topk=128，BF16 | 18 · `311x1x1/512x1x1/1x1x1` | 39,227（39,142–39,800） | 1,940,679 |
| <a id="mlf-mlnorm-rope-s02"></a>MLF-MLNORM-ROPE-S02 | SQ=1324, Hq=64, Dqk=512, SK=8192, topk=128，BF16 | 18 · `1324x1x1/512x1x1/1x1x1` | 116,148（116,143–117,886） | 1,906,753 |

<a id="cases-6"></a>

## sparse_prefill_h128

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="mlf-mlspf-h128-c01"></a>MLF-MLSPF-H128-C01 | SQ=237, Hq=128, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `474x1x1/512x1x1/2x1x1` | 35,546（35,213–35,940） | 1,916,122 |
| <a id="mlf-mlspf-h128-c05"></a>MLF-MLSPF-H128-C05 | SQ=294, Hq=128, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `588x1x1/512x1x1/2x1x1` | 37,770（37,373–38,311） | 1,909,579 |
| <a id="mlf-mlspf-h128-c06"></a>MLF-MLSPF-H128-C06 | SQ=403, Hq=128, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `806x1x1/512x1x1/2x1x1` | 52,109（50,684–52,861） | 1,886,383 |
| <a id="mlf-mlspf-h128-c07"></a>MLF-MLSPF-H128-C07 | SQ=309, Hq=128, Dqk=512, topk=512, KV长度=8192，BF16 | 6 · `618x1x1/512x1x1/2x1x1` | 77,656（77,065–77,675） | 1,852,820 |
| <a id="mlf-mlspf-h128st-c01"></a>MLF-MLSPF-H128ST-C01 | SQ=237, Hq=128, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `474x1x1/512x1x1/2x1x1` | 34,934（34,717–35,045） | 1,911,933 |
| <a id="mlf-mlspf-h128st-c05"></a>MLF-MLSPF-H128ST-C05 | SQ=296, Hq=128, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `592x1x1/512x1x1/2x1x1` | 38,893（38,339–39,056） | 1,906,476 |
| <a id="mlf-mlspf-h128st-c06"></a>MLF-MLSPF-H128ST-C06 | SQ=405, Hq=128, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `810x1x1/512x1x1/2x1x1` | 50,374（49,782–50,809） | 1,895,599 |
| <a id="mlf-mlspf-h128st-c07"></a>MLF-MLSPF-H128ST-C07 | SQ=312, Hq=128, Dqk=512, topk=512, KV长度=8192，BF16 | 6 · `624x1x1/512x1x1/2x1x1` | 77,521（77,223–77,779） | 1,843,787 |

<a id="cases-7"></a>

## sparse_prefill_h64

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="mlf-mlspf-h64-c01"></a>MLF-MLSPF-H64-C01 | SQ=273, Hq=64, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `273x1x1/384x1x1/0x0x0` | 26,100（25,784–26,236） | 1,935,566 |
| <a id="mlf-mlspf-h64-c04"></a>MLF-MLSPF-H64-C04 | SQ=363, Hq=64, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `363x1x1/384x1x1/0x0x0` | 34,104（33,806–34,164） | 1,928,351 |
| <a id="mlf-mlspf-h64-c05"></a>MLF-MLSPF-H64-C05 | SQ=502, Hq=64, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `502x1x1/384x1x1/0x0x0` | 41,859（41,462–42,415） | 1,907,636 |
| <a id="mlf-mlspf-h64-c06"></a>MLF-MLSPF-H64-C06 | SQ=694, Hq=64, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `694x1x1/384x1x1/0x0x0` | 51,485（51,084–52,208） | 1,905,817 |
| <a id="mlf-mlspf-h64-c07"></a>MLF-MLSPF-H64-C07 | SQ=385, Hq=64, Dqk=512, topk=512, KV长度=8192，BF16 | 6 · `385x1x1/384x1x1/0x0x0` | 68,654（68,636–68,995） | 1,882,473 |
| <a id="mlf-mlspf-h64-c08"></a>MLF-MLSPF-H64-C08 | SQ=1327, Hq=64, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `1327x1x1/384x1x1/0x0x0` | 86,854（86,680–87,619） | 1,882,134 |
| <a id="mlf-mlspf-h64-c10"></a>MLF-MLSPF-H64-C10 | SQ=2624, Hq=64, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `2624x1x1/384x1x1/0x0x0` | 160,649（160,603–160,726） | 1,889,259 |
| <a id="mlf-mlspf-h64-r01"></a>MLF-MLSPF-H64-R01 | SQ=1091, Hq=64, Dqk=512, topk=128, KV长度=8192，BF16 | 6 · `1091x1x1/384x1x1/0x0x0` | 73,346（73,345–74,319） | 1,891,063 |

<a id="cases-8"></a>

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
| --- | --- | --- | --- | --- | --- |
| `MLF-MLDEC-H64-NOSPLIT-R05` | 11 | 10 | False | False | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

<a id="suite-inputs"></a>

## 形状轴、默认参数与测量器

稠密前向和反向的 shape 按 `(B, SQ, Hq, Hkv, D)` 读取，KV 长度另取独立的 `seqlen_k`（缺省或为零时才回落到 `SQ`）；Q、`dout` 与 `cu_q` 用 `SQ`，K/V 与 `cu_k` 用 `SK`。候选集合共有 33 个 `dense_fwd`（11 种 SK）与 27 个 `dense_bwd`（12 种 SK），其中分别有 8 个与 2 个进入本表。两个实测反向行同为 `B=1, SQ=731, Hq=Hkv=16, D=128`，但 `SK` 分别为 1536 与 3584，固定 `shape_tag` 会掩盖这一工作量差异。

<a id="asymmetric-lengths"></a>

例如 `C10` 实为 `B=4, SQ=3898, SK=512`，Q 与 K 分别对应 15,592 与 2,048 个 token；`shape_tag` 中的 `S4096` 仅为族名。

## 相关条目

[参考 active.max 的实际测窗和序号](E40009-active-cycles-case-identity.md) · [选择 kernel、范围与重放方式](../2025.4.0.0/E40003-range-replay-and-kernel-filters.md)
