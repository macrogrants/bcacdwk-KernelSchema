# 如何从原卡条件推导峰值、占用率和 stage 数

每行可以使用所列 derive 命令回放。峰值、ridge 和并发是模型计算；应先匹配精度、SS/TS 供数路径或每 CTA 的资源输入，再用对应配置实测验证。 [返回主题](instructions.md#mma-operand-supply) · [Wiki 入口](../../../README.md)

## 按存储层选带宽

| 正式调用 | 所选结果或答题范围 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| <a id="v-90bab1453ad2"></a>`derive peak_bandwidth --level hbm` | 6.92 TB/s | 此请求未单列其他计算量 | stored chip-level figure |
| <a id="v-87ff6622e230"></a>`derive peak_bandwidth --level l2` | 29.4 TB/s | 此请求未单列其他计算量 | stored chip-level figure |
| <a id="v-1e9b988bca67"></a>`derive peak_bandwidth --level nvlink` | 0.9563 TB/s | 此请求未单列其他计算量 | stored GB/s / 1e3 |
| <a id="v-6fc44bd42c89"></a>`derive peak_bandwidth --level smem` | 38.418 TB/s | 此请求未单列其他计算量 | bytes_per_cyc_per_sm x sm_count x cudacore_ghz / 1e3 |
| <a id="v-6891fe18ba66"></a>`derive peak_bandwidth --level smem2tmem` | 18.5 TB/s | 此请求未单列其他计算量 | stored chip-level figure |
| <a id="v-f5b650154253"></a>`derive peak_bandwidth --level smem_write` | 33.316 TB/s | 此请求未单列其他计算量 | bytes_per_cyc_per_sm x sm_count x cudacore_ghz / 1e3 |
| <a id="v-dc536fd64ba8"></a>`derive peak_bandwidth --level tmem` | 18.5 TB/s | 此请求未单列其他计算量 | stored chip-level figure |

## 用哪层带宽计算 FLOP/byte

| 正式调用 | 所选结果或答题范围 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| <a id="flop-byte-bc59dcc472a5"></a>`derive ridge_point --precision bf16 --level hbm` | 330.9 FLOP/byte；value=330.9 | SS / ridge_flop_per_byte=330.9；SS / peak_tflops=2290.0；TS / ridge_flop_per_byte=296.0；TS / peak_tflops=2048.3 | 同一单位体系用运算峰除以该内存层带宽求 FLOP/byte。 |
| <a id="flop-byte-836848fdc1d0"></a>`derive ridge_point --precision bf16 --level l2` | 77.9 FLOP/byte | 此请求未单列其他计算量 | ridge_point = peak_compute / peak_bw   (stored as t:arithmetic_intensity) |
| <a id="flop-byte-1c2ebbfff15c"></a>`derive ridge_point --precision bf16 --level nvlink` | 2394.6 FLOP/byte | 此请求未单列其他计算量 | ridge_point = peak_compute / peak_bw   (stored as t:arithmetic_intensity) |
| <a id="flop-byte-7b6a7d7b4572"></a>`derive ridge_point --precision bf16 --level smem` | 59.6 FLOP/byte | 此请求未单列其他计算量 | ridge_point = peak_compute / peak_bw   (stored as t:arithmetic_intensity) |
| <a id="flop-byte-f34ca1f71994"></a>`derive ridge_point --precision bf16 --level smem2tmem` | 123.8 FLOP/byte | 此请求未单列其他计算量 | ridge_point = peak_compute / peak_bw   (stored as t:arithmetic_intensity) |
| <a id="flop-byte-36eb13773192"></a>`derive ridge_point --precision bf16 --level smem_write` | 68.7 FLOP/byte | 此请求未单列其他计算量 | ridge_point = peak_compute / peak_bw   (stored as t:arithmetic_intensity) |
| <a id="flop-byte-d6645bc0b307"></a>`derive ridge_point --precision bf16 --level tmem` | 123.8 FLOP/byte | 此请求未单列其他计算量 | ridge_point = peak_compute / peak_bw   (stored as t:arithmetic_intensity) |

## 可用的推导

| 正式调用 | 所选结果或答题范围 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| <a id="v-27ed1f0eec4e"></a>`derive --list` | 该次只返回接口或参数说明 | 此请求未单列其他计算量 | 列出可计算的量和内存层；概览不能作一个实测点。 |

## 块与 warp 的哪种准入预算最紧

| 正式调用 | 所选结果或答题范围 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| <a id="warp-4d257528248f"></a>`derive occupancy` | 该次只返回接口或参数说明 | 此请求未单列其他计算量 | 各算线程/warp 槽、块数上限、分配粒度后的寄存器和共享内存容量，取限制驻留的最小值。 |
| <a id="warp-62adfc204c41"></a>`derive occupancy --regs 128 --smem 65536 --threads 256` | blocks_per_sm=2；warps_per_sm=16；occupancy_pct=25.0 | 输入 regs_per_thread=128；输入 smem_bytes_per_block=65536；输入 threads_per_block=256；limits_per_sm / warp_slots=8；limits_per_sm / hw_block_slots=32；limits_per_sm / registers=2；limits_per_sm / smem=3；取整中间量 warps_per_block=8；取整中间量 regs_per_warp_rounded=4096；取整中间量 regs_per_block=32768；取整中间量 smem_per_block_rounded=66560 | 各算线程/warp 槽、块数上限、分配粒度后的寄存器和共享内存容量，取限制驻留的最小值。 |

## 按 SS 或 TS 选每卡算力

| 正式调用 | 所选结果或答题范围 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| <a id="ss-ts-99d310f02c8d"></a>`derive peak_tflops` | 具体分支见同一行 | bf16 peak_tflops=2290.0；bf16 mac_per_cyc_per_sm=4067.6；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops bf16=2290.0；SS / derate_x=1.0；TS / peak_tflops bf16=2048.3；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 原返回限制：alt_path_ceiling=1；cited_claim_chars=90；per_precision=5 |
| <a id="ss-ts-412853298371"></a>`derive peak_tflops --precision bf16 --operand-form ss` | GEMM / selected_peak_tflops bf16=2290.0 | bf16 peak_tflops=2290.0；bf16 mac_per_cyc_per_sm=4067.6；bf16 flop_per_cyc_per_sm=8135.1；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops bf16=2290.0；SS / derate_x=1.0；TS / peak_tflops bf16=2048.3；TS / derate_x=1.118；备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6；备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6；备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 原返回限制：per_precision_cross_check=1 |
| <a id="ss-ts-f4b93528f196"></a>`derive peak_tflops --precision bf16 --operand-form ts` | GEMM / selected_peak_tflops bf16=2048.3 | bf16 peak_tflops=2290.0；bf16 mac_per_cyc_per_sm=4067.6；bf16 flop_per_cyc_per_sm=8135.1；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops bf16=2290.0；SS / derate_x=1.0；TS / peak_tflops bf16=2048.3；TS / derate_x=1.118；备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6；备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6；备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 原返回限制：per_precision_cross_check=1 |
| <a id="ss-ts-ccecd42285aa"></a>`derive peak_tflops --precision fp16 --operand-form ss` | GEMM / selected_peak_tflops fp16=2290.0 | fp16 peak_tflops=2290.0；fp16 mac_per_cyc_per_sm=4067.6；fp16 flop_per_cyc_per_sm=8135.1；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops fp16=2290.0；SS / derate_x=1.0；TS / peak_tflops fp16=2048.3；TS / derate_x=1.118；备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6；备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6；备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 原返回限制：per_precision_cross_check=1 |
| <a id="ss-ts-b76518ae630b"></a>`derive peak_tflops --precision fp16 --operand-form ts` | GEMM / selected_peak_tflops fp16=2048.3 | fp16 peak_tflops=2290.0；fp16 mac_per_cyc_per_sm=4067.6；fp16 flop_per_cyc_per_sm=8135.1；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops fp16=2290.0；SS / derate_x=1.0；TS / peak_tflops fp16=2048.3；TS / derate_x=1.118；备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6；备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6；备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 原返回限制：per_precision_cross_check=1 |
| <a id="ss-ts-236fa230e4bd"></a>`derive peak_tflops --precision fp4 --operand-form ss` | GEMM / selected_peak_tflops fp4=9164.0 | fp4 peak_tflops=9164.0；fp4 mac_per_cyc_per_sm=16277.3；fp4 flop_per_cyc_per_sm=32554.6；fp4 value=4582；fp4 value=9164；fp4 max_delta_pct=50.0；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops fp4=9164.0；SS / derate_x=1.0；TS / peak_tflops fp4=8196.7；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| <a id="ss-ts-e5ff8e8c0283"></a>`derive peak_tflops --precision fp4 --operand-form ts` | GEMM / selected_peak_tflops fp4=8196.7 | fp4 peak_tflops=9164.0；fp4 mac_per_cyc_per_sm=16277.3；fp4 flop_per_cyc_per_sm=32554.6；fp4 value=4582；fp4 value=9164；fp4 max_delta_pct=50.0；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops fp4=9164.0；SS / derate_x=1.0；TS / peak_tflops fp4=8196.7；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| <a id="ss-ts-c65a4a30d81e"></a>`derive peak_tflops --precision fp8 --operand-form ss` | GEMM / selected_peak_tflops fp8=4581.0 | fp8 peak_tflops=4581.0；fp8 mac_per_cyc_per_sm=8136.9；fp8 flop_per_cyc_per_sm=16273.8；fp8 value=4581；fp8 max_delta_pct=0.0；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops fp8=4581.0；SS / derate_x=1.0；TS / peak_tflops fp8=4097.5；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| <a id="ss-ts-8f7294248a87"></a>`derive peak_tflops --precision fp8 --operand-form ts` | GEMM / selected_peak_tflops fp8=4097.5 | fp8 peak_tflops=4581.0；fp8 mac_per_cyc_per_sm=8136.9；fp8 flop_per_cyc_per_sm=16273.8；fp8 value=4581；fp8 max_delta_pct=0.0；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops fp8=4581.0；SS / derate_x=1.0；TS / peak_tflops fp8=4097.5；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| <a id="ss-ts-d570829fb3cb"></a>`derive peak_tflops --precision nvfp4 --operand-form ss` | GEMM / selected_peak_tflops nvfp4=9164.0 | nvfp4 peak_tflops=9164.0；nvfp4 mac_per_cyc_per_sm=16277.3；nvfp4 flop_per_cyc_per_sm=32554.6；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops nvfp4=9164.0；SS / derate_x=1.0；TS / peak_tflops nvfp4=8196.7；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| <a id="ss-ts-0494eb557fba"></a>`derive peak_tflops --precision nvfp4 --operand-form ts` | GEMM / selected_peak_tflops nvfp4=8196.7 | nvfp4 peak_tflops=9164.0；nvfp4 mac_per_cyc_per_sm=16277.3；nvfp4 flop_per_cyc_per_sm=32554.6；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops nvfp4=9164.0；SS / derate_x=1.0；TS / peak_tflops nvfp4=8196.7；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| <a id="ss-ts-372571cdd0fb"></a>`derive peak_tflops --precision tf32 --operand-form ss` | GEMM / selected_peak_tflops tf32=1146.0 | tf32 peak_tflops=1146.0；tf32 mac_per_cyc_per_sm=2035.6；tf32 flop_per_cyc_per_sm=4071.1；tf32 value=1146；tf32 max_delta_pct=0.0；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops tf32=1146.0；SS / derate_x=1.0；TS / peak_tflops tf32=1025.0；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| <a id="ss-ts-daac38dce362"></a>`derive peak_tflops --precision tf32 --operand-form ts` | GEMM / selected_peak_tflops tf32=1025.0 | tf32 peak_tflops=1146.0；tf32 mac_per_cyc_per_sm=2035.6；tf32 flop_per_cyc_per_sm=4071.1；tf32 value=1146；tf32 max_delta_pct=0.0；GEMM / cadences mma_pipe_occupancy_cyc value=64.4；GEMM / cadences tcgen05_cp_cyc_per_cp value=72；SS / peak_tflops tf32=1146.0；SS / derate_x=1.0；TS / peak_tflops tf32=1025.0；TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算；SS 直接供给两操作数，TS 还受 cp 节奏约束。 |

## 时延与发射间隔需要几级缓冲

| 正式调用 | 所选结果或答题范围 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| <a id="v-ada4992cc803"></a>`derive pipeline_stages` | 该次只返回接口或参数说明 | 此请求未单列其他计算量 | 按完成时延除以可持续每次间隔，向上取整后加一个缓冲级，并与 SMEM 容量核对。 |
| <a id="v-72412af772f4"></a>`derive pipeline_stages --latency 334.6 --throughput 64.4` | stages=7 | in_flight_needed=5.2；smem_budget_per_stage_bytes=33353 | 按完成时延除以可持续每次间隔，向上取整后加一个缓冲级，并与 SMEM 容量核对。 |
| <a id="v-6a6b9991a34b"></a>`derive pipeline_stages --op mma` | stages=7 | in_flight_needed=5.2；smem_budget_per_stage_bytes=33353 | 按完成时延除以可持续每次间隔，向上取整后加一个缓冲级，并与 SMEM 容量核对。 |
