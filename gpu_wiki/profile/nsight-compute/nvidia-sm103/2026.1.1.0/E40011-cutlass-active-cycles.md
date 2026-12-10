# E40011　CUTLASS GEMM、分组与卷积周期

按 GEMM/分组/卷积及精度筛选后，再核 tile、cluster 与实选 ordinal。CUF-DSL-BS-SM103-C04 的 active.max 为 32,772 / 33,190 / 33,219 周期（min/median/max）。多次启动的初始化、split-K 归并与主乘法是不同工作；同名 trace 的 launch 序号也可能变化。

CycleScope 的 B300 SXM6 AC 参考，NCU 2026.1.1.0。每次取所有 SM 的 active cycles 最大值，三个重复报告中位与范围。grid/block/cluster 的三元组照采集保留，时钟以 kHz 给出。逐案 Session 未提供。

[CycleScope 作者与数据许可](CycleScope-LICENSE.txt)

<a id="cases-1"></a>

## dense_f16bf16

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c70-f16-c03"></a>CUF-C70-F16-C03 | f16，实现=70_blackwell_fp16_gemm_sc，m=1664，n=1664，k=1152，l=1，iterations=3 | 8 · `14x14x1/256x1x1/2x2x1` | 19,797（19,388–19,830） | 1,946,828 |
| <a id="cuf-c70-f16-c06"></a>CUF-C70-F16-C06 | f16，实现=70_blackwell_fp16_gemm_sc，m=2304，n=2304，k=2304，l=1，iterations=3 | 8 · `18x18x1/256x1x1/2x2x1` | 40,575（40,403–41,541） | 1,885,235 |
| <a id="cuf-dsl-dense-f16-2cta-c02"></a>CUF-DSL-DENSE-F16-2CTA-C02 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=256,128，mnkl=1920,1920,832,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1，use_2cta_instrs=true | 4 · `16x15x1/128x1x1/2x1x1` | 19,872（19,595–19,924） | 1,931,842 |
| <a id="cuf-dsl-dense-f16-2cta-c04"></a>CUF-DSL-DENSE-F16-2CTA-C04 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=256,128，mnkl=2688,2688,832,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1，use_2cta_instrs=true | 4 · `22x21x1/128x1x1/2x1x1` | 37,487（37,280–37,630） | 1,922,068 |
| <a id="cuf-dsl-dense-f16-c02"></a>CUF-DSL-DENSE-F16-C02 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=1664,1664,1088,1，iterations=1，warmup_iterations=3，use_tma_store=true | 4 · `13x13x1/128x1x1/1x1x1` | 22,181（21,855–22,183） | 1,934,665 |
| <a id="cuf-dsl-dense-f16-c04"></a>CUF-DSL-DENSE-F16-C04 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=3072,3072,512,1，iterations=1，warmup_iterations=3，use_tma_store=true | 4 · `24x24x1/128x1x1/1x1x1` | 30,833（30,527–31,127） | 1,921,897 |
| <a id="cuf-dsl-dense-f16-cluster2-c02"></a>CUF-DSL-DENSE-F16-CLUSTER2-C02 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=1792,1792,512,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1 | 4 · `14x14x1/128x1x1/2x1x1` | 16,077（16,073–16,560） | 1,958,212 |
| <a id="cuf-dsl-dense-f16-cluster2-r05"></a>CUF-DSL-DENSE-F16-CLUSTER2-R05 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=2688,2688,448,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1 | 4 · `22x21x1/128x1x1/2x1x1` | 29,397（29,320–29,465） | 1,936,460 |

<a id="cases-2"></a>

