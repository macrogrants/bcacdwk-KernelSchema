# E40010　cuBLASLt 的形状、布局与周期

cuBLASLt 的 BLF-BATCHED-C00 用 BF16 512³、batch 64、NN、beta=0、无 epilogue。ordinal 3 的 grid 512×1×1、block 256×1×1、cluster 4×1×1，active.max 中位 31,100（30,772–31,632）周期，时钟 1,930,021 kHz。切换 beta=1 会读旧 C，bias/GELU 或布局改动后须查另一行。此套使用默认启发式返回的首项。

CycleScope 的 B300 SXM6 AC 参考，NCU 2026.1.1.0。每次取所有 SM 的 active cycles 最大值，三个重复报告中位与范围。grid/block/cluster 的三元组照采集保留，时钟以 kHz 给出。逐案 Session 未提供。

[CycleScope 作者与数据许可](CycleScope-LICENSE.txt)

<a id="cases-1"></a>

## batched

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-batched-c00"></a>BLF-BATCHED-C00 | bf16 512×512×512，batch=64, layout=NN, beta=0.0, epilogue=none | 3 · `512x1x1/256x1x1/4x1x1` | 31,100（30,772–31,632） | 1,930,021 |
| <a id="blf-batched-c05"></a>BLF-BATCHED-C05 | tf32 512×512×512，batch=32, layout=NN, beta=0.0, epilogue=none | 3 · `4x2x32/256x1x1/2x1x1` | 35,984（35,815–37,084） | 1,937,027 |
| <a id="blf-batched-c07"></a>BLF-BATCHED-C07 | nvfp4 1024×1024×2048，batch=32, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/4x1x1` | 51,337（51,134–51,842） | 1,905,136 |
| <a id="blf-batched-c09"></a>BLF-BATCHED-C09 | fp8 256×256×4096，batch=64, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/256x1x1/4x1x1` | 42,429（41,868–42,987） | 1,928,420 |

<a id="cases-2"></a>

## beta1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-beta1-c02"></a>BLF-BETA1-C02 | tf32 2048×2048×2048，batch=1, layout=NN, beta=1.0, epilogue=none | 3 · `16x8x1/256x1x1/2x1x1` | 66,247（65,827–67,289） | 1,944,663 |
| <a id="blf-beta1-c06"></a>BLF-BETA1-C06 | fp16 3072×3072×3072，batch=1, layout=NN, beta=1.0, epilogue=none | 3 · `288x1x1/256x1x1/2x1x1` | 56,987（56,967–57,043） | 1,906,742 |
| <a id="blf-beta1-c07"></a>BLF-BETA1-C07 | fp8 8192×4096×2048，batch=1, layout=TN, beta=1.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 65,651（65,614–65,751） | 1,893,903 |

<a id="cases-3"></a>

## bf16

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-bf16-c05"></a>BLF-BF16-C05 | bf16 2048×2048×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,236（72,193–72,972） | 1,912,559 |
| <a id="blf-bf16-c13"></a>BLF-BF16-C13 | bf16 8192×4096×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 65,490（65,287–65,797） | 1,905,297 |
| <a id="blf-bf16-c14"></a>BLF-BF16-C14 | bf16 3072×3072×3072，batch=1, layout=NT, beta=0.0, epilogue=none | 3 · `288x1x1/256x1x1/2x1x1` | 56,127（55,834–56,159） | 1,906,930 |

<a id="cases-4"></a>

## epi_bias

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-epi-bias-c03"></a>BLF-EPI-BIAS-C03 | tf32 2048×2048×2048，batch=1, layout=NN, beta=0.0, epilogue=bias | 3 · `16x8x1/256x1x1/2x1x1` | 45,226（44,706–45,350） | 1,921,466 |
| <a id="blf-epi-bias-c06"></a>BLF-EPI-BIAS-C06 | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=bias | 3 · `288x1x1/256x1x1/2x1x1` | 56,538（56,137–56,645） | 1,906,598 |
| <a id="blf-epi-bias-c07"></a>BLF-EPI-BIAS-C07 | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=bias | 3 · `1024x1x1/256x1x1/2x1x1` | 64,955（64,954–65,416） | 1,894,328 |

<a id="cases-5"></a>

