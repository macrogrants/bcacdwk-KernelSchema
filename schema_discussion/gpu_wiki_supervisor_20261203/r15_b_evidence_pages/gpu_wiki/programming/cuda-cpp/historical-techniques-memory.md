# 布局、向量化与地址 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h092"></a>

### nvfp4-split-k-gemv-pitfalls · nvidia/blackwell-geforce/any/cuda

原 NVFP4 循环每步处理两个 m16n8k64，各 K 分片必须整除 128；挑 split 数时先核 K/S。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/nvfp4-split-k-gemv-pitfalls.md，41-53 行`。

<a id="h093"></a>

### nvfp4-split-k-gemv-pitfalls · nvidia/blackwell-geforce/any/cuda

档案中这版二进制直接读 CUTLASS-swizzled SF_B；沿用旧 scale 转换可错，即便 packed B 本身未变。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/nvfp4-split-k-gemv-pitfalls.md，54-66 行`。

<a id="h098"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

CUDA Graph 下对比相同服务配置、prompt 正确性和两种顺序的 TPOT；冷算子、中间 fallback 或历史基线的胜负不能替代这项检验。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，146-159 行`。

<a id="h105"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

加深 cold-weight GEMV 的预取会增加每 CTA 共享内存。若驻留块减少，单 warp 的延迟收益可被总并发请求数下降抵消。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，116-129 行`。

<a id="h100"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

档案中这版二进制直接读 CUTLASS-swizzled SF_B；沿用旧 scale 转换可错，即便 packed B 本身未变。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，43-57 行`。

<a id="h106"></a>

### sm120-nvfp4-decode-gemm-production-pitfalls · nvidia/blackwell-geforce/any/cuda

该例冲突发生在给 MMA 输出端口喂 scale 的标量 LDS；单改 padding/swizzle 可能破坏对齐与 copy layout，应核最终 scalar load。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-nvfp4-decode-gemm-production-pitfalls.md，130-145 行`。

<a id="h111"></a>

### sm120-rmsnorm-mlp-pdl-pitfalls · nvidia/blackwell-geforce/any/cuda

缩小 row chunk 会重复 GEMM 启动与 scheduler 设置；等待未就绪 chunk 的 CTA 还占驻留资源，cache 标志只省部分轮询。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-rmsnorm-mlp-pdl-pitfalls.md，70-83 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cuda/sm120-rmsnorm-mlp-pdl-pitfalls.md，84-97 行`。

<a id="h519"></a>

### block-scaled-mma · nvidia/blackwell/any/any

NVF4 与 MXF4 都能用 E2M1 payload；scale 每组的长度、UE8M0/UE4M3 表示与 global scale 分别随 kind/格式核。旧稿的一律转 UE8M0 说法由厂商表和示例 89 收窄。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/block-scaled-mma.md，3-24 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/block-scaled-mma.md，25-44 行`。

<a id="h525"></a>

### mla-decode · nvidia/blackwell/any/any

MLA 按 dense/sparse、prefill/decode 及 KV 压缩格式选路径。作者例的 FP8 token cache 另含 scale 与位置编码，不能当一块连续 BF16 的 K/V。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/mla-decode.md，3-37 行`。

<a id="h526"></a>

### pipeline-comparison · nvidia/blackwell/any/any

Hopper 的 TMA/WGMMA 与 Blackwell 的 TMA/UMMA/TMEM epilogue 分工不同；哪个 warp 发起，哪个 warp 等待和回写，依具体 schedule。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/pipeline-comparison.md，11-22 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/pipeline-comparison.md，3-10 行`。

<a id="h535"></a>

### tma-gather-sparse-decode · nvidia/blackwell/any/any

原 sparse decode 遇到离散 KV token，gather4 合并四个坐标。性能表区分原卡与工作负载；实际合法的坐标、完成机制见对应 PTX。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/tma-gather-sparse-decode.md，26-88 行`。

<a id="h536"></a>

### two-cta-cooperation · nvidia/blackwell/any/any

两 CTA 组成配对组，同一 MMA group/资源释放需按两边 warp 的参与合同核；TMA 复制的去向另由 cluster mask 指定。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/two-cta-cooperation.md，3-34 行`。

<a id="h549"></a>

### deepgemm · nvidia/blackwell/any/any