## dense_tf32_fp8

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c70-fp8-c06"></a>CUF-C70-FP8-C06 | f16，实现=70_blackwell_fp8_gemm_sc，m=2048，n=2048，k=2752，l=1，iterations=3 | 3 · `16x16x1/256x1x1/2x2x1` | 35,504（35,358–35,940） | 1,893,252 |
| <a id="cuf-dsl-dense-e4m3-2cta-r05"></a>CUF-DSL-DENSE-E4M3-2CTA-R05 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float8E4M3FN，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=256,128，mnkl=3200,3200,640,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1，use_2cta_instrs=true | 8 · `26x25x1/128x1x1/2x1x1` | 36,304（36,184–36,476） | 1,925,181 |
| <a id="cuf-dsl-dense-e4m3-c05"></a>CUF-DSL-DENSE-E4M3-C05 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float8E4M3FN，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=3456,3456,640,1，iterations=1，warmup_iterations=3，use_tma_store=true | 8 · `27x27x1/128x1x1/1x1x1` | 33,517（32,866–33,708） | 1,924,508 |
| <a id="cuf-dsl-dense-e4m3-cluster2-c04"></a>CUF-DSL-DENSE-E4M3-CLUSTER2-C04 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float8E4M3FN，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=3200,3200,704,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1 | 8 · `26x25x1/128x1x1/2x1x1` | 35,918（35,637–36,409） | 1,914,579 |
| <a id="cuf-dsl-dense-e5m2-r05"></a>CUF-DSL-DENSE-E5M2-R05 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=Float8E5M2，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=3200,3200,576,1，iterations=1，warmup_iterations=3，use_tma_store=true | 8 · `25x25x1/128x1x1/1x1x1` | 34,801（34,741–34,964） | 1,923,843 |
| <a id="cuf-dsl-dense-tf32-2cta-c05"></a>CUF-DSL-DENSE-TF32-2CTA-C05 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=TFloat32，c_dtype=Float32，acc_dtype=Float32，mma_tiler_mn=256,128，mnkl=2816,2816,384,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1，use_2cta_instrs=true | 4 · `22x22x1/128x1x1/2x1x1` | 42,679（42,590–42,944） | 1,918,341 |
| <a id="cuf-dsl-dense-tf32-c03"></a>CUF-DSL-DENSE-TF32-C03 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=TFloat32，c_dtype=Float32，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=1664,1664,704,1，iterations=1，warmup_iterations=3，use_tma_store=true | 4 · `13x13x1/128x1x1/1x1x1` | 31,953（31,750–32,039） | 1,923,951 |
| <a id="cuf-dsl-dense-tf32-cluster2-c05"></a>CUF-DSL-DENSE-TF32-CLUSTER2-C05 | 登记 f16，DSL 实现=稠密 GEMM，ab_dtype=TFloat32，c_dtype=Float32，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=2816,2816,320,1，iterations=1，warmup_iterations=3，use_tma_store=true，cluster_shape_mn=2,1 | 4 · `22x22x1/128x1x1/2x1x1` | 41,943（41,798–42,140） | 1,926,275 |

<a id="cases-3"></a>

## blockscaled_narrow

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c72a-nvf4-c05"></a>CUF-C72A-NVF4-C05 | f16，实现=72a_blackwell_nvfp4_bf16_gemm，m=4736，n=4736，k=832，l=1，iterations=3 | 3 · `10x76x1/256x1x1/2x4x1` | 43,404（42,860–43,457） | 1,922,847 |
| <a id="cuf-c72b-nvf4-c04"></a>CUF-C72B-NVF4-C04 | f16，实现=72b_blackwell_nvfp4_nvfp4_gemm，m=4224，n=4224，k=832，l=1，iterations=3 | 3 · `33x33x1/256x1x1/0x0x0` | 35,153（34,882–35,464） | 1,922,799 |
| <a id="cuf-c72c-mxf8-r05"></a>CUF-C72C-MXF8-R05 | f16，实现=72c_blackwell_mixed_mxfp8_bf16_gemm，m=2432，n=2432，k=128，l=1，iterations=3 | 3 · `6x40x1/256x1x1/2x4x1` | 16,528（16,486–16,531） | 1,968,926 |
| <a id="cuf-dsl-bs-amax-r05"></a>CUF-DSL-BS-AMAX-R05 | 登记 f16，DSL 实现=带 amax 的持久 block-scaled GEMM，ab_dtype=Float4E2M1FN，sf_dtype=Float8E4M3FN，sf_vec_size=16，c_dtype=Float16，mma_tiler_mn=128,128，mnkl=4608,4608,576,1，warmup_iterations=3，iterations=1 | 17 · `1x1x148/192x1x1/1x1x1` | 28,299（28,221–28,416） | 1,915,129 |
| <a id="cuf-dsl-bs-grp-c04"></a>CUF-DSL-BS-GRP-C04 | 登记 f16，DSL 实现=分组 block-scaled GEMM，num_groups=1，problem_sizes_mnkl=(4352,4352,576,1)，mma_tiler_mn=128,128，a_dtype=Float4E2M1FN，b_dtype=Float4E2M1FN，sf_dtype=Float8E8M0FNU，sf_vec_size=16，c_dtype=Float16，iterations=1，warmup_iterations=3 | 25 · `1x1x148/224x1x1/1x1x1` | 31,504（31,204–31,787） | 1,930,925 |
| <a id="cuf-dsl-bs-mxf8-v32-c04"></a>CUF-DSL-BS-MXF8-V32-C04 | 登记 f16，DSL 实现=持久 block-scaled GEMM，a_dtype=Float8E4M3FN，b_dtype=Float8E4M3FN，sf_dtype=Float8E8M0FNU，sf_vec_size=32，c_dtype=Float16，mma_tiler_mn=128,128，mnkl=4736,4736,448,1，iterations=1，warmup_iterations=3 | 29 · `1x1x148/192x1x1/1x1x1` | 33,323（33,109–33,367） | 1,898,110 |
| <a id="cuf-dsl-bs-nvf4-v16-r05"></a>CUF-DSL-BS-NVF4-V16-R05 | 登记 f16，DSL 实现=持久 block-scaled GEMM，a_dtype=Float4E2M1FN，b_dtype=Float4E2M1FN，sf_dtype=Float8E4M3FN，sf_vec_size=16，c_dtype=Float16，mma_tiler_mn=128,128，mnkl=4608,4608,576,1，iterations=1，warmup_iterations=3 | 25 · `1x1x148/192x1x1/1x1x1` | 28,202（28,048–28,325） | 1,908,533 |
| <a id="cuf-dsl-bs-sm103-c04"></a>CUF-DSL-BS-SM103-C04 | 登记 f16，DSL 实现=SM103 持久 block-scaled GEMM，ab_dtype=Float4E2M1FN，sf_dtype=Float8E4M3FN，sf_vec_size=16，c_dtype=Float16，mma_tiler_mn=128,128，mnkl=5120,5120,448,1，iterations=1，warmup_iterations=3，use_tma_store=true | 17 · `2x4x15/224x1x1/2x4x1` | 33,190（32,772–33,219） | 1,923,304 |

