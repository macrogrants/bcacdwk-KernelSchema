# SM120 · CuTe DSL 状态、访存与编译的反例

以下为固定旧树 ebce3d754c46287d8008352c0a012b12f4f0651c 的内部作者观察。每题按原实现、卡和版本解释，不把量化指标或故障归为 B300 的通用保证。

<a id="version-abi"></a>

### JIT 编译时的签名和 warm executor 为什么不同

旧 cutlass-dsl 4.4.2 与 vendored flash-attn.cute 的内部 API 可不兼容，先按 vendor revision 的实际依赖重现。cute.compile 的冷调用需要编译期参数；返回 executor 中已固化的 Constexpr 不在 warm 运行时 ABI 中，只传声明所需的动态 tensors/Int32，并保留顺序。不要拿一次成功导入替代这一检查。 原权限位置 `cute-442-vendor-flash-attn-pitfalls.md 1-2`；`gdn-chunk-fwd-pitfalls.md 91-113`；`sm120-tma-warp-spec-pitfalls.md 137-170`。

<a id="copy-align"></a>

### BF16 的 128-bit cp.async 如何同时满足线程载荷和每行对齐

每线程 16 B 对应连续 8 个 BF16，旧例的 (1,4) val_layout 只有 8 B。shared 下一行也要保持 16 B：K=128 时 row stride 改为 136 可保持 8 元素对齐，改为 130 不行。K/Q 归一化张量若按 (B,H,T,K) 存储，固定 B/H 后的 (T,K) 更容易给出连续内轴；DLpack 标记的对齐仍必须真实成立。原 .cg 普通 cp.async 只允许 16 B 的形式，直接把该 atom 改成 8 B 并不能作为合法回退。 原权限位置 `gdn-chunk-fwd-pitfalls.md 15-51, 52-69, 70-90`；`gdn-decode-pitfalls.md 31-51, 52-64`。

<a id="tma-participation"></a>

### TMA 的 full barrier 少了哪一次到达会挂起

在所记版本中，PipelineTmaAsync 的 producer_acquire 已按参与者设置预期事务，TMA 自身完成相应字节，producer_commit 可为空操作。只让 tidx==0 进入另有 warp 级选举的 producer 通路、或向同一 barrier 任意再加到达，都会改变本 phase 的记账。该 SM120/4.4.2 SF 实验选择独立普通 cp.async 的 commit/wait，让 SF 与原 TMA 的固定 tx_count 各自完成。迁到别版应重新读实际 pipeline 类。 原权限位置 `gdn-chunk-fwd-pitfalls.md 248-287, 288-319, 208-247`；`gdn-decode-pitfalls.md 141-171`；`nvfp4-gemm-pitfalls.md 62-99`。

<a id="tma-small"></a>

### 用一个小 tile 证明输出正确后还缺什么

串行 state 依赖、额外同步与低驻留可能使 TMA+warp-specialization 在小 tile 比旧 cp.async 更慢，即便输出相同。4096 个值由 96 个 consumer 整除切分会留 64 个余项；应明确分配尾部并检查每个位置只写一次。GDN 的最终验收还含 final_state，并要求指定的预处理每次重算，只有输出的 harness 不足。 原权限位置 `gdn-chunk-fwd-pitfalls.md 320-359, 360-384, 620-639`。

<a id="state-dataflow"></a>

### 怎样决定 GDN 的 K、V 与 FP32 state 应放在哪里

V 只用一次不自动适合逐元素 global 读，先核它是否真走 vector load。消掉 STS.U16 后还要看 LDS、pack 和 barrier。Kᵀ·diag(decay)·V 的衰减沿 token 维可交换到 V 上，能去掉一块 K scratch；若坚持转置 K，则 LDSM 的 atom 取向和指针对齐均要随新布局改变。旧实验以寄存器保持 FP32 state，只将 BF16 MMA 的桥接值走 shared。融合后短寿命 acc_qS 若能跨两个阶段保留可省一次 global 往返；更宽输出仍要核 register fragment 与 GMEM 两侧都连续。 原权限位置 `gdn-chunk-fwd-pitfalls.md 385-404, 405-422, 423-446, 447-473, 474-490, 508-525, 189-207`。

<a id="register-cliff"></a>

### 为什么减了 shared 或多加一个 iterator 反而变慢

CuTe DSL 的 helper 被内联时，拆函数不会自动缩短值的实际活跃区间。原 GDN 试验中，v-outer/t-inner 会使多组 state 同时活跃；交换循环后再添加 iterator，而不是在已接近寄存器极限的版本中叠加。原形状 BV=16 是可用控制；更大 BV 可能使驻留下降，或让 L1 hit 上升而 wall 不变。拆 K 到多个 warp 后还需 shared 跨 warp 归约，省掉的局部等待须与这份开销同窗对比。 原权限位置 `gdn-chunk-fwd-pitfalls.md 491-507, 114-131, 132-164, 165-188`；`gdn-decode-pitfalls.md 217-232, 102-119`。