DeepGEMM 的 Hopper 路径与 SM100 路径在 scale 打包、WGMMA/tcgen05 与 promotion 上不同；固定版本 README 要求对 scale 做 TMA 对齐与相应转置。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，153-158 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，9-27 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，28-78 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，122-136 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，137-140 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，79-121 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，141-146 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/deepgemm.md，147-152 行`。

<a id="h558"></a>

### flash-attention-4 · nvidia/blackwell/any/any

FA4 让 MMA 与 softmax/epilogue 重叠；阶段工作量、TMEM 周转及 tile 交接依固定 kernel 的调度。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md，142-147 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md，128-135 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md，9-119 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md，120-127 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flash-attention-4.md，136-141 行`。

<a id="h564"></a>

### flashmla · nvidia/blackwell/any/any

MLA 按 dense/sparse、prefill/decode 及 KV 压缩格式选路径。作者例的 FP8 token cache 另含 scale 与位置编码，不能当一块连续 BF16 的 K/V。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，151-157 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，164-169 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，26-88 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，120-138 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，9-25 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，139-150 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，89-119 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/flashmla.md，158-163 行`。

<a id="h574"></a>

### fp8-block-scale-gemm · nvidia/blackwell/any/any

DeepGEMM 的 Hopper 路径与 SM100 路径在 scale 打包、WGMMA/tcgen05 与 promotion 上不同；固定版本 README 要求对 scale 做 TMA 对齐与相应转置。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md，74-84 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md，85-89 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md，90-94 行`。

<a id="h573"></a>

### fp8-block-scale-gemm · nvidia/blackwell/any/any

NVF4 与 MXF4 都能用 E2M1 payload；scale 每组的长度、UE8M0/UE4M3 表示与 global scale 分别随 kind/格式核。旧稿的一律转 UE8M0 说法由厂商表和示例 89 收窄。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fp8-block-scale-gemm.md，9-21 行`。

<a id="h581"></a>

### fused-moe · nvidia/blackwell/any/any

两个 expert projection 共享输入 X，可同时计算 gate、up 后做 activation×up；输入 tile 复用须保住两组 accumulator、路由与输出的对应关系。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/fused-moe.md，130-149 行`。

<a id="h612"></a>

### nsa · nvidia/blackwell/any/any

NSA 的压缩、选择和局部 sliding-window 是不同的数据通路；块选取引入 metadata 和合并代价，论文速度只归原模型与输入。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nsa.md，142-149 行`。

<a id="h620"></a>

### nvfp4-gemm · nvidia/blackwell/any/any

NVF4 与 MXF4 都能用 E2M1 payload；scale 每组的长度、UE8M0/UE4M3 表示与 global scale 分别随 kind/格式核。旧稿的一律转 UE8M0 说法由厂商表和示例 89 收窄。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md，186-192 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md，9-26 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md，151-169 行`。

<a id="h619"></a>

### nvfp4-gemm · nvidia/blackwell/any/any

原稿的 128 B TMA 对齐过宽。tensor map 对齐按实际 API 的地址、stride、interleave、swizzle 字段；示例 89 的 A/B 类型对齐为 16 B。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/nvfp4-gemm.md，136-150 行`。

<a id="h628"></a>

### sparse-mla · nvidia/blackwell/any/any

MLA 按 dense/sparse、prefill/decode 及 KV 压缩格式选路径。作者例的 FP8 token cache 另含 scale 与位置编码，不能当一块连续 BF16 的 K/V。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md，7-28 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md，38-80 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md，81-90 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md，29-37 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/kernels/sparse-mla.md，91-95 行`。

<a id="h633"></a>

### cuda-cpp · nvidia/blackwell/any/any

把 TMA 每 stage 的预期字节与 arrive 对齐；CTA 中的单发起者发 MMA，alloc/dealloc 则需要规范指定的全 warp 参与。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md，48-74 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cuda-cpp.md，75-94 行`。

<a id="h640"></a>

### cute-dsl · nvidia/blackwell/any/any

Hopper 的 TMA/WGMMA 与 Blackwell 的 TMA/UMMA/TMEM epilogue 分工不同；哪个 warp 发起，哪个 warp 等待和回写，依具体 schedule。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cute-dsl.md，48-76 行`。

<a id="h638"></a>

### cute-dsl · nvidia/blackwell/any/any

按 1/2SM atom 及 A/B 存储位置实例化 tiled MMA。TMA copy 附带 descriptor 和坐标，不可把普通线性偏移当坐标张量。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/languages/cute-dsl.md，32-47 行`。

<a id="h663"></a>

### compute-bound · nvidia/blackwell/any/any

将 TMA readiness、tensor issue、非 MMA 工作及 stage 循环分离；sectors、等待和 active-cycle 指标要带原分母与真实工作负载。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/compute-bound.md，14-23 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/compute-bound.md，35-38 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/compute-bound.md，24-34 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/compute-bound.md，7-13 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/compute-bound.md，3-6 行`。