<a id="cases-4"></a>

## streamk_splitk

这一组共同取 实现=74_blackwell_gemm_streamk_sc，iterations=3

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c74-heuristic-c03"></a>CUF-C74-HEURISTIC-C03 | f16，m=1664，n=1664，k=192，decomposition=Heuristic | 8 · `14x13x1/256x1x1/2x1x1` | 42,050（41,674–48,498） | 1,991,110 |
| <a id="cuf-c74-heuristic-c06"></a>CUF-C74-HEURISTIC-C06 | f16，m=1792，n=1792，k=1152，decomposition=Heuristic | 8 · `148x1x1/256x1x1/2x1x1` | 52,184（51,939–52,743） | 1,956,942 |
| <a id="cuf-c74-heuristic-r05"></a>CUF-C74-HEURISTIC-R05 | f16，m=2688，n=2688，k=512，decomposition=Heuristic | 8 · `22x21x1/256x1x1/2x1x1` | 59,059（58,269–59,461） | 1,963,617 |
| <a id="cuf-c74-splitk-c06"></a>CUF-C74-SPLITK-C06 | f16，m=1280，n=1280，k=960，decomposition=SplitK，splits=2 | 8 · `10x10x2/256x1x1/2x1x1` | 63,897（63,413–64,137） | 1,993,230 |
| <a id="cuf-c74-splitk-c07"></a>CUF-C74-SPLITK-C07 | f16，m=1408，n=1408，k=3712，decomposition=SplitK，splits=2 | 8 · `12x11x2/256x1x1/2x1x1` | 71,150（70,713–71,719） | 1,944,583 |
| <a id="cuf-c74-streamk-c01"></a>CUF-C74-STREAMK-C01 | f16，m=1280，n=1280，k=64，decomposition=StreamK | 8 · `10x10x1/256x1x1/2x1x1` | 32,792（31,614–32,877） | 1,988,975 |
| <a id="cuf-c74-streamk-c06"></a>CUF-C74-STREAMK-C06 | f16，m=1536，n=1536，k=2112，decomposition=StreamK | 8 · `148x1x1/256x1x1/2x1x1` | 41,752（41,382–42,172） | 1,925,166 |
| <a id="cuf-c74-streamk-r05"></a>CUF-C74-STREAMK-R05 | f16，m=2688，n=2688，k=448，decomposition=StreamK | 8 · `22x21x1/256x1x1/2x1x1` | 58,946（58,179–59,232） | 1,972,663 |

<a id="cases-5"></a>

## grouped_moe

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c75-grp-bs-r03"></a>CUF-C75-GRP-BS-R03 | f16，实现=75_blackwell_grouped_gemm_block_scaled，m=2304，n=2304，k=256，groups=1，iterations=3 | 7 · `2x74x1/384x1x1/2x1x1` | 44,488（44,199–44,614） | 1,995,118 |
| <a id="cuf-c75-grp-f16-c03"></a>CUF-C75-GRP-F16-C03 | f16，实现=75_blackwell_grouped_gemm，m=2560，n=2560，k=320，groups=1，iterations=3 | 14 · `72x2x1/384x1x1/2x1x1` | 33,779（33,068–34,716） | 1,961,716 |
| <a id="cuf-c75-grp-f16-c06"></a>CUF-C75-GRP-F16-C06 | f16，实现=75_blackwell_grouped_gemm，m=3072，n=3072，k=1408，groups=1，iterations=3 | 8 · `72x2x1/384x1x1/2x1x1` | 41,294（40,017–42,228） | 1,921,456 |
| <a id="cuf-c92-moe-fp4-c04"></a>CUF-C92-MOE-FP4-C04 | f16，实现=92_blackwell_moe_gemm_fp4_regular_sc，m=2432，n=2432，k=384，l=1，iterations=3，no_verif=true | 47 · `20x40x1/320x1x1/4x4x1` | 29,245（29,004–29,572） | 1,950,628 |
| <a id="cuf-c92-moe-reg-c01"></a>CUF-C92-MOE-REG-C01 | f16，实现=92_blackwell_moe_gemm_regular_sc，m=896，n=896，k=320，l=1，iterations=3，no_verif=true | 41 · `16x56x1/320x1x1/4x4x1` | 18,374（18,128–18,377） | 1,979,046 |
| <a id="cuf-c92-moe-reg-c07"></a>CUF-C92-MOE-REG-C07 | f16，实现=92_blackwell_moe_gemm_regular_sc，m=896，n=896，k=2432，l=1，iterations=3，no_verif=true | 41 · `16x56x1/320x1x1/4x4x1` | 59,141（59,091–59,325） | 1,936,509 |
| <a id="cuf-c92-moe-reg-s05"></a>CUF-C92-MOE-REG-S05 | f16，实现=92_blackwell_moe_gemm_regular_sc，m=1664，n=1664，k=128，l=1，iterations=3，no_verif=true | 34 · `16x104x1/384x1x1/4x4x1` | 36,013（35,782–36,078） | 1,947,274 |
| <a id="cuf-dsl-grouped-r05"></a>CUF-DSL-GROUPED-R05 | 登记 f16，DSL 实现=分组 GEMM，num_groups=1，problem_sizes_mnkl=(4608,4608,192,1)，mma_tiler_mn=128,128，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，iterations=1，warmup_iterations=3 | 4 · `1x1x148/224x1x1/1x1x1` | 26,260（25,899–26,498） | 1,935,740 |

