# GPU Wiki · B300 样章

这组页面从一份运行过的 MXFP4 GEMM、一组可重新编译的公开实现，以及带原始指标的 B300 报告出发。选择手边的问题，即可跳到卡型字段、测量行、代码或报告中的一次 launch。Moral 的公开报告可从作者发布包下载；历史算子包与 ATH 正式接口的定位供已有权限的读者回查，引用某页时须按该条来源的受众和许可。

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
