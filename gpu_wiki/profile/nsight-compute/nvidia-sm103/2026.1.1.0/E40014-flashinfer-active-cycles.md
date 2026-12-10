# E40014　FlashInfer attention、GEMM 与融合算子周期

FlashInfer 的 GQA decode、RoPE/page、block sparse、GEMM 与 sampling/top-k 各自有独立的输入和输出。先按 routine 与输入编码选行；GQA 要区分 Q 和 KV 头数，sampling 的词表大小不能代入矩阵乘的 K。选中 launch 的几何与 active.max 才能共同定位一项观测。

CycleScope 的 B300 SXM6 AC 参考，NCU 2026.1.1.0。每次取所有 SM 的 active cycles 最大值，三个重复报告中位与范围。grid/block/cluster 的三元组照采集保留，时钟以 kHz 给出。逐案 Session 未提供。

[CycleScope 作者与数据许可](CycleScope-LICENSE.txt)

<a id="cases-1"></a>

## gemm_fp8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-bmm-fp8-1c-c09"></a>FIF-BMM-FP8-1C-C09 | batch=5, M=4786, N=4786, K=128，e4m3，cta_group=1，cluster=1x1x1，sms=1，entry_family=fi_bmm_fp8，use_2cta=false，cluster=1×1 | 10 · `1x1x148/192x1x1/1x1x1` | 73,671（73,585–74,011） | 1,872,769 |
| <a id="fif-bmm-fp8-2c-c10"></a>FIF-BMM-FP8-2C-C10 | batch=5, M=5154, N=5154, K=128，e4m3，cta_group=2，cluster=2x1x1，sms=2，entry_family=fi_bmm_fp8，use_2cta=true，cluster=2×1 | 10 · `2x1x74/192x1x1/2x1x1` | 82,058（82,027–82,312） | 1,867,297 |
| <a id="fif-tgv-t18-c05"></a>FIF-TGV-T18-C05 | M=1371, N=1371, K=256，bf16，cta_group=2，cluster=2x1x1，sms=2，entry_family=fi_tgv_gemm，tactic=18，use_2cta=true | 5 · `22x86x1/256x1x1/2x1x1` | 47,506（46,504–49,276） | 1,926,870 |
| <a id="fif-tgv-t5-c05"></a>FIF-TGV-T5-C05 | M=1423, N=1423, K=256，bf16，cta_group=1，cluster=1x1x1，sms=1，entry_family=fi_tgv_gemm，tactic=5，use_2cta=false | 5 · `23x89x1/256x1x1/1x1x1` | 50,149（49,566–51,687） | 1,926,030 |

<a id="cases-2"></a>

## gemm_blockscaled

这一组共同取 cta_group=1，cluster=1x1x1，sms=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-bs-sm100-mxf8-c04"></a>FIF-BS-SM100-MXF8-C04 | L=1, M=4866, N=4866, K=512，mxfp8，entry_family=fi_bs_gemm_sm100，sm=100，tile_m=128，sf_vec_size=32，ab_dtype=float8_e4m3fn，sf_dtype=float8_e8m0fnu | 17 · `1x1x148/192x1x1/1x1x1` | 30,982（30,794–31,044） | 1,883,685 |
| <a id="fif-bs-sm100-nvf4-c02"></a>FIF-BS-SM100-NVF4-C02 | L=1, M=4058, N=4058, K=128，nvfp4，entry_family=fi_bs_gemm_sm100，sm=100，tile_m=128，sf_vec_size=16，ab_dtype=float4_e2m1fn，sf_dtype=float8_e4m3fn | 17 · `1x1x148/192x1x1/1x1x1` | 17,537（17,458–17,612） | 1,945,417 |
| <a id="fif-bs-sm100-nvf4-c04"></a>FIF-BS-SM100-NVF4-C04 | L=1, M=5914, N=5914, K=128，nvfp4，entry_family=fi_bs_gemm_sm100，sm=100，tile_m=128，sf_vec_size=16，ab_dtype=float4_e2m1fn，sf_dtype=float8_e4m3fn | 17 · `1x1x148/192x1x1/1x1x1` | 33,431（33,347–33,444） | 1,924,600 |
| <a id="fif-bs-sm103-nvf4-c03"></a>FIF-BS-SM103-NVF4-C03 | L=1, M=4345, N=4345, K=128，nvfp4，entry_family=fi_bs_gemm_sm103，sm=103，tile_m=128，sf_vec_size=16，use_tma_store=true，ab_dtype=float4_e2m1fn，sf_dtype=float8_e4m3fn | 17 · `1x1x148/224x1x1/1x1x1` | 23,845（23,822–24,281） | 1,929,793 |
| <a id="fif-bs-sm103-nvf4-c05"></a>FIF-BS-SM103-NVF4-C05 | L=1, M=5819, N=5819, K=128，nvfp4，entry_family=fi_bs_gemm_sm103，sm=103，tile_m=128，sf_vec_size=16，use_tma_store=true，ab_dtype=float4_e2m1fn，sf_dtype=float8_e4m3fn | 17 · `1x1x148/224x1x1/1x1x1` | 41,683（41,619–41,962） | 1,921,381 |