<a id="h673"></a>

### memory-bound · nvidia/blackwell/any/any

GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/memory-bound.md，13-22 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/memory-bound.md，38-41 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/memory-bound.md，23-37 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/memory-bound.md，7-12 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/memory-bound.md，3-6 行`。

<a id="h684"></a>

### pipeline-stalls · nvidia/blackwell/any/any

将 TMA readiness、tensor issue、非 MMA 工作及 stage 循环分离；sectors、等待和 active-cycle 指标要带原分母与真实工作负载。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/pipeline-stalls.md，15-23 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/pipeline-stalls.md，43-47 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/pipeline-stalls.md，24-34 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/pipeline-stalls.md，7-14 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/patterns/pipeline-stalls.md，3-6 行`。

<a id="h700"></a>

### cache-policy · nvidia/blackwell/any/any

GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cache-policy.md，21-26 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cache-policy.md，27-31 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cache-policy.md，7-20 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/cache-policy.md，32-37 行`。

<a id="h722"></a>

### fine-grained-quantization · nvidia/blackwell/any/any

NVF4 与 MXF4 都能用 E2M1 payload；scale 每组的长度、UE8M0/UE4M3 表示与 global scale 分别随 kind/格式核。旧稿的一律转 UE8M0 说法由厂商表和示例 89 收窄。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，136-174 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，221-226 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，35-79 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，80-135 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，186-214 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，7-34 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，175-185 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/fine-grained-quantization.md，215-220 行`。

<a id="h734"></a>

### persistent-kernels · nvidia/blackwell/any/any

CLC worker 先执行自己的 work tile，再处理被取消的未启动 cluster；终止由 cancel 结果决定。MoE 不均衡和末波会改变可节省的空闲。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/persistent-kernels.md，76-105 行`。

<a id="h738"></a>

### ping-pong-scheduling · nvidia/blackwell/any/any

两个工作组交错 MMA 与 epilogue/访存；只有前一份结果完成且下一块可领时才能重叠。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/ping-pong-scheduling.md，7-36 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/ping-pong-scheduling.md，44-48 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/ping-pong-scheduling.md，37-43 行`。

<a id="h748"></a>

### register-budgeting · nvidia/blackwell/any/any

GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/register-budgeting.md，20-28 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/register-budgeting.md，29-37 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/register-budgeting.md，7-19 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/register-budgeting.md，44-47 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/register-budgeting.md，38-43 行`。

<a id="h761"></a>

### swizzling · nvidia/blackwell/any/any

swizzle 要同时符合 TMA descriptor、SMEM tile 布局与 consumer 的地址约定。历史“Blackwell 一律 128 B”按具体 opcode、形状和 swizzle 修正。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md，148-152 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md，97-126 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md，19-58 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md，59-96 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md，127-141 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md，142-147 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md，5-18 行`。

<a id="h770"></a>

### tile-scheduling · nvidia/blackwell/any/any

最后一波 tile 数不满可产生 SM 空闲。修改 raster、grouping 或细分 K 同时会改变 L2 重用、reduce 和调度开销。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/tile-scheduling.md，143-168 行`。

<a id="h774"></a>

### vectorized-loads · nvidia/blackwell/any/any

GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md，283-288 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md，184-265 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md，86-142 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md，266-276 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md，143-183 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md，277-282 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/vectorized-loads.md，5-85 行`。

<a id="h781"></a>

### warp-specialization · nvidia/blackwell/any/any

Hopper 的 TMA/WGMMA 与 Blackwell 的 TMA/UMMA/TMEM epilogue 分工不同；哪个 warp 发起，哪个 warp 等待和回写，依具体 schedule。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md，7-18 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md，221-225 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md，19-29 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md，182-214 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md，159-181 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md，30-158 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/warp-specialization.md，215-220 行`。

<a id="h288"></a>

### flash-attention-4-release-pipeline-redesign · nvidia/blackwell/any/any

attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-release-pipeline-redesign.md，1-6 行`。

<a id="h289"></a>

### flash-attention-4-source-code-analysis-part1 · nvidia/blackwell/any/any

attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/ref-docs/flash-attention-4-source-code-analysis-part1.md，1-6 行`。

<a id="h537"></a>

### nvfp4-gemv · nvidia/blackwell/b200/any

GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，50-67 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，205-211 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，154-177 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，191-198 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，90-137 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，178-190 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，9-31 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，68-89 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，138-153 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/kernel-opt/kernels/nvfp4-gemv.md，199-204 行`。

<a id="h276"></a>

