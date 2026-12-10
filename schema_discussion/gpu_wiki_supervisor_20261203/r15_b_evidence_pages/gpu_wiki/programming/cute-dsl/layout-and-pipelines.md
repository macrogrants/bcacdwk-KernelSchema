# CuTe DSL 的视图、stage 与分发


<a id="layout"></a>

## Python view 如何约束底层数据

按 Python 函数的实际 Tensor/layout、dtype、stride 和 A/B/C 角色核物理偏移。SM120 的多 tile 旧例中，recast 视图必须跟随动态循环当前 buffer。首 tile 成功仍要测后续 tile 和输出 state。

[按架构、操作和条件进入专题分册](layout-and-pipelines-layout-guide.md)。


[pipelines_O[split].consumer_release](call-pipelines-o-split-consumer-release.md)。

[pipelines_O[split].consumer_wait](call-pipelines-o-split-consumer-wait.md)。

[pipelines_O[split].producer_acquire](call-pipelines-o-split-producer-acquire.md)。

[pipelines_O[split].producer_commit](call-pipelines-o-split-producer-commit.md)。


[接口的参数、形状和实际转调](library-api-shapes-layout.md)。

[PORTABLE api 的具名调用（1）](portable-api-reader-contracts-1.md)。

[PORTABLE api 的具名调用（2）](portable-api-reader-contracts-2.md)。

[PORTABLE api 的具名调用（3）](portable-api-reader-contracts-3.md)。

[BLACKWELL api 的具名调用](blackwell-api-reader-contracts.md)。

[SM100 api 的具名调用](sm100-api-reader-contracts.md)。

[SM90 api 的具名调用](sm90-api-reader-contracts.md)。

[SM120 api 的具名调用](sm120-api-reader-contracts.md)。

[SM80 api 的具名调用](sm80-api-reader-contracts.md)。

[PORTABLE validation 的具名调用（1）](portable-validation-reader-contracts-1.md)。

[PORTABLE validation 的具名调用（2）](portable-validation-reader-contracts-2.md)。

[SM120 validation 的具名调用](sm120-validation-reader-contracts.md)。

[SM100 validation 的具名调用](sm100-validation-reader-contracts.md)。

[SM90 validation 的具名调用](sm90-validation-reader-contracts.md)。

[BLACKWELL validation 的具名调用](blackwell-validation-reader-contracts.md)。

[SM100 config 的具体条件](sm100-config-additional-contracts.md)。

[SM90 config 的具体条件](sm90-config-additional-contracts.md)。

[PORTABLE config 的具体条件](portable-config-additional-contracts.md)。

[BLACKWELL config 的具体条件](blackwell-config-additional-contracts.md)。

[PORTABLE api 的具体条件](portable-api-additional-contracts.md)。

<a id="stages"></a>

## Python pipeline 的 full 与 empty 如何推进

原 4.4.2 的 PipelineTmaAsync 里，producer_acquire 的 elect 和到达、TMA 完成记入 full barrier、消费者释放分别驱动不同计数。增加额外 warp 到达会改变 phase；据实际 pipeline 类和生产/消费组核参与者。

## 固定实现如何使用 stages


| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

[接口的参数、形状和实际转调](library-api-shapes-stages.md)。

[Python 调用 · 流水、张量和测试实参（1）](python-input-and-runtime-arguments-1.md)。

[Python 调用 · 流水、张量和测试实参（2）](python-input-and-runtime-arguments-2.md)。

[Python 调用 · 流水、张量和测试实参（3）](python-input-and-runtime-arguments-3.md)。

[Python 调用 · 流水、张量和测试实参（4）](python-input-and-runtime-arguments-4.md)。

[Python 调用 · 流水、张量和测试实参（5）](python-input-and-runtime-arguments-5.md)。

[Python 调用 · 流水、张量和测试实参（6）](python-input-and-runtime-arguments-6.md)。

[Python 调用 · 流水、张量和测试实参（7）](python-input-and-runtime-arguments-7.md)。

[Python 调用 · 流水、张量和测试实参（8）](python-input-and-runtime-arguments-8.md)。

[Python 调用 · 流水、张量和测试实参（9）](python-input-and-runtime-arguments-9.md)。

[Python 调用 · 流水、张量和测试实参（10）](python-input-and-runtime-arguments-10.md)。

[Python 调用 · 流水、张量和测试实参（11）](python-input-and-runtime-arguments-11.md)。

[Python 调用 · 流水、张量和测试实参（12）](python-input-and-runtime-arguments-12.md)。

