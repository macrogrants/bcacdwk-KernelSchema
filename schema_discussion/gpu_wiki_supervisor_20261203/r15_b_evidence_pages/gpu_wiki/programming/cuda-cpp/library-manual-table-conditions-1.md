# 固定文档中的配置与量纲（1）

这些原行分别属于库的支持声明、布局/配置或作者实验。识别完整表头和目标后再使用；相对排名不提供独立性能归因。

<a id="data-483c8c7dad1235"></a> `1024` 在 `Legacy-vs-unified kernel equivalence (cross-check, 2026-06-01)` 的该行给出 `num_tokens` `1024`, `legacy trtllm_fp4_block_scale_moe` `1.412 ms`, `unified trtllm_fp4_routed` `1.300 ms`, `Δ (unified − legacy)` `−8%`, `unified cute_dsl_nvfp4` `1.199 ms`, `MoELayer winner` `cute_dsl_nvfp4`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/design_docs/flashinfer_moe_api.md#L790)

<a id="data-b96d5a76f0b2d5"></a> `128` 在 `Local RTX 5060 timing pass` 的该行给出 `tile_m` `128`, `tile_n` `64`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/docs/sm120_ncu_profiling.md#L104)

<a id="data-e64fb66c1447e8"></a> `128` 在 `Local RTX 5060 timing pass` 的该行给出 `tile_m` `128`, `tile_n` `64`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/docs/sm120_ncu_profiling.md#L106)

<a id="data-268b88af7c6c3b"></a> `128` 在 `Measured perf on H100 and gap to the GMEM roof` 的该行给出 `EPT` `128`, `tpt` `256`, `regs/thread` `159`, `warps active (avg)` `7.8 /  8`, `effective S` `2 (tail-direct on)`, `DRAM %peak` `63%`, `GB/s` `2156`, `long_scoreboard stall` `44.4%`, `mio_throttle stall` `5.2%`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L286)

<a id="data-96d901992fb008"></a> `16` 在 `Cross-backend autotune value + a selection bug (DeepSeek-V3, B200)` 的该行给出 `EP16 tokens` `16`, `CuteDSL (ms)` `0.077`, `TRTLLM-gen (ms)` `0.073`, `winner` `trtllm_fp4_routed`, `bandwidth` `~5.5 TB/s`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/design_docs/flashinfer_moe_api.md#L770)

<a id="data-68e45d6bc3f0c0"></a> `16` 在 `Kernel-Only` 的该行给出 `B` `16`, `FLA Triton (ms)` `0.0581`, `cuLA (ms)` `0.0218`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L145)

<a id="data-77158c760ec250"></a> `16` 在 `Kernel-Only` 的该行给出 `B` `16`, `FLA Triton (ms)` `0.0664`, `cuLA (ms)` `0.0210`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L145)

<a id="data-1900198f11b0a8"></a> `16` 在 `Kernel-Only` 的该行给出 `B` `16`, `FLA Triton (ms)` `0.0763`, `cuLA (ms)` `0.0209`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L145)

<a id="data-9b7f560c096bba"></a> `16` 在 `Performance` 的该行给出 `Number Of GPUs` `16`, `Node Count` `2`, `Dispatch BW (GB/s)` `76.7`, `Combine BW (GB/s)` `73.0`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/README.md#L94)

<a id="data-52120a2ecf21f8"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `128x128x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L135)

<a id="data-85d45cce360192"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `128x192x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L136)

<a id="data-241336a24ef49c"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `128x256x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L137)

<a id="data-7027a890e787f2"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `128x64x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L134)

<a id="data-9e55217fa0b136"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `64x128x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L131)

<a id="data-9db73ffc328cc7"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `64x192x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L132)

