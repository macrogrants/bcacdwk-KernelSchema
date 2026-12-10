# E40002　L20D 多 launch 的五窗中位

<a id="launch"></a>

原报告设备名为 **NVIDIA L20D**（CC 10.3），采集端为 Nsight Compute `2025.4.1.0`。20 个算子各有 10 个输入工况，每工况采集五次完整前向，共 **1,000 窗、1,900 次 launch**（505 窗为单 launch，495 窗含多次 launch）。聚合口径：先把同一 capture 内所有 launch 的 `gpu__time_duration.sum` 相加，再在同算子、同输入的五个窗和之间取中位数。

[200 个工况的输入、逐 launch 纳秒数、逐窗和与中位数](E40002-l20d-capture-times.tsv)按 `operator` 和 `case` 定位。每工况先预热两次，逐窗在采集范围外恢复输入并驱逐 256 MiB，NCU 使用 `--cache-control all`。各窗记录的前置 SM 时钟采样均为 2,032 MHz（仅反映启动前状态）。

[复算时窗或读取自己的报告](../../../../examples/profiling/ncu_action.py)

<a id="measurement"></a>

## 从 MoE 七次 launch 算一次前向时长

- **多 launch 示例（`nvfp4_fused_moe` case 7）**：输入 1,536 tokens、`hidden=2,048`、`intermediate=768`、128 个本地 expert、`top-k=8`、balanced 路由、开启 `masked_routes`、`expert_tp=1`。五次 capture 各含 7 次 launch；窗 0 的计数、扫描、分派、gather、两次 GEMM 与最终写回依次为 **3,808、3,904、4,064、6,272、60,032、44,416、11,168 ns**，合计 133,664 ns（133.664 µs）。五窗依次为 **133.664、132.512、133.152、131.648、133.504 µs**，中位数 **133.152 µs**。
- **单 launch 对照（`mxfp4_gemm` case 0）**：`M=1, N=8,192, K=2,560`，每窗仅 1 次 launch。五个原值 10,400、9,664、9,920、9,920、9,696 ns，中位数 **9.920 µs**。

附表关键列：`input_kwargs` 为实际输入设置，`launches_per_capture` 为各窗 launch 数，`capture_0_launch_ns`…`capture_4_launch_ns` 按发射顺序列各次纳秒数，`capture_sums_ns` 列五个窗和，`median_us` 为中位微秒数。在 `examples/profiling` 用 Python 标准库即可复算任意一行：

```sh
python3 ncu_action.py --case nvfp4_fused_moe 7
python3 ncu_action.py --case mxfp4_gemm 0
```