## epi_gelu_aux_bias

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-epi-geluauxbias-c03"></a>BLF-EPI-GELUAUXBIAS-C03 | bf16 6144×6144×1024，batch=1, layout=NN, beta=0.0, epilogue=gelu_aux_bias | 3 · `1152x1x1/256x1x1/2x1x1` | 90,887（90,807–91,335） | 1,901,390 |
| <a id="blf-epi-geluauxbias-c05"></a>BLF-EPI-GELUAUXBIAS-C05 | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=gelu_aux_bias | 3 · `288x1x1/256x1x1/2x1x1` | 59,969（59,967–60,540） | 1,903,600 |
| <a id="blf-epi-geluauxbias-c06"></a>BLF-EPI-GELUAUXBIAS-C06 | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=gelu_aux_bias | 3 · `1024x1x1/256x1x1/2x1x1` | 81,000（80,826–81,222） | 1,889,611 |

<a id="cases-6"></a>

## epi_gelu_bias

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-epi-gelubias-c04"></a>BLF-EPI-GELUBIAS-C04 | bf16 2048×2048×8192，batch=1, layout=NN, beta=0.0, epilogue=gelu_bias | 3 · `128x1x1/256x1x1/4x1x1` | 75,839（75,446–75,885） | 1,909,599 |
| <a id="blf-epi-gelubias-c05"></a>BLF-EPI-GELUBIAS-C05 | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=gelu_bias | 3 · `288x1x1/256x1x1/2x1x1` | 58,538（58,473–58,566） | 1,905,924 |
| <a id="blf-epi-gelubias-c06"></a>BLF-EPI-GELUBIAS-C06 | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=gelu_bias | 3 · `1024x1x1/256x1x1/2x1x1` | 66,768（66,692–66,884） | 1,888,499 |

<a id="cases-7"></a>

## epi_relu_bias

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-epi-relubias-c04"></a>BLF-EPI-RELUBIAS-C04 | bf16 2048×2048×8192，batch=1, layout=NN, beta=0.0, epilogue=relu_bias | 3 · `128x1x1/256x1x1/4x1x1` | 73,615（73,498–73,873） | 1,909,847 |
| <a id="blf-epi-relubias-c05"></a>BLF-EPI-RELUBIAS-C05 | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=relu_bias | 3 · `288x1x1/256x1x1/2x1x1` | 56,406（56,401–56,680） | 1,910,228 |
| <a id="blf-epi-relubias-c06"></a>BLF-EPI-RELUBIAS-C06 | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=relu_bias | 3 · `1024x1x1/256x1x1/2x1x1` | 65,038（65,005–65,232） | 1,895,243 |

<a id="cases-8"></a>

## fp16

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-f16-c02"></a>BLF-F16-C02 | fp16 2048×2048×8192，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,317（72,312–72,341） | 1,903,295 |
| <a id="blf-f16-c05"></a>BLF-F16-C05 | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `288x1x1/256x1x1/2x1x1` | 56,037（55,862–56,169） | 1,904,049 |
| <a id="blf-f16-c07"></a>BLF-F16-C07 | fp16 6144×6144×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `1152x1x1/256x1x1/2x1x1` | 73,651（73,335–74,084） | 1,899,129 |

<a id="cases-9"></a>

## fp32

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-f32-c00"></a>BLF-F32-C00 | fp32 1024×1024×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `8x16x1/128x1x1/0x0x0` | 84,969（84,814–85,085） | 2,014,924 |
| <a id="blf-f32-c01"></a>BLF-F32-C01 | fp32 1024×1024×1024，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `8x16x1/128x1x1/0x0x0` | 88,234（88,089–88,262） | 2,020,589 |
| <a id="blf-f32-c02"></a>BLF-F32-C02 | fp32 2048×1024×512，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `16x16x1/128x1x1/0x0x0` | 83,234（83,115–83,439） | 2,023,282 |
| <a id="blf-f32-c03"></a>BLF-F32-C03 | fp32 512×2048×2048，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `4x32x1/128x1x1/0x0x0` | 162,333（162,299–162,379） | 2,022,732 |

<a id="cases-10"></a>

## fp64

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-f64-c05"></a>BLF-F64-C05 | fp64 256×256×128，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `64x1x1/128x1x1/0x0x0` | 78,587（78,513–79,019） | 2,028,610 |
| <a id="blf-f64-c06"></a>BLF-F64-C06 | fp64 192×192×192，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `48x1x1/128x1x1/0x0x0` | 116,337（115,979–116,409） | 2,029,563 |
| <a id="blf-f64-c07"></a>BLF-F64-C07 | fp64 256×128×256，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `32x1x1/128x1x1/0x0x0` | 153,299（153,151–153,890） | 2,030,794 |