<a id="cases-3"></a>

## block_sparse_attn

这一组共同取 cta_group=1，entry_family=fi_bsa

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-bsa-blk128-c06"></a>FIF-BSA-BLK128-C06 | B=3, SQ=2048, H=12, D=128, 块长=128，bf16，SK=512 | 8 · `148x1x1/512x1x1/0x0x0` | 35,013（34,282–35,517） | 1,873,830 |
| <a id="fif-bsa-blk128-c07"></a>FIF-BSA-BLK128-C07 | B=3, SQ=4096, H=14, D=128, 块长=128，bf16，SK=512 | 8 · `148x1x1/512x1x1/0x0x0` | 67,927（67,588–68,409） | 1,789,514 |
| <a id="fif-bsa-blk128-r03"></a>FIF-BSA-BLK128-R03 | B=3, SQ=1536, H=11, D=128, 块长=128，bf16，SK=512 | 8 · `148x1x1/512x1x1/0x0x0` | 27,761（27,316–28,126） | 1,878,595 |
| <a id="fif-bsa-blk64-c10"></a>FIF-BSA-BLK64-C10 | B=3, SQ=384, H=12, D=128, 块长=64，bf16，SK=512，cluster=1x1x1，sms=1，block=64，clc=0 | 11 · `6x12x3/512x1x1/0x0x0` | 29,172（28,789–29,828） | 1,946,718 |
| <a id="fif-bsa-blk64-r03"></a>FIF-BSA-BLK64-R03 | B=2, SQ=1408, H=7, D=128, 块长=64，bf16，SK=512，cluster=1x1x1，sms=1，block=64，clc=0 | 11 · `22x7x2/512x1x1/0x0x0` | 38,588（38,281–38,874） | 1,931,315 |

<a id="cases-4"></a>

## rope_page

<a id="cases-5"></a>
<a id="cases-6"></a>