<a id="cases-6"></a>

## conv

这一组共同取 iterations=3

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c76-conv-dgrad-r02"></a>CUF-C76-CONV-DGRAD-R02 | f16，实现=76_blackwell_conv_dgrad_sc，n=12，d=1，h=192，w=64，c=128，k=128，t=1，r=1，s=1 | 8 · `1x1152x1/256x1x1/0x0x0` | 32,167（32,161–32,209） | 1,931,583 |
| <a id="cuf-c76-conv-dgrad-r05"></a>CUF-C76-CONV-DGRAD-R05 | f16，实现=76_blackwell_conv_dgrad_sc，n=6，d=1，h=96，w=64，c=32，k=128，t=1，r=1，s=1 | 8 · `1x288x1/256x1x1/0x0x0` | 15,465（15,211–15,878） | 1,976,649 |
| <a id="cuf-c76-conv-fprop-c04"></a>CUF-C76-CONV-FPROP-C04 | f16，实现=76_blackwell_conv_fprop，n=9，d=1，h=152，w=64，c=512，k=128，t=1，r=1，s=1 | 8 · `1x715x1/256x1x1/0x0x0` | 33,851（33,728–34,247） | 1,905,974 |
| <a id="cuf-c76-conv-fprop-r04"></a>CUF-C76-CONV-FPROP-R04 | f16，实现=76_blackwell_conv_fprop，n=6，d=1，h=96，w=64，c=512，k=128，t=1，r=1，s=1 | 8 · `1x304x1/256x1x1/0x0x0` | 22,072（20,879–22,383） | 1,945,733 |
| <a id="cuf-c76-conv-fprop-r05"></a>CUF-C76-CONV-FPROP-R05 | f16，实现=76_blackwell_conv_fprop，n=6，d=1，h=96，w=64，c=32，k=128，t=1，r=1，s=1 | 8 · `1x304x1/256x1x1/0x0x0` | 14,385（14,285–14,611） | 1,974,639 |
| <a id="cuf-c76-conv-wgrad-s01"></a>CUF-C76-CONV-WGRAD-S01 | f16，实现=76_blackwell_conv_wgrad_sc，n=1，d=1，h=64，w=64，c=2048，k=2048，t=1，r=1，s=1 | 8 · `16x16x1/256x1x1/0x0x0` | 55,504（55,396–56,221） | 1,861,859 |
| <a id="cuf-c76-conv-wgrad-s02"></a>CUF-C76-CONV-WGRAD-S02 | f16，实现=76_blackwell_conv_wgrad_sc，n=1，d=1，h=64，w=64，c=4096，k=4096，t=1，r=1，s=1 | 8 · `32x32x1/256x1x1/0x0x0` | 178,497（178,366–180,412） | 1,865,641 |

<a id="cases-7"></a>

## attention

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c77-fmha-bwd-c07"></a>CUF-C77-FMHA-BWD-C07 | f16，实现=77_blackwell_fmha_bwd，q=512，k=512，h=58，b=1，iterations=3，verify=true | 21 · `4x58x1/512x1x1/1x1x1` | 64,023（63,960–64,612） | 1,843,860 |
| <a id="cuf-c77-fmha-fwd-c06"></a>CUF-C77-FMHA-FWD-C06 | f16，实现=77_blackwell_fmha，q=512，k=256，h=51，b=2，iterations=3，verify=true | 6 · `2x51x2/512x1x1/1x1x1` | 62,107（61,985–62,542） | 1,931,656 |
| <a id="cuf-c77-fmha-fwd-persistent-c06"></a>CUF-C77-FMHA-FWD-PERSISTENT-C06 | f16，实现=77_blackwell_fmha，q=256，k=384，h=85，b=3，iterations=3，persistent=true，verify=true | 6 · `148x1x1/512x1x1/1x1x1` | 65,737（65,388–66,205） | 1,909,897 |
| <a id="cuf-c77-mla-individual-r02"></a>CUF-C77-MLA-INDIVIDUAL-R02 | f16，实现=77_blackwell_mla，q=256，k=1920，h=218，b=6，iterations=3，kernel-filter=individual，verify=true | 8 · `2x6x15/256x1x1/2x1x1` | 158,483（158,294–158,778） | 1,997,816 |
| <a id="cuf-c77-mla-persistent-r02"></a>CUF-C77-MLA-PERSISTENT-R02 | f16，实现=77_blackwell_mla，q=256，k=1152，h=256，b=9，iterations=3，kernel-filter=persistent，verify=true | 8 · `148x1x1/256x1x1/2x1x1` | 148,834（147,154–150,994） | 1,998,494 |
| <a id="cuf-dsl-fmha-c06"></a>CUF-DSL-FMHA-C06 | 登记 f16，DSL 实现=FMHA，in_dtype=BFloat16，qk_dtype=BFloat16，pv_dtype=BFloat16，out_dtype=BFloat16，q_shape=2,512,64,128，k_shape=2,640,64,128，iterations=1，warmup_iterations=3 | 13 · `2x64x2/512x1x1/1x1x1` | 47,545（47,484–47,586） | 1,858,253 |
| <a id="cuf-dsl-mla-c10"></a>CUF-DSL-MLA-C10 | 登记 f16，DSL 实现=半精度 MLA decode，batch_size=128，seq_len_q=1，seq_len_k=384，num_heads=128，split_kv=1，warmup_iterations=3，iterations=1 | 4 · `2x128x1/384x1x1/2x1x1` | 53,028（51,716–53,050） | 1,912,245 |

