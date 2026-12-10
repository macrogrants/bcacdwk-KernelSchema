# B300 cublas · 同一工作负载的活跃周期

固定 M/N/K 后，beta=0 与读旧 C 的 beta=1、带偏置/GELU 的 epilogue 还是不同工作。用 batch、layout 和实际选择的函数筛条件，再比较重复窗口。

本页按 [工况 manifest](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/cases_cublas.json) 的实际数值和原参考 ordinal 对齐。计数口径与原环境见 [active.max 的计量条件](../2025.4.0.0/b300-bf16-gemm.md#active-cycles)。

## batched

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-batched-c00"></a> [BLF-BATCHED-C00](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L2) | bf16 512×512×512，batch=64, layout=NN, beta=0.0, epilogue=none | 3 · `512x1x1/256x1x1/4x1x1` | 31,100（30,772–31,632） | 1,930,021 |
| <a id="blf-batched-c05"></a> [BLF-BATCHED-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L3) | tf32 512×512×512，batch=32, layout=NN, beta=0.0, epilogue=none | 3 · `4x2x32/256x1x1/2x1x1` | 35,984（35,815–37,084） | 1,937,027 |
| <a id="blf-batched-c07"></a> [BLF-BATCHED-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L4) | nvfp4 1024×1024×2048，batch=32, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/4x1x1` | 51,337（51,134–51,842） | 1,905,136 |
| <a id="blf-batched-c09"></a> [BLF-BATCHED-C09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L5) | fp8 256×256×4096，batch=64, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/256x1x1/4x1x1` | 42,429（41,868–42,987） | 1,928,420 |

## beta1

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-beta1-c02"></a> [BLF-BETA1-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L6) | tf32 2048×2048×2048，batch=1, layout=NN, beta=1.0, epilogue=none | 3 · `16x8x1/256x1x1/2x1x1` | 66,247（65,827–67,289） | 1,944,663 |
| <a id="blf-beta1-c06"></a> [BLF-BETA1-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L7) | fp16 3072×3072×3072，batch=1, layout=NN, beta=1.0, epilogue=none | 3 · `288x1x1/256x1x1/2x1x1` | 56,987（56,967–57,043） | 1,906,742 |
| <a id="blf-beta1-c07"></a> [BLF-BETA1-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L8) | fp8 8192×4096×2048，batch=1, layout=TN, beta=1.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 65,651（65,614–65,751） | 1,893,903 |

## bf16

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-bf16-c05"></a> [BLF-BF16-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L9) | bf16 2048×2048×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,236（72,193–72,972） | 1,912,559 |
| <a id="blf-bf16-c13"></a> [BLF-BF16-C13](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L10) | bf16 8192×4096×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 65,490（65,287–65,797） | 1,905,297 |
| <a id="blf-bf16-c14"></a> [BLF-BF16-C14](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L11) | bf16 3072×3072×3072，batch=1, layout=NT, beta=0.0, epilogue=none | 3 · `288x1x1/256x1x1/2x1x1` | 56,127（55,834–56,159） | 1,906,930 |

## epi_bias

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-epi-bias-c03"></a> [BLF-EPI-BIAS-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L12) | tf32 2048×2048×2048，batch=1, layout=NN, beta=0.0, epilogue=bias | 3 · `16x8x1/256x1x1/2x1x1` | 45,226（44,706–45,350） | 1,921,466 |
| <a id="blf-epi-bias-c06"></a> [BLF-EPI-BIAS-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L13) | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=bias | 3 · `288x1x1/256x1x1/2x1x1` | 56,538（56,137–56,645） | 1,906,598 |
| <a id="blf-epi-bias-c07"></a> [BLF-EPI-BIAS-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L14) | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=bias | 3 · `1024x1x1/256x1x1/2x1x1` | 64,955（64,954–65,416） | 1,894,328 |

## epi_gelu_aux_bias

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-epi-geluauxbias-c03"></a> [BLF-EPI-GELUAUXBIAS-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L15) | bf16 6144×6144×1024，batch=1, layout=NN, beta=0.0, epilogue=gelu_aux_bias | 3 · `1152x1x1/256x1x1/2x1x1` | 90,887（90,807–91,335） | 1,901,390 |
| <a id="blf-epi-geluauxbias-c05"></a> [BLF-EPI-GELUAUXBIAS-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L16) | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=gelu_aux_bias | 3 · `288x1x1/256x1x1/2x1x1` | 59,969（59,967–60,540） | 1,903,600 |
| <a id="blf-epi-geluauxbias-c06"></a> [BLF-EPI-GELUAUXBIAS-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L17) | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=gelu_aux_bias | 3 · `1024x1x1/256x1x1/2x1x1` | 81,000（80,826–81,222） | 1,889,611 |

## epi_gelu_bias

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-epi-gelubias-c04"></a> [BLF-EPI-GELUBIAS-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L18) | bf16 2048×2048×8192，batch=1, layout=NN, beta=0.0, epilogue=gelu_bias | 3 · `128x1x1/256x1x1/4x1x1` | 75,839（75,446–75,885） | 1,909,599 |
| <a id="blf-epi-gelubias-c05"></a> [BLF-EPI-GELUBIAS-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L19) | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=gelu_bias | 3 · `288x1x1/256x1x1/2x1x1` | 58,538（58,473–58,566） | 1,905,924 |
| <a id="blf-epi-gelubias-c06"></a> [BLF-EPI-GELUBIAS-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L20) | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=gelu_bias | 3 · `1024x1x1/256x1x1/2x1x1` | 66,768（66,692–66,884） | 1,888,499 |

## epi_relu_bias

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-epi-relubias-c04"></a> [BLF-EPI-RELUBIAS-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L21) | bf16 2048×2048×8192，batch=1, layout=NN, beta=0.0, epilogue=relu_bias | 3 · `128x1x1/256x1x1/4x1x1` | 73,615（73,498–73,873） | 1,909,847 |
| <a id="blf-epi-relubias-c05"></a> [BLF-EPI-RELUBIAS-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L22) | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=relu_bias | 3 · `288x1x1/256x1x1/2x1x1` | 56,406（56,401–56,680） | 1,910,228 |
| <a id="blf-epi-relubias-c06"></a> [BLF-EPI-RELUBIAS-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L23) | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=relu_bias | 3 · `1024x1x1/256x1x1/2x1x1` | 65,038（65,005–65,232） | 1,895,243 |

## fp16

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-f16-c02"></a> [BLF-F16-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L24) | fp16 2048×2048×8192，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,317（72,312–72,341） | 1,903,295 |
| <a id="blf-f16-c05"></a> [BLF-F16-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L25) | fp16 3072×3072×3072，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `288x1x1/256x1x1/2x1x1` | 56,037（55,862–56,169） | 1,904,049 |
| <a id="blf-f16-c07"></a> [BLF-F16-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L26) | fp16 6144×6144×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `1152x1x1/256x1x1/2x1x1` | 73,651（73,335–74,084） | 1,899,129 |

## fp32

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-f32-c00"></a> [BLF-F32-C00](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L27) | fp32 1024×1024×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `8x16x1/128x1x1/0x0x0` | 84,969（84,814–85,085） | 2,014,924 |
| <a id="blf-f32-c01"></a> [BLF-F32-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L28) | fp32 1024×1024×1024，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `8x16x1/128x1x1/0x0x0` | 88,234（88,089–88,262） | 2,020,589 |
| <a id="blf-f32-c02"></a> [BLF-F32-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L29) | fp32 2048×1024×512，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `16x16x1/128x1x1/0x0x0` | 83,234（83,115–83,439） | 2,023,282 |
| <a id="blf-f32-c03"></a> [BLF-F32-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L30) | fp32 512×2048×2048，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `4x32x1/128x1x1/0x0x0` | 162,333（162,299–162,379） | 2,022,732 |

## fp64

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-f64-c05"></a> [BLF-F64-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L31) | fp64 256×256×128，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `64x1x1/128x1x1/0x0x0` | 78,587（78,513–79,019） | 2,028,610 |
| <a id="blf-f64-c06"></a> [BLF-F64-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L32) | fp64 192×192×192，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `48x1x1/128x1x1/0x0x0` | 116,337（115,979–116,409） | 2,029,563 |
| <a id="blf-f64-c07"></a> [BLF-F64-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L33) | fp64 256×128×256，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `32x1x1/128x1x1/0x0x0` | 153,299（153,151–153,890） | 2,030,794 |

## fp8

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-fp8-c02"></a> [BLF-FP8-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L34) | fp8 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 64,641（64,406–64,800） | 1,892,035 |
| <a id="blf-fp8-c03"></a> [BLF-FP8-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L35) | fp8 2048×2048×16384，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,567（72,452–72,733） | 1,907,617 |
| <a id="blf-fp8-c08"></a> [BLF-FP8-C08](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L36) | fp8 8192×8192×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `2048x1x1/256x1x1/2x1x1` | 125,171（124,642–125,236） | 1,900,898 |

## fp8e5m2

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-fp8e5m2-c01"></a> [BLF-FP8E5M2-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L37) | fp8e5m2 8192×4096×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 64,712（64,655–64,858） | 1,906,823 |
| <a id="blf-fp8e5m2-c02"></a> [BLF-FP8E5M2-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L38) | fp8e5m2 2048×2048×16384，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 72,673（72,663–72,972） | 1,905,255 |
| <a id="blf-fp8e5m2-c03"></a> [BLF-FP8E5M2-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L39) | fp8e5m2 6144×6144×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1152x1x1/256x1x1/2x1x1` | 72,997（72,837–73,323） | 1,892,687 |

## int8

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-i8-c05"></a> [BLF-I8-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L40) | int8 1024×1024×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `64x1x1/256x1x1/0x0x0` | 141,776（141,715–141,928） | 2,030,055 |
| <a id="blf-i8-c07"></a> [BLF-I8-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L41) | int8 1024×2048×1024，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/128x1x1/0x0x0` | 73,200（72,987–73,540） | 2,023,550 |

## mxfp8

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-mxfp8-c01"></a> [BLF-MXFP8-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L42) | mxfp8 8192×4096×4096，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1024x1x1/256x1x1/2x1x1` | 128,207（128,032–128,260） | 1,897,891 |
| <a id="blf-mxfp8-c02"></a> [BLF-MXFP8-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L43) | mxfp8 8192×8192×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `2048x1x1/256x1x1/2x1x1` | 134,401（134,351–135,409） | 1,900,337 |
| <a id="blf-mxfp8-c05"></a> [BLF-MXFP8-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L44) | mxfp8 8192×256×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 29,968（29,898–31,154） | 1,921,457 |
| <a id="blf-mxfp8-c09"></a> [BLF-MXFP8-C09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L45) | mxfp8 6144×6144×2048，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `1152x1x1/256x1x1/2x1x1` | 78,262（78,194–78,606） | 1,895,126 |

## nvfp4

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-nvfp4-c05"></a> [BLF-NVFP4-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L46) | nvfp4 512×16384×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/256x1x1/4x1x1` | 43,935（43,489–44,832） | 1,913,580 |
| <a id="blf-nvfp4-c06"></a> [BLF-NVFP4-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L47) | nvfp4 16384×512×8192，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `256x1x1/256x1x1/4x1x1` | 43,800（43,421–44,218） | 1,905,734 |
| <a id="blf-nvfp4-c09"></a> [BLF-NVFP4-C09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L48) | nvfp4 2048×2048×32768，batch=1, layout=TN, beta=0.0, epilogue=none | 3 · `128x1x1/256x1x1/4x1x1` | 73,166（72,893–73,815） | 1,901,773 |

## tf32

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="blf-tf32-c00"></a> [BLF-TF32-C00](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L49) | tf32 2048×2048×2048，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `16x8x1/256x1x1/2x1x1` | 44,600（44,332–44,975） | 1,923,613 |
| <a id="blf-tf32-c02"></a> [BLF-TF32-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L50) | tf32 4096×2048×1024，batch=1, layout=NN, beta=0.0, epilogue=none | 3 · `16x16x1/256x1x1/2x1x1` | 47,266（47,248–47,503） | 1,921,187 |
| <a id="blf-tf32-c05"></a> [BLF-TF32-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L51) | tf32 3072×3072×1024，batch=1, layout=NT, beta=0.0, epilogue=none | 3 · `24x12x1/256x1x1/2x1x1` | 48,436（48,218–48,564） | 1,924,204 |

[返回B300 cublas 专题](../2025.4.0.0/b300-bf16-gemm.md#active-cycles) · [GPU Wiki 目录](../../../../README.md)
