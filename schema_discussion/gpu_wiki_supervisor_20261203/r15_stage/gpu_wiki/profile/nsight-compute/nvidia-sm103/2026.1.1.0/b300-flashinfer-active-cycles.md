# B300 flashinfer · 同一工作负载的活跃周期

不同 routine 可能执行 paged attention、RoPE、稀疏、量化或 GEMM。先限同一 routine，再对相同页大小、head 或 dtype 与 CTA 配置；全套并非同一个算子的缩放曲线。

本页按 [工况 manifest](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/cases_flashinfer.json) 的实际数值和原参考 ordinal 对齐。计数口径与原环境见 [active.max 的计量条件](../2025.4.0.0/b300-bf16-gemm.md#active-cycles)。

## gemm_fp8

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-bmm-fp8-1c-c09"></a> [FIF-BMM-FP8-1C-C09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L352) | e4m3 5×4786×4786×128，cta_group=1, cluster=1x1x1, sms=1 | 10 · `1x1x148/192x1x1/1x1x1` | 73,671（73,585–74,011） | 1,872,769 |
| <a id="fif-bmm-fp8-2c-c10"></a> [FIF-BMM-FP8-2C-C10](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L353) | e4m3 5×5154×5154×128，cta_group=2, cluster=2x1x1, sms=2 | 10 · `2x1x74/192x1x1/2x1x1` | 82,058（82,027–82,312） | 1,867,297 |
| <a id="fif-tgv-t18-c05"></a> [FIF-TGV-T18-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L400) | bf16 1371×1371×256，cta_group=2, cluster=2x1x1, sms=2 | 5 · `22x86x1/256x1x1/2x1x1` | 47,506（46,504–49,276） | 1,926,870 |
| <a id="fif-tgv-t5-c05"></a> [FIF-TGV-T5-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L401) | bf16 1423×1423×256，cta_group=1, cluster=1x1x1, sms=1 | 5 · `23x89x1/256x1x1/1x1x1` | 50,149（49,566–51,687） | 1,926,030 |

## gemm_blockscaled

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-bs-sm100-mxf8-c04"></a> [FIF-BS-SM100-MXF8-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L354) | mxfp8 1×4866×4866×512，cta_group=1, cluster=1x1x1, sms=1, tile_m=128, ab_dtype=float8_e4m3fn, sf_dtype=float8_e8m0fnu, sf_vec_size=32 | 17 · `1x1x148/192x1x1/1x1x1` | 30,982（30,794–31,044） | 1,883,685 |
| <a id="fif-bs-sm100-nvf4-c02"></a> [FIF-BS-SM100-NVF4-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L355) | nvfp4 1×4058×4058×128，cta_group=1, cluster=1x1x1, sms=1, tile_m=128, ab_dtype=float4_e2m1fn, sf_dtype=float8_e4m3fn, sf_vec_size=16 | 17 · `1x1x148/192x1x1/1x1x1` | 17,537（17,458–17,612） | 1,945,417 |
| <a id="fif-bs-sm100-nvf4-c04"></a> [FIF-BS-SM100-NVF4-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L356) | nvfp4 1×5914×5914×128，cta_group=1, cluster=1x1x1, sms=1, tile_m=128, ab_dtype=float4_e2m1fn, sf_dtype=float8_e4m3fn, sf_vec_size=16 | 17 · `1x1x148/192x1x1/1x1x1` | 33,431（33,347–33,444） | 1,924,600 |
| <a id="fif-bs-sm103-nvf4-c03"></a> [FIF-BS-SM103-NVF4-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L357) | nvfp4 1×4345×4345×128，cta_group=1, cluster=1x1x1, sms=1, tile_m=128, ab_dtype=float4_e2m1fn, sf_dtype=float8_e4m3fn, sf_vec_size=16 | 17 · `1x1x148/224x1x1/1x1x1` | 23,845（23,822–24,281） | 1,929,793 |
| <a id="fif-bs-sm103-nvf4-c05"></a> [FIF-BS-SM103-NVF4-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L358) | nvfp4 1×5819×5819×128，cta_group=1, cluster=1x1x1, sms=1, tile_m=128, ab_dtype=float4_e2m1fn, sf_dtype=float8_e4m3fn, sf_vec_size=16 | 17 · `1x1x148/224x1x1/1x1x1` | 41,683（41,619–41,962） | 1,921,381 |

## block_sparse_attn

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-bsa-blk128-c06"></a> [FIF-BSA-BLK128-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L359) | bf16 3×2048×12×128×128，cta_group=1 | 8 · `148x1x1/512x1x1/0x0x0` | 35,013（34,282–35,517） | 1,873,830 |
| <a id="fif-bsa-blk128-c07"></a> [FIF-BSA-BLK128-C07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L360) | bf16 3×4096×14×128×128，cta_group=1 | 8 · `148x1x1/512x1x1/0x0x0` | 67,927（67,588–68,409） | 1,789,514 |
| <a id="fif-bsa-blk128-r03"></a> [FIF-BSA-BLK128-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L361) | bf16 3×1536×11×128×128，cta_group=1 | 8 · `148x1x1/512x1x1/0x0x0` | 27,761（27,316–28,126） | 1,878,595 |
| <a id="fif-bsa-blk64-c10"></a> [FIF-BSA-BLK64-C10](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L362) | bf16 3×384×12×128×64，cta_group=1, cluster=1x1x1, sms=1, block=64 | 11 · `6x12x3/512x1x1/0x0x0` | 29,172（28,789–29,828） | 1,946,718 |
| <a id="fif-bsa-blk64-r03"></a> [FIF-BSA-BLK64-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L363) | bf16 2×1408×7×128×64，cta_group=1, cluster=1x1x1, sms=1, block=64 | 11 · `22x7x2/512x1x1/0x0x0` | 38,588（38,281–38,874） | 1,931,315 |

## rope_page

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-classic-apply-rope-p01"></a> [FIF-CLASSIC-APPLY-ROPE-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L364) | bf16 8×256×24×4×128，cta_group=1, cluster=1x1x1, sms=148 | 8 · `224x1x1/16x8x1/0x0x0` | 54,318（53,665–54,944） | 2,027,710 |
| <a id="fif-classic-apply-rope-u03"></a> [FIF-CLASSIC-APPLY-ROPE-U03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L365) | bf16 7×128×20×4×128，cta_group=1, cluster=1x1x1, sms=148 | 8 · `168x1x1/16x8x1/0x0x0` | 29,017（28,333–29,052） | 2,023,820 |
| <a id="fif-classic-silu-and-mul-e02"></a> [FIF-CLASSIC-SILU-AND-MUL-E02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L366) | bf16 8192×2432，cta_group=1, cluster=1x1x1, sms=148 | 4 · `8192x1x1/152x1x1/0x0x0` | 19,002（18,756–19,429） | 1,992,412 |
| <a id="fif-classic-silu-and-mul-e04"></a> [FIF-CLASSIC-SILU-AND-MUL-E04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L367) | bf16 11024×3200，cta_group=1, cluster=1x1x1, sms=148 | 4 · `11024x1x1/200x1x1/0x0x0` | 29,613（29,565–29,672） | 1,985,056 |

## classic_attention

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-classic-single-prefill-e02"></a> [FIF-CLASSIC-SINGLE-PREFILL-E02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L368) | bf16 2048×384×8×4×128，cta_group=1, cluster=1x1x1, sms=148, causal=False | 9 · `32x2x4/32x4x1/0x0x0` | 24,201（24,134–24,229） | 1,931,461 |
| <a id="fif-classic-single-prefill-e03"></a> [FIF-CLASSIC-SINGLE-PREFILL-E03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L369) | bf16 2048×512×8×4×128，cta_group=1, cluster=1x1x1, sms=148, causal=False | 9 · `32x2x4/32x4x1/0x0x0` | 29,511（29,338–29,535） | 1,925,724 |
| <a id="fif-classic-single-prefill-e05"></a> [FIF-CLASSIC-SINGLE-PREFILL-E05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L370) | bf16 2048×896×8×4×128，cta_group=1, cluster=1x1x1, sms=148, causal=False | 9 · `32x2x4/32x4x1/0x0x0` | 45,409（45,063–45,538） | 1,916,568 |
| <a id="fif-classic-single-prefill-e07"></a> [FIF-CLASSIC-SINGLE-PREFILL-E07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L371) | bf16 2048×1536×8×4×128，cta_group=1, cluster=1x1x1, sms=148, causal=False | 9 · `32x2x4/32x4x1/0x0x0` | 71,778（71,445–71,828） | 1,910,055 |
| <a id="fif-classic-single-prefill-e09"></a> [FIF-CLASSIC-SINGLE-PREFILL-E09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L372) | bf16 2048×2816×8×4×128，cta_group=1, cluster=1x1x1, sms=148, causal=False | 9 · `32x2x4/32x4x1/0x0x0` | 124,544（124,441–124,584） | 1,901,898 |

## sampling_topk

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-classic-top-k-sampling-e01"></a> [FIF-CLASSIC-TOP-K-SAMPLING-E01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L373) | bf16 1024×128，cta_group=1, cluster=1x1x1, sms=148 | 5 · `1024x1x1/1024x1x1/0x0x0` | 86,525（86,370–87,769） | 2,030,077 |
| <a id="fif-classic-top-k-sampling-e04"></a> [FIF-CLASSIC-TOP-K-SAMPLING-E04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L374) | bf16 1024×256，cta_group=1, cluster=1x1x1, sms=148 | 5 · `1024x1x1/1024x1x1/0x0x0` | 102,012（100,479–102,549） | 2,030,689 |
| <a id="fif-classic-top-k-sampling-e05"></a> [FIF-CLASSIC-TOP-K-SAMPLING-E05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L375) | bf16 1024×384，cta_group=1, cluster=1x1x1, sms=148 | 5 · `1024x1x1/1024x1x1/0x0x0` | 113,745（113,591–113,944） | 2,029,394 |
| <a id="fif-classic-top-k-sampling-e07"></a> [FIF-CLASSIC-TOP-K-SAMPLING-E07](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L376) | bf16 1024×1024，cta_group=1, cluster=1x1x1, sms=148 | 5 · `1024x1x1/1024x1x1/0x0x0` | 145,437（145,278–145,637） | 2,028,961 |

## fmha_prefill

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-fmha-bf16-c03"></a> [FIF-FMHA-BF16-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L377) | bf16 4×640×4×4×64，cta_group=1, cluster=1x1x1, sms=1, head_dim=64 | 8 · `3x16x4/512x1x1/1x1x1` | 32,733（32,621–32,741） | 1,942,715 |
| <a id="fif-fmha-bf16-c06"></a> [FIF-FMHA-BF16-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L378) | bf16 3×1408×3×3×64，cta_group=1, cluster=1x1x1, sms=1, head_dim=64 | 8 · `6x9x3/512x1x1/1x1x1` | 51,397（51,172–51,559） | 1,924,733 |
| <a id="fif-fmha-bs-nvf4-r02"></a> [FIF-FMHA-BS-NVF4-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L379) | nvfp4 5×768×5×5×128，cta_group=1, cluster=1x1x1, sms=1, head_dim=128, ab_dtype=float4_e2m1fn, sf_dtype=float8_e4m3fn, sf_vec_size=16 | 26 · `3x25x5/512x1x1/1x1x1` | 65,471（65,186–66,009） | 1,872,598 |
| <a id="fif-fmha-fp16-r02"></a> [FIF-FMHA-FP16-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L380) | fp16 5×768×5×5×128，cta_group=1, cluster=1x1x1, sms=1, head_dim=128 | 8 · `3x25x5/512x1x1/1x1x1` | 66,039（65,545–66,292） | 1,884,328 |
| <a id="fif-fmha-fp8-c06"></a> [FIF-FMHA-FP8-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L381) | e4m3 3×1408×3×3×128，cta_group=1, cluster=1x1x1, sms=1, head_dim=128 | 14 · `6x9x3/512x1x1/1x1x1` | 53,964（53,882–54,186） | 1,927,228 |

## gqa_decode

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-gqa-dec-c05"></a> [FIF-GQA-DEC-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L382) | bf16 4×1×128×8×128×0，cta_group=1, cluster=1x1x1, sms=1 | 13 · `9x1x32/512x1x1/1x1x1` | 31,724（31,399–32,014） | 1,926,526 |
| <a id="fif-gqa-dec-c06"></a> [FIF-GQA-DEC-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L383) | bf16 4×1×128×8×128×0，cta_group=1, cluster=1x1x1, sms=1 | 13 · `9x1x32/512x1x1/1x1x1` | 42,830（42,622–43,773） | 1,915,355 |
| <a id="fif-gqa-dec-r05"></a> [FIF-GQA-DEC-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L384) | bf16 4×1×128×8×128×0，cta_group=1, cluster=1x1x1, sms=1 | 13 · `7x1x32/512x1x1/1x1x1` | 18,181（18,090–18,181） | 1,958,253 |
| <a id="fif-gqa-paged-c05"></a> [FIF-GQA-PAGED-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L385) | bf16 4×1×128×8×128×0，cta_group=1, cluster=2x1x1, sms=2 | 13 · `9x1x32/384x1x1/1x1x1` | 31,783（31,671–32,951） | 1,929,427 |
| <a id="fif-gqa-paged-r05"></a> [FIF-GQA-PAGED-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L386) | bf16 4×1×128×8×128×0，cta_group=1, cluster=2x1x1, sms=2 | 13 · `7x1x32/384x1x1/1x1x1` | 19,402（19,223–19,448） | 1,961,495 |

## grouped_moe

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-grp-msk-nvf4-c03"></a> [FIF-GRP-MSK-NVF4-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L387) | nvfp4 3×3149×3152×128，cta_group=1, cluster=1x1x1, sms=1, groups=4, tile_m=128, ab_dtype=float4_e2m1fn, sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 25,807（25,548–25,938） | 1,926,523 |
| <a id="fif-grp-msk-nvf4-r01"></a> [FIF-GRP-MSK-NVF4-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L388) | nvfp4 3×3850×3856×1024，cta_group=1, cluster=1x1x1, sms=1, groups=4, tile_m=128, ab_dtype=float4_e2m1fn, sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 55,752（55,730–56,230） | 1,863,130 |
| <a id="fif-grp-msk-nvf4-r03"></a> [FIF-GRP-MSK-NVF4-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L389) | nvfp4 2×2425×2432×1024，cta_group=1, cluster=1x1x1, sms=1, groups=4, tile_m=128, ab_dtype=float4_e2m1fn, sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 18,283（17,791–18,334） | 1,920,875 |
| <a id="fif-grp-msk-nvf4-r05"></a> [FIF-GRP-MSK-NVF4-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L390) | nvfp4 3×3850×3856×128，cta_group=1, cluster=1x1x1, sms=1, groups=4, tile_m=128, ab_dtype=float4_e2m1fn, sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 37,559（37,530–37,654） | 1,912,986 |

## mla_decode

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-mla-fp16-c02"></a> [FIF-MLA-FP16-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L391) | bf16 128×1×128×576×512×64，cta_group=2, cluster=2x1x1, sms=2 | 7 · `148x1x1/384x1x1/2x1x1` | 52,751（52,413–53,143） | 1,843,900 |
| <a id="fif-mla-fp16-c03"></a> [FIF-MLA-FP16-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L392) | bf16 128×1×128×576×512×64，cta_group=2, cluster=2x1x1, sms=2 | 7 · `148x1x1/384x1x1/2x1x1` | 38,089（37,369–38,180） | 1,929,425 |
| <a id="fif-mla-fp16-c06"></a> [FIF-MLA-FP16-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L393) | bf16 128×1×128×576×512×64，cta_group=2, cluster=2x1x1, sms=2 | 7 · `148x1x1/384x1x1/2x1x1` | 53,127（52,401–53,284） | 1,874,689 |
| <a id="fif-mla-fp8-c03"></a> [FIF-MLA-FP8-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L394) | e4m3 128×1×128×576×256×64，cta_group=2, cluster=2x1x1, sms=2 | 11 · `148x1x1/512x1x1/2x1x1` | 29,201（29,119–29,390） | 1,962,026 |
| <a id="fif-mla-fp8-c05"></a> [FIF-MLA-FP8-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L395) | e4m3 128×1×128×576×256×64，cta_group=2, cluster=2x1x1, sms=2 | 11 · `148x1x1/512x1x1/2x1x1` | 29,796（29,736–31,296） | 1,933,405 |

## norm_quant

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="fif-rmsnorm-c01"></a> [FIF-RMSNORM-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L396) | nvfp4 44889×128，cta_group=1, cluster=1x1x1, sms=1, sf_vec_size=16 | 9 · `5612x1x1/128x1x1/0x0x0` | 13,794（13,758–13,865） | 2,008,543 |
| <a id="fif-rmsnorm-c02"></a> [FIF-RMSNORM-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L397) | nvfp4 60409×128，cta_group=1, cluster=1x1x1, sms=1, sf_vec_size=16 | 9 · `7552x1x1/128x1x1/0x0x0` | 17,066（17,014–17,135） | 2,001,904 |
| <a id="fif-rmsnorm-c03"></a> [FIF-RMSNORM-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L398) | nvfp4 65536×128，cta_group=1, cluster=1x1x1, sms=1, sf_vec_size=16 | 9 · `8192x1x1/128x1x1/0x0x0` | 19,684（19,601–19,868） | 2,012,722 |
| <a id="fif-rmsnorm-c09"></a> [FIF-RMSNORM-C09](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L399) | nvfp4 23943×4096，cta_group=1, cluster=1x1x1, sms=1, sf_vec_size=16 | 9 · `11972x1x1/128x1x1/0x0x0` | 124,255（122,689–125,527） | 2,001,669 |

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
|---|---|---|---|---|---|
| `FIF-CLASSIC-APPLY-ROPE-P01` | 9 | 8 | False | False | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

[返回B300 flashinfer 专题](../2025.4.0.0/b300-bf16-gemm.md#active-cycles) · [GPU Wiki 目录](../../../../README.md)