<a id="cases-8"></a>

## mixed_emulated

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c78-bf16x9-c06"></a>CUF-C78-BF16X9-C06 | f16，实现=78_blackwell_emulated_bf16x9_gemm_sc，m=1792，n=1792，k=192，l=1，iterations=3 | 8 · `14x14x1/384x1x1/2x1x1` | 52,178（51,805–53,502） | 1,957,615 |
| <a id="cuf-c78-bf16x9-r05"></a>CUF-C78-BF16X9-R05 | f16，实现=78_blackwell_emulated_bf16x9_gemm_sc，m=1792，n=1792，k=128，l=1，iterations=3 | 8 · `14x14x1/384x1x1/2x1x1` | 45,352（45,181–46,863） | 1,964,545 |
| <a id="cuf-c86-mixed-r02"></a>CUF-C86-MIXED-R02 | f16，实现=86_blackwell_mixed_dtype_gemm_sc，m=4864，n=4864，k=1408，l=1，iterations=3 | 757 · `38x38x1/416x1x1/2x1x1` | 166,883（166,621–166,955） | 1,897,321 |
| <a id="cuf-c86-mixed-r04"></a>CUF-C86-MIXED-R04 | f16，实现=86_blackwell_mixed_dtype_gemm_sc，m=2432，n=2432，k=5632，l=1，iterations=3 | 757 · `20x19x1/416x1x1/2x1x1` | 186,214（185,838–186,254） | 1,890,598 |
| <a id="cuf-dsl-grouped-mixed-r05"></a>CUF-DSL-GROUPED-MIXED-R05 | 登记 f16，DSL 实现=分组混合输入 GEMM，mnkl=4608,4608,128,1，mma_tiler_mnk=128,128,128，a_dtype=Int4，b_dtype=BFloat16，c_dtype=BFloat16，acc_dtype=Float32，scale_granularity_m=1，scale_granularity_k=128，warmup_iterations=3，iterations=1 | 6 · `1x1x148/384x1x1/1x1x1` | 25,154（25,143–25,250） | 1,933,826 |
| <a id="cuf-dsl-mixed-int4-r05"></a>CUF-DSL-MIXED-INT4-R05 | 登记 f16，DSL 实现=混合输入 GEMM，a_dtype=Int4，b_dtype=BFloat16，c_dtype=Float16，acc_dtype=Float32，scale_granularity_m=1，scale_granularity_k=128，mnkl=4608,4608,128,1，mma_tiler_mnk=128,128,128，iterations=1，warmup_iterations=3 | 6 · `1x1x148/384x1x1/1x1x1` | 26,363（26,358–26,505） | 1,931,480 |
| <a id="cuf-dsl-mixed-int4-s03"></a>CUF-DSL-MIXED-INT4-S03 | 登记 f16，DSL 实现=混合输入 GEMM，a_dtype=Int4，b_dtype=BFloat16，c_dtype=Float16，acc_dtype=Float32，scale_granularity_m=1，scale_granularity_k=128，mnkl=2304,2304,512,1，mma_tiler_mnk=128,128,128，iterations=1，warmup_iterations=3 | 6 · `1x1x148/384x1x1/1x1x1` | 22,209（22,004–22,340） | 1,942,955 |

<a id="cases-9"></a>