这一组共同取 cta_group=1，cluster=1x1x1，sms=148，entry_family=fi_classic_jit

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-classic-apply-rope-p01"></a>FIF-CLASSIC-APPLY-ROPE-P01 | B=8, 每请求 token=256, Hq=24, Hkv=4, D=128，bf16，operation=apply_rope | 8 · `224x1x1/16x8x1/0x0x0` | 54,318（53,665–54,944） | 2,027,710 |
| <a id="fif-classic-apply-rope-u03"></a>FIF-CLASSIC-APPLY-ROPE-U03 | B=7, 每请求 token=128, Hq=20, Hkv=4, D=128，bf16，operation=apply_rope | 8 · `168x1x1/16x8x1/0x0x0` | 29,017（28,333–29,052） | 2,023,820 |
| <a id="fif-classic-silu-and-mul-e02"></a>FIF-CLASSIC-SILU-AND-MUL-E02 | rows=8192, 两倍 hidden=2432，bf16，operation=silu_and_mul | 4 · `8192x1x1/152x1x1/0x0x0` | 19,002（18,756–19,429） | 1,992,412 |
| <a id="fif-classic-silu-and-mul-e04"></a>FIF-CLASSIC-SILU-AND-MUL-E04 | rows=11024, 两倍 hidden=3200，bf16，operation=silu_and_mul | 4 · `11024x1x1/200x1x1/0x0x0` | 29,613（29,565–29,672） | 1,985,056 |

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-classic-single-prefill-e02"></a>FIF-CLASSIC-SINGLE-PREFILL-E02 | SQ=2048, SK=384, Hq=8, Hkv=4, D=128，bf16，operation=single_prefill，causal=false | 9 · `32x2x4/32x4x1/0x0x0` | 24,201（24,134–24,229） | 1,931,461 |
| <a id="fif-classic-single-prefill-e03"></a>FIF-CLASSIC-SINGLE-PREFILL-E03 | SQ=2048, SK=512, Hq=8, Hkv=4, D=128，bf16，operation=single_prefill，causal=false | 9 · `32x2x4/32x4x1/0x0x0` | 29,511（29,338–29,535） | 1,925,724 |
| <a id="fif-classic-single-prefill-e05"></a>FIF-CLASSIC-SINGLE-PREFILL-E05 | SQ=2048, SK=896, Hq=8, Hkv=4, D=128，bf16，operation=single_prefill，causal=false | 9 · `32x2x4/32x4x1/0x0x0` | 45,409（45,063–45,538） | 1,916,568 |
| <a id="fif-classic-single-prefill-e07"></a>FIF-CLASSIC-SINGLE-PREFILL-E07 | SQ=2048, SK=1536, Hq=8, Hkv=4, D=128，bf16，operation=single_prefill，causal=false | 9 · `32x2x4/32x4x1/0x0x0` | 71,778（71,445–71,828） | 1,910,055 |
| <a id="fif-classic-single-prefill-e09"></a>FIF-CLASSIC-SINGLE-PREFILL-E09 | SQ=2048, SK=2816, Hq=8, Hkv=4, D=128，bf16，operation=single_prefill，causal=false | 9 · `32x2x4/32x4x1/0x0x0` | 124,544（124,441–124,584） | 1,901,898 |

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-classic-top-k-sampling-e01"></a>FIF-CLASSIC-TOP-K-SAMPLING-E01 | B=1024, 词表=128，bf16，operation=top_k_sampling，top_k=50 | 5 · `1024x1x1/1024x1x1/0x0x0` | 86,525（86,370–87,769） | 2,030,077 |
| <a id="fif-classic-top-k-sampling-e04"></a>FIF-CLASSIC-TOP-K-SAMPLING-E04 | B=1024, 词表=256，bf16，operation=top_k_sampling，top_k=50 | 5 · `1024x1x1/1024x1x1/0x0x0` | 102,012（100,479–102,549） | 2,030,689 |
| <a id="fif-classic-top-k-sampling-e05"></a>FIF-CLASSIC-TOP-K-SAMPLING-E05 | B=1024, 词表=384，bf16，operation=top_k_sampling，top_k=50 | 5 · `1024x1x1/1024x1x1/0x0x0` | 113,745（113,591–113,944） | 2,029,394 |
| <a id="fif-classic-top-k-sampling-e07"></a>FIF-CLASSIC-TOP-K-SAMPLING-E07 | B=1024, 词表=1024，bf16，operation=top_k_sampling，top_k=50 | 5 · `1024x1x1/1024x1x1/0x0x0` | 145,437（145,278–145,637） | 2,028,961 |

<a id="cases-7"></a>

## fmha_prefill

