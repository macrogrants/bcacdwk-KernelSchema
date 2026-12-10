# GPU Wiki

按你要核对的问题选入口：设备规格走硬件、指令/访存测窗走微测、采集指标走性能报告、语言/指令语义走编程资料，本地复算走样例目录。

每个条目有唯一 E 号（文件名格式 `E编号-英文主题`）：`E1` 硬件、`E2` 微测、`E4` 性能报告、`E5`–`E9` 依次为 CUDA C++、CuTe C++、CuTe DSL、PTX、SASS。已知编号可直接搜文件名前缀（如 `E60001-`）；各层 README 按问题列下一层，最下层把正文与同号 TSV 放在一起。

<a id="by-card"></a>

## 按卡查规格与资源

从 [全部硬件卡档](hardware/README.md) 按厂商进入（[NVIDIA](hardware/nvidia/README.md) · [AMD Instinct](hardware/amd/README.md) · [平头哥 PPU](hardware/t-head/README.md)），查 SM/CU 预算、片上存储、显存带宽与厂规/模型口径。

- **常用主力卡与口径分界：** [E10001 B300](hardware/nvidia/E10001-b300-hardware-specifications.md#execution-limits)（SXM6 AC 148 SM 实机、CTA/SM shared 预算，含 [HGX 单卡与八卡 INT8 两张原厂表](hardware/nvidia/E10001-b300-hardware-specifications.md#hgx-int8)）· [E10020 MI355X](hardware/amd/E10020-mi355x-hardware-specifications.md#on-chip-memory)（gfx950 每 CU 160 KB LDS 与 64 banks）。
- **其余独立板档与按板型分流：** Tesla K40–V100、A100 两种 40 GB 板型及 RTX 2080 Ti / A6000 / A4500 见 [NVIDIA 按设备与板型索引](hardware/nvidia/README.md#by-measured-device)。H800 按板型分别查 [SXM5 FlashMLA 与仅标 SXM 的 chunk-scan](hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#h800-sxm-chunk-scan)、[仅标 SXM 的 GEMM](microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm) 与 [具名 PCIe 的 attention](microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h800-pcie)。
- **仅有实验图例的型号：** A2、A40、L40、Titan V、H20Z 等没有独立板档，按图例查 [NVIDIA 跨卡微测](microbench/nvidia/cross-card/README.md)。

<a id="by-instruction"></a>

## 按指令或访存查测法

从 [按卡与测量对象查微测](microbench/README.md) 进入，核对延迟、吞吐、工作集和计时窗口。

- **指令延迟与发射：** [E20001 B300 CREDUX 的依赖链与独立归约两个分母](microbench/nvidia/b300/arithmetic/E20001-warp-reduction-latency-and-throughput.md#credux-max-f32) · [E20031 B300 dense S8 warp MMA 的整卡 event 与每 SM 周期窗口](microbench/nvidia/b300/tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp)。
- **访存地址与 bank：** [E21101 H100 的 sector、half-line 与 shared bank](microbench/nvidia/h100/E21101-warp-address-sectors-and-shared-memory-banks.md)。

<a id="by-tool"></a>

## 按工具、平台和采集版查报告

从 [性能工具与平台](profile/README.md) 按工具、架构和采集版本进入，核对同一 action 的读写字节、时长、stall 采样与校准分母。

- **SM103（B300 / L20D）：** [2025.4.0.0 · E40001 B300 4096³ BF16 persistent-2CTA GEMM 热启动（同一 action DRAM 读写字节、时长与带宽）](profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#gemm-hot) · [2025.4.1.0 · E40002 L20D 五窗中位](profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch) · [2026.1 · B300 校准指标与 shared stride 自测](profile/nsight-compute/nvidia-sm103/2026.1/README.md)。
- **SM86（RTX A4500）：** [2023.3.0.0 · 六份示教报告与转置/访存复算](profile/nsight-compute/nvidia-sm86/2023.3.0.0/README.md)。

<a id="by-problem"></a>

## 按语言、接口和指令层查资料

从 [五种编程栈总览](programming/README.md) 跨栈查找，或直接进入对应栈：

- [CUDA C++（E5）](programming/cuda-cpp/README.md)：张量 ABI、数值舍入、launch 几何、stream 与库入口。
- [CuTe C++（E6）](programming/cute-cpp/README.md)：shape/stride、copy atom、scale 布局（如 [E60001](programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout)）与 collective 流水。
- [CuTe DSL（E7）](programming/cute-dsl/README.md)：Python/JIT 接口、TMA/UMMA 流水完成条件、独立参考与编译目标验证。
- [PTX（E8）](programming/ptx/README.md)：虚拟指令操作数、异步搬运与 mbarrier 完成协议、TMEM 生命周期与目标准入矩阵。
- [SASS（E9）](programming/sass/README.md)：同一 cubin 的函数相对 PC 配对（如 [E90001](programming/sass/E90001-cubin-function-offsets.md#same-cubin)）、绝对 PC 与源行映射。

需要离线复算或核对本地命令时，直接进入 [本地样例与输入](examples/README.md)（按访存、发射、算子、布局、性能报告、反汇编分目录，附运行环境与预期输出）。