## blockwise_groupwise

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c81-bw-c02"></a>CUF-C81-BW-C02 | f16，实现=81_blackwell_gemm_blockwise_sc，m=2048，n=2048，k=640，l=1，iterations=3 | 3 · `16x16x1/384x1x1/0x0x0` | 16,894（16,867–17,176） | 1,961,197 |
| <a id="cuf-c81-bw-c04"></a>CUF-C81-BW-C04 | f16，实现=81_blackwell_gemm_blockwise_sc，m=3072，n=3072，k=640，l=1，iterations=3 | 3 · `24x24x1/384x1x1/0x0x0` | 27,872（27,809–28,047） | 1,929,273 |
| <a id="cuf-c81-gw-c03"></a>CUF-C81-GW-C03 | f16，实现=81_blackwell_gemm_groupwise_sc，m=1920，n=1920，k=1280，l=1，iterations=3 | 3 · `16x15x1/384x1x1/2x1x1` | 21,753（21,625–23,133） | 1,943,353 |
| <a id="cuf-c81-gw-c05"></a>CUF-C81-GW-C05 | f16，实现=81_blackwell_gemm_groupwise_sc，m=3712，n=3712，k=640，l=1，iterations=3 | 3 · `30x29x1/384x1x1/2x1x1` | 37,582（37,396–37,972） | 1,911,619 |
| <a id="cuf-dsl-bw-c03"></a>CUF-DSL-BW-C03 | 登记 f16，DSL 实现=分块缩放 GEMM，ab_dtype=Float8E4M3FN，c_dtype=BFloat16，acc_dtype=Float32，scale_dtype=Float32，mnkl=2816,2816,896,1，mma_tiler_mn=128,128，iterations=1，warmup_iterations=3 | 8 · `1x1x148/384x1x1/1x1x1` | 18,899（18,806–18,940） | 1,913,187 |
| <a id="cuf-dsl-bw-c04"></a>CUF-DSL-BW-C04 | 登记 f16，DSL 实现=分块缩放 GEMM，ab_dtype=Float8E4M3FN，c_dtype=BFloat16，acc_dtype=Float32，scale_dtype=Float32，mnkl=4480,4480,448,1，mma_tiler_mn=128,128，iterations=1，warmup_iterations=3 | 8 · `1x1x148/384x1x1/1x1x1` | 31,043（30,736–31,358） | 1,907,977 |
| <a id="cuf-dsl-bw-msk-c03"></a>CUF-DSL-BW-MSK-C03 | 登记 f16，DSL 实现=掩码分组 GEMM，ab_dtype=Float8E4M3FN，c_dtype=BFloat16，acc_dtype=Float32，scale_dtype=Float32，mnkl=4608,4608,2176,1，mma_tiler_mn=128,128，iterations=1，warmup_iterations=3 | 8 · `1x1x148/384x1x1/1x1x1` | 19,697（19,633–20,360） | 1,911,448 |
| <a id="cuf-dsl-bw-msk-r03"></a>CUF-DSL-BW-MSK-R03 | 登记 f16，DSL 实现=掩码分组 GEMM，ab_dtype=Float8E4M3FN，c_dtype=BFloat16，acc_dtype=Float32，scale_dtype=Float32，mnkl=2304,2304,4352,1，mma_tiler_mn=128,128，iterations=1，warmup_iterations=3 | 8 · `1x1x148/384x1x1/1x1x1` | 31,508（30,901–31,712） | 1,867,476 |

<a id="cases-10"></a>

## sparse

这一组共同取 iterations=3

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c83-sparse-c02"></a>CUF-C83-SPARSE-C02 | f16，实现=83_blackwell_sparse_gemm_sc，m=1792，n=1792，k=1344，l=1 | 9 · `14x14x1/256x1x1/2x1x1` | 19,799（19,653–19,931） | 1,946,677 |
| <a id="cuf-c83-sparse-c04"></a>CUF-C83-SPARSE-C04 | f16，实现=83_blackwell_sparse_gemm_sc，m=3328，n=3328，k=640，l=1 | 9 · `26x26x1/256x1x1/2x1x1` | 31,876（31,855–31,912） | 1,922,812 |
| <a id="cuf-c83-sparse-c06"></a>CUF-C83-SPARSE-C06 | f16，实现=83_blackwell_sparse_gemm_sc，m=2816，n=2816，k=2624，l=1 | 9 · `22x22x1/256x1x1/2x1x1` | 52,071（51,845–52,174） | 1,873,884 |
| <a id="cuf-c84a-sparse-c03"></a>CUF-C84A-SPARSE-C03 | f16，实现=84a_blackwell_nvfp4_bf16_sparse_gemm_sc，m=2688，n=2688，k=2048，l=1 | 4 · `22x21x1/256x1x1/2x1x1` | 18,960（18,767–18,988） | 1,948,610 |
| <a id="cuf-c84a-sparse-c05"></a>CUF-C84A-SPARSE-C05 | f16，实现=84a_blackwell_nvfp4_bf16_sparse_gemm_sc，m=4864，n=4864，k=1024，l=1 | 4 · `38x38x1/256x1x1/2x1x1` | 35,574（35,565–35,776） | 1,924,895 |
| <a id="cuf-c84a-sparse-r01"></a>CUF-C84A-SPARSE-R01 | f16，实现=84a_blackwell_nvfp4_bf16_sparse_gemm_sc，m=3968，n=3968，k=4032，l=1 | 4 · `32x31x1/256x1x1/2x1x1` | 62,694（62,667–62,971） | 1,887,565 |
| <a id="cuf-c84b-sparse-r03"></a>CUF-C84B-SPARSE-R03 | f16，实现=84b_blackwell_mixed_mxfp8_bf16_sparse_gemm_sc，m=1792，n=1792，k=3328，l=1 | 4 · `14x14x1/256x1x1/2x1x1` | 19,943（19,510–20,084） | 1,941,715 |
| <a id="cuf-c84b-sparse-s05"></a>CUF-C84B-SPARSE-S05 | f16，实现=84b_blackwell_mixed_mxfp8_bf16_sparse_gemm_sc，m=3712，n=3712，k=768，l=1 | 4 · `30x29x1/256x1x1/2x1x1` | 24,658（24,563–24,804） | 1,931,271 |

