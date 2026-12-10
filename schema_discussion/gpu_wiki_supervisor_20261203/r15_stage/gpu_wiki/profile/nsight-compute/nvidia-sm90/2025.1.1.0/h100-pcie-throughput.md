# 既有 H100 PCIe 报告与其他工具的读法



<a id="same-launch"></a>

## 一份 roofline set 是否保证有读写总字节

CuTeX 原件 txl_fa_profile.ncu-rep 的设备为 H100 PCIe / CC9.0，采集 2025.1.1.0，本机导入 2025.4.1.0。raw 逻辑第 1、2、3 行对应表头、单位和唯一 launch。其 SM、DRAM、memory composite 是三个具有各自 sustained 分母的指标。精确 DRAM 总/读/写 byte 和 achieved active warp 四个键在该表缺失。原件含主机信息，按原受众回源。

<a id="other-cards"></a>

## 已有旧卡的观察怎样复用

原 SM120 GDN 笔记用 global LSU load lookup_hit 与 lookup_miss 重算子集比率，分母有别于综合 L1 sector 命中率。现存 Jetson Orin / SM8.7 的 decode 文字即使在 B200 目录也归原板型；单 kernel 与框架累计开销分别读。保留真实原卡、版次和作者方法；只给方法的资料只作旁注。

**H100 SXM 上的独立 Hadamard 实验。** 对 M=16,384、N=32,768、BF16，作者的 EPT=32 与 64 分别对应 1,024 与 512 线程/CTA，均为 1 CTA/SM。有效带宽为 2,512 和 2,102 GB/s。更大的每线程工作量并未加速这一题；同时观察到活跃 warp 更少且 long scoreboard 更高。要区分较少 shared 指令与较弱延迟隐藏，应对同输入分别核每 SM 可发射 warp 和有效字节。这里的作者工况与该页开头的 H100 PCIe 单 launch 来自不同设备。[作者比较的原窗口](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L1-L60)。

<a id="other-tools"></a>

## 时间线和 dispatch counter 各能回答什么

Nsight Systems 的 GPU projected duration 可按 NVTX 步骤量 graph 重放的时间线；eager event 的起止位置另查。已有 ROCprofiler 原章只能在原 AMD dispatch、counter、单位与采集范围内解释。未取得独立原报告与采集版的旧方法不另建目录。

[返回 GPU Wiki 目录](../../../../README.md#by-tool)

## 其他采样器如何命名端点和缓存事件



| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

<a id="history-8bda376decb0d8"></a> **generic / ncu-profiling-guide**。该工况应核 NCU 原采集版本、报告、launch 与分母。复放窗口与端到端时间分开。 原位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md@1-2`。

<a id="impl-cee269484e5b"></a>AMD 计数 TCP_TOTAL_READ 是所引资料的 L1 cache read 计数，用来调查缓存访问。 | 作者对该实现的说明 | [profile_guide.md L196](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/profile_guide.md#L196) · [profile_guide.md L196](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/reference/profile_guide.md#L196) |
| <a id="impl-fc24a09a7749"></a>AMD 计数 TCP_TCC_MISS 用于观察通往 L2 的 miss；解释前核具体 GPU 与计数范围。 | 作者对该实现的说明 | [profile_guide.md L197](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/reference/profile_guide.md#L197) · [profile_guide.md L197](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/profile_guide.md#L197) |
| <a id="impl-5ae65b53d009"></a>NCCL Inspector 的 P2P Recv 图按接收方向展示 bus 带宽和执行时间，区分 NVLink-only 和多节点。 | 作者对该实现的说明 | [README.md L17](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/grafana/README.md#L17) |
| <a id="impl-0ab7440a82d4"></a>NCCL Inspector 的 P2P Send 图按发送方向展示 bus 带宽和执行时间，区分 NVLink-only 和多节点。 | 作者对该实现的说明 | [README.md L18](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/grafana/README.md#L18) |