<a id="cases-11"></a>

## fp8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-fp8-c02"></a>BLF-FP8-C02 | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 64,641（64,406–64,800） | 1,892,035 |
| <a id="blf-fp8-c03"></a>BLF-FP8-C03 | fp8 2048×2048×16384，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,567（72,452–72,733） | 1,907,617 |
| <a id="blf-fp8-c08"></a>BLF-FP8-C08 | fp8 8192×8192×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `2048x1x1/256x1x1/2x1x1` | 125,171（124,642–125,236） | 1,900,898 |

<a id="cases-12"></a>

## fp8e5m2

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-fp8e5m2-c01"></a>BLF-FP8E5M2-C01 | fp8e5m2 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 64,712（64,655–64,858） | 1,906,823 |
| <a id="blf-fp8e5m2-c02"></a>BLF-FP8E5M2-C02 | fp8e5m2 2048×2048×16384，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,673（72,663–72,972） | 1,905,255 |
| <a id="blf-fp8e5m2-c03"></a>BLF-FP8E5M2-C03 | fp8e5m2 6144×6144×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1152x1x1/256x1x1/2x1x1` | 72,997（72,837–73,323） | 1,892,687 |

<a id="cases-13"></a>

## int8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-i8-c05"></a>BLF-I8-C05 | int8 1024×1024×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `64x1x1/256x1x1/0x0x0` | 141,776（141,715–141,928） | 2,030,055 |
| <a id="blf-i8-c07"></a>BLF-I8-C07 | int8 1024×2048×1024，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/128x1x1/0x0x0` | 73,200（72,987–73,540） | 2,023,550 |

<a id="cases-14"></a>

## mxfp8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-mxfp8-c01"></a>BLF-MXFP8-C01 | mxfp8 8192×4096×4096，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 128,207（128,032–128,260） | 1,897,891 |
| <a id="blf-mxfp8-c02"></a>BLF-MXFP8-C02 | mxfp8 8192×8192×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `2048x1x1/256x1x1/2x1x1` | 134,401（134,351–135,409） | 1,900,337 |
| <a id="blf-mxfp8-c05"></a>BLF-MXFP8-C05 | mxfp8 8192×256×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 29,968（29,898–31,154） | 1,921,457 |
| <a id="blf-mxfp8-c09"></a>BLF-MXFP8-C09 | mxfp8 6144×6144×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1152x1x1/256x1x1/2x1x1` | 78,262（78,194–78,606） | 1,895,126 |

<a id="cases-15"></a>

## nvfp4

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-nvfp4-c05"></a>BLF-NVFP4-C05 | nvfp4 512×16384×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/256x1x1/4x1x1` | 43,935（43,489–44,832） | 1,913,580 |
| <a id="blf-nvfp4-c06"></a>BLF-NVFP4-C06 | nvfp4 16384×512×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/256x1x1/4x1x1` | 43,800（43,421–44,218） | 1,905,734 |
| <a id="blf-nvfp4-c09"></a>BLF-NVFP4-C09 | nvfp4 2048×2048×32768，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 73,166（72,893–73,815） | 1,901,773 |

<a id="cases-16"></a>

## tf32

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="blf-tf32-c00"></a>BLF-TF32-C00 | tf32 2048×2048×2048，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `16x8x1/256x1x1/2x1x1` | 44,600（44,332–44,975） | 1,923,613 |
| <a id="blf-tf32-c02"></a>BLF-TF32-C02 | tf32 4096×2048×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `16x16x1/256x1x1/2x1x1` | 47,266（47,248–47,503） | 1,921,187 |
| <a id="blf-tf32-c05"></a>BLF-TF32-C05 | tf32 3072×3072×1024，batch=1, layout=NT, beta=0.0, epilogue=none | 3 · `24x12x1/256x1x1/2x1x1` | 48,436（48,218–48,564） | 1,924,204 |

## 相关条目

[参考 active.max 的实际测窗和序号](E40009-active-cycles-case-identity.md) · [选择 kernel、范围与重放方式](../2025.4.0.0/E40003-range-replay-and-kernel-filters.md)