这一组共同取 cta_group=1，cluster=1x1x1，sms=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-fmha-bf16-c03"></a>FIF-FMHA-BF16-C03 | B=4, S=640, Hkv=4, 每KV头的Q头数=4, D=64，bf16，SQ=640, SK=640，entry_family=fi_fmha_prefill，head_dim=64，mma_tiler=128×128，mask=RESIDUAL_MASK，ex2_emulation=false，skip_correction=true，tma_store=true | 8 · `3x16x4/512x1x1/1x1x1` | 32,733（32,621–32,741） | 1,942,715 |
| <a id="fif-fmha-bf16-c06"></a>FIF-FMHA-BF16-C06 | B=3, S=1408, Hkv=3, 每KV头的Q头数=3, D=64，bf16，SQ=1408, SK=1408，entry_family=fi_fmha_prefill，head_dim=64，mma_tiler=128×128，mask=RESIDUAL_MASK，ex2_emulation=false，skip_correction=true，tma_store=true | 8 · `6x9x3/512x1x1/1x1x1` | 51,397（51,172–51,559） | 1,924,733 |
| <a id="fif-fmha-bs-nvf4-r02"></a>FIF-FMHA-BS-NVF4-R02 | B=5, S=768, Hkv=5, 每KV头的Q头数=5, D=128，nvfp4，SQ=768, SK=768，entry_family=fi_fmha_blockscaled，head_dim=128，ab_dtype=float4_e2m1fn，sf_dtype=float8_e4m3fn，sf_vec_size=16 | 26 · `3x25x5/512x1x1/1x1x1` | 65,471（65,186–66,009） | 1,872,598 |
| <a id="fif-fmha-fp16-r02"></a>FIF-FMHA-FP16-R02 | B=5, S=768, Hkv=5, 每KV头的Q头数=5, D=128，fp16，SQ=768, SK=768，entry_family=fi_fmha_prefill，head_dim=128，mma_tiler=128×128，mask=RESIDUAL_MASK，ex2_emulation=false，skip_correction=true，tma_store=true | 8 · `3x25x5/512x1x1/1x1x1` | 66,039（65,545–66,292） | 1,884,328 |
| <a id="fif-fmha-fp8-c06"></a>FIF-FMHA-FP8-C06 | B=3, S=1408, Hkv=3, 每KV头的Q头数=3, D=128，e4m3，SQ=1408, SK=1408，entry_family=fi_fmha_prefill，head_dim=128，mma_tiler=128×128，mask=RESIDUAL_MASK，ex2_emulation=false，skip_correction=true，tma_store=true，qkv_dtype=float8_e4m3fn | 14 · `6x9x3/512x1x1/1x1x1` | 53,964（53,882–54,186） | 1,927,228 |

<a id="cases-8"></a>

## gqa_decode