[Python 调用 · 流水、张量和测试实参（13）](python-input-and-runtime-arguments-13.md)。

[Python 调用 · 流水、张量和测试实参（14）](python-input-and-runtime-arguments-14.md)。

[Python 调用 · 流水、张量和测试实参（15）](python-input-and-runtime-arguments-15.md)。

[Python 调用 · 流水、张量和测试实参（16）](python-input-and-runtime-arguments-16.md)。

[Python 调用 · 可实例化的 dtype 与 tile](python-configuration-and-runtime-arguments.md)。

<a id="impl-9546ca9e7e6a"></a>hd_padded=16 推出 52 stages 会超过 227 KB；实现按每 stage 的 KV 大小与余量取商，并把 stage 数截到 32。hd_padded≥32 时源注释给至多 26。 | 作者对该实现的说明 | [flash_fwd_sm100.py L350](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L350) |
| <a id="impl-ca4cc070bc3d"></a>SM120 的 tile 表按 99 KB SMEM 配置选择。 | 作者对该实现的说明 | [interface.py L461](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L461) · [interface.py L529](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L529) |
| <a id="impl-ea568b7d2863"></a>SM120 此路径使用 SM80 MMA，按 99 KB SMEM、128 threads（四 warp）布置。 | 作者对该实现的说明 | [interface.py L1006](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1006) · [interface.py L1364](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1364) |
| <a id="impl-8cdb69c84f8e"></a>SM12x 宽度≥32 的分支对 16K/32K/64K/128K 元素分别选 cluster 1/2/4/8，以满足 99 KB 预算。 | 作者对该实现的说明 | [cross_entropy.py L57](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L57) · [softmax.py L54](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L54) |
| <a id="impl-d7ed2a54ccfc"></a>SM12x 的 residual 配置对 FP32 采用更保守的 cluster 阈值以控制共享存储。 | 作者对该实现的说明 | [rmsnorm_config.py L65](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L65) |
| <a id="impl-71c1adfa0846"></a>Blackwell、FP32 且 N≥64K 时，4 个 SMEM stage 将双倍于 2 个 stage 的缓冲推过 227 KB；此 autotune 只尝试 2、3。 | 作者对该实现的说明 | [rmsnorm_config.py L294](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L294) |
| <a id="impl-a79bc3ecfebd"></a>FP32 backward 需两份共享张量，因此 SM12x 的 99 KB 路径收紧 cluster 门槛。 | 作者对该实现的说明 | [softmax.py L238](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L238) |
| <a id="impl-16ba4113b7f5"></a>d_chunk=256 使每个 stage 字节数加倍，A 的 stages 从 3 改成 2，以把 shared 预算控制在 228 KB 内。 | 作者对该实现的说明 | [_dkdv_d384_sm90.py L140](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L140) · [_dkdv_d512_sm90.py L130](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L130) |
| <a id="impl-908dc324c80d"></a>该分支先用 128 KiB 最小 shared 容量筛出可把 chunk 加宽的设备，举 A100 约 164 KB、server Blackwell/Hopper 约 228 KB 为例。 | 作者对该实现的说明 | [_utils.py L64](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L64) |
| <a id="impl-5b38b0b10046"></a>部署选保守 chunk 的 SM89/86/120/121 与可加宽的 SM90/100/103/110 分开；L20 backward 的较宽选择在作者微测约慢 45%。 | 固定源中的构建或调用条件 | [_utils.py L263](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L263) |

<a id="dispatch"></a>

## 怎样知道 Python 前端产生了 kernel

沿实际 import 和 wrapper 找所选 kernel，再核导入的发行 overlay、目标、编译日志和生成物。固定 FlashInfer 的 CuTe DSL 专用 103 runner 为 None，独立厂商示例的 103a 编译产物另有自己的发布版本和输入。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[按架构、操作和条件进入专题分册](layout-and-pipelines-dispatch-guide.md)。


[接口的参数、形状和实际转调](library-api-shapes-dispatch.md)。

[BLACKWELL implementation 作用域](blackwell-implementation-body-contracts.md)。

[PORTABLE implementation 作用域](portable-implementation-body-contracts.md)。

[SM100 implementation 作用域](sm100-implementation-body-contracts.md)。

[SM120 implementation 作用域](sm120-implementation-body-contracts.md)。

[SM80 implementation 作用域](sm80-implementation-body-contracts.md)。

[SM90 implementation 作用域](sm90-implementation-body-contracts.md)。
