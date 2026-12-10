# 实现选择 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h095"></a>

### nvfp4-split-k-gemv-pitfalls · nvidia/blackwell-geforce/any/cuda

C1 外面新包 custom op 会改变图节点和编译边界。即使内部仍调 CUTLASS，也需复查逐 prompt 输出。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/nvfp4-split-k-gemv-pitfalls.md，80-93 行`。

<a id="h091"></a>

### nvfp4-split-k-gemv-pitfalls · nvidia/blackwell-geforce/any/cuda

CUDA Graph 下对比相同服务配置、prompt 正确性和两种顺序的 TPOT；冷算子、中间 fallback 或历史基线的胜负不能替代这项检验。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/nvfp4-split-k-gemv-pitfalls.md，26-40 行`。

<a id="h090"></a>

### nvfp4-split-k-gemv-pitfalls · nvidia/blackwell-geforce/any/cuda

SM120 小 M 的 split-K 先看 N 方向 CTA 数；N 已提供足量 tile 时，拆 K 只增 partial workspace、二次 reduce 与依赖边。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/nvfp4-split-k-gemv-pitfalls.md，12-25 行`。

<a id="h094"></a>

### nvfp4-split-k-gemv-pitfalls · nvidia/blackwell-geforce/any/cuda

把 split-K partial workspace 的申请移出 graph capture/replay 热段，并按存活期复用。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/nvfp4-split-k-gemv-pitfalls.md，67-79 行`。

<a id="h101"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

C1 外面新包 custom op 会改变图节点和编译边界。即使内部仍调 CUTLASS，也需复查逐 prompt 输出。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，58-71 行`。

<a id="h099"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

CUDA Graph 下对比相同服务配置、prompt 正确性和两种顺序的 TPOT；冷算子、中间 fallback 或历史基线的胜负不能替代这项检验。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，28-42 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，72-85 行`。

<a id="h097"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

SM120 小 M 的 split-K 先看 N 方向 CTA 数；N 已提供足量 tile 时，拆 K 只增 partial workspace、二次 reduce 与依赖边。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，13-27 行`。

<a id="h103"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

历史 b12x tactic 对 M bucket 敏感；仅按 N/K 的 dispatch 无法保证 symbolic M 的其余桶适用。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，86-100 行`。

<a id="h107"></a>

### sm120-rmsnorm-mlp-pdl-pitfalls · nvidia/blackwell-geforce/any/cuda

PDL 可提前启动消费者。读 input_fp4/input_sf 前需等生产完成；只有整 A 一个信号时，可消费的粒度也是整 A。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-rmsnorm-mlp-pdl-pitfalls.md，11-25 行`。

<a id="h109"></a>

### sm120-rmsnorm-mlp-pdl-pitfalls · nvidia/blackwell-geforce/any/cuda

该 fused/PDL 试验的 kernel、component 与端到端 TTFT 使用不同窗口；次序翻转或较差的组件路径都须单独保留。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-rmsnorm-mlp-pdl-pitfalls.md，41-55 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-rmsnorm-mlp-pdl-pitfalls.md，98-110 行`。

<a id="h262"></a>

### sm120-nvfp4-decode-gemm-production-lessons · nvidia/blackwell-geforce/any/cuda

原 SM120 NVFP4 decode 与 RMSNorm/MLP 比较将 split-K、workspace 或 PDL 的组件计时再接同配置 graph replay、prompt 精度和服务延迟。逐失败条件见 91–114。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-decode-gemm-production-lessons.md，1-6 行`。

<a id="h263"></a>

### sm120-nvfp4-split-k-gemv-bf16-optimization · nvidia/blackwell-geforce/any/cuda

原 SM120 NVFP4 decode 与 RMSNorm/MLP 比较将 split-K、workspace 或 PDL 的组件计时再接同配置 graph replay、prompt 精度和服务延迟。逐失败条件见 91–114。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-split-k-gemv-bf16-optimization.md，1-8 行`。

<a id="h264"></a>

### sm120-rmsnorm-mlp-pdl-fusion-report · nvidia/blackwell-geforce/any/cuda

