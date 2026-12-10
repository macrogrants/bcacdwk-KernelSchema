# B300 triton · 同一工作负载的活跃周期

此处仅记录作者的 GPU 参考计量。保留实际 shape 和输入签名，以便在同一计量窗口比较；这组前端不作为 Programming 的实现或教程。

本页按 [工况 manifest](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/cases_triton.json) 的实际数值和原参考 ordinal 对齐。计数口径与原环境见 [active.max 的计量条件](../2025.4.0.0/b300-bf16-gemm.md#active-cycles)。

## gluon_attention

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-gluon-attention-forward-p01"></a> [TRF-GLUON-ATTENTION-FORWARD-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L452) | fp16 4×48×1024×128，causal=False, use_tmem_red=False | 6 · `148x1x1/512x1x1/0x0x0` | 178,971（178,789–179,035） | 1,827,060 |
| <a id="trf-gluon-attention-forward-s01"></a> [TRF-GLUON-ATTENTION-FORWARD-S01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L453) | fp16 3×48×768×64，causal=False, use_tmem_red=False | 6 · `148x1x1/512x1x1/0x0x0` | 62,936（62,800–63,060） | 1,878,728 |
| <a id="trf-gluon-attention-forward-s04"></a> [TRF-GLUON-ATTENTION-FORWARD-S04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L454) | fp16 3×48×768×128，causal=False, use_tmem_red=False | 6 · `148x1x1/512x1x1/0x0x0` | 79,179（79,078–79,234） | 1,831,466 |

## gluon_matmul

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-gluon07-persistent-r05"></a> [TRF-GLUON07-PERSISTENT-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L455) | fp16 4608×4608×128，num_buffers=3 | 5 · `148x1x1/128x1x1/0x0x0` | 31,838（31,532–31,869） | 1,928,778 |
| <a id="trf-gluon08-warp-specialized-c04"></a> [TRF-GLUON08-WARP-SPECIALIZED-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L456) | fp16 4736×4608×256，num_buffers=3 | 5 · `148x1x1/256x1x1/0x0x0` | 28,319（28,284–28,856） | 1,904,720 |
| <a id="trf-gluon09-gather-scatter-r05"></a> [TRF-GLUON09-GATHER-SCATTER-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L457) | bfloat16 4608×4608×64，num_buffers=3 | 15 · `148x1x1/128x1x1/0x0x0` | 36,813（36,794–37,535） | 1,928,446 |
| <a id="trf-gluon10-matmul-accumulate-r05"></a> [TRF-GLUON10-MATMUL-ACCUMULATE-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L458) | fp16 4608×4608×128，num_buffers=3 | 6 · `148x1x1/256x1x1/0x0x0` | 54,525（54,490–55,287） | 1,890,370 |
| <a id="trf-gluon11-mma-scaled-p01"></a> [TRF-GLUON11-MMA-SCALED-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L459) | nvfp4 4096×4096×4096 | 180 · `148x1x1/256x1x1/0x0x0` | 59,645（59,498–60,199） | 1,853,423 |

## triton_kernels_moe

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tk-compaction-p01"></a> [TRF-TK-COMPACTION-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L460) | bfloat16 32768×64 | 33 · `32768x1x1/128x1x1/0x0x0` | 36,713（36,333–36,891） | 2,024,289 |
| <a id="trf-tk-reduce-r03"></a> [TRF-TK-REDUCE-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L461) | float32 8×1024×640 | 4 · `32x5x1/128x1x1/0x0x0` | 34,385（33,863–34,450） | 2,023,917 |
| <a id="trf-tk-swiglu-p01"></a> [TRF-TK-SWIGLU-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L462) | bfloat16 4096×8192 | 4 · `1184x1x1/128x1x1/0x0x0` | 30,075（29,861–30,259） | 1,986,441 |
| <a id="trf-tk-topk-p01"></a> [TRF-TK-TOPK-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L463) | float32 8192×128 | 16 · `256x1x1/128x1x1/0x0x0` | 18,968（18,888–19,034） | 2,019,531 |
| <a id="trf-tk-topk-r03"></a> [TRF-TK-TOPK-R03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L464) | float32 6465×96 | 16 · `203x1x1/128x1x1/0x0x0` | 15,620（15,493–15,640） | 2,015,460 |

## elementwise_misc

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-asin-p01"></a> [TRF-TUT-ASIN-P01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L465) | fp32 16777216 | 4 · `16384x1x1/128x1x1/0x0x0` | 30,656（30,639–30,883） | 1,975,282 |
| <a id="trf-tut-pdl-add-c05"></a> [TRF-TUT-PDL-ADD-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L491) | fp32 13777920 | 5 · `13455x1x1/128x1x1/0x0x0` | 37,950（37,630–38,157） | 2,000,200 |
| <a id="trf-tut-seeded-dropout-c05"></a> [TRF-TUT-SEEDED-DROPOUT-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L497) | fp32 6454272 | 8 · `6303x1x1/128x1x1/0x0x0` | 37,217（37,210–37,248） | 1,999,691 |
| <a id="trf-tut-vecadd-d02"></a> [TRF-TUT-VECADD-D02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L500) | fp32 6648832 | 5 · `6493x1x1/128x1x1/0x0x0` | 18,622（18,602–18,816） | 1,987,207 |
| <a id="trf-tut-vecadd-d05"></a> [TRF-TUT-VECADD-D05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L501) | fp32 14217216 | 5 · `13884x1x1/128x1x1/0x0x0` | 39,445（39,380–39,544） | 1,984,362 |

## attention_bwd

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-attn-bwd-fp16-r02"></a> [TRF-TUT-ATTN-BWD-FP16-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L466) | fp16 2×32×768×64，causal=False | 35 · `6x1x64/128x1x1/0x0x0` | 140,030（138,023–144,371） | 1,891,645 |

## attention_fwd

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-attn-fwd-fp16-causal-c05"></a> [TRF-TUT-ATTN-FWD-FP16-CAUSAL-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L467) | fp16 2×32×640×64，causal=True | 16 · `10x64x1/128x1x1/0x0x0` | 36,732（36,522–36,962） | 1,921,986 |
| <a id="trf-tut-attn-fwd-fp16-causal-ws-c05"></a> [TRF-TUT-ATTN-FWD-FP16-CAUSAL-WS-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L468) | fp16 3×32×640×64，causal=True | 16 · `5x96x1/384x1x1/0x0x0` | 48,635（48,463–48,758） | 1,916,636 |
| <a id="trf-tut-attn-fwd-fp16-noncausal-c06"></a> [TRF-TUT-ATTN-FWD-FP16-NONCAUSAL-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L469) | fp16 3×32×640×64，causal=False | 12 · `5x96x1/128x1x1/0x0x0` | 47,457（47,170–47,646） | 1,894,450 |
| <a id="trf-tut-attn-fwd-fp16-noncausal-ws-c06"></a> [TRF-TUT-ATTN-FWD-FP16-NONCAUSAL-WS-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L470) | fp16 3×32×640×64，causal=False | 12 · `5x96x1/384x1x1/0x0x0` | 47,432（47,231–47,435） | 1,895,468 |
| <a id="trf-tut-attn-fwd-fp8-1c-c05"></a> [TRF-TUT-ATTN-FWD-FP8-1C-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L471) | fp8 3×32×640×64，causal=False | 18 · `5x96x1/128x1x1/0x0x0` | 41,736（41,734–41,892） | 1,921,735 |

## matmul_blockscaled

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-blockscaled-mxfp4-r01"></a> [TRF-TUT-BLOCKSCALED-MXFP4-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L472) | fp16 3584×3584×3328 | 235 · `392x1x1/128x1x1/0x0x0` | 44,639（44,607–44,918） | 1,864,183 |
| <a id="trf-tut-blockscaled-mxfp4-r05"></a> [TRF-TUT-BLOCKSCALED-MXFP4-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L473) | fp16 3584×3584×768 | 235 · `392x1x1/128x1x1/0x0x0` | 26,024（25,753–26,216） | 1,934,922 |
| <a id="trf-tut-blockscaled-mxfp8-c04"></a> [TRF-TUT-BLOCKSCALED-MXFP8-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L474) | fp16 3328×3328×1024 | 233 · `338x1x1/128x1x1/0x0x0` | 35,312（34,780–35,544） | 1,893,292 |
| <a id="trf-tut-blockscaled-nvfp4-c03"></a> [TRF-TUT-BLOCKSCALED-NVFP4-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L475) | fp16 2560×2560×1792 | 173 · `200x1x1/128x1x1/0x0x0` | 23,264（22,781–23,699） | 1,925,795 |
| <a id="trf-tut-blockscaled-nvfp4-r01"></a> [TRF-TUT-BLOCKSCALED-NVFP4-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L476) | fp16 3584×3584×3072 | 173 · `392x1x1/128x1x1/0x0x0` | 44,135（44,054–44,772） | 1,867,367 |

## grouped_gemm

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-group-gemm-ptr-c01"></a> [TRF-TUT-GROUP-GEMM-PTR-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L477) | fp16 768×384×256×128 | 19 · `148x1x1/128x1x1/0x0x0` | 16,760（16,317–16,980） | 1,981,735 |
| <a id="trf-tut-group-gemm-ptr-c03"></a> [TRF-TUT-GROUP-GEMM-PTR-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L478) | fp16 1280×640×256×128 | 19 · `148x1x1/128x1x1/0x0x0` | 24,984（24,817–25,017） | 1,935,976 |
| <a id="trf-tut-group-gemm-ptr-r02"></a> [TRF-TUT-GROUP-GEMM-PTR-R02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L479) | fp16 1792×1024×384×256 | 19 · `148x1x1/128x1x1/0x0x0` | 54,931（54,666–55,375） | 1,903,912 |
| <a id="trf-tut-group-gemm-tma-c01"></a> [TRF-TUT-GROUP-GEMM-TMA-C01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L480) | fp16 896×512×128×128 | 19 · `148x1x1/128x1x1/0x0x0` | 19,147（19,008–19,584） | 1,998,892 |
| <a id="trf-tut-group-gemm-tma-r01"></a> [TRF-TUT-GROUP-GEMM-TMA-R01](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L481) | fp16 1024×640×256×256 | 19 · `148x1x1/256x1x1/0x0x0` | 21,137（21,007–21,270） | 1,982,654 |

## norm_softmax

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-layernorm-bwd-c05"></a> [TRF-TUT-LAYERNORM-BWD-C05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L482) | fp16 492×8192 | 29 · `492x1x1/256x1x1/0x0x0` | 39,467（36,697–40,225） | 2,021,475 |
| <a id="trf-tut-layernorm-fwd-c02"></a> [TRF-TUT-LAYERNORM-FWD-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L483) | fp16 512×14208 | 6 · `512x1x1/256x1x1/0x0x0` | 22,561（22,132–22,766） | 2,004,080 |
| <a id="trf-tut-layernorm-fwd-p05"></a> [TRF-TUT-LAYERNORM-FWD-P05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L484) | fp16 4096×4096 | 6 · `4096x1x1/256x1x1/0x0x0` | 36,131（35,895–36,219） | 1,996,261 |
| <a id="trf-tut-softmax-c02"></a> [TRF-TUT-SOFTMAX-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L498) | fp16 6272×1792 | 4 · `1332x1x1/256x1x1/0x0x0` | 26,342（26,071–26,408） | 1,999,956 |
| <a id="trf-tut-softmax-c04"></a> [TRF-TUT-SOFTMAX-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L499) | fp16 11520×1792 | 4 · `1332x1x1/256x1x1/0x0x0` | 44,797（44,772–45,207） | 2,010,191 |

## matmul_tutorial

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-matmul-fp16-c02"></a> [TRF-TUT-MATMUL-FP16-C02](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L485) | fp16 2304×2304×896 | 5 · `324x1x1/128x1x1/0x0x0` | 28,797（28,560–28,973） | 1,891,433 |
| <a id="trf-tut-matmul-fp16-c04"></a> [TRF-TUT-MATMUL-FP16-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L486) | fp16 2304×2304×1536 | 5 · `324x1x1/128x1x1/0x0x0` | 40,768（40,568–41,312） | 1,841,534 |
| <a id="trf-tut-matmul-fp16-c06"></a> [TRF-TUT-MATMUL-FP16-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L487) | fp16 2688×2688×2048 | 5 · `441x1x1/128x1x1/0x0x0` | 50,324（50,216–50,836） | 1,796,326 |
| <a id="trf-tut-matmul-fp8-c03"></a> [TRF-TUT-MATMUL-FP8-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L488) | fp8 2432×2432×2048 | 9 · `190x1x1/256x1x1/0x0x0` | 39,850（38,918–39,955） | 1,891,149 |
| <a id="trf-tut-matmul-fp8-c04"></a> [TRF-TUT-MATMUL-FP8-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L489) | fp8 2944×2944×2048 | 9 · `276x1x1/256x1x1/0x0x0` | 39,725（39,699–39,746） | 1,863,194 |
| <a id="trf-tut-matmul-fp8-c06"></a> [TRF-TUT-MATMUL-FP8-C06](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L490) | fp8 2688×2688×4096 | 9 · `231x1x1/256x1x1/0x0x0` | 64,059（63,865–65,405） | 1,837,099 |

## matmul_persistent

| 作者 case · 原参考行 | 计算输入/差异参数 | ordinal · grid/block/cluster | active cycles 中位（范围） | SM 时钟 kHz |
|---|---|---|---|---|
| <a id="trf-tut-persist-descriptor-persistent-r05"></a> [TRF-TUT-PERSIST-DESCRIPTOR-PERSISTENT-R05](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L492) | fp16 4608×4608×256 | 5 · `148x1x1/128x1x1/0x0x0` | 36,898（36,827–36,906） | 1,910,424 |
| <a id="trf-tut-persist-naive-c04"></a> [TRF-TUT-PERSIST-NAIVE-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L493) | fp16 2304×2304×1664 | 5 · `162x1x1/128x1x1/0x0x0` | 47,306（47,022–47,763） | 1,835,062 |
| <a id="trf-tut-persist-persistent-c03"></a> [TRF-TUT-PERSIST-PERSISTENT-C03](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L494) | fp16 2304×2304×512 | 5 · `148x1x1/256x1x1/0x0x0` | 42,149（41,574–42,896） | 1,937,886 |
| <a id="trf-tut-persist-tma-c04"></a> [TRF-TUT-PERSIST-TMA-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L495) | fp16 2304×2304×1792 | 5 · `162x1x1/128x1x1/0x0x0` | 44,538（44,383–44,888） | 1,838,069 |
| <a id="trf-tut-persist-ws-c04"></a> [TRF-TUT-PERSIST-WS-C04](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv#L496) | fp16 2560×2560×1792 | 5 · `148x1x1/256x1x1/0x0x0` | 40,969（40,590–41,240） | 1,841,817 |

[返回B300 triton 专题](../2025.4.0.0/b300-bf16-gemm.md#active-cycles) · [GPU Wiki 目录](../../../../README.md)