### cutlass-python-blackwell-gemm-peak-performance · nvidia/blackwell/b200/any

原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/cutlass-python-blackwell-gemm-peak-performance.md，1-6 行`。

<a id="h277"></a>

### flash-attention-4-blackwell-hardware-imbalance · nvidia/blackwell/b200/any

attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/flash-attention-4-blackwell-hardware-imbalance.md，1-6 行`。

<a id="h803"></a>

### thread-block-cluster · nvidia/generic/any/any

使用 cluster launch 后 CTA 才能按 rank 访问 peer shared memory；读取前和 peer 退出前分别保证访问已经安全。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/kernel-opt/thread-block-cluster.md，5-22 行`, `ebce3d75/gpu-wiki/docs/nvidia/common/kernel-opt/thread-block-cluster.md，23-29 行`。

<a id="h315"></a>

### flash-attention-1-to-4-gpu-evolution · nvidia/generic/any/any

attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/flash-attention-1-to-4-gpu-evolution.md，1-6 行`。

<a id="h320"></a>

### hierarchical-reduction-memory-bound · nvidia/generic/any/any

行规约按 lane/warp/block 分层合并，行长、连续维与最后一次 store 决定加载宽度和 shared 临时空间。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md，1-8 行`。

<a id="h343"></a>

### smem-swizzling-bank-conflicts · nvidia/generic/any/any

shared swizzle 减少给定 lane-to-bank 映射冲突；CTA raster 改变 L2 tile 重用。两者作用层级不同。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/smem-swizzling-bank-conflicts.md，1-2 行`。

<a id="h347"></a>

### tile-rasterization-l2-locality · nvidia/generic/any/any

shared swizzle 减少给定 lane-to-bank 映射冲突；CTA raster 改变 L2 tile 重用。两者作用层级不同。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/tile-rasterization-l2-locality.md，1-6 行`。

<a id="h352"></a>

### warp-specialization-design-principles · nvidia/generic/any/any

SM90 中可由不同 warpgroup 负责 TMA 与 WGMMA，交接依赖 mbarrier 与组等待。与 SM100 的单发起者 MMA 分开。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/warp-specialization-design-principles.md，1-8 行`。

<a id="h805"></a>

### cluster-level-reduction · nvidia/hopper/any/any

使用 cluster launch 后 CTA 才能按 rank 访问 peer shared memory；读取前和 peer 退出前分别保证访问已经安全。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/cluster-level-reduction.md，3-25 行`。

<a id="h811"></a>

### gdn-decode-state-management · nvidia/hopper/any/any

SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/gdn-decode-state-management.md，3-28 行`。

<a id="h812"></a>

### mamba2-ssd-warp-specialization · nvidia/hopper/any/any

SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/mamba2-ssd-warp-specialization.md，3-24 行`。

<a id="h813"></a>

### mbarrier-software-pipeline · nvidia/hopper/any/any

SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/mbarrier-software-pipeline.md，3-34 行`。

<a id="h815"></a>

### persistent-kernel-tile-scheduler · nvidia/hopper/any/any

Hopper persistent/Seesaw 用两组错开 QK、softmax 和 PV 以填补 pipeline 空隙；具体有效性依寄存器、原 KV shape 与 warmup。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/persistent-kernel-tile-scheduler.md，5-14 行`。

<a id="h817"></a>

### seesaw-warpgroup-scheduling · nvidia/hopper/any/any

Hopper persistent/Seesaw 用两组错开 QK、softmax 和 PV 以填补 pipeline 空隙；具体有效性依寄存器、原 KV shape 与 warmup。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/seesaw-warpgroup-scheduling.md，62-68 行`, `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/seesaw-warpgroup-scheduling.md，18-61 行`。

<a id="h822"></a>

### tma-tensor-memory-accelerator · nvidia/hopper/any/any

TMA load 的主机 descriptor 限定形状与 strides。epilogue 的 shared→global store 使用单独的提交/完成协议，重用源 buffer 前要等待。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/tma-tensor-memory-accelerator.md，3-33 行`, `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/tma-tensor-memory-accelerator.md，34-47 行`。

<a id="h826"></a>

### warp-specialization · nvidia/hopper/any/any

SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/kernel-opt/hands-on/warp-specialization.md，23-40 行`。

<a id="h375"></a>

### hopper-optimization-insights · nvidia/hopper/any/any

SM90 侧 TMA 与 WGMMA 的生产消费要分别核 transaction、warpgroup commit/wait 和最后一次 output store。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/hopper/ref-docs/hopper-optimization-insights.md，1-8 行`。

[返回布局、向量化与地址 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
