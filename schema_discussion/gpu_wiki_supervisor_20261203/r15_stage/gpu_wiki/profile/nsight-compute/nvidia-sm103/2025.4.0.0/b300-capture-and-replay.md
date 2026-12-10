# NCU · 将外部 benchmark 限定为可比的采集窗口

这里以 2025.4.0.0 的公开 B300 捕获为目标条件，再看不同项目的 harness 改了哪些输入。项目代码说明采集方法，不能替代这台卡的报告。

<a id="range"></a>

### 同名 kernel 有多次调用，怎样只取得目标那一遍

先从指定输入的一次普通运行确认 kernel 名、发生顺序、grid/block 和校验状态。限定 NVTX 范围与 kernel 过滤后，launch-skip 只对匹配项计数，launch-skip-before-match 则对全部 launch 计数。Moral 原 BF16 在预热后仅取范围内一次普通 launch；与另窗的 graph 多次计时要分开。若范围里出现两次同名函数，不能把第一次性能计数与第二次 duration 相除。[公开 B300 的一次普通 launch](b300-bf16-gemm.md#one-launch) · [2025.4 过滤语义](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile)

<a id="single"></a>

### benchmark 的 --ncu-single 与 graph 均值是同一结果吗

FlashInfer 的 RoPE/FP8 cache 示例表明两者走不同控制流。single-run 仅执行一次 execute()，在 NVTX range 弹出前同步 GPU，随后直接返回五个空的计时结果；普通路径才进入 CUDA graph 计时。该选项使外部采集器容易选择一次调用，并不自行产生 graph 均值。其他脚本若只有命令示例，先核实际执行的入口与开关，不给示例命令补填 collector 或计数值。[单次与 graph 分支](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope_quantize_fp8_append_cache.py#L200-L214) · [实际入口选项](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope_quantize_fp8_append_cache.py#L276-L298)

<a id="checks"></a>

### 开 source counters 或省掉参考后，怎样仍然验证结果

固定 AKA launcher 需要 launch-skip≥0、launch-count≥1，使用匹配名、跳过数和计数选择采集。清除旧同名文件后须确认新 rep 已生成，导入后逐个核 action。默认 full、以及可能传入的 --kill yes，会影响目标进程能否运行结尾的验证；应先用相同输入单独取得正确性结果。CuTe 示例中的 --skip_ref_check（或项目自己的同义选项）只改变验证动作。--iterations、--warmup_iterations 是应用调用次数，不等于 NCU 为同一 action 重放了多少 pass。[AKA 参数检查、输出与采集](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/ncu_profile.py#L223-L281)

<a id="cross-rank"></a>

### 多 rank 配方在别的 GPU 上能复用哪些部分

DeepGEMM 的原脚本先暖 JIT 缓存，随后用 application replay、PmSampling 和 SourceCounters，按实际多 rank 参与者设置通信器与锁步，并筛一个具名 SM100 kernel。profile-only 分支和正确性运行分别存在。迁到其他卡先重新解析实际函数、参与 rank 数、可用 section 与是否需要 lineinfo，再确认每一遍重放稳定命中同一调用。不要把原脚本的 SM100 过滤名倒推成 B300 的实测。[多进程过滤和采集集合](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/scripts/run_ncu_mega_moe.sh#L48-L86)

<a id="raw"></a>

### 为什么 helper 的 0 与原字段缺失不是一回事

在宽 CSV 先读字段行、单位行和属于同一 launch 的值。AKA 解析器在能读取明确的 DRAM 总字节时优先使用；若拆成读写，必须两侧同时有值才能相加。若 L2 已给 byte，不应再把另一列 sector 乘 32 后叠加。原 helper 的回退可选 range 0/action 0，因此请求的 kernel 未命中时须再比 action.name()。对可加计数检查总量，比例或均值不在来源不同的样本间直接相加。[读表及数据归并](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/ncu_profile.py#L32-L158) · [真实报告的字段结构与可用分母](b300-resource-and-rollup-checks.md#structure)

[返回NCU 专题](b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../../../README.md)