这组计时缺同窗的 DRAM 读写字节、SM 实际吞吐率和逐 PC stall 样本。需要单 action 物理带宽算例时，可另查 B300 `2025.4.0.0` 的 4096³ BF16（`256×128` tile）报告：读 43,549,696 B + 写 67,417,088 B 除以 84,864 ns 得 1,307.584 GB/s，二者设备和测窗各自独立。[B300 的单 action 原值和采集条件](../2025.4.0.0/E40001-gemm-action-bandwidth.md#gemm-hot)

<a id="detail-2"></a>

## 哪些算子与输入每窗要加多次 launch

| 算子与输入合同 | case → 每 case 五次采集的结构 |
| --- | --- |
| fmha_bf16 | 0,1,3,6,7,8 → 5 单窗、0 多窗、共 5 launch；2,4,5,9 → 0 单窗、5 多窗、共 10 launch |
| fmha_bf16_fp8 | 0,1,2,3,4,5,6,7,8 → 0 单窗、5 多窗、共 10 launch；9 → 0 单窗、5 多窗、共 15 launch |
| fmha_fp8 | 0,1,4,6,7 → 5 单窗、0 多窗、共 5 launch；2,3,5,8,9 → 0 单窗、5 多窗、共 10 launch |
| fmha_fp8_per_token_head | 0,1,7,9 → 5 单窗、0 多窗、共 5 launch；2,3,4,5,6,8 → 0 单窗、5 多窗、共 10 launch |
| fmha_mxfp8_qkv | 0,1,4,6,7 → 5 单窗、0 多窗、共 5 launch；2,3,8 → 0 单窗、5 多窗、共 15 launch；5 → 0 单窗、5 多窗、共 25 launch；9 → 0 单窗、5 多窗、共 20 launch |
| bf16_nvfp4_gemm | 0,1,3 → 5 单窗、0 多窗、共 5 launch；2,4,5,6,7,8,9 → 0 单窗、5 多窗、共 10 launch |
| mxfp4_gemm | 0,1,6 → 5 单窗、0 多窗、共 5 launch；2,3,4,5,7,8,9 → 0 单窗、5 多窗、共 10 launch |
| mxfp8_gemm | 0,1,3,4,6,8 → 5 单窗、0 多窗、共 5 launch；2,5,7,9 → 0 单窗、5 多窗、共 10 launch |
| fp8_scaled_grouped_gemm | 0,1,2,3,4,5,6,7,8,9 → 5 单窗、0 多窗、共 5 launch |
| bf16_grouped_gemm_masked | 0,1,2,3,4,5,6,7,8,9 → 5 单窗、0 多窗、共 5 launch |
| fp8_mxfp4_grouped_gemm_masked | 0,1,2,3,4,5,6,7,8,9 → 5 单窗、0 多窗、共 5 launch |
| gdn_conv_mtp_bf16_state_bf16 | 0,5 → 5 单窗、0 多窗、共 5 launch；1,2,3,4,6,7,8,9 → 0 单窗、5 多窗、共 10 launch |
| gdn_decode_core_bf16_state_fp32 | 0,1,2,3,4,5,6,7,8,9 → 0 单窗、5 多窗、共 10 launch |
| gdn_postconv_mtp_bf16_state_bf16 | 0,1,2,3,4,5,6,7,8,9 → 5 单窗、0 多窗、共 5 launch |
| gdn_prefill_bf16_state_bf16 | 0,2,3,4,5,6,7,9 → 0 单窗、5 多窗、共 10 launch；1,8 → 0 单窗、5 多窗、共 15 launch |
| mla_expanded_bf16 | 0,1,2,3,4,5,6,7,8,9 → 5 单窗、0 多窗、共 5 launch |
| mla_expanded_fp8 | 0,1,2,3,4,5,6,7,8,9 → 5 单窗、0 多窗、共 5 launch |
| fp8_scaled_fused_moe | 0,1 → 0 单窗、5 多窗、共 20 launch；2,3,4,5,6,8,9 → 0 单窗、5 多窗、共 30 launch；7 → 0 单窗、5 多窗、共 25 launch |
| nvfp4_fused_moe | 0,1,2 → 0 单窗、5 多窗、共 25 launch；3,4,5,6,7 → 0 单窗、5 多窗、共 35 launch；8,9 → 5 单窗、0 多窗、共 5 launch |
| dual_cache_latent_bf16 | 0,1,2,7,8 → 5 单窗、0 多窗、共 5 launch；3,4,5,6 → 0 单窗、5 多窗、共 10 launch；9 → 0 单窗、5 多窗、共 15 launch |

<a id="user-csv"></a>

## 从自己的 CSV 恢复五个 capture

先按设备、context、算子和输入形状锁定一个 case，再整理成三列 `capture,launch,ns`：

1. **提取时长**：长表（一行一个 metric）只保留 `gpu__time_duration.sum`；宽表（一行一个 kernel 多个 metric）取该列并核对单位行。
2. **统一为 ns**：`ns` 原样保留，`µs` 乘 1,000，`ms` 乘 1,000,000。
3. **唯一标识 launch**：用本 capture 内唯一的 `(range_id, action_id)` 编码（单次请求跨多个 range 时两项都须保留）；每个 launch 只出一行，不要叠加重复指标或另次运行。

在 `examples/profiling` 可先用人工样例验证格式（五窗和为 3.5、4、1、3、5 µs，中位数 3.5 µs）：

```sh
python3 ncu_action.py --windows windows.csv
```

换自己的文件时只替换 CSV 路径。脚本会自动校验重复 launch、非有限或负时长及窗口数，依次打印各窗和与中位数。若并发 launch 在时间轴上重叠，kernel duration 之和与该窗首尾墙钟耗时应分开统计。[五窗输入](../../../../examples/profiling/windows.csv)

## 相关条目

[MXFP4 GEMM 的解包、缩放与写回](../../../../programming/cuda-cpp/E50001-mxfp4-gemm-writeback.md) · [BF16/FP16 与逐 token/head FP8 FMHA 的可见输出](../../../../programming/cuda-cpp/E50002-fmha-normalization-and-outputs.md) · [低精度 MoE 的 expert 寻址和量化写回](../../../../programming/cuda-cpp/E50005-quantized-moe-expert-dispatch.md) · [B300 的硬件规格与适用条件 · identity](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#identity)