这一组共同取 cta_group=1

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-gqa-dec-c05"></a>FIF-GQA-DEC-C05 | B=4, Q长=1, Hq=128, Hkv=8, D=128, 登记末轴=0，bf16，SK=5376，cluster=1x1x1，sms=1，entry_family=fi_gqa_decode，登记 kv_splits=1，登记 reduction=none，实际 kv_splits=None、reduction=auto，paged=false，seq_k=5376 | 13 · `9x1x32/512x1x1/1x1x1` | 31,724（31,399–32,014） | 1,926,526 |
| <a id="fif-gqa-dec-c06"></a>FIF-GQA-DEC-C06 | B=4, Q长=1, Hq=128, Hkv=8, D=128, 登记末轴=0，bf16，SK=8192，cluster=1x1x1，sms=1，entry_family=fi_gqa_decode，登记 kv_splits=1，登记 reduction=none，实际 kv_splits=None、reduction=auto，paged=false，seq_k=8192 | 13 · `9x1x32/512x1x1/1x1x1` | 42,830（42,622–43,773） | 1,915,355 |
| <a id="fif-gqa-dec-r05"></a>FIF-GQA-DEC-R05 | B=4, Q长=1, Hq=128, Hkv=8, D=128, 登记末轴=0，bf16，SK=1792，cluster=1x1x1，sms=1，entry_family=fi_gqa_decode，登记 kv_splits=1，登记 reduction=none，实际 kv_splits=None、reduction=auto，paged=false，seq_k=1792 | 13 · `7x1x32/512x1x1/1x1x1` | 18,181（18,090–18,181） | 1,958,253 |
| <a id="fif-gqa-paged-c05"></a>FIF-GQA-PAGED-C05 | B=4, Q长=1, Hq=128, Hkv=8, D=128, 登记末轴=0，bf16，SK=5120，cluster=2x1x1，sms=2，entry_family=fi_gqa_decode_paged，登记 kv_splits=2，登记 reduction=atomic，实际 kv_splits=None、reduction=auto，paged=true，page=64，seq_k=5120 | 13 · `9x1x32/384x1x1/1x1x1` | 31,783（31,671–32,951） | 1,929,427 |
| <a id="fif-gqa-paged-r05"></a>FIF-GQA-PAGED-R05 | B=4, Q长=1, Hq=128, Hkv=8, D=128, 登记末轴=0，bf16，SK=1792，cluster=2x1x1，sms=2，entry_family=fi_gqa_decode_paged，登记 kv_splits=2，登记 reduction=atomic，实际 kv_splits=None、reduction=auto，paged=true，page=64，seq_k=1792 | 13 · `7x1x32/384x1x1/1x1x1` | 19,402（19,223–19,448） | 1,961,495 |

<a id="cases-9"></a>

## grouped_moe

这一组共同取 cta_group=1，cluster=1x1x1，sms=1，entry_family=fi_grouped_masked

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-grp-msk-nvf4-c03"></a>FIF-GRP-MSK-NVF4-C03 | groups=3, M=3149, N=3152, K=128，nvfp4，登记 groups=4，tile_m=128，cluster=1×1，ab_dtype=float4_e2m1fn，sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 25,807（25,548–25,938） | 1,926,523 |
| <a id="fif-grp-msk-nvf4-r01"></a>FIF-GRP-MSK-NVF4-R01 | groups=3, M=3850, N=3856, K=1024，nvfp4，登记 groups=4，tile_m=128，cluster=1×1，ab_dtype=float4_e2m1fn，sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 55,752（55,730–56,230） | 1,863,130 |
| <a id="fif-grp-msk-nvf4-r03"></a>FIF-GRP-MSK-NVF4-R03 | groups=2, M=2425, N=2432, K=1024，nvfp4，登记 groups=4，tile_m=128，cluster=1×1，ab_dtype=float4_e2m1fn，sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 18,283（17,791–18,334） | 1,920,875 |
| <a id="fif-grp-msk-nvf4-r05"></a>FIF-GRP-MSK-NVF4-R05 | groups=3, M=3850, N=3856, K=128，nvfp4，登记 groups=4，tile_m=128，cluster=1×1，ab_dtype=float4_e2m1fn，sf_vec_size=16 | 11 · `1x1x148/192x1x1/1x1x1` | 37,559（37,530–37,654） | 1,912,986 |

<a id="cases-10"></a>

## mla_decode