<a id="cases-11"></a>

## fp4_ultra_sm103

这一组共同取 实现=90_sm103_fp4_ultra_grouped_gemm，iterations=3

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-c90-fp4ultra-g-c06"></a>CUF-C90-FP4ULTRA-G-C06 | f16，m=2304，n=2304，k=384，groups=1 | 7 · `2x74x1/384x1x1/2x1x1` | 70,997（69,960–71,504） | 1,992,889 |
| <a id="cuf-c90-fp4ultra-g-c08"></a>CUF-C90-FP4ULTRA-G-C08 | f16，m=3456，n=3456，k=832，groups=1 | 3 · `2x74x1/384x1x1/2x1x1` | 87,861（86,647–88,463） | 1,966,308 |
| <a id="cuf-c90-fp4ultra-g-c09"></a>CUF-C90-FP4ULTRA-G-C09 | f16，m=4224，n=4224，k=6400，groups=1 | 3 · `2x74x1/384x1x1/2x1x1` | 143,914（143,589–146,699） | 1,903,555 |
| <a id="cuf-c90-fp4ultra-g-c10"></a>CUF-C90-FP4ULTRA-G-C10 | f16，m=5760，n=5760，k=384，groups=1 | 3 · `2x74x1/384x1x1/2x1x1` | 169,134（168,359–169,596） | 1,944,101 |
| <a id="cuf-c90-fp4ultra-g-p01"></a>CUF-C90-FP4ULTRA-G-P01 | f16，m=4096，n=4096，k=4096，groups=1 | 3 · `2x74x1/384x1x1/2x1x1` | 97,646（97,395–98,003） | 1,908,208 |
| <a id="cuf-c90-fp4ultra-g-r01"></a>CUF-C90-FP4ULTRA-G-R01 | f16，m=4608，n=4608，k=1344，groups=1 | 3 · `2x74x1/384x1x1/2x1x1` | 122,412（122,015–122,682） | 1,941,151 |
| <a id="cuf-c90-fp4ultra-g-r04"></a>CUF-C90-FP4ULTRA-G-R04 | f16，m=4608，n=4608，k=5376，groups=1 | 3 · `2x74x1/384x1x1/2x1x1` | 157,025（155,971–157,401） | 1,905,925 |
| <a id="cuf-c90-fp4ultra-g-r05"></a>CUF-C90-FP4ULTRA-G-R05 | f16，m=4608，n=4608，k=320，groups=1 | 3 · `2x74x1/384x1x1/2x1x1` | 119,398（119,108–119,943） | 1,964,260 |

<a id="cases-12"></a>

## dense_persistent_sched

这一组共同取 iterations=1，warmup_iterations=3

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-dsl-dense-dynamic-c04"></a>CUF-DSL-DENSE-DYNAMIC-C04 | 登记 f16，DSL 实现=动态持久稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=3968,3968,576,1，use_tma_store=true | 28 · `31x31x1/224x1x1/1x1x1` | 30,893（30,623–31,638） | 1,889,808 |
| <a id="cuf-dsl-dense-persist-2cta-p01"></a>CUF-DSL-DENSE-PERSIST-2CTA-P01 | 登记 f16，DSL 实现=持久稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=256,128，mnkl=4096,4096,4096,1，use_tma_store=true，cluster_shape_mn=2,1，use_2cta_instrs=true | 28 · `2x1x74/192x1x1/2x1x1` | 138,991（137,210–139,897） | 1,839,943 |
| <a id="cuf-dsl-dense-persist-c04"></a>CUF-DSL-DENSE-PERSIST-C04 | 登记 f16，DSL 实现=持久稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=5248,5248,256,1，use_tma_store=true | 28 · `1x1x148/192x1x1/1x1x1` | 30,513（30,501–30,548） | 1,897,533 |
| <a id="cuf-dsl-dense-persist-cluster2-c04"></a>CUF-DSL-DENSE-PERSIST-CLUSTER2-C04 | 登记 f16，DSL 实现=持久稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=5120,5120,256,1，use_tma_store=true，cluster_shape_mn=2,1 | 28 · `2x1x74/192x1x1/2x1x1` | 27,063（27,033–27,511） | 1,904,019 |
| <a id="cuf-dsl-dense-prefetch-c04"></a>CUF-DSL-DENSE-PREFETCH-C04 | 登记 f16，DSL 实现=预取持久稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=4480,4480,192,1，use_tma_store=true，benchmark=true | 33 · `1x1x148/192x1x1/1x1x1` | 27,454（27,428–27,551） | 1,924,779 |
| <a id="cuf-dsl-dense-prefetch-cluster2-c04"></a>CUF-DSL-DENSE-PREFETCH-CLUSTER2-C04 | 登记 f16，DSL 实现=预取持久稠密 GEMM，ab_dtype=Float16，c_dtype=Float16，acc_dtype=Float32，mma_tiler_mn=128,128，mnkl=4864,4864,192,1，use_tma_store=true，cluster_shape_mn=2,1，benchmark=true | 33 · `2x1x74/192x1x1/2x1x1` | 27,426（27,380–27,543） | 1,903,221 |
| <a id="cuf-dsl-dense-swpipe-2cta-c07"></a>CUF-DSL-DENSE-SWPIPE-2CTA-C07 | 登记 f16，DSL 实现=软件流水稠密 GEMM，mnkl=1664,1664,384,1，mma_tiler_mn=256,128，tolerance=1000，cluster_shape_mn=2,1，use_2cta_instrs=true | 4 · `14x13x1/128x1x1/2x1x1` | 66,306（66,249–66,470） | 1,981,749 |
| <a id="cuf-dsl-dense-swpipe-c06"></a>CUF-DSL-DENSE-SWPIPE-C06 | 登记 f16，DSL 实现=软件流水稠密 GEMM，mnkl=1664,1664,704,1，mma_tiler_mn=128,128，tolerance=1000 | 4 · `13x13x1/128x1x1/1x1x1` | 69,556（68,775–70,496） | 1,959,434 |