<a id="data-f2fd4cc45f646a"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `64x256x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L133)

<a id="data-739d1126a5a699"></a> `1SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `1SM`, `Mma Tile Shape` `64x64x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized1SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L130)

<a id="data-03c730653bf1a5"></a> `1` 在 `7.1 Pipeline Stages` 的该行给出 `Stages` `1`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/GEMM.md#L423)

<a id="data-d66553aa238210"></a> `1` 在 `Cross-backend autotune value + a selection bug (DeepSeek-V3, B200)` 的该行给出 `EP16 tokens` `1`, `CuteDSL (ms)` `0.045`, `TRTLLM-gen (ms)` `0.045`, `bandwidth` `~4.4 TB/s`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/design_docs/flashinfer_moe_api.md#L769)

<a id="data-d6a85ea96431ce"></a> `1` 在 `Kernel-Only` 的该行给出 `B` `1`, `FLA Triton (ms)` `0.0533`, `cuLA (ms)` `0.0110`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L143)

<a id="data-7b491a2dfdda15"></a> `1` 在 `Kernel-Only` 的该行给出 `B` `1`, `FLA Triton (ms)` `0.0645`, `cuLA (ms)` `0.0129`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L143)

<a id="data-aedf18ea7df4d6"></a> `1` 在 `Kernel-Only` 的该行给出 `B` `1`, `FLA Triton (ms)` `0.0728`, `cuLA (ms)` `0.0149`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L143)

<a id="data-1cea4c5b8bfbaf"></a> `1` 在 `Legacy-vs-unified kernel equivalence (cross-check, 2026-06-01)` 的该行给出 `num_tokens` `1`, `legacy trtllm_fp4_block_scale_moe` `0.047 ms`, `unified trtllm_fp4_routed` `0.041 ms`, `Δ (unified − legacy)` `−13%`, `unified cute_dsl_nvfp4` `0.045 ms`, `MoELayer winner` `trtllm_fp4_routed`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/design_docs/flashinfer_moe_api.md#L789)

<a id="data-be3b2a8568c262"></a> `1` 在 `Results` 的该行给出 `Transcript per source (MiB)` `1`, `Responses` `256`, `Invocation wall time (s)` `0.070 → 0.194`, `Supervisor CPU time (s)` `0.004 → 0.092`, `Peak Supervisor RSS (MiB)` `31.2 → 41.5`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/docs/session-capture-performance.md#L15)

<a id="data-113b55cf4d135b"></a> `256` 在 `Kernel-Only` 的该行给出 `B` `256`, `FLA Triton (ms)` `0.3489`, `cuLA (ms)` `0.3134`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L147)

<a id="data-b2c02aa5b089d3"></a> `256` 在 `Kernel-Only` 的该行给出 `B` `256`, `FLA Triton (ms)` `0.3494`, `cuLA (ms)` `0.3123`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L147)

<a id="data-998d1ac89829b8"></a> `256` 在 `Kernel-Only` 的该行给出 `B` `256`, `FLA Triton (ms)` `0.3709`, `cuLA (ms)` `0.3550`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L147)

<a id="data-7262315d62fd03"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `128x128x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L139)

<a id="data-683b7cd19c4e6a"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `128x192x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L140)

<a id="data-ac97f447c3e3ee"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `128x256x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L141)

<a id="data-c950a6b396fd8e"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `128x64x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L138)

<a id="data-55eb25dc73f124"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `256x128x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L143)

<a id="data-90454f184356ac"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `256x192x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L144)

<a id="data-d3fa30df157022"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `256x256x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L145)

<a id="data-a6bb0d29dc8f9d"></a> `2SM` 在 `MMA tile shapes supported` 的该行给出 `1/2 SM` `2SM`, `Mma Tile Shape` `256x64x(4*MMA-K)`, `Dispatch Policy` `KernelTmaWarpSpecialized2SmSm100`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L142)

<a id="data-66d20d771638bb"></a> `2` 在 `1. Number of Warp Groups (num_wg)` 的该行给出 `num_wg` `2`, `tile_m (fwd)` `128`, `Threads` `384`, `Reg budget` `216/thread`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/SM90_BLOCK_SIZE_TUNING.md#L43)