这一组共同取 cta_group=2，cluster=2x1x1，sms=2，entry_family=fi_mla_decode

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-mla-fp16-c02"></a>FIF-MLA-FP16-C02 | 登记 shape=128×1×128×576×512×64，bf16，实际 B=74, SQ=1, SK=1280, H=128, Dqk=576，heads=128，latent=512，rope=64，seq_k=1280，page=64，batch=74 | 7 · `148x1x1/384x1x1/2x1x1` | 52,751（52,413–53,143） | 1,843,900 |
| <a id="fif-mla-fp16-c03"></a>FIF-MLA-FP16-C03 | 登记 shape=128×1×128×576×512×64，bf16，实际 B=78, SQ=1, SK=256, H=128, Dqk=576，heads=128，latent=512，rope=64，seq_k=256，page=64，batch=78 | 7 · `148x1x1/384x1x1/2x1x1` | 38,089（37,369–38,180） | 1,929,425 |
| <a id="fif-mla-fp16-c06"></a>FIF-MLA-FP16-C06 | 登记 shape=128×1×128×576×512×64，bf16，实际 B=126, SQ=1, SK=512, H=128, Dqk=576，heads=128，latent=512，rope=64，seq_k=512，page=64，batch=126 | 7 · `148x1x1/384x1x1/2x1x1` | 53,127（52,401–53,284） | 1,874,689 |
| <a id="fif-mla-fp8-c03"></a>FIF-MLA-FP8-C03 | 登记 shape=128×1×128×576×256×64，e4m3，实际 B=76, SQ=1, SK=256, H=128, Dqk=576，heads=128，latent=512，rope=64，seq_k=256，page=64，batch=76 | 11 · `148x1x1/512x1x1/2x1x1` | 29,201（29,119–29,390） | 1,962,026 |
| <a id="fif-mla-fp8-c05"></a>FIF-MLA-FP8-C05 | 登记 shape=128×1×128×576×256×64，e4m3，实际 B=128, SQ=1, SK=256, H=128, Dqk=576，heads=128，latent=512，rope=64，seq_k=256，page=64，batch=128 | 11 · `148x1x1/512x1x1/2x1x1` | 29,796（29,736–31,296） | 1,933,405 |

<a id="cases-11"></a>

## norm_quant

这一组共同取 cta_group=1，cluster=1x1x1，sms=1，entry_family=fi_rmsnorm_fp4quant

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="fif-rmsnorm-c01"></a>FIF-RMSNORM-C01 | rows=44889, hidden=128，nvfp4，sf_vec_size=16 | 9 · `5612x1x1/128x1x1/0x0x0` | 13,794（13,758–13,865） | 2,008,543 |
| <a id="fif-rmsnorm-c02"></a>FIF-RMSNORM-C02 | rows=60409, hidden=128，nvfp4，sf_vec_size=16 | 9 · `7552x1x1/128x1x1/0x0x0` | 17,066（17,014–17,135） | 2,001,904 |
| <a id="fif-rmsnorm-c03"></a>FIF-RMSNORM-C03 | rows=65536, hidden=128，nvfp4，sf_vec_size=16 | 9 · `8192x1x1/128x1x1/0x0x0` | 19,684（19,601–19,868） | 2,012,722 |
| <a id="fif-rmsnorm-c09"></a>FIF-RMSNORM-C09 | rows=23943, hidden=4096，nvfp4，sf_vec_size=16 | 9 · `11972x1x1/128x1x1/0x0x0` | 124,255（122,689–125,527） | 2,001,669 |

<a id="cases-12"></a>

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
| --- | --- | --- | --- | --- | --- |
| `FIF-CLASSIC-APPLY-ROPE-P01` | 9 | 8 | False | False | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

<a id="suite-inputs"></a>

## 形状轴、默认参数与测量器

形状的轴随入口改变；在 FMHA 中有效 Q 头数为 Hkv×每 KV 头的 Q 头数，mma_tiler、mask、ex2_emulation、skip_correction、tma_store 是独立的构造选项。GQA 的 SK 单取 seq_k，缺省 512；full 模式若未指定 single_cluster，传给 plan 的 kv_splits=None、reduction=auto，登记请求另列。MLA decode 以参数 batch（缺省 1）、heads 和 latent+rope 构造 Q，q_len 固定为 1，KV 按 seq_k 分页。FP16-C02 的登记首轴为 128，实际 batch=74、Q 形状 (74,1,128,576)。

## 相关条目

[参考 active.max 的实际测窗和序号](E40009-active-cycles-case-identity.md) · [选择 kernel、范围与重放方式](../2025.4.0.0/E40003-range-replay-and-kernel-filters.md)