<a id="cases-13"></a>

## misc_kernels

这一组共同取 DSL 实现=RMSNorm，warmup_iterations=3，iterations=1，benchmark=true

| case | 输入参数 | launch ordinal · grid/block/cluster | active.max 中位（范围，cycle） | SM 时钟（kHz） |
| --- | --- | --- | --- | --- |
| <a id="cuf-dsl-rmsnorm-c01"></a>CUF-DSL-RMSNORM-C01 | bf16，M=8064，N=1152 | 49 · `2016x1x1/128x1x1/0x0x0` | 12,000（11,757–12,125） | 1,987,517 |
| <a id="cuf-dsl-rmsnorm-c02"></a>CUF-DSL-RMSNORM-C02 | bf16，M=11136，N=1152 | 49 · `2784x1x1/128x1x1/0x0x0` | 14,938（14,916–15,057） | 1,989,242 |
| <a id="cuf-dsl-rmsnorm-c04"></a>CUF-DSL-RMSNORM-C04 | bf16，M=52736，N=512 | 49 · `13184x1x1/128x1x1/0x0x0` | 26,452（26,383–26,512） | 1,980,570 |
| <a id="cuf-dsl-rmsnorm-c05"></a>CUF-DSL-RMSNORM-C05 | bf16，M=65536，N=512 | 49 · `16384x1x1/128x1x1/0x0x0` | 32,546（32,422–33,120） | 1,985,253 |
| <a id="cuf-dsl-rmsnorm-c06"></a>CUF-DSL-RMSNORM-C06 | bf16，M=18688，N=2304 | 49 · `4672x1x1/128x1x1/0x0x0` | 55,891（55,623–56,702） | 1,993,232 |
| <a id="cuf-dsl-rmsnorm-r02"></a>CUF-DSL-RMSNORM-R02 | bf16，M=65536，N=2048 | 49 · `16384x1x1/128x1x1/0x0x0` | 150,575（150,484–151,148） | 2,005,860 |
| <a id="cuf-dsl-rmsnorm-r03"></a>CUF-DSL-RMSNORM-R03 | bf16，M=4224，N=2048 | 49 · `1056x1x1/128x1x1/0x0x0` | 13,917（12,828–13,990） | 1,999,707 |

<a id="cases-14"></a>

## 与另行 trace 能否配对

| case | trace launch | NCU ordinal | 函数名相同 | 几何相同 | 判读 |
| --- | --- | --- | --- | --- | --- |
| `CUF-DSL-DENSE-F16-2CTA-C02` | 5 | 4 | True | True | 即使两列相同，独立采集的 ordinal 仍不可当同一 launch 或 PC 采样 |

<a id="suite-inputs"></a>

## 形状轴、默认参数与测量器

各行开头的 dtype 是登记类别，实际 A/B、scale、累加与输出类型看对应 CLI 字段。例如 DSL-FMHA-C06 登记为 f16，实际 in/qk/pv/out 均为 BFloat16。各行参数取 full 模式最终送给可执行文件或脚本的值。C++ 用 full_iterations 或 calls−1；DSL 的 warmup_iterations 为 max(calls−2,0)，iterations 为 1。卷积输入轴、attention 的 Q/KV 长度、分组问题、指令与 cluster 选择均按各自参数名保留。

## 相关条目

[参考 active.max 的实际测窗和序号](E40009-active-cycles-case-identity.md) · [选择 kernel、范围与重放方式](../2025.4.0.0/E40003-range-replay-and-kernel-filters.md)
