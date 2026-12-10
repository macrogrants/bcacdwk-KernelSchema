# E20046 屋顶线、带宽分母与缓冲级数

以 6.92 TB/s HBM、BF16 SS 2,290.0 与 TS 2,048.3 TFLOP/s 得到 330.9、296.0 FLOP/B。若完成时间 334.6 cyc、发射间隔 64.4 cyc/op，则需 5.19565 个在途操作；向上取整另加一填充槽得 7 级，233,472 B 均分每级最多 33,353 B，实际还需扣其他缓冲。

**如何从所选 HBM/L2、SS/TS 峰值和延迟算脊点及 stage 数？**

按资源估算流水时使用 ceil(完成周期/发射间隔)+1，容量预算使用 floor(可分配 shared B/stages)。峰值除以带宽时 TFLOP/s 与 TB/s 同取十进制，商的单位为 FLOP/B。

<a id="requests-in-flight"></a>

## 按有效请求字节估算在途并行度

给定一个共同作用域，目标有效带宽 B（B/s）、平均完成时延 L（s）、每请求有效载荷 S（B/request），至少需 ceil(B×L/S) 个独立在途请求。人工算例取 64×10⁹ B/s、400 ns、128 B/request，目标在途数据为 25600 B，需 **200 个请求**。指针链必须先取到上一次结果才知道下一地址，单链无法发出这些独立请求。实际可并发数还受驻留、队列和带宽影响。不要将该例中的 128 B 与 cp.async 整个 warp 的 512 B 或设备 MSHR 容量混用。

<a id="ridge-point"></a>

## 选择计算与带宽分母

**按给定资源或峰值推导**

| 计算对象与参数 | 计算结果 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| 脊点 precision bf16 level hbm | 330.9 FLOP/byte，value=330.9 | SS / ridge_flop_per_byte=330.9，SS / peak_tflops=2290.0，TS / ridge_flop_per_byte=296.0，TS / peak_tflops=2048.3 | 同一单位体系用运算峰除以该内存层带宽求 FLOP/byte。 |
| 脊点 precision bf16 level l2 | 77.9 FLOP/byte | — | ridge_point = peak_compute / peak_bw |
| 脊点 precision bf16 level nvlink | 2394.6 FLOP/byte | — | ridge_point = peak_compute / peak_bw |
| 脊点 precision bf16 level smem | 59.6 FLOP/byte | — | ridge_point = peak_compute / peak_bw |
| 脊点 precision bf16 level smem2tmem | 123.8 FLOP/byte | — | ridge_point = peak_compute / peak_bw |
| 脊点 precision bf16 level smem_write | 68.7 FLOP/byte | — | ridge_point = peak_compute / peak_bw |
| 脊点 precision bf16 level tmem | 123.8 FLOP/byte | — | ridge_point = peak_compute / peak_bw |

**历史规格表**

| 参数 | 值与单位 |
| --- | --- |
| B300 | Precision = FP16/BF16 Tensor，Ridge Point (FLOPs/Byte) = 2,250 / 8.0 ≈ 281.25 |
| B300 | Precision = FP8 Tensor，Ridge Point (FLOPs/Byte) = 4,500 / 8.0 ≈ 562.5 |
| B300 | Precision = FP4 Tensor，Ridge Point (FLOPs/Byte) = 13,500 / 8.0 ≈ 1,688 |
| B300 | Precision = FP32 CUDA，Ridge Point (FLOPs/Byte) = 75 / 8.0 ≈ 9.4 |
| B300 | Precision = TF32 Tensor，Ridge Point (FLOPs/Byte) = 1,100 / 8.0 ≈ 137.5 |

证据：`4169750 Oct25 p.5 单 GPU 各精度与带宽列`

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| 额定 Roofline 脊点 / FP64 合列 | 0.155844 FLOP/byte | HGX B300 单 GPU，1.2 TFLOPS ÷ 7.7 TB/s，两个发行表值均有舍入 |
| 额定 Roofline 脊点 / FP32 CUDA | 9.740260 FLOP/byte | HGX B300 单 GPU，75 TFLOPS ÷ 7.7 TB/s，两个发行表值均有舍入 |
| 额定 Roofline 脊点 / TF32 dense，sparse/2 | 142.857143 FLOP/byte | HGX B300 单 GPU，1100 TFLOPS ÷ 7.7 TB/s，两个发行表值均有舍入 |
| 额定 Roofline 脊点 / FP16 / BF16 dense，sparse/2 | 292.207792 FLOP/byte | HGX B300 单 GPU，2250 TFLOPS ÷ 7.7 TB/s，两个发行表值均有舍入 |
| 额定 Roofline 脊点 / FP8 / FP6 dense，sparse/2 | 584.415584 FLOP/byte | HGX B300 单 GPU，4500 TFLOPS ÷ 7.7 TB/s，两个发行表值均有舍入 |
| 额定 Roofline 脊点 / FP4 dense，单 GPU 印值 | 1818.181818 FLOP/byte | HGX B300 单 GPU，14000 TFLOPS ÷ 7.7 TB/s，两个发行表值均有舍入 |

<a id="layer-bandwidth"></a>

## 如何从设备条件推导峰值、占用率和 stage 数

峰值、ridge 和并发是模型计算，应先匹配精度、SS/TS 供数路径或每 CTA 的资源输入，再用对应配置实测验证。

**按给定资源或峰值推导**

| 计算对象与参数 | 计算结果 | 公式和使用条件 |
| --- | --- | --- |
| 层级带宽 level hbm | 6.92 TB/s | stored chip-level figure |
| 层级带宽 level l2 | 29.4 TB/s | stored chip-level figure |
| 层级带宽 level nvlink | 0.9563 TB/s | stored GB/s / 1e3 |
| 层级带宽 level smem | 38.418 TB/s | bytes_per_cyc_per_sm x sm_count x cudacore_ghz / 1e3 |
| 层级带宽 level smem2tmem | 18.5 TB/s | stored chip-level figure |
| 层级带宽 level smem_write | 33.316 TB/s | bytes_per_cyc_per_sm x sm_count x cudacore_ghz / 1e3 |
| 层级带宽 level tmem | 18.5 TB/s | stored chip-level figure |

<a id="stage-count"></a>

## 所需在途数及每级预算

公式和使用条件：按完成时延除以可持续每次间隔，向上取整后加一个缓冲级，并与 SMEM 容量核对。

**按给定资源或峰值推导**

| 计算对象与参数 | 计算结果 | 同次输入、中间量与可比较的分支 |
| --- | --- | --- |
| pipeline_stages latency 334.6 throughput 64.4 | stages=7 | in_flight_needed=5.2，smem_budget_per_stage_bytes=33353 |
| pipeline_stages op mma | stages=7 | in_flight_needed=5.2，smem_budget_per_stage_bytes=33353 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [逐组等待、组宽与轮转 mbarrier 的实测差异](../tensor/E20030-tensor-core-commit-wait-and-fence.md#depth-and-group-width) · [用 TMEM ILP 反算完成时延](../tensor/E20006-tensor-memory-load-store-and-wait.md#tmem-ilp-and-port)
