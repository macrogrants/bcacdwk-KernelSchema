# 边界与输出验证 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h253"></a>

### gemm-optimization-guide · generic/generic/any/any

从 workload 的读写字节、访问方向与 tile 重用估算候选优化，再按 reference 校验输出；整模型的效益仍需原服务范围。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/gemm-optimization-guide.md，1-8 行`。

<a id="h254"></a>

### gpu-application-optimization · generic/generic/any/any

从 workload 的读写字节、访问方向与 tile 重用估算候选优化，再按 reference 校验输出；整模型的效益仍需原服务范围。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/gpu-application-optimization.md，1-2 行`。

<a id="h257"></a>

### gpu-memory-hierarchy · generic/generic/any/any

从 workload 的读写字节、访问方向与 tile 重用估算候选优化，再按 reference 校验输出；整模型的效益仍需原服务范围。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/gpu-memory-hierarchy.md，1-4 行`。

<a id="h259"></a>

### llm-inference-kernel-optimization · generic/generic/any/any

从 workload 的读写字节、访问方向与 tile 重用估算候选优化，再按 reference 校验输出；整模型的效益仍需原服务范围。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/llm-inference-kernel-optimization.md，1-10 行`。

<a id="h260"></a>

### operator-optimization-cookbook · generic/generic/any/any

从 workload 的读写字节、访问方向与 tile 重用估算候选优化，再按 reference 校验输出；整模型的效益仍需原服务范围。

原作者位置 `ebce3d75/gpu-wiki/docs/generic/ref-docs/operator-optimization-cookbook.md，1-8 行`。

<a id="h523"></a>

### distributed-gemm-allreduce · nvidia/blackwell/any/any

融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/distributed-gemm-allreduce.md，3-26 行`。

<a id="h524"></a>

### epilogue-fusion · nvidia/blackwell/any/any

融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/epilogue-fusion.md，3-33 行`。

<a id="h534"></a>

### tma-gather-sparse-decode · nvidia/blackwell/any/any

原 sparse decode 遇到离散 KV token，gather4 合并四个坐标。性能表区分原卡与工作负载；实际合法的坐标、完成机制见对应 PTX。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md，9-25 行`。

<a id="h603"></a>

### grouped-gemm · nvidia/blackwell/any/any

分组 GEMM 的 M 按 expert 变，host 或 device scheduler 用组边界把全局 tile id 还原为 expert 与局部 tile；动态小组和 tail 影响利用率。排名/评测漏洞归测试边界。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md，172-179 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md，63-93 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md，27-62 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md，9-26 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md，153-165 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md，94-152 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/grouped-gemm.md，166-171 行`。

<a id="h716"></a>

### epilogue-fusion · nvidia/blackwell/any/any

融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/epilogue-fusion.md，180-184 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/epilogue-fusion.md，163-173 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/epilogue-fusion.md，130-162 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/epilogue-fusion.md，174-179 行`。

<a id="h730"></a>

### kernel-fusion · nvidia/blackwell/any/any

融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/kernel-fusion.md，33-38 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/kernel-fusion.md，7-32 行`。

<a id="h753"></a>

### software-exp · nvidia/blackwell/any/any

software exp 通过 range reduction 后用 FMA 多项式近似并重建指数；需与 exp2 参考核误差。SFU 需求、数据类型及负载决定原 B200/B300 可比性。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，184-192 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，199-207 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，208-213 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，22-75 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，76-141 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，193-198 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，7-21 行`。

<a id="h772"></a>

### tile-scheduling · nvidia/blackwell/any/any

最后一波 tile 数不满可产生 SM 空闲。修改 raster、grouping 或细分 K 同时会改变 L2 重用、reduce 和调度开销。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/tile-scheduling.md，169-184 行`。

<a id="h806"></a>

### dsm-crossover-fp8-dequant · nvidia/hopper/any/any

原 H800 FP8 MLA 的 DSM crossover 让两 CTA 各自解量化一部分 token，再把半块供 peer 消费；多出的同步与单 CTA 版本分开比较。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/dsm-crossover-fp8-dequant.md，9-17 行`。

<a id="h816"></a>

### seesaw-warpgroup-scheduling · nvidia/hopper/any/any

Hopper persistent/Seesaw 用两组错开 QK、softmax 和 PV 以填补 pipeline 空隙；具体有效性依寄存器、原 KV shape 与 warmup。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/seesaw-warpgroup-scheduling.md，9-17 行`。

<a id="h819"></a>

### split-kv-tile-scheduler · nvidia/hopper/any/any

Split-KV 先按 KV 段产生 partial_O 与 log-sum-exp，再按每段归一化权重合并。分得太细会增 combine。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/split-kv-tile-scheduler.md，9-12 行`。

[返回边界与输出验证 专题](historical-techniques.md#correctness) · [GPU Wiki 目录](../../README.md)