<a id="data-d85f60e62db572"></a> `3000` 在 `Runtime Lookup Rules` 的该行给出 `Runtime <span style="color:#c77dff;">seqlen</span>` `3000`, `Persisted <span style="color:#c77dff;">seqlen</span>` `4096`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/user_guide/autotune.md#L306)

<a id="data-68807bef5cf5ea"></a> `32768` 在 `Runtime Lookup Rules` 的该行给出 `Runtime <span style="color:#c77dff;">seqlen</span>` `32768`, `Persisted <span style="color:#c77dff;">seqlen</span>` `8192 or 16384, depending on what was generated`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/user_guide/autotune.md#L307)

<a id="data-764a6ae1a20edf"></a> `32` 在 `Measured perf on H100 and gap to the GMEM roof` 的该行给出 `EPT` `32`, `tpt` `1024`, `regs/thread` `63`, `warps active (avg)` `30.1 / 32`, `effective S` `3 (no tail-direct)`, `DRAM %peak` `75%`, `GB/s` `2512`, `long_scoreboard stall` `19.5%`, `mio_throttle stall` `19.9%`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L284)

<a id="data-8827e4d65cd3e3"></a> `32` 在 `Performance` 的该行给出 `Number Of GPUs` `32`, `Node Count` `4`, `Dispatch BW (GB/s)` `53.6`, `Combine BW (GB/s)` `50.0`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/README.md#L95)

<a id="data-c1bf9cfebeb723"></a> `32` 在 `Results` 的该行给出 `Transcript per source (MiB)` `32`, `Responses` `8,192`, `Invocation wall time (s)` `0.127 → 2.324`, `Supervisor CPU time (s)` `0.043 → 2.186`, `Peak Supervisor RSS (MiB)` `139.9 → 471.8`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/docs/session-capture-performance.md#L17)

<a id="data-fabdff405f9377"></a> `384` 在 `Runtime Lookup Rules` 的该行给出 `Runtime <span style="color:#c77dff;">D</span>` `384`, `Persisted <span style="color:#c77dff;">D</span>` `320`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/user_guide/autotune.md#L296)

<a id="data-cb000d41e137b8"></a> `3` 在 `1. Number of Warp Groups (num_wg)` 的该行给出 `num_wg` `3`, `tile_m (fwd)` `192`, `Threads` `512`, `Reg budget` `128/thread`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/SM90_BLOCK_SIZE_TUNING.md#L44)

<a id="data-86ddb961d8ab69"></a> `4096` 在 `Cross-backend autotune value + a selection bug (DeepSeek-V3, B200)` 的该行给出 `EP16 tokens` `4096`, `CuteDSL (ms)` `0.696`, `TRTLLM-gen (ms)` `0.975`, `winner` `cute_dsl_nvfp4`, `bandwidth` `~0.68 TB/s`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/design_docs/flashinfer_moe_api.md#L771)

<a id="data-1cbb04d1049e20"></a> `448` 在 `Runtime Lookup Rules` 的该行给出 `Runtime <span style="color:#c77dff;">D</span>` `448`, `Persisted <span style="color:#c77dff;">D</span>` `512`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/user_guide/autotune.md#L297)

<a id="data-479f7b040edf85"></a> `4` 在 `7.1 Pipeline Stages` 的该行给出 `Stages` `4`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/GEMM.md#L424)

<a id="data-a3d80277348855"></a> `4` 在 `Kernel-Only` 的该行给出 `B` `4`, `FLA Triton (ms)` `0.0530`, `cuLA (ms)` `0.0112`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L144)

<a id="data-f6b7f7db51b115"></a> `4` 在 `Kernel-Only` 的该行给出 `B` `4`, `FLA Triton (ms)` `0.0661`, `cuLA (ms)` `0.0129`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L144)