原 SM120 NVFP4 decode 与 RMSNorm/MLP 比较将 split-K、workspace 或 PDL 的组件计时再接同配置 graph replay、prompt 精度和服务延迟。逐失败条件见 91–114。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-rmsnorm-mlp-pdl-fusion-report.md，1-6 行`。

<a id="h274"></a>

### blackwell-tensor-core-analysis-b300 · nvidia/blackwell-ultra/any/any

旧稿将 K96 限成仅 2CTA。CuTe 两种 CTA 组均有 K96 traits 且本地两个组都发出机器指令；规范/实际运行分层见 target 争议。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-ultra/ref-docs/blackwell-tensor-core-analysis-b300.md，1-6 行`。

<a id="h521"></a>

### cluster-launch-control · nvidia/blackwell/any/any

CLC worker 先执行自己的 work tile，再处理被取消的未启动 cluster；终止由 cancel 结果决定。MoE 不均衡和末波会改变可节省的空闲。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/cluster-launch-control.md，27-48 行`。

<a id="h532"></a>

### tma-gather-sparse-decode · nvidia/blackwell/any/any

原 sparse decode 遇到离散 KV token，gather4 合并四个坐标。性能表区分原卡与工作负载；实际合法的坐标、完成机制见对应 PTX。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md，89-99 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md，100-107 行`。

<a id="h579"></a>

### fused-moe · nvidia/blackwell/any/any

两个 expert projection 共享输入 X，可同时计算 gate、up 后做 activation×up；输入 tile 复用须保住两组 accumulator、路由与输出的对应关系。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，221-228 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，206-214 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，198-205 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，63-129 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，40-62 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，9-39 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，215-220 行`。

<a id="h589"></a>

### gated-delta-net · nvidia/blackwell/any/any

Gated DeltaNet 用上一个 token 状态更新当前状态；chunk prefill 可把块内工作变为矩阵运算，decode 仍要返回正确最终状态。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，9-22 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，208-214 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，60-122 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，23-59 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，195-201 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，186-194 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，123-168 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，169-185 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-delta-net.md，202-207 行`。

<a id="h599"></a>

### gated-dual-gemm · nvidia/blackwell/any/any

两个 expert projection 共享输入 X，可同时计算 gate、up 后做 activation×up；输入 tile 复用须保住两组 accumulator、路由与输出的对应关系。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-dual-gemm.md，9-22 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-dual-gemm.md，23-59 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-dual-gemm.md，60-66 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/gated-dual-gemm.md，67-71 行`。

<a id="h611"></a>

### nsa · nvidia/blackwell/any/any

NSA 的压缩、选择和局部 sliding-window 是不同的数据通路；块选取引入 metadata 和合并代价，论文速度只归原模型与输入。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nsa.md，164-170 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nsa.md，150-157 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nsa.md，9-33 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nsa.md，158-163 行`。

<a id="h650"></a>

### register-to-tmem · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md，363-431 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md，318-362 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md，209-317 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md，84-208 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md，432-444 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/register-to-tmem.md，9-57 行`。

<a id="h656"></a>

### wgmma-to-tcgen05 · nvidia/blackwell/any/any

从 WGMMA 迁移至 tcgen05 需把 D 改用 TMEM 并重做读回和 group 完成协议。swizzle、单次 M/N/K 必须按 descriptor 与 variant 核，无统一 128 B 规则。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md，333-344 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md，345-367 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md，13-26 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md，27-154 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md，155-291 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/migration/wgmma-to-tcgen05.md，321-332 行`。

<a id="h668"></a>

### low-sm-utilization · nvidia/blackwell/any/any

CLC worker 先执行自己的 work tile，再处理被取消的未启动 cluster；终止由 cancel 结果决定。MoE 不均衡和末波会改变可节省的空闲。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/low-sm-utilization.md，14-21 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/low-sm-utilization.md，30-33 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/low-sm-utilization.md，22-29 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/low-sm-utilization.md，7-13 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/low-sm-utilization.md，3-6 行`。

<a id="h678"></a>

### moe-load-imbalance · nvidia/blackwell/any/any

CLC worker 先执行自己的 work tile，再处理被取消的未启动 cluster；终止由 cancel 结果决定。MoE 不均衡和末波会改变可节省的空闲。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/moe-load-imbalance.md，14-24 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/moe-load-imbalance.md，33-39 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/moe-load-imbalance.md，25-32 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/moe-load-imbalance.md，7-13 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/moe-load-imbalance.md，3-6 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/moe-load-imbalance.md，40-44 行`。

<a id="h690"></a>

### register-pressure · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/register-pressure.md，21-34 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/register-pressure.md，13-20 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/register-pressure.md，35-38 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/register-pressure.md，7-12 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/register-pressure.md，3-6 行`。

