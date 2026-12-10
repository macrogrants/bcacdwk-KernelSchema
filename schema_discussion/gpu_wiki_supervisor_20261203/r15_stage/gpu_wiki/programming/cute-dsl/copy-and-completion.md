# CuTe DSL copy · 先选分片，再选完成协议

cute.copy 的调用拼写相同。要决定下一条读能否开始，先写下 atom、源与目的空间、谁发起、由哪个事件证明完成。V/Rest 形状不合法时在生成阶段就应处理，绕过等待则是另一类错误。

<a id="partition"></a>

### 两边的元素总数一样，可以直接 copy 吗

先按同一个 CopyAtom 的线程/值布局分区。固定版的接口对主 tensor 核元素位宽、rank 和相应 mode 的大小；分片的通常形状是 (V, Rest...)，mode 1 的 size 必须相同。若一侧逻辑 shape 为 (4,8)，另一侧为 (8,4)，两边都是 32 个元素，但 Rest 分别为 8 与 4，不能因此匹配。使用 pred 时，其 profile 要与 atom 消费 V 后余下的 mode 相容；该实现把 V 的嵌套 rank 限为至多 2。

快速检查可对已经分区的对象运行下列两项，然后按 atom 验证方向、地址空间和位宽。

~~~python
assert cute.rank(src_part) == cute.rank(dst_part)
assert cute.size(src_part, mode=[1]) == cute.size(dst_part, mode=[1])
~~~

