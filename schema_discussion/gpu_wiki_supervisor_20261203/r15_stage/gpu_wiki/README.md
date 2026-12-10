# GPU Wiki

B300 专题从一份运行过的 MXFP4 GEMM、一组可重新编译的公开实现，以及带原始指标的 B300 报告出发。选择手边的问题，即可跳到卡型字段、测量行、代码或报告中的一次 launch。Moral 的公开报告可从作者发布包下载；历史算子包与 ATH 正式接口的定位供已有权限的读者回查，引用某页时须按该条来源的受众和许可。

<a id="by-card"></a>

## 我手上是哪块卡

- 想确认 **NVIDIA B300 SXM6 AC、NVIDIA L20D、CC 10.3** 分别能识别什么，查公开板型和历史设备原名的来源。[设备身份](hardware/nvidia/B300_hardware_datasheet.md#identity)
- 确定 block 的共享内存能否申请，查看实例的每 CTA 默认值、opt-in 上限和每 SM 容量。估算 FP4 计算上限时，另选与精度和系统规模一致的规格分母。[执行资源](hardware/nvidia/B300_hardware_datasheet.md#execution-limits) · [Tensor Core](hardware/nvidia/B300_hardware_datasheet.md#tensor-core)
- 查单卡显存与板级规格，或判断双卡带宽矩阵里谁发起、数据向哪端移动。[显存](hardware/nvidia/B300_hardware_datasheet.md#memory) · [双卡端点](microbench/nvidia/B300/memory.md#p2p)

<a id="by-instruction"></a>

## 我关心哪条指令或访存路径

| 手上的问题 | 直接读取 |
|---|---|
| 下一条 warp max 依赖上一步的结果，要等多少周期？如果有很多独立归约呢？ | [B300 的 CREDUX.MAX.F32](microbench/nvidia/B300/warp-collectives.md#credux-max-f32) · [H100 的作者对照](microbench/nvidia/H100/warp-collectives.md#warp-mix) |
| 单条依赖 load 越过缓存后用时如何变化？ | [按工作集和计时器读指针链](microbench/nvidia/B300/memory.md#pointer-chase) |
| 怎样从 CUDA 源行找到 B300 的 LDGSTS？ | [同一 action 的源码、PTX 与 SASS](programming/sass/b300-blockscaled-mma.md#report-source) · [同卡拷贝协议](microbench/nvidia/B300/memory.md#ldgsts-tma) |
| 想比较 MMA 的发射间隔和整核时间，或核实 block16 编译出了哪条机器指令。 | [MMA 发射窗口](microbench/nvidia/B300/instructions.md#mma-issue) · [例 89 的同一 cubin](programming/sass/b300-blockscaled-mma.md#same-cubin) |

<a id="by-problem"></a>

## 我要写或改一个 GEMM

1. 接已有 L20D 算子的 payload 和 scale，从最小手算题核对符号、半字节顺序、K32 分组、alpha 与 C。若改尾块，接着对同一候选的参考输出。[CUDA 输入合同](programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [手算及验收](programming/cuda-cpp/b300-mxfp4-gemm.md#reference-check)
2. 移植到 CuTe C++ 时先算两块 scale 缓冲区的实际地址。用 CuTe DSL 时，先把 K 的对齐门禁和 cluster 的要求跑一遍。[主机可跑的 CuTe 布局例](programming/cute-cpp/b300-blockscaled-gemm-layout.md#scale-layout) · [Python 参数检查](programming/cute-dsl/b300-blockscaled-gemm.md#input-contract)
3. 想适配旧 CUDA 的 alpha、加数 C 或原位写回，用 28、14、15 三个整矩阵结果辨认 epilogue。[参考的正常调用](programming/cuda-cpp/b300-mxfp4-gemm.md#epilogue-oracle) · [例 89 的 beta](programming/cute-cpp/b300-blockscaled-gemm-layout.md#epilogue) · [DSL 的输出缓冲区](programming/cute-dsl/b300-blockscaled-gemm.md#reference-inputs)
4. 修改其他架构的既有模板时，查看对应的特化及断言。[SM80 双精度 tile 至少需要几个 warp](programming/cuda-cpp/target-selection.md#sm80-fp64-warp-count) · [SM90 的 A、B 能否用不同 stage 数](programming/cuda-cpp/target-selection.md#sm90-ss-pipe)
5. 已有源码和目标名，想确认编译结果，生成版本固定的 PTX，随后只反汇编由它得到的 cubin。[三种目标和构建命令](programming/ptx/b300-blockscaled-mma.md#build-target)

<a id="by-tool"></a>

## 我要读 Nsight Compute

- **NCU 2025.4.0.0，公开 B300 BF16。** 从作者的原包离线导入，读取同一 launch 的 DRAM 读写与时间，再换一个输入尺寸看判断是否改变。[取报告](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#one-launch) · [两种方阵的配对 launch](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot) · [非方阵的两次 launch](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#rectangular)
- **NCU 2025.4.0.0，公开 B300 LDGSTS。** 用相同报告识别一条指令的地址与整次 kernel 的字节数。[搬运报告](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window)
- **NCU 2025.4.1.0，历史 L20D MXFP4。** 按原有访问权限从 CSV 找到 case 0 第一次采集，按 ns 对 JSON 的 µs，再辨认一个 capture 含两条 launch 的情形。[原窗定位](profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch)

## 按实际算子查合同

- GEMM 的分组、掩码与 scale。[分组与量化 GEMM](programming/cuda-cpp/grouped-and-quantized-gemm.md)
- 注意力中的稀疏索引、页表、量化与 LSE。[注意力与 KV cache](programming/cuda-cpp/attention-cache-contracts.md)
- token 路由到专家后怎样回写以及 recurrent 算子的最终 state。[MoE](programming/cuda-cpp/moe-routing-and-combine.md) · [GDN 与 KDA](programming/cuda-cpp/recurrent-state-contracts.md)
- 四题包的 baseline、selected 与 production 入口。[FA4、QSA 和 GDN](programming/cute-dsl/operator-entry-points.md)

需要分组 FP4 GEMM 时，可先用同一组 K=768/769 检验宿主能看到哪些形状，再看 A/B、scale 与 accumulator 各自的级数。[SM103 宿主准入](programming/cute-cpp/b300-blockscaled-gemm-layout.md#host-shape-and-vector) · [固定模板的级数](programming/cute-cpp/selecting-a-collective.md#independent-stage-depths)

## 按实现问题查栈

| 栈 | 有材料的技术页 |
|---|---|
| CUDA C++ | [数据、启动与验收](programming/cuda-cpp/launch-and-data-movement.md) · [实际库分发](programming/cuda-cpp/target-selection.md) · [根据症状选改动](programming/cuda-cpp/kernel-optimization.md) · [已有旧卡工况](programming/cuda-cpp/historical-techniques.md) |
| CuTe C++ | [张量视图与流水](programming/cute-cpp/layout-and-pipelines.md) · [SM103 blockscaled 的 atom 和 scale](programming/cute-cpp/b300-blockscaled-gemm-layout.md) |
| CuTe DSL | [Python 视图、参与者和后端](programming/cute-dsl/layout-and-pipelines.md) · [SM103 发行版本与产物](programming/cute-dsl/b300-blockscaled-gemm.md) · [已有旧卡工况](programming/cute-dsl/historical-techniques.md) |
| PTX | [操作数与同步](programming/ptx/operand-and-synchronization-contracts.md) · [CCCL wrapper 与 guard](programming/ptx/instruction-wrappers.md) · [SM103 ISA 与实编](programming/ptx/b300-blockscaled-mma.md) · [既有架构迁移经验](programming/ptx/historical-techniques.md) |
| SASS | [同构建函数、同报告地址与缺失的行表](programming/sass/b300-blockscaled-mma.md) |


## 查现有型号与测法

**AMD 卡档**　[MI300X](hardware/amd/MI300X_hardware_datasheet.md) · [MI308X](hardware/amd/MI308X_hardware_datasheet.md) · [MI355X](hardware/amd/MI355X_hardware_datasheet.md)

**NVIDIA 卡档**　[A100-SXM-80GB](hardware/nvidia/A100-SXM-80GB_hardware_datasheet.md) · [B200](hardware/nvidia/B200_hardware_datasheet.md) · [B300](hardware/nvidia/B300_hardware_datasheet.md) · [H100-PCIe](hardware/nvidia/H100-PCIe_hardware_datasheet.md) · [H100-SXM](hardware/nvidia/H100-SXM_hardware_datasheet.md) · [H100](hardware/nvidia/H100_hardware_datasheet.md) · [H200](hardware/nvidia/H200_hardware_datasheet.md) · [H20](hardware/nvidia/H20_hardware_datasheet.md) · [H800-SXM5](hardware/nvidia/H800-SXM5_hardware_datasheet.md) · [L20](hardware/nvidia/L20_hardware_datasheet.md) · [RTX-4090](hardware/nvidia/RTX-4090_hardware_datasheet.md) · [RTX-5080](hardware/nvidia/RTX-5080_hardware_datasheet.md) · [RTX-5090](hardware/nvidia/RTX-5090_hardware_datasheet.md) · [RTX-PRO-5000-Blackwell](hardware/nvidia/RTX-PRO-5000-Blackwell_hardware_datasheet.md) · [RTX-PRO-6000-Blackwell-Max-Q](hardware/nvidia/RTX-PRO-6000-Blackwell-Max-Q_hardware_datasheet.md) · [RTX-PRO-6000-Blackwell-Workstation](hardware/nvidia/RTX-PRO-6000-Blackwell-Workstation_hardware_datasheet.md)

**t-head**　[PPU001](hardware/t-head/PPU001_hardware_datasheet.md)

**按卡和测量问题**　[B200 / instructions](microbench/nvidia/B200/instructions.md) · [B200 / memory](microbench/nvidia/B200/memory.md) · [B300 / instructions](microbench/nvidia/B300/instructions.md) · [B300 / memory](microbench/nvidia/B300/memory.md) · [B300 / warp-collectives](microbench/nvidia/B300/warp-collectives.md) · [H100-PCIe / instructions](microbench/nvidia/H100-PCIe/instructions.md) · [H100-PCIe / memory](microbench/nvidia/H100-PCIe/memory.md) · [H100 / memory](microbench/nvidia/H100/memory.md) · [H100 / warp-collectives](microbench/nvidia/H100/warp-collectives.md) · [H200 / instructions](microbench/nvidia/H200/instructions.md) · [RTX-5080 / instructions](microbench/nvidia/RTX-5080/instructions.md) · [RTX-5080 / memory](microbench/nvidia/RTX-5080/memory.md) · [PPU001 / memory](microbench/t-head/PPU001/memory.md)

## 按采集器和权限回源

[H100 PCIe，NCU 2025.1.1.0 的 roofline 范围](profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md#same-launch)。[B300，NCU 2026.1.1.0 作者登记的七个 suite 与 500 个 active.max 参考窗](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#active-cycles)。[用字段、分母和缺值复核瓶颈标签](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#classifier)。

公开资料保留项目、提交、技术行或厂商原章节。ATH 内容按原授权以正式 UID 回证。历史算子页中的验证结论、文件标识和冻结版本供已有原包访问权的读者复查，原输入与时长保留在原系统。CUDA C++、CuTe C++、CuTe DSL、PTX、SASS 分别记接口、源码或实际构建层的证据。报告的采集器在路径上，本机复导的版本列在正文。
