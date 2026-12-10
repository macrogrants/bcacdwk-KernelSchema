# CuTe DSL 的视图、stage 与分发



<a id="layout"></a>

## Python view 如何约束底层数据

按 Python 函数的实际 Tensor/layout、dtype、stride 和 A/B/C 角色核物理偏移。SM120 的多 tile 旧例中，recast 视图必须跟随动态循环当前 buffer。首 tile 成功仍要测后续 tile 和输出 state。

[总元素数相等但分片不能 copy 的反例](copy-and-completion.md#partition)。

<a id="stages"></a>

## Python pipeline 的 full 与 empty 如何推进

原 4.4.2 的 PipelineTmaAsync 里，producer_acquire 的 elect 和到达、TMA 完成记入 full barrier、消费者释放分别驱动不同计数。增加额外 warp 到达会改变 phase；据实际 pipeline 类和生产/消费组核参与者。

[在实际 decoder 中区分 TMEM 读回、写入与 peer 完成](copy-and-completion.md#tmem-read)。

## 固定实现如何使用 stages



| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

<a id="pipeline-handoff"></a> **环形 stage 的一轮交接。** producer_acquire 等待当前槽空闲，producer_commit 或与该 pipeline 配套的 TMA 完成记账使数据可用；consumer_wait 等本 phase，consumer_release 在最后一次读/算术使用完成后归还槽。对于同一 stage，tx_count 是字节，CooperativeGroup 表述参与者，num_stages 是不同槽数，三者不能互换。若 consumer 过早 release，下一轮 producer 可覆盖仍在用的片段；漏掉 release 则可能在复用时停住。带 UMMA 的 pipeline 还要按异步 MMA 的完成协议选配套类型。[真实 KDA 的 G/K/V 和 accumulator 对应不同 stage](copy-and-completion.md#kda-stages)。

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

<a id="quack-build-and-tune"></a> **命中 QuACK 编译缓存就说明本形状选到了最快的 kernel 吗？** 编译对象缓存复用同一编译配置的工件；autotuning 结果缓存选择性能测试得到的配置。旧记录把 QuACK 的 reduction 与带融合 epilogue 的 GEMM 分开：相同输入表示不保证同一种 epilogue、varlen 索引或返回值。对 graph/torch.compile 还要核 fake/meta 的 shape 以及真实输出；仅命中磁盘缓存或预选候选不能证明数值与实际速度。[JIT 工件入口](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cache/jit.py#L1-L60) · [调参入口](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/autotuner.py#L1-L88)。

<a id="helper-layers"></a> **SM100 helper、SM103 Ultra helper 和已编译 executor 各自证明什么？** 一般 tiled MMA、blockscaled MMA 和 SM103 Ultra 的 helper 是不同选型点。先定 payload/scale 编码、scale vector、MMA tile、cluster 与 CTA group，再构造 shared 布局和 TMA atom；TMEM 的分配/取址/释放及读回 atom 仍要分别配对。旧 helper 名能定位设计意图，在当前 wheel 中是否可导入、can_implement 的布尔结果、最终 PTX/cubin 和板上验数是四层不同证据。[固定 4.4.0 的实际 gate 与编译结果](b300-blockscaled-gemm.md#compile-target)。

<a id="which-thread"></a> **当前 lane、warp leader 与 CTA。** thread_idx、warp_idx、lane_idx 和 block_idx 回答的是不同层级的位置。elect_one 只选当前参与 warp 中一个执行者；它不会为整个 cluster 选择唯一线程。make_warp_uniform 用于需要 warp 内一致的值。单线程发起的 TMA 和要求整个 warp 或 warpgroup 一致参与的矩阵操作要按各自的指令粒度使用，即使源码都由同一个 helper 调入。[选举指令的具体参与者](../ptx/instruction-wrappers.md#elect-sync)。

<a id="ring-phases"></a>

### 两级环形 pipeline 在重用第 0 槽时应等哪个 phase？

固定 CuTe DSL 的 make_pipeline_state 将 producer 起于 (index,phase)=(0,1)，consumer 起于 (0,0)。每次 advance 先加 index，达到 stages 才回到 0 并异或 1。两级时 producer 依次 (0,1)、(1,1)、(0,0)、(1,0)，consumer 对应 (0,0)、(1,0)、(0,1)、(1,1)。错把 slot index 当 phase 会在第二次访问同一槽时等错世代；还要配对 producer 提交与 consumer 释放。[advance 与翻相](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/CuTeDSL/cutlass/pipeline/helpers.py#L823-L850) · [初始状态](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/CuTeDSL/cutlass/pipeline/helpers.py#L896-L919)。

<!-- end ring-phases -->

<a id="bias-and-loss"></a>

### 非方形输出怎样查融合 bias 的广播方向？交叉熵可选梯度又怎样验？

固定 QuACK 的 RowVecLoad 长度为 N、沿 M 广播；ColVecLoad 长度为 M、沿 N 广播。取 2×3 的零矩阵，同时加 row=(1,2,4) 和 col=(10,20)，应得两行 (11,12,14)、(21,22,24)。原实现 N-major 的 col 向量可跨连续 epi_n 重用。[实际维度及寄存器复用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L384-L409)。

对不加类别权重的单行 logits=(0,ln 3)，target=1，loss=ln(4/3)，dx=(1/4,−1/4)。该发行版求 lse 后单独处理 ignore 与 target_weight，可按需写出 lse 与 dx。online 分支会依据 mdX 是否为空选择是否返回 exp_x；因此仅凭“需要梯度”不能断言一定走双遍。[两种归约与实际 loss](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L205-L238) · [可选梯度与忽略行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L240-L264)。

<!-- end bias-and-loss -->