<a id="data-005da49367ec7a"></a> `4` 在 `Kernel-Only` 的该行给出 `B` `4`, `FLA Triton (ms)` `0.0722`, `cuLA (ms)` `0.0147`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L144)

<a id="data-8dc8ff61b0455f"></a> `64` 在 `Kernel-Only` 的该行给出 `B` `64`, `FLA Triton (ms)` `0.0997`, `cuLA (ms)` `0.0843`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L146)

<a id="data-ae7a4f57496afd"></a> `64` 在 `Kernel-Only` 的该行给出 `B` `64`, `FLA Triton (ms)` `0.0997`, `cuLA (ms)` `0.0843`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L146)

<a id="data-b8ae8763ce21d7"></a> `64` 在 `Kernel-Only` 的该行给出 `B` `64`, `FLA Triton (ms)` `0.1039`, `cuLA (ms)` `0.0967`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L146)

<a id="data-5c3d74552b9428"></a> `64` 在 `Local RTX 5060 timing pass` 的该行给出 `tile_m` `64`, `tile_n` `128`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/docs/sm120_ncu_profiling.md#L105)

<a id="data-9174f1ee803491"></a> `64` 在 `Local RTX 5060 timing pass` 的该行给出 `tile_m` `64`, `tile_n` `128`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/docs/sm120_ncu_profiling.md#L107)

<a id="data-c75efd9c686267"></a> `64` 在 `Measured perf on H100 and gap to the GMEM roof` 的该行给出 `EPT` `64`, `tpt` `512`, `regs/thread` `128`, `warps active (avg)` `14.9 / 16`, `effective S` `2 (tail-direct on)`, `DRAM %peak` `63%`, `GB/s` `2102`, `long_scoreboard stall` `35.6%`, `mio_throttle stall` `7.6%`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L285)

<a id="data-3316fac168580d"></a> `64` 在 `Performance` 的该行给出 `Number Of GPUs` `64`, `Node Count` `8`, `Dispatch BW (GB/s)` `48.8`, `Combine BW (GB/s)` `43.8`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/README.md#L96)

<a id="data-e28849242047e6"></a> `8` 在 `Performance` 的该行给出 `Number Of GPUs` `8`, `Node Count` `1`, `Dispatch BW (GB/s)` `224.3`, `Combine BW (GB/s)` `185.2`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/README.md#L93)

<a id="data-0faa2bb096efe2"></a> `8` 在 `Results` 的该行给出 `Transcript per source (MiB)` `8`, `Responses` `2,048`, `Invocation wall time (s)` `0.094 → 0.689`, `Supervisor CPU time (s)` `0.014 → 0.593`, `Peak Supervisor RSS (MiB)` `55.7 → 141.6`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/docs/session-capture-performance.md#L16)

<a id="data-5d55d4afda8b83"></a> `900` 在 `Runtime Lookup Rules` 的该行给出 `Runtime <span style="color:#c77dff;">D</span>` `900`, `Persisted <span style="color:#c77dff;">D</span>` `1024`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/user_guide/autotune.md#L298)

<a id="data-34f1563f144695"></a> `<span style="color:#c77dff;">dropout</span>` 在 `Shape Coverage` 的该行给出 `Case` `<span style="color:#c77dff;">dropout</span>`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/user_guide/autotune.md#L252)

<a id="data-458622f8f87e9b"></a> `<span style="color:#c77dff;">mqa</span>` 在 `Shape Coverage` 的该行给出 `Case` `<span style="color:#c77dff;">mqa</span>`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/user_guide/autotune.md#L254)

<a id="data-a7ab1587094865"></a> `A100 80GB SXM` 在 `Hardware assumptions` 的该行给出 `GPU` `A100 80GB SXM`, `SMs` `108`, `clock` `1.41 GHz`, `GMEM BW` `2.039 TB/s`, `GMEM B/clk/SM` `13.39`, `aggregate SMEM BW` `19.49 TB/s`, `SMEM / GMEM` `9.56x`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L48)

