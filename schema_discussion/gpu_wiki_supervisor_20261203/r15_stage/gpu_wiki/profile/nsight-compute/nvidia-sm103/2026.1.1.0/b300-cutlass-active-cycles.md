# B300 cutlass · 同一工作负载的活跃周期

先分普通 GEMM、blockwise 与 native blockscaled，再核 A/B/scale 表示、tile 与 cluster。举例 C04 的 33,190 个 active cycles 是最忙 SM 的三次中位，不是整卡平均或 wall time。

本页按 [工况 manifest](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/cases_cutlass.json) 的实际数值和原参考 ordinal 对齐。计数口径与原环境见 [active.max 的计量条件](../2025.4.0.0/b300-bf16-gemm.md#active-cycles)。

## dense_f16bf16

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c70-f16-c03"></a> [CUF-C70-F16-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L52) | f16 1664×1664×1152 | 8 · `14x14x1/256x1x1/2x2x1` | 19,797（19,388–19,830） | 1,946,828 |
| <a id="cuf-c70-f16-c06"></a> [CUF-C70-F16-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L53) | f16 2304×2304×2304 | 8 · `18x18x1/256x1x1/2x2x1` | 40,575（40,403–41,541） | 1,885,235 |
| <a id="cuf-dsl-dense-f16-2cta-c02"></a> [CUF-DSL-DENSE-F16-2CTA-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L123) | f16 1920,1920,832,1，mma_tiler_mn=256,128, cluster_shape_mn=2,1, ab_dtype=Float16 | 4 · `16x15x1/128x1x1/2x1x1` | 19,872（19,595–19,924） | 1,931,842 |
| <a id="cuf-dsl-dense-f16-2cta-c04"></a> [CUF-DSL-DENSE-F16-2CTA-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L124) | f16 2688,2688,832,1，mma_tiler_mn=256,128, cluster_shape_mn=2,1, ab_dtype=Float16 | 4 · `22x21x1/128x1x1/2x1x1` | 37,487（37,280–37,630） | 1,922,068 |
| <a id="cuf-dsl-dense-f16-c02"></a> [CUF-DSL-DENSE-F16-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L125) | f16 1664,1664,1088,1，mma_tiler_mn=128,128, ab_dtype=Float16 | 4 · `13x13x1/128x1x1/1x1x1` | 22,181（21,855–22,183） | 1,934,665 |
| <a id="cuf-dsl-dense-f16-c04"></a> [CUF-DSL-DENSE-F16-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L126) | f16 3072,3072,512,1，mma_tiler_mn=128,128, ab_dtype=Float16 | 4 · `24x24x1/128x1x1/1x1x1` | 30,833（30,527–31,127） | 1,921,897 |
| <a id="cuf-dsl-dense-f16-cluster2-c02"></a> [CUF-DSL-DENSE-F16-CLUSTER2-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L127) | f16 1792,1792,512,1，mma_tiler_mn=128,128, cluster_shape_mn=2,1, ab_dtype=Float16 | 4 · `14x14x1/128x1x1/2x1x1` | 16,077（16,073–16,560） | 1,958,212 |
| <a id="cuf-dsl-dense-f16-cluster2-r05"></a> [CUF-DSL-DENSE-F16-CLUSTER2-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L128) | f16 2688,2688,448,1，mma_tiler_mn=128,128, cluster_shape_mn=2,1, ab_dtype=Float16 | 4 · `22x21x1/128x1x1/2x1x1` | 29,397（29,320–29,465） | 1,936,460 |

## dense_tf32_fp8

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c70-fp8-c06"></a> [CUF-C70-FP8-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L54) | f16 2048×2048×2752 | 3 · `16x16x1/256x1x1/2x2x1` | 35,504（35,358–35,940） | 1,893,252 |
| <a id="cuf-dsl-dense-e4m3-2cta-r05"></a> [CUF-DSL-DENSE-E4M3-2CTA-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L119) | f16 3200,3200,640,1，mma_tiler_mn=256,128, cluster_shape_mn=2,1, ab_dtype=Float8E4M3FN | 8 · `26x25x1/128x1x1/2x1x1` | 36,304（36,184–36,476） | 1,925,181 |
| <a id="cuf-dsl-dense-e4m3-c05"></a> [CUF-DSL-DENSE-E4M3-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L120) | f16 3456,3456,640,1，mma_tiler_mn=128,128, ab_dtype=Float8E4M3FN | 8 · `27x27x1/128x1x1/1x1x1` | 33,517（32,866–33,708） | 1,924,508 |
| <a id="cuf-dsl-dense-e4m3-cluster2-c04"></a> [CUF-DSL-DENSE-E4M3-CLUSTER2-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L121) | f16 3200,3200,704,1，mma_tiler_mn=128,128, cluster_shape_mn=2,1, ab_dtype=Float8E4M3FN | 8 · `26x25x1/128x1x1/2x1x1` | 35,918（35,637–36,409） | 1,914,579 |
| <a id="cuf-dsl-dense-e5m2-r05"></a> [CUF-DSL-DENSE-E5M2-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L122) | f16 3200,3200,576,1，mma_tiler_mn=128,128, ab_dtype=Float8E5M2 | 8 · `25x25x1/128x1x1/1x1x1` | 34,801（34,741–34,964） | 1,923,843 |
| <a id="cuf-dsl-dense-tf32-2cta-c05"></a> [CUF-DSL-DENSE-TF32-2CTA-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L136) | f16 2816,2816,384,1，mma_tiler_mn=256,128, cluster_shape_mn=2,1, ab_dtype=TFloat32 | 4 · `22x22x1/128x1x1/2x1x1` | 42,679（42,590–42,944） | 1,918,341 |
| <a id="cuf-dsl-dense-tf32-c03"></a> [CUF-DSL-DENSE-TF32-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L137) | f16 1664,1664,704,1，mma_tiler_mn=128,128, ab_dtype=TFloat32 | 4 · `13x13x1/128x1x1/1x1x1` | 31,953（31,750–32,039） | 1,923,951 |
| <a id="cuf-dsl-dense-tf32-cluster2-c05"></a> [CUF-DSL-DENSE-TF32-CLUSTER2-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L138) | f16 2816,2816,320,1，mma_tiler_mn=128,128, cluster_shape_mn=2,1, ab_dtype=TFloat32 | 4 · `22x22x1/128x1x1/2x1x1` | 41,943（41,798–42,140） | 1,926,275 |

## blockscaled_narrow

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c72a-nvf4-c05"></a> [CUF-C72A-NVF4-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L55) | f16 4736×4736×832 | 3 · `10x76x1/256x1x1/2x4x1` | 43,404（42,860–43,457） | 1,922,847 |
| <a id="cuf-c72b-nvf4-c04"></a> [CUF-C72B-NVF4-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L56) | f16 4224×4224×832 | 3 · `33x33x1/256x1x1/0x0x0` | 35,153（34,882–35,464） | 1,922,799 |
| <a id="cuf-c72c-mxf8-r05"></a> [CUF-C72C-MXF8-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L57) | f16 2432×2432×128 | 3 · `6x40x1/256x1x1/2x4x1` | 16,528（16,486–16,531） | 1,968,926 |
| <a id="cuf-dsl-bs-amax-r05"></a> [CUF-DSL-BS-AMAX-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L109) | f16 4608,4608,576,1，sf_vec_size=16, mma_tiler_mn=128,128, ab_dtype=Float4E2M1FN, sf_dtype=Float8E4M3FN | 17 · `1x1x148/192x1x1/1x1x1` | 28,299（28,221–28,416） | 1,915,129 |
| <a id="cuf-dsl-bs-grp-c04"></a> [CUF-DSL-BS-GRP-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L110) | f16，sf_vec_size=16, mma_tiler_mn=128,128, sf_dtype=Float8E8M0FNU | 25 · `1x1x148/224x1x1/1x1x1` | 31,504（31,204–31,787） | 1,930,925 |
| <a id="cuf-dsl-bs-mxf8-v32-c04"></a> [CUF-DSL-BS-MXF8-V32-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L111) | f16 4736,4736,448,1，sf_vec_size=32, mma_tiler_mn=128,128, sf_dtype=Float8E8M0FNU | 29 · `1x1x148/192x1x1/1x1x1` | 33,323（33,109–33,367） | 1,898,110 |
| <a id="cuf-dsl-bs-nvf4-v16-r05"></a> [CUF-DSL-BS-NVF4-V16-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L112) | f16 4608,4608,576,1，sf_vec_size=16, mma_tiler_mn=128,128, sf_dtype=Float8E4M3FN | 25 · `1x1x148/192x1x1/1x1x1` | 28,202（28,048–28,325） | 1,908,533 |
| <a id="cuf-dsl-bs-sm103-c04"></a> [CUF-DSL-BS-SM103-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L113) | f16 5120,5120,448,1，sf_vec_size=16, mma_tiler_mn=128,128, ab_dtype=Float4E2M1FN, sf_dtype=Float8E4M3FN | 17 · `2x4x15/224x1x1/2x4x1` | 33,190（32,772–33,219） | 1,923,304 |

## streamk_splitk

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c74-heuristic-c03"></a> [CUF-C74-HEURISTIC-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L58) | f16 1664×1664×192 | 8 · `14x13x1/256x1x1/2x1x1` | 42,050（41,674–48,498） | 1,991,110 |
| <a id="cuf-c74-heuristic-c06"></a> [CUF-C74-HEURISTIC-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L59) | f16 1792×1792×1152 | 8 · `148x1x1/256x1x1/2x1x1` | 52,184（51,939–52,743） | 1,956,942 |
| <a id="cuf-c74-heuristic-r05"></a> [CUF-C74-HEURISTIC-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L60) | f16 2688×2688×512 | 8 · `22x21x1/256x1x1/2x1x1` | 59,059（58,269–59,461） | 1,963,617 |
| <a id="cuf-c74-splitk-c06"></a> [CUF-C74-SPLITK-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L61) | f16 1280×1280×960 | 8 · `10x10x2/256x1x1/2x1x1` | 63,897（63,413–64,137） | 1,993,230 |
| <a id="cuf-c74-splitk-c07"></a> [CUF-C74-SPLITK-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L62) | f16 1408×1408×3712 | 8 · `12x11x2/256x1x1/2x1x1` | 71,150（70,713–71,719） | 1,944,583 |
| <a id="cuf-c74-streamk-c01"></a> [CUF-C74-STREAMK-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L63) | f16 1280×1280×64 | 8 · `10x10x1/256x1x1/2x1x1` | 32,792（31,614–32,877） | 1,988,975 |
| <a id="cuf-c74-streamk-c06"></a> [CUF-C74-STREAMK-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L64) | f16 1536×1536×2112 | 8 · `148x1x1/256x1x1/2x1x1` | 41,752（41,382–42,172） | 1,925,166 |
| <a id="cuf-c74-streamk-r05"></a> [CUF-C74-STREAMK-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L65) | f16 2688×2688×448 | 8 · `22x21x1/256x1x1/2x1x1` | 58,946（58,179–59,232） | 1,972,663 |

## grouped_moe

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c75-grp-bs-r03"></a> [CUF-C75-GRP-BS-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L66) | f16 2304×2304×256 | 7 · `2x74x1/384x1x1/2x1x1` | 44,488（44,199–44,614） | 1,995,118 |
| <a id="cuf-c75-grp-f16-c03"></a> [CUF-C75-GRP-F16-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L67) | f16 2560×2560×320 | 14 · `72x2x1/384x1x1/2x1x1` | 33,779（33,068–34,716） | 1,961,716 |
| <a id="cuf-c75-grp-f16-c06"></a> [CUF-C75-GRP-F16-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L68) | f16 3072×3072×1408 | 8 · `72x2x1/384x1x1/2x1x1` | 41,294（40,017–42,228） | 1,921,456 |
| <a id="cuf-c92-moe-fp4-c04"></a> [CUF-C92-MOE-FP4-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L105) | f16 2432×2432×384 | 47 · `20x40x1/320x1x1/4x4x1` | 29,245（29,004–29,572） | 1,950,628 |
| <a id="cuf-c92-moe-reg-c01"></a> [CUF-C92-MOE-REG-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L106) | f16 896×896×320 | 41 · `16x56x1/320x1x1/4x4x1` | 18,374（18,128–18,377） | 1,979,046 |
| <a id="cuf-c92-moe-reg-c07"></a> [CUF-C92-MOE-REG-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L107) | f16 896×896×2432 | 41 · `16x56x1/320x1x1/4x4x1` | 59,141（59,091–59,325） | 1,936,509 |
| <a id="cuf-c92-moe-reg-s05"></a> [CUF-C92-MOE-REG-S05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L108) | f16 1664×1664×128 | 34 · `16x104x1/384x1x1/4x4x1` | 36,013（35,782–36,078） | 1,947,274 |
| <a id="cuf-dsl-grouped-r05"></a> [CUF-DSL-GROUPED-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L141) | f16，mma_tiler_mn=128,128, ab_dtype=Float16 | 4 · `1x1x148/224x1x1/1x1x1` | 26,260（25,899–26,498） | 1,935,740 |

## conv

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c76-conv-dgrad-r02"></a> [CUF-C76-CONV-DGRAD-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L69) | f16，s=1 | 8 · `1x1152x1/256x1x1/0x0x0` | 32,167（32,161–32,209） | 1,931,583 |
| <a id="cuf-c76-conv-dgrad-r05"></a> [CUF-C76-CONV-DGRAD-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L70) | f16，s=1 | 8 · `1x288x1/256x1x1/0x0x0` | 15,465（15,211–15,878） | 1,976,649 |
| <a id="cuf-c76-conv-fprop-c04"></a> [CUF-C76-CONV-FPROP-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L71) | f16，s=1 | 8 · `1x715x1/256x1x1/0x0x0` | 33,851（33,728–34,247） | 1,905,974 |
| <a id="cuf-c76-conv-fprop-r04"></a> [CUF-C76-CONV-FPROP-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L72) | f16，s=1 | 8 · `1x304x1/256x1x1/0x0x0` | 22,072（20,879–22,383） | 1,945,733 |
| <a id="cuf-c76-conv-fprop-r05"></a> [CUF-C76-CONV-FPROP-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L73) | f16，s=1 | 8 · `1x304x1/256x1x1/0x0x0` | 14,385（14,285–14,611） | 1,974,639 |
| <a id="cuf-c76-conv-wgrad-s01"></a> [CUF-C76-CONV-WGRAD-S01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L74) | f16，s=1 | 8 · `16x16x1/256x1x1/0x0x0` | 55,504（55,396–56,221） | 1,861,859 |
| <a id="cuf-c76-conv-wgrad-s02"></a> [CUF-C76-CONV-WGRAD-S02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L75) | f16，s=1 | 8 · `32x32x1/256x1x1/0x0x0` | 178,497（178,366–180,412） | 1,865,641 |

## attention

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c77-fmha-bwd-c07"></a> [CUF-C77-FMHA-BWD-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L76) | f16 | 21 · `4x58x1/512x1x1/1x1x1` | 64,023（63,960–64,612） | 1,843,860 |
| <a id="cuf-c77-fmha-fwd-c06"></a> [CUF-C77-FMHA-FWD-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L77) | f16 | 6 · `2x51x2/512x1x1/1x1x1` | 62,107（61,985–62,542） | 1,931,656 |
| <a id="cuf-c77-fmha-fwd-persistent-c06"></a> [CUF-C77-FMHA-FWD-PERSISTENT-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L78) | f16 | 6 · `148x1x1/512x1x1/1x1x1` | 65,737（65,388–66,205） | 1,909,897 |
| <a id="cuf-c77-mla-individual-r02"></a> [CUF-C77-MLA-INDIVIDUAL-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L79) | f16 | 8 · `2x6x15/256x1x1/2x1x1` | 158,483（158,294–158,778） | 1,997,816 |
| <a id="cuf-c77-mla-persistent-r02"></a> [CUF-C77-MLA-PERSISTENT-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L80) | f16 | 8 · `148x1x1/256x1x1/2x1x1` | 148,834（147,154–150,994） | 1,998,494 |
| <a id="cuf-dsl-fmha-c06"></a> [CUF-DSL-FMHA-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L139) | f16 | 13 · `2x64x2/512x1x1/1x1x1` | 47,545（47,484–47,586） | 1,858,253 |
| <a id="cuf-dsl-mla-c10"></a> [CUF-DSL-MLA-C10](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L144) | f16 | 4 · `2x128x1/384x1x1/2x1x1` | 53,028（51,716–53,050） | 1,912,245 |

## mixed_emulated

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c78-bf16x9-c06"></a> [CUF-C78-BF16X9-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L81) | f16 1792×1792×192 | 8 · `14x14x1/384x1x1/2x1x1` | 52,178（51,805–53,502） | 1,957,615 |
| <a id="cuf-c78-bf16x9-r05"></a> [CUF-C78-BF16X9-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L82) | f16 1792×1792×128 | 8 · `14x14x1/384x1x1/2x1x1` | 45,352（45,181–46,863） | 1,964,545 |
| <a id="cuf-c86-mixed-r02"></a> [CUF-C86-MIXED-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L95) | f16 4864×4864×1408 | 757 · `38x38x1/416x1x1/2x1x1` | 166,883（166,621–166,955） | 1,897,321 |
| <a id="cuf-c86-mixed-r04"></a> [CUF-C86-MIXED-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L96) | f16 2432×2432×5632 | 757 · `20x19x1/416x1x1/2x1x1` | 186,214（185,838–186,254） | 1,890,598 |
| <a id="cuf-dsl-grouped-mixed-r05"></a> [CUF-DSL-GROUPED-MIXED-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L140) | f16 4608,4608,128,1 | 6 · `1x1x148/384x1x1/1x1x1` | 25,154（25,143–25,250） | 1,933,826 |
| <a id="cuf-dsl-mixed-int4-r05"></a> [CUF-DSL-MIXED-INT4-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L142) | f16 4608,4608,128,1 | 6 · `1x1x148/384x1x1/1x1x1` | 26,363（26,358–26,505） | 1,931,480 |
| <a id="cuf-dsl-mixed-int4-s03"></a> [CUF-DSL-MIXED-INT4-S03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L143) | f16 2304,2304,512,1 | 6 · `1x1x148/384x1x1/1x1x1` | 22,209（22,004–22,340） | 1,942,955 |

## blockwise_groupwise

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c81-bw-c02"></a> [CUF-C81-BW-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L83) | f16 2048×2048×640 | 3 · `16x16x1/384x1x1/0x0x0` | 16,894（16,867–17,176） | 1,961,197 |
| <a id="cuf-c81-bw-c04"></a> [CUF-C81-BW-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L84) | f16 3072×3072×640 | 3 · `24x24x1/384x1x1/0x0x0` | 27,872（27,809–28,047） | 1,929,273 |
| <a id="cuf-c81-gw-c03"></a> [CUF-C81-GW-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L85) | f16 1920×1920×1280 | 3 · `16x15x1/384x1x1/2x1x1` | 21,753（21,625–23,133） | 1,943,353 |
| <a id="cuf-c81-gw-c05"></a> [CUF-C81-GW-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L86) | f16 3712×3712×640 | 3 · `30x29x1/384x1x1/2x1x1` | 37,582（37,396–37,972） | 1,911,619 |
| <a id="cuf-dsl-bw-c03"></a> [CUF-DSL-BW-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L114) | f16 2816,2816,896,1，mma_tiler_mn=128,128, ab_dtype=Float8E4M3FN | 8 · `1x1x148/384x1x1/1x1x1` | 18,899（18,806–18,940） | 1,913,187 |
| <a id="cuf-dsl-bw-c04"></a> [CUF-DSL-BW-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L115) | f16 4480,4480,448,1，mma_tiler_mn=128,128, ab_dtype=Float8E4M3FN | 8 · `1x1x148/384x1x1/1x1x1` | 31,043（30,736–31,358） | 1,907,977 |
| <a id="cuf-dsl-bw-msk-c03"></a> [CUF-DSL-BW-MSK-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L116) | f16 4608,4608,2176,1，mma_tiler_mn=128,128, ab_dtype=Float8E4M3FN | 8 · `1x1x148/384x1x1/1x1x1` | 19,697（19,633–20,360） | 1,911,448 |
| <a id="cuf-dsl-bw-msk-r03"></a> [CUF-DSL-BW-MSK-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L117) | f16 2304,2304,4352,1，mma_tiler_mn=128,128, ab_dtype=Float8E4M3FN | 8 · `1x1x148/384x1x1/1x1x1` | 31,508（30,901–31,712） | 1,867,476 |

## sparse

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c83-sparse-c02"></a> [CUF-C83-SPARSE-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L87) | f16 1792×1792×1344 | 9 · `14x14x1/256x1x1/2x1x1` | 19,799（19,653–19,931） | 1,946,677 |
| <a id="cuf-c83-sparse-c04"></a> [CUF-C83-SPARSE-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L88) | f16 3328×3328×640 | 9 · `26x26x1/256x1x1/2x1x1` | 31,876（31,855–31,912） | 1,922,812 |
| <a id="cuf-c83-sparse-c06"></a> [CUF-C83-SPARSE-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L89) | f16 2816×2816×2624 | 9 · `22x22x1/256x1x1/2x1x1` | 52,071（51,845–52,174） | 1,873,884 |
| <a id="cuf-c84a-sparse-c03"></a> [CUF-C84A-SPARSE-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L90) | f16 2688×2688×2048 | 4 · `22x21x1/256x1x1/2x1x1` | 18,960（18,767–18,988） | 1,948,610 |
| <a id="cuf-c84a-sparse-c05"></a> [CUF-C84A-SPARSE-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L91) | f16 4864×4864×1024 | 4 · `38x38x1/256x1x1/2x1x1` | 35,574（35,565–35,776） | 1,924,895 |
| <a id="cuf-c84a-sparse-r01"></a> [CUF-C84A-SPARSE-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L92) | f16 3968×3968×4032 | 4 · `32x31x1/256x1x1/2x1x1` | 62,694（62,667–62,971） | 1,887,565 |
| <a id="cuf-c84b-sparse-r03"></a> [CUF-C84B-SPARSE-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L93) | f16 1792×1792×3328 | 4 · `14x14x1/256x1x1/2x1x1` | 19,943（19,510–20,084） | 1,941,715 |
| <a id="cuf-c84b-sparse-s05"></a> [CUF-C84B-SPARSE-S05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L94) | f16 3712×3712×768 | 4 · `30x29x1/256x1x1/2x1x1` | 24,658（24,563–24,804） | 1,931,271 |

## fp4_ultra_sm103

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-c90-fp4ultra-g-c06"></a> [CUF-C90-FP4ULTRA-G-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L97) | f16 2304×2304×384 | 7 · `2x74x1/384x1x1/2x1x1` | 70,997（69,960–71,504） | 1,992,889 |
| <a id="cuf-c90-fp4ultra-g-c08"></a> [CUF-C90-FP4ULTRA-G-C08](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L98) | f16 3456×3456×832 | 3 · `2x74x1/384x1x1/2x1x1` | 87,861（86,647–88,463） | 1,966,308 |
| <a id="cuf-c90-fp4ultra-g-c09"></a> [CUF-C90-FP4ULTRA-G-C09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L99) | f16 4224×4224×6400 | 3 · `2x74x1/384x1x1/2x1x1` | 143,914（143,589–146,699） | 1,903,555 |
| <a id="cuf-c90-fp4ultra-g-c10"></a> [CUF-C90-FP4ULTRA-G-C10](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L100) | f16 5760×5760×384 | 3 · `2x74x1/384x1x1/2x1x1` | 169,134（168,359–169,596） | 1,944,101 |
| <a id="cuf-c90-fp4ultra-g-p01"></a> [CUF-C90-FP4ULTRA-G-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L101) | f16 4096×4096×4096 | 3 · `2x74x1/384x1x1/2x1x1` | 97,646（97,395–98,003） | 1,908,208 |
| <a id="cuf-c90-fp4ultra-g-r01"></a> [CUF-C90-FP4ULTRA-G-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L102) | f16 4608×4608×1344 | 3 · `2x74x1/384x1x1/2x1x1` | 122,412（122,015–122,682） | 1,941,151 |
| <a id="cuf-c90-fp4ultra-g-r04"></a> [CUF-C90-FP4ULTRA-G-R04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L103) | f16 4608×4608×5376 | 3 · `2x74x1/384x1x1/2x1x1` | 157,025（155,971–157,401） | 1,905,925 |
| <a id="cuf-c90-fp4ultra-g-r05"></a> [CUF-C90-FP4ULTRA-G-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L104) | f16 4608×4608×320 | 3 · `2x74x1/384x1x1/2x1x1` | 119,398（119,108–119,943） | 1,964,260 |

## dense_persistent_sched

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-dsl-dense-dynamic-c04"></a> [CUF-DSL-DENSE-DYNAMIC-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L118) | f16 3968,3968,576,1，mma_tiler_mn=128,128, ab_dtype=Float16 | 28 · `31x31x1/224x1x1/1x1x1` | 30,893（30,623–31,638） | 1,889,808 |
| <a id="cuf-dsl-dense-persist-2cta-p01"></a> [CUF-DSL-DENSE-PERSIST-2CTA-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L129) | f16 4096,4096,4096,1，mma_tiler_mn=256,128, cluster_shape_mn=2,1, ab_dtype=Float16 | 28 · `2x1x74/192x1x1/2x1x1` | 138,991（137,210–139,897） | 1,839,943 |
| <a id="cuf-dsl-dense-persist-c04"></a> [CUF-DSL-DENSE-PERSIST-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L130) | f16 5248,5248,256,1，mma_tiler_mn=128,128, ab_dtype=Float16 | 28 · `1x1x148/192x1x1/1x1x1` | 30,513（30,501–30,548） | 1,897,533 |
| <a id="cuf-dsl-dense-persist-cluster2-c04"></a> [CUF-DSL-DENSE-PERSIST-CLUSTER2-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L131) | f16 5120,5120,256,1，mma_tiler_mn=128,128, cluster_shape_mn=2,1, ab_dtype=Float16 | 28 · `2x1x74/192x1x1/2x1x1` | 27,063（27,033–27,511） | 1,904,019 |
| <a id="cuf-dsl-dense-prefetch-c04"></a> [CUF-DSL-DENSE-PREFETCH-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L132) | f16 4480,4480,192,1，mma_tiler_mn=128,128, ab_dtype=Float16 | 33 · `1x1x148/192x1x1/1x1x1` | 27,454（27,428–27,551） | 1,924,779 |
| <a id="cuf-dsl-dense-prefetch-cluster2-c04"></a> [CUF-DSL-DENSE-PREFETCH-CLUSTER2-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L133) | f16 4864,4864,192,1，mma_tiler_mn=128,128, cluster_shape_mn=2,1, ab_dtype=Float16 | 33 · `2x1x74/192x1x1/2x1x1` | 27,426（27,380–27,543） | 1,903,221 |
| <a id="cuf-dsl-dense-swpipe-2cta-c07"></a> [CUF-DSL-DENSE-SWPIPE-2CTA-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L134) | f16 1664,1664,384,1，mma_tiler_mn=256,128, cluster_shape_mn=2,1 | 4 · `14x13x1/128x1x1/2x1x1` | 66,306（66,249–66,470） | 1,981,749 |
| <a id="cuf-dsl-dense-swpipe-c06"></a> [CUF-DSL-DENSE-SWPIPE-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L135) | f16 1664,1664,704,1，mma_tiler_mn=128,128 | 4 · `13x13x1/128x1x1/1x1x1` | 69,556（68,775–70,496） | 1,959,434 |

## misc_kernels

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="cuf-dsl-rmsnorm-c01"></a> [CUF-DSL-RMSNORM-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L145) | bf16 | 49 · `2016x1x1/128x1x1/0x0x0` | 12,000（11,757–12,125） | 1,987,517 |
| <a id="cuf-dsl-rmsnorm-c02"></a> [CUF-DSL-RMSNORM-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L146) | bf16 | 49 · `2784x1x1/128x1x1/0x0x0` | 14,938（14,916–15,057） | 1,989,242 |
| <a id="cuf-dsl-rmsnorm-c04"></a> [CUF-DSL-RMSNORM-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L147) | bf16 | 49 · `13184x1x1/128x1x1/0x0x0` | 26,452（26,383–26,512） | 1,980,570 |
| <a id="cuf-dsl-rmsnorm-c05"></a> [CUF-DSL-RMSNORM-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L148) | bf16 | 49 · `16384x1x1/128x1x1/0x0x0` | 32,546（32,422–33,120） | 1,985,253 |
| <a id="cuf-dsl-rmsnorm-c06"></a> [CUF-DSL-RMSNORM-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L149) | bf16 | 49 · `4672x1x1/128x1x1/0x0x0` | 55,891（55,623–56,702） | 1,993,232 |
| <a id="cuf-dsl-rmsnorm-r02"></a> [CUF-DSL-RMSNORM-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L150) | bf16 | 49 · `16384x1x1/128x1x1/0x0x0` | 150,575（150,484–151,148） | 2,005,860 |
| <a id="cuf-dsl-rmsnorm-r03"></a> [CUF-DSL-RMSNORM-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L151) | bf16 | 49 · `1056x1x1/128x1x1/0x0x0` | 13,917（12,828–13,990） | 1,999,707 |

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
|---|---|---|---|---|---|
| `CUF-DSL-DENSE-F16-2CTA-C02` | 5 | 4 | True | True | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

[返回B300 cutlass 专题](../2025.4.0.0/b300-bf16-gemm.md#active-cycles) · [GPU Wiki 目录](../../../../README.md)
