# E10029 RTX A4500 的报告可见资源

<a id="reported-device"></a>

## 报告里的容量、shared 与 profiler 版本怎样读？

Nsight Compute 的六份示例 Session 都给出 NVIDIA RTX A4500，CC 8.6、56 SM、位宽 320 bit。L2 是 5,242,880 B（5 MiB），block 可 opt-in 到 101,376 B shared（99 KiB）。设备报告的总内存为 20,937,506,816 B，约 19.50 GiB，这是该环境的可见字节数。

生产端 Nsight Compute Target 2023.3.0.0 build 33266684，命令路径标为 2023.3.1；CUDA 12.3、display driver 545.19。2025.4.1.0 是读取现存报告的版本。每份报告各含一个 action。

| 两份独立输入 | 同窗可比的量 |
| --- | --- |
| Sobel float / double，1024² 像素 | 22 / 34 regs/thread，31,872 / 628,032 ns |
| 8192² FP32 转置，shared tile 32×32 / 32×33 | 两份都是 4 个 global-load sectors/request，shared load bank conflicts 为 65,011,712 / 0 |
| addConstDouble / addConstDouble3，同为 1,048,576 个 double3 | global-load sectors/request 为 8 / 24，单 action 分别为 89,728 / 89,856 ns |

[Sobel 的源行与 long scoreboard 计数](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40007-pc-correlation-and-source-lines.md#measurement)

[三组示教报告的原计数与时长](../../profile/nsight-compute/nvidia-sm86/2023.3.0.0/E40018-rtx-a4500-sobel-transpose-and-double3-actions.md#samples)
