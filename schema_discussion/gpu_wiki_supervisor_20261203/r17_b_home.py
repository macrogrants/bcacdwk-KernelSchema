"""Home page retains stable R13/R14 entry fragments and the device catalog."""
from r17_b_compact import D,W,archives
ROOT='''# GPU Wiki

B300 的公开板型、历史算子设备名 L20D、编译目标 SM103 和报告中的实际设备各有独立证据。按手头要做的判断进入。

| 手头的问题 | 去哪里找 |
|---|---|
| 确认卡型、显存、每块可申请的 shared，或选择 FP4 峰值分母 | [按卡](#by-card) · [B300 卡档](hardware/nvidia/B300_hardware_datasheet.md#identity) |
| 判断依赖延迟、独立指令发射间隔或某个工作集的带宽 | [指令与访存](#by-instruction) |
| 写或移植算子，查 shape 门槛、输入编码、epilogue 和整块输出 | [编程](#by-problem) |
| 从 .ncu-rep 找一次 launch，核字节、周期和时间 | [Nsight Compute](#by-tool) |

<a id="by-card"></a>

## 按卡查规格与实机条件

B300 单卡、GB300 系统和算子任务别名分别按来源识别。算每卡峰值时选匹配的 dtype、block scale 和 SS/TS 操作数。算能否 launch 时用每 CTA 默认值、opt-in 上限和该函数请求。双卡传输还要分开记录发起 GPU 与方向。[设备身份](hardware/nvidia/B300_hardware_datasheet.md#identity) · [Tensor Core](hardware/nvidia/B300_hardware_datasheet.md#tensor-core) · [执行资源](hardware/nvidia/B300_hardware_datasheet.md#execution-limits) · [显存与带宽](hardware/nvidia/B300_hardware_datasheet.md#memory) · [P2P 方向](microbench/nvidia/B300/memory.md#p2p)

CATALOG

<a id="by-instruction"></a>

## 按指令或访存查测法

| 要改的条件 | 能回答这个变化的观测 |
|---|---|
| 前一条归约的结果喂给下一条，或改成多条独立链 | [B300 CREDUX.MAX.F32](microbench/nvidia/B300/warp-collectives.md#credux-max-f32) · [H100 warp 对照](microbench/nvidia/H100/warp-collectives.md#warp-mix) |
| 指针链越过 cache，或将 LDGSTS 替换为 TMA | [工作集、步数与 cycles/load](microbench/nvidia/B300/memory.md#pointer-chase) · [拷贝工况](microbench/nvidia/B300/memory.md#ldgsts-tma) · [报告同一 PC 的 SASS 与源码](programming/sass/b300-blockscaled-mma.md#report-source) |
| 将相关 MMA 累加链切成多条，或修改 block16 形式 | [MMA 发射窗](microbench/nvidia/B300/instructions.md#mma-issue) · [同一份 cubin 的机器指令](programming/sass/b300-blockscaled-mma.md#same-cubin) |

MEASURE

<a id="by-problem"></a>

## 按编程问题查合同

| 层级 | 最短可控对照 |
|---|---|
| CUDA C++ | 历史 MXFP4 输入用 M=129 的尾行和 K=32/64/256 检查入口。保留同一个点积，改变 alpha 和别名 C，整块 D 应分别为 28、14、15。[输入与参考](programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [实际分支](programming/cuda-cpp/b300-mxfp4-gemm.md#dispatch) · [整 D 对照](programming/cuda-cpp/b300-mxfp4-gemm.md#epilogue-oracle) |
| CuTe C++ | 按三个坐标核 scale 地址，给例 89 的 epilogue 明传 beta=1 才保留旧 C。换到其他代时按实际特化核 warp 数与 PIPE。[scale 布局](programming/cute-cpp/b300-blockscaled-gemm-layout.md#scale-layout) · [beta 和 C](programming/cute-cpp/b300-blockscaled-gemm-layout.md#epilogue) · [SM80 双精度](programming/cuda-cpp/target-selection.md#sm80-fp64-warp-count) · [SM90 SS](programming/cuda-cpp/target-selection.md#sm90-ss-pipe) |
| CuTe DSL | 从 K、cluster 和输入 dtype 的 Python 谓词到实际生成的模块。用独立保留的 A/B 与 scale 求 FP32 参考，再与设备输出比较。[准入](programming/cute-dsl/b300-blockscaled-gemm.md#input-contract) · [参考输入与输出](programming/cute-dsl/b300-blockscaled-gemm.md#reference-inputs) |
| PTX 与 SASS | 源码目标、PTX 拼写和最终 cubin 分别检查。用同一模块的函数与相对偏移，或同一报告 action 的绝对 PC 配准。[构建目标](programming/ptx/b300-blockscaled-mma.md#build-target) · [指令与完成协议](programming/ptx/operand-and-synchronization-contracts.md) · [同一函数的反汇编](programming/sass/b300-blockscaled-mma.md#same-cubin) |

**实现与诊断。** [CUDA 启动和数据移动](programming/cuda-cpp/launch-and-data-movement.md#cuda-runtime-decisions) · [CuTe 实例化失败](programming/cute-cpp/diagnosing-instantiation-errors.md#read-first-failing-predicate) · [CuTe C++ 流水](programming/cute-cpp/layout-and-pipelines.md) · [DSL 视图和参与者](programming/cute-dsl/layout-and-pipelines.md) · [由性能症状选对照](programming/cuda-cpp/kernel-optimization.md) · [CCCL 指令 wrapper](programming/ptx/instruction-wrappers.md)

**算子与组织方式。** [分组与量化 GEMM](programming/cuda-cpp/grouped-and-quantized-gemm.md) · [KV cache](programming/cuda-cpp/attention-cache-contracts.md) · [MoE 路由](programming/cuda-cpp/moe-routing-and-combine.md) · [GDN/KDA 状态](programming/cuda-cpp/recurrent-state-contracts.md) · [FA4、QSA 与 GDN 入口](programming/cute-dsl/operator-entry-points.md) · [分组 tile 到 expert 的边界](programming/cuda-cpp/grouped-tile-scheduling.md#problem-visitor-boundary) · [SM90 epilogue 同写 Aux 与 D](programming/cute-cpp/hopper-mma-operands.md#split-tree-aux)

<a id="by-tool"></a>

## 按工具、报告和采集窗查指标

| 报告身份 | 可核对的动作 |
|---|---|
| B300，NCU 2025.4.0.0，作者公开采集 | 取一个 action 的 DRAM 读写和原始时长，再按同 shape 比 tile N=128/256。放大方阵和换成非方阵会改变收益。[一次 launch](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#one-launch) · [两组方阵](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot) · [非方阵](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#rectangular) · [LDGSTS](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window) |
| L20D，NCU 2025.4.1.0，历史算子 | 分清同一 capture 中的 launch 数；把 CSV 的 ns 换成 µs 后再核 JSON。[原窗与缺项](profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch) |
| B300，NCU 2026.1.1.0，七组作者用例 | 用 suite、case、实际 ordinal 与 grid/block/cluster 选同一项；sm__cycles_active.max 的活跃周期用该项时钟解读。[500 个参考窗](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#active-cycles) |
| H100 PCIe，NCU 2025.1.1.0 | 按同一 launch 核 roofline 分子和分母。[吞吐与采集范围](profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md#same-launch) |

Moral 的原报告见作者公开发布包。历史算子的源码、输入与原时长按原包访问权回查；ATH 观测按各自的正式 UID 和原授权读取。
'''
def content():
    old=archives()['README.md']
    cats=[x for x in old if x.startswith(('**AMD 卡档','**NVIDIA 卡档','**t-head**'))]
    ms=next(x for x in old if x.startswith('**按卡和测量问题'))
    return ROOT.replace('CATALOG','\n\n'.join(cats)).replace('MEASURE',ms).strip()+'\n'
if __name__=='__main__':(W/'README.md').write_text(content())