[CopyAtom 接口与限制](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/CuTeDSL/cutlass/cute/algorithm.py#L486-L561)

<a id="tma"></a>

### TMA 的多播参数和普通 pred 有什么区别

TMA 从 global 将 tile 写到 shared 时，producer 要有该组 tensor map、目标 stage 和跟踪完成字节的 mbarrier；向多个 CTA 广播时还需指定目的 rank 的 mask。pred 决定哪些逻辑位置参与，mcast_mask 决定哪些 CTA 收到 tile，二者作用不同。在此版 CuTe 的 TMA 调用面，atom 可接收 tma_bar_ptr、mcast_mask、cache_policy。由原 atom 管单线程发起的情形不要另在外部任意缩窄选举范围。反向 TMA store 的完成用其 bulk group 协议。[TMA 变体与谓词](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/CuTeDSL/cutlass/cute/algorithm.py#L529-L560) · [按搬运方向核完成机制](../ptx/operand-and-synchronization-contracts.md#memory)

<a id="tmem-read"></a>

### 为什么从 TMEM 读回后要区分 producer 与 consumer 的到达

FlashInfer 固定 GQA decode 中，colsum_load 先等待本 phase 的 producer 屏障，从该 phase 的 TMEM 分片读到新建的 Float32 寄存器 tensor，再执行 fence_view_async_tmem_load，通知 consumer 后才返回寄存器值。初始化 O/colsum 用相反方向的 TMEM store atom，最后执行 store 侧 fence。把另一段局部变量硬套进来会混淆源、目的、屏障和 phase；真正决定选择的是这四项。[读回和初始化的两个方向](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1390-L1414)

<a id="peer"></a>

### 同一个 peer store 能给 max 和 sum 共用一把屏障吗

在同一 decoder 的 cluster 蝶形归约中，第 i 步取 peer rank = 当前 split id XOR (1 << i)，仅处理该掩码小于 kv_splits 的步。目的 shared 指针和到达用的 mbarrier 都映射到这个 peer。发送后先作 CTA acquire-release fence，再在本 CTA 等配对的本地 barrier，读取收到的值。前一轮对 score 取 max，后一轮对 colsum 做加法；它们使用不同缓冲片及屏障段，后一段的索引在 max_reduction_iters 后开始。把这两处合成“copy 到 shared”会丢失屏障身份和归约操作。[max 的 peer 地址与本地等待](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1739-L1758) · [colsum 的第二段屏障](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1774-L1792)

[返回CuTe DSL copy 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)

<a id="ordinary-async"></a>

### 普通 cp.async 与 TMA 可以共用一个完成信号吗

在 paged GQA 中，长度、页表下标这类 Int32 标量用 32-bit CopyG2SOp，从 global 送到 shared；越界页不去读，而是写 −1。此处 warp 同步并提交普通 cp.async 的组。紧接着 Q 的 tile 由 TMA 读取，显式把 q_load_mbar 交给 TMA atom；K/V 则使用本次 kv_handle.index 和 kv_handle.barrier，不能把 Q 或上一阶段的 barrier 代入。另一份非分页 reduction 中，32-bit Float32 的普通 cp.async 搬运各 split 的 max/sum，等待组完成后才用这些量按 exp2(max_partial−max_final) 校准并相加。两者都曾拼为 cute.copy，却不能用同一个 wait 完成消费者交接。[32-bit 元数据加载](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L630-L658) · [页表提交、Q barrier 与 K stage](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1027-L1083) · [split 统计量的提交、等待与归并](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1910-L1957)

<a id="store-output"></a>

### Q/K/V 都是 TMA 时，写 O 为什么仍是另一类调用

paged GQA 的 O 使用从 shared 写到 global 的 TMA atom。先等负责产出最终 sO 的参与者进入 sO_final_nbar，再发起输出搬运。它与反向的 Q/K/V 载入方向、tensor map 以及完成/重用协议不同；以 full barrier 等到生产者写完，不能代替异步 store 完成后对源缓冲复用的判断。[V 阶段与 O 输出](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1164-L1206)

<a id="kda-retiling"></a>

### 局部名称 A_tiled_copy 能证明它按 MMA 的 A 坐标排列吗

不能从变量名判断。cuLA 此版 SM100 的 KDA WIP 源在相同局部实现中让 A_tiled_copy、C_tiled_copy 通过 make_tiled_copy_B 对齐 B 的分片，D_tiled_copy 则取 make_tiled_copy_A；输出按 make_tiled_copy_C。要检查读到哪块数据，应从定义追到所选 tiled MMA、转置 atom、thread slice 和 partition_S/D。半尺寸路径把逻辑 K 从 128 分成 64 一半，寄存器分片由 16×8×16 的 warp MMA 组织。原位显示三组不同命名的 copy 也不能据此多算三次独立访存限制。这里是源码中的分工，不把 WIP 变体说成已验证的产线速度。[半尺寸分片与 warp MMA](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2258-L2278) · [局部命名与实际 A/B/C 分片](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5024-L5097)

<a id="kda-stages"></a>

### KDA 中从 Tensor Memory 读部分积后，何时能写下一个 stage

在这个 chunkwise 例里，G/Q/K/V 的 TMA 各取对应 producer handle 的共享 stage，MMA 产生的中间值再沿 TMEM→寄存器的分片读回。向 shared 写入 pseudo-V 后要按该生产者的 handle 提交；消费 gate 或 K/Q 时使用其自己的 wait_and_advance 取得的 index。比如把 K 的 stage index 替给刚就绪的 G，即使两个 shared view 一样大，数据仍不是同一轮。后段读取已求出的 KK 逆矩阵与 QK 时，分别采用 inverse_dtype、io_dtype 的 atom。[四个输入的独立 TMA stage](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1568-L1633) · [部分积和 pseudo-V 的交接](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2634-L2690) · [G/K 的消费阶段](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2848-L2890) · [KK 与 QK 的实际元素类型](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3408-L3416)

<a id="predicated-tail"></a>

### 向量化写回在尾块上要屏蔽哪一项

QuACK Hadamard 的 direct tail-store 先把每线程的寄存器值重排，并乘 scale 后转输出元素类型。CopyUniversalOp 的宽度是 copy_vecsize × dtype.width；将线程/值布局与真正的 global 目的分区配对。row_is_valid 先排除无效行：整 N 可直接写，非整 N 则从 identity tensor 取出每个目的坐标，再由有效 N 的谓词屏蔽末向量。只屏蔽行而遗漏列仍可能越界。[如何建立向量宽度和 TV 布局](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L642-L666) · [两步边界检查及写回](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L773-L800)