<a id="validate-loop"></a>

### 为什么只跑一个 tile、只看 NCU 或只开缓存会误判

多 tile 会暴露静态视图在动态 K 循环里被错误复用、五维 shared 切片与 LDSM 物理地址不符等问题。用两个不同的 K tile 和各自 scale，核完整输出/状态；若复算是 ABI 要求，不能缓存 K0/K_inv 代替本次计算。Copy atom 的 Bx2/Bx4 改变静态布局时应分别编译 launcher。缓存提示、寄存器双缓冲或 K 手动展开既要过同输入数值，也要过原基线：NCU 的 bytes/duration 可解释其本次采集，生产时延另在同进程配对或时间线取得。 原权限位置 `gdn-chunk-fwd-pitfalls.md 526-539, 540-560, 561-580, 581-601, 602-619`；`nvfp4-gemm-pitfalls.md 14-40, 100-121, 122-145`。

<a id="frontend-details"></a>

### 哪些是 SM120/旧 DSL 使用边界，哪些是硬件能力

SM120 与 SM100 数据路径不能按 Blackwell 名称互换。旧版示例中的 get_value 需要坐标/分量并消费底层 raw_value，不能把 Numeric proxy 当作原始 MLIR value；recast_tensor 改元素 Numeric 表示，不是任意修改为 vector 类型。cpasync.CopyOp 是抽象基类，需选具体方向。cache operator 与显式 L1 eviction hint 的组合受语法限制。4.4.2 的 cute.struct/MemRange 有标注求值、构造位置和 kernel 形参适用边界；字符串化注解或不合法动态 Int32 ceil_div 会在前端/MLIR 被拒。应先用最小原调用验证，再把失败归因于某条设备指令。 原权限位置 `gdn-decode-pitfalls.md 12-30, 193-216, 233-252, 65-81, 82-101, 172-192`；`sm120-tma-warp-spec-pitfalls.md 9-33, 34-60, 61-106, 107-136`。

<a id="cache-shared"></a>

### L1/TEX 的综合命中率能否证明 global load 命中

旧 SM120 工作负载包含 shared 操作和极少的控制性 global load。综合 sector hit rate 可非零，即使目标 global 路径是流式。要解释 global 读取，仅用对应 global LSU 的 lookup_hit 与 lookup_miss 形成 hit/(hit+miss)，分母为零时留缺项；再比较 DRAM/L2 的所采字节和同一时间窗。不能用提高/降低某个百分比代替 wall time。 原权限位置 `gdn-decode-pitfalls.md 120-140`；`sm120-ncu-l1-hit-rate-shared-pollution.md 1-2`。

<a id="scale-storage"></a>

### scale buffer 的分配字节都是逻辑 scale 吗

旧 SM120 某个布局的 SF 每个 atom/stage 占 512 B，真正携带值的是其中 64 B；其余由索引和广播布局形成。若改成较紧凑表示，要连同 MMA 的 lane→scale 映射验证，不能只减小分配大小。这个 8 倍差只属于文中那一布局。 原权限位置 `nvfp4-gemm-pitfalls.md 41-61`。

<a id="attention-route"></a>

### 客户端架构可否继承服务端的注意力快路径

在旧 SM120 案例，已安装的上层 varlen API 未选择期待的优化内核。固定 batch、GQA 头数、head_dim、causal 条件，核真正的函数和 device target，再比较单个路径与混合方案。函数名与支持列表本身不证明该输入得到快路径。 原权限位置 `sm120-flash-attn-vllm-no-fast-path.md 1-2`。

[返回SM120 专题](historical-techniques.md#correctness) · [GPU Wiki 目录](../../README.md)

<a id="streaming-state"></a>

### SM120 的 GDN decode 怎样查“L2 忙，DRAM 尚有余量”？

旧作者在 RTX PRO 5000、B=64、FP32 recurrent state 下用一次性读取的 state 作对照。先证明起址及每线程切片连续且满足 16 B，再将保证传给 DLPack；每线程连续搬 4 个 FP32，换 BF16 时同宽要 8 个。用 .cg 型 128-bit 普通 cp.async 将 state 送入 shared，提交后先算无依赖的 q/k 归一化等工作，wait_group(0) 并与同 CTA 消费者汇合后才读 state。作者同时修改了多处，B=64 工况整组 wall 比约 0.632；单步贡献需另作对照。换成带偏移的切片须重新核首址与行步幅。内部授权旧树 `ebce3d75`，原文件 `sm120-gdn-decode-cpasync-cache-mode.md`，第 11–75 行。

<!-- end streaming-state -->