<a id="data-ce07d5202a0949"></a> `A100 80GB SXM` 在 `Predicted roofline gain from QuACK vs previous FHT` 的该行给出 `GPU` `A100 80GB SXM`, `8K (S=2)` `1.26x`, `16K (S=2)` `1.26x`, `32K (S=3)` `1.26x`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L263)

<a id="data-919c9c50cc36d8"></a> `A100 80GB SXM` 在 `Previous shuffle-heavy CUDA implementation` 的该行给出 `GPU` `A100 80GB SXM`, `8K` `34.7 SM-local`, `16K` `37.3 SM-local`, `32K` `40.0 SM-local`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L199)

<a id="data-34c74538a00357"></a> `A100 80GB SXM` 在 `QuACK staged-SMEM implementation` 的该行给出 `GPU` `A100 80GB SXM`, `8K (S=2)` `43.5 GMEM`, `16K (S=2)` `46.9 GMEM`, `32K (S=3)` `50.2 GMEM`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L179)

<a id="data-ff42e543157c90"></a> `A` 在 `64B half-line validation` 的该行给出 `sectors` `16`, `64B half-lines` `8`, `128B lines` `4`, `time ms` `6.141`, `useful GB/s` `2885`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L99)

<a id="data-31a4e861aa2f36"></a> `A` 在 `A/B/C/D/E/F load shape` 的该行给出 `sectors` `16`, `half-lines` `8`, `lines` `4`, `shape` `one contiguous 512B stream`, `time ms` `6.122`, `useful GB/s` `2894`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L116)

<a id="data-856e244d16d6ff"></a> `A` 在 `CUTLASS 2.x layout tags and CUTLASS 3.0 major modes` 的该行给出 `Major ordinal` `0 (outer)`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L295)

<a id="data-d391084ad995a5"></a> `A` 在 `CUTLASS 2.x layout tags and CUTLASS 3.0 major modes` 的该行给出 `Major ordinal` `1 (inner)`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L296)

<a id="data-5a4fe37f8724e8"></a> `A` 在 `Warp-pattern stores` 的该行给出 `sectors` `16`, `lines` `4`, `time ms` `5.581`, `useful GB/s` `3175`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/global_memory_coalescing_notes.md#L145)

<a id="data-7ec4e536f0bbf4"></a> `Ada Lovelace` 在 `GPU Support` 的该行给出 `Compute Capability` `SM 8.9`, `Example GPUs` `L4, L40, RTX 40 series`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/README.md#L69)

<a id="data-932c8f7f5125b8"></a> `Ampere` 在 `GPU Support` 的该行给出 `Compute Capability` `SM 8.0, 8.6`, `Example GPUs` `A100, A10, RTX 30 series`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/README.md#L68)

<a id="data-1d9da210001d67"></a> `B200` 在 `Hardware assumptions` 的该行给出 `GPU` `B200`, `SMs` `148`, `clock` `1.85 GHz`, `GMEM BW` `8.0 TB/s`, `GMEM B/clk/SM` `29.22`, `aggregate SMEM BW` `35.05 TB/s`, `SMEM / GMEM` `4.38x`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L50)

<a id="data-9dafdc07d1f419"></a> `B200` 在 `Predicted roofline gain from QuACK vs previous FHT` 的该行给出 `GPU` `B200`, `8K (S=2)` `2.74x`, `16K (S=2)` `2.74x`, `32K (S=3)` `2.00x`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L265)

<a id="data-10b0c4b3e753eb"></a> `B200` 在 `Previous shuffle-heavy CUDA implementation` 的该行给出 `GPU` `B200`, `8K` `34.7 SM-local`, `16K` `37.3 SM-local`, `32K` `40.0 SM-local`。各列沿用原表的单位与实验层级。 [定版表行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L201)

[返回固定文档中的配置与量纲（1）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