<a id="h695"></a>

### tail-effect · nvidia/blackwell/any/any

最后一波 tile 数不满可产生 SM 空闲。修改 raster、grouping 或细分 K 同时会改变 L2 重用、reduce 和调度开销。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/tail-effect.md，13-20 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/tail-effect.md，32-35 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/tail-effect.md，21-31 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/tail-effect.md，7-12 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/tail-effect.md，3-6 行`。

<a id="h710"></a>

### double-buffering · nvidia/blackwell/any/any

TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md，230-234 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md，194-223 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/double-buffering.md，224-229 行`。

<a id="h732"></a>

### persistent-kernels · nvidia/blackwell/any/any

CLC worker 先执行自己的 work tile，再处理被取消的未启动 cluster；终止由 cancel 结果决定。MoE 不均衡和末波会改变可节省的空闲。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md，192-196 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md，7-75 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md，106-171 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md，172-185 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md，186-191 行`。

<a id="h768"></a>

### tile-scheduling · nvidia/blackwell/any/any

最后一波 tile 数不满可产生 SM 空闲。修改 raster、grouping 或细分 K 同时会改变 L2 重用、reduce 和调度开销。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/tile-scheduling.md，192-196 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/tile-scheduling.md，111-142 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/tile-scheduling.md，5-110 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/tile-scheduling.md，185-191 行`。

<a id="h292"></a>

### nvidia-cuda-toolkit-blackwell-support · nvidia/blackwell/any/any

toolkit、CUTLASS release、PTX ISA 与目标 arch 各有独立门禁；编译/运行以对应版本同一模块为准。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/nvidia-cuda-toolkit-blackwell-support.md，1-6 行`。

<a id="h293"></a>

### qwen3.5-gdn-prefill-kernel-optimization · nvidia/blackwell/any/any

单 token GDN decode 与成块 prefill 的状态依赖和有效矩阵规模不同。分开核 tile 并验证最终 state。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/qwen3.5-gdn-prefill-kernel-optimization.md，1-6 行`。

<a id="h279"></a>

### gdn-decode-kernel-no-tensor-core · nvidia/blackwell/b200/any

单 token GDN decode 与成块 prefill 的状态依赖和有效矩阵规模不同。分开核 tile 并验证最终 state。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/gdn-decode-kernel-no-tensor-core.md，1-6 行`。

<a id="h790"></a>

### l2-cache-persistence · nvidia/generic/any/any

stream 的 L2 access policy window 区分 reuse 与 streaming；命中比例和窗口字节受实际 set-aside 与竞争限制。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/kernel-opt/l2-cache-persistence.md，5-9 行`, `ebce3d75/gpu-wiki/docs/nvidia/common/kernel-opt/l2-cache-persistence.md，35-41 行`。

<a id="h316"></a>

### flashinfer-efficient-attention-engine · nvidia/generic/any/any

FlashInfer 的 JIT 生成/外部 cubin 加载是不同后端；记录 target、数据布局、最终选择函数及缓存的模块版本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/flashinfer-efficient-attention-engine.md，1-6 行`。

<a id="h317"></a>

### flashinfer-tensorrt-llm-cubin-integration · nvidia/generic/any/any

FlashInfer 的 JIT 生成/外部 cubin 加载是不同后端；记录 target、数据布局、最终选择函数及缓存的模块版本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/flashinfer-tensorrt-llm-cubin-integration.md，1-6 行`。

<a id="h322"></a>

### low-precision-accumulation-strategies · nvidia/generic/any/any

低精度输入不决定每一步 accumulator 舍入。以输入可判别的累积变化和最终 dtype 回读区分周期性 promotion。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/low-precision-accumulation-strategies.md，1-6 行`。

<a id="h820"></a>

### split-kv-tile-scheduler · nvidia/hopper/any/any

Split-KV 先按 KV 段产生 partial_O 与 log-sum-exp，再按每段归一化权重合并。分得太细会增 combine。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/split-kv-tile-scheduler.md，78-84 行`, `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/split-kv-tile-scheduler.md，13-77 行`。

[返回实现选择 专题](historical-techniques.md#implementation) · [GPU Wiki 目录](../../README.md)
