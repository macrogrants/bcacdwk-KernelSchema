# R02 A 域新目录样张

此表按冻结目标生成，供 R06 生成各层独立 README。正文、声明的数据文件与示例逐一列出。相对链接按粗体标题所在的目标目录解释。根/共享 examples 的 B 域入口由全局合并加入。

## gpu_wiki/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [examples/](examples/README.md) · E20002、E21101 等 | 运行条目用到的示例 | CUDA GPU 或 Python；各例独立标环境 |
| [hardware/](hardware/README.md) · E10001、E10002 等 | 查板型、精度与资源上限 | HGX B300、SXM6 AC、L20D、GB110、CC 10.3、opt-in、FP4、NVLink；先定单卡或八卡、实机或额定值、SS/TS 与 dense 或块缩放 |
| [microbench/](microbench/README.md) · E20001、E20002 等 | 按设备和独立测量问题选择工况 | CREDUX.MAX.F32、REDUX、SHFL、elect.sync、ballot；依赖链或独立累加器、活动 lanes、每 SM 的 warp-inst/clk |

根页另外保留四个跳点。按卡由资源预算或精度进入；按指令由归约、访存或 MMA 进入；按工具选 NCU 版本及具体 action；按编程问题选真实栈。

| 问题 | 首选入口 |
| --- | --- |
| 每 block 的 opt-in shared 与每 SM shared | [E10001 设备预算](hardware/nvidia/E10001-b300-hardware-specifications.md#execution-limits) |
| CREDUX 依赖与独立吞吐、指针链越过 L2 | [E20001 归约窗口](microbench/nvidia/b300/arithmetic/E20001-warp-reduction-latency-and-throughput.md#credux-max-f32) · [E20002 单环负载](microbench/nvidia/b300/memory/E20002-pointer-chase-latency-by-working-set.md#pointer-chase) |
| 一个 NCU action 的 bytes/ns 或 L20D 多次 capture | [E40001 同窗带宽](profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#one-launch) · [E40002 历史窗](profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch) |
| 同一 MXFP4 算例从实现到机器指令 | [E50001 CUDA 写回](programming/cuda-cpp/E50001-mxfp4-gemm-writeback.md#epilogue-oracle) · [E60001 CuTe 布局](programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout) · [E70001 DSL 参考](programming/cute-dsl/E70001-blockscaled-gemm-reference.md#reference-inputs) · [E80001 PTX scale](programming/ptx/E80001-blockscaled-mma-operands.md#scale-vector) · [E90001 cubin 函数](programming/sass/E90001-cubin-function-offsets.md#same-cubin) |

合并时直属目录还需加入 [profile/](profile/README.md)、[programming/](programming/README.md)。

## examples/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [memory/](memory/README.md) · E20002、E21101 等 | 查工作集、逻辑/实测字节与搬运方向 | CUDA GPU 或 Python；各例独立标环境 |

## examples/memory/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E20002 · pointer_chase.cu](pointer_chase.cu) | 依赖指针链的最小可编译实验 | uint32、ld.global.cg.u32、clock64、CUDA；自写 4 B 索引随机单环，1 线程，预热后 7 次；CPU 可核末索引和静编，计时需 CUDA GPU |
| [E21101 · warp_addresses.py](warp_addresses.py) | 计算两个 warp 地址图的 sector 与半行分布 | sector、half-line、lane、H100；Python 标准库，32 lanes 与对齐基址；输出是人工地址图 |

## hardware/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [amd/](amd/README.md) · E10018、E10019 等 | MI300X 的哪些资源、精度或板型条件能用于这次选型？ | CDNA3、gfx942、LDS、MFMA、dense；按具体板卡，项目的 gfx1250 编译策略另行标注 |
| [nvidia/](nvidia/README.md) · E10001、E10002 等 | B300 的哪些资源、精度或板型条件能用于这次选型？ | HGX B300、SXM6 AC、L20D、GB110、CC 10.3、opt-in、FP4、NVLink；先定单卡或八卡、实机或额定值、SS/TS 与 dense 或块缩放 |
| [t-head/](t-head/README.md) · E10021 等 | PPU001 的哪些资源、精度或板型条件能用于这次选型？ | AIU、LBM、shared、bank、SM count；算法包的预设和实测设备字段各列；不套 NVIDIA bank 模型 |

## hardware/amd/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E10018 · E10018-mi300x-hardware-specifications.md](E10018-mi300x-hardware-specifications.md) | MI300X 的哪些资源、精度或板型条件能用于这次选型？ | CDNA3、gfx942、LDS、MFMA、dense；按具体板卡，项目的 gfx1250 编译策略另行标注 |
| [E10019 · E10019-mi308x-hardware-specifications.md](E10019-mi308x-hardware-specifications.md) | MI308X 的哪些资源、精度或板型条件能用于这次选型？ | CDNA3、gfx942、LDS、MFMA、ridge point；同为 gfx942 仍使用各板独立带宽与精度分母 |
| [E10020 · E10020-mi355x-hardware-specifications.md](E10020-mi355x-hardware-specifications.md) | MI355X 的哪些资源、精度或板型条件能用于这次选型？ | CDNA4、gfx950、LDS、MFMA、roofline；保留板型、目标与编译器专用路径的边界 |

## hardware/nvidia/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E10001 · E10001-b300-hardware-specifications.md](E10001-b300-hardware-specifications.md) | B300 的哪些资源、精度或板型条件能用于这次选型？ | HGX B300、SXM6 AC、L20D、GB110、CC 10.3、opt-in、FP4、NVLink；先定单卡或八卡、实机或额定值、SS/TS 与 dense 或块缩放 |
| [E10002 · E10002-b200-hardware-specifications.md](E10002-b200-hardware-specifications.md) | B200 的哪些资源、精度或板型条件能用于这次选型？ | SM100、148 SM、FP8、FP4、TMEM、TCA、MFU；区别芯片、卡与整机；HBM 与别卡比较须对齐工作集 |
| [E10003 · E10003-a100-sxm-80gb-hardware-specifications.md](E10003-a100-sxm-80gb-hardware-specifications.md) | A100-SXM-80GB 的哪些资源、精度或板型条件能用于这次选型？ | SM80、SXM 80 GB、2:4、异步拷贝、HBM；保留 SXM 80 GB 板型、精度和稀疏列 |
| [E10004 · E10004-h100-hardware-specifications.md](E10004-h100-hardware-specifications.md) | H100 的哪些资源、精度或板型条件能用于这次选型？ | Hopper、未标板型、每 SM 在途字节；资料只写 H100 时保留原范围 |
| [E10005 · E10005-h100-pcie-hardware-specifications.md](E10005-h100-pcie-hardware-specifications.md) | H100-PCIe 的哪些资源、精度或板型条件能用于这次选型？ | PCIe、Hopper、HBM、SM90、Tensor；只用 PCIe 版本数据；按精度与稀疏列比较 |
| [E10006 · E10006-h100-sxm-hardware-specifications.md](E10006-h100-sxm-hardware-specifications.md) | H100-SXM 的哪些资源、精度或板型条件能用于这次选型？ | SXM、Hopper、H20、H200、脊点；分开厂商额定规格、软件采用的上限、实测 |
| [E10007 · E10007-h200-hardware-specifications.md](E10007-h200-hardware-specifications.md) | H200 的哪些资源、精度或板型条件能用于这次选型？ | Hopper、H200、HBM3e、屋顶线；实际值与代码假设各列对象、单位和精度 |
| [E10008 · E10008-h20-hardware-specifications.md](E10008-h20-hardware-specifications.md) | H20 的哪些资源、精度或板型条件能用于这次选型？ | Hopper、H20、HBM、Roofline；用 H20 专有分母估算计算和流量 |
| [E10009 · E10009-h800-sxm5-hardware-specifications.md](E10009-h800-sxm5-hardware-specifications.md) | H800-SXM5 的哪些资源、精度或板型条件能用于这次选型？ | SXM5、MLA、FP8 cache、656 B；保留 SXM5 实例、稀疏和稠密的形状与缓存编码 |
| [E10010 · E10010-l20-hardware-specifications.md](E10010-l20-hardware-specifications.md) | L20 的哪些资源、精度或板型条件能用于这次选型？ | Ada、FP16 Tensor Core、119.5 TFLOP/s、HGEMM；作者负载中的 L20；硬件预算与 L20D 的历史报告各自识别 |
| [E10011 · E10011-rtx-3080-laptop-hardware-specifications.md](E10011-rtx-3080-laptop-hardware-specifications.md) | RTX-3080-Laptop 的哪些资源、精度或板型条件能用于这次选型？ | Ampere、LeetCUDA、WSL2、WMMA；具名 Laptop；未报告的显存、频率、SM 数不补桌面卡资料 |
| [E10012 · E10012-rtx-4090-hardware-specifications.md](E10012-rtx-4090-hardware-specifications.md) | RTX-4090 的哪些资源、精度或板型条件能用于这次选型？ | Ada、HGEMM、cuBLAS、attention；以作者具名板卡的形状/精度界定观测 |
| [E10013 · E10013-rtx-5080-hardware-specifications.md](E10013-rtx-5080-hardware-specifications.md) | RTX-5080 的哪些资源、精度或板型条件能用于这次选型？ | Blackwell、SM120、GDDR7、Tensor；消费卡资源和指令匹配实际目标 |
| [E10014 · E10014-rtx-5090-hardware-specifications.md](E10014-rtx-5090-hardware-specifications.md) | RTX-5090 的哪些资源、精度或板型条件能用于这次选型？ | Blackwell、SM120、shared、reduction；按公开板型、实测机器与归约宽度区分 |
| [E10015 · E10015-rtx-pro-5000-blackwell-hardware-specifications.md](E10015-rtx-pro-5000-blackwell-hardware-specifications.md) | RTX-PRO-5000-Blackwell 的哪些资源、精度或板型条件能用于这次选型？ | RTX PRO 5000、GDDR7、tensor、roofline；保留板卡完整 SKU 与原单位 |
| [E10016 · E10016-rtx-pro-6000-blackwell-max-q-hardware-specifications.md](E10016-rtx-pro-6000-blackwell-max-q-hardware-specifications.md) | RTX-PRO-6000-Blackwell-Max-Q 的哪些资源、精度或板型条件能用于这次选型？ | Max-Q、RTX PRO 6000、GDDR7、功率；按 Max-Q 版的功率与长度核算 |
| [E10017 · E10017-rtx-pro-6000-blackwell-workstation-hardware-specifications.md](E10017-rtx-pro-6000-blackwell-workstation-hardware-specifications.md) | RTX-PRO-6000-Blackwell-Workstation 的哪些资源、精度或板型条件能用于这次选型？ | Workstation、RTX PRO 6000、GDDR7、SM120；保留 Workstation 版功率、精度和内存配置 |

## hardware/t-head/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E10021 · E10021-ppu001-hardware-specifications.md](E10021-ppu001-hardware-specifications.md) | PPU001 的哪些资源、精度或板型条件能用于这次选型？ | AIU、LBM、shared、bank、SM count；算法包的预设和实测设备字段各列；不套 NVIDIA bank 模型 |

## microbench/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [amd/](amd/README.md) · E21501、E21502 等 | 怎样区分系统 trace、ATT、PMC、导出与配置缓冲区？ | gfx942、rocprofv3、ATT、PMC、rocprof、HSA；按一次 dispatch、工具版本和采集类型，保留 1 GB/64 KB 含义 |
| [nvidia/](nvidia/README.md) · E20001、E20002 等 | CREDUX 的依赖延迟和多条独立归约的发射率分别是多少？ | CREDUX.MAX.F32、REDUX、SHFL、elect.sync、ballot；依赖链或独立累加器、活动 lanes、每 SM 的 warp-inst/clk |
| [t-head/](t-head/README.md) · E21601 等 | 何种访存模式暴露 bank 冲突，AIU 搬运的端点在哪里？ | AIU、LBM、bank conflict、SM count；使用 PPU001 的原有地址和并发口径 |

## microbench/amd/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [mi300x/](mi300x/README.md) · E21501、E21502 等 | 怎样区分系统 trace、ATT、PMC、导出与配置缓冲区？ | gfx942、rocprofv3、ATT、PMC、rocprof、HSA；按一次 dispatch、工具版本和采集类型，保留 1 GB/64 KB 含义 |
| [mi308x/](mi308x/README.md) · E21503 等 | 同一负载的 ATT、LDS 指令比、P50、debug 拷贝与 MFU 各能证明什么？ | gfx942、dispatch、ATT、P50、GDN、MoE、valid_blocks；同次同窗、形状、写回与 CU 数；区分导致比较污染的操作 |
| [mi355x/](mi355x/README.md) · E21504 等 | 如何还原行相关 XOR 并用同形状 D256 作性能对照？ | GQA、D256、gfx950、CDNA4、LDS XOR、MFMA；按实际 D256 软件版本、参考、dispatch 窗与编译目标 |

## microbench/amd/mi300x/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21501 · E21501-rocprof-dispatch-att-and-counter-windows.md](E21501-rocprof-dispatch-att-and-counter-windows.md) | 怎样区分系统 trace、ATT、PMC、导出与配置缓冲区？ | gfx942、rocprofv3、ATT、PMC、rocprof、HSA；按一次 dispatch、工具版本和采集类型，保留 1 GB/64 KB 含义 |
| [E21502 · E21502-matrix-fragments-and-tile-roofline.md](E21502-matrix-fragments-and-tile-roofline.md) | CDNA3 的 32×32×16、CK/ASM 权重及 CU 占用如何解释？ | MFMA、gfx942、FP8、CK、ASM、wave64、CU utilization；矩阵编排、输入精度和峰值出处须匹配真实实现 |

## microbench/amd/mi308x/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21503 · E21503-dispatch-attention-and-occupancy-measurements.md](E21503-dispatch-attention-and-occupancy-measurements.md) | 同一负载的 ATT、LDS 指令比、P50、debug 拷贝与 MFU 各能证明什么？ | gfx942、dispatch、ATT、P50、GDN、MoE、valid_blocks；同次同窗、形状、写回与 CU 数；区分导致比较污染的操作 |

## microbench/amd/mi355x/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21504 · E21504-lds-swizzle-and-attention-dispatch.md](E21504-lds-swizzle-and-attention-dispatch.md) | 如何还原行相关 XOR 并用同形状 D256 作性能对照？ | GQA、D256、gfx950、CDNA4、LDS XOR、MFMA；按实际 D256 软件版本、参考、dispatch 窗与编译目标 |

## microbench/nvidia/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [b200/](b200/README.md) · E21001、E21002 等 | 混合 ALU、张量核与不同 dtype 的值如何保持原单位和 New/N/A？ | Blackwell、Table VII、MMA、TFLOPS、TOPS；保留论文板型、ILP、精度、稀疏和加速比分母；知识共享署名 |
| [b300/](b300/README.md) · E20001、E20002 等 | CREDUX 的依赖延迟和多条独立归约的发射率分别是多少？ | CREDUX.MAX.F32、REDUX、SHFL、elect.sync、ballot；依赖链或独立累加器、活动 lanes、每 SM 的 warp-inst/clk |
| [h100/](h100/README.md) · E21101、E21102 等 | 同为 16 sectors 的两种地址图为何需要看半行分布？ | coalescing、half-line、sector、32 banks、transpose；逐 lane 地址、32 B sector、缓存线/事务、访问宽度及实测作用域 |
| [h100-pcie/](h100-pcie/README.md) · E21104 等 | 在同一篇论文的 H100 PCIe 实验中如何按精度和协议读取结果？ | GH100、MMA completion、ILP、power、L1、L2；保留 PCIe，具体实验的 ILP、warp、工作集及字段缺项 |
| [h200/](h200/README.md) · E21201、E21202 等 | 比较 H200 与 B200 同形状时哪些 dtype 无数据或分母缺失？ | Hopper、Table VII、N/A、New、INT8、TFLOPS；按论文原表头、数值、单位及注记，不给 New 补倍数 |
| [l20/](l20/README.md) · E21301、E21302 等 | 按实际打印的 H、N、D，改变 tiling 或 swizzle 怎样影响时间？ | split-Q、tiling-QKV、swizzle、H48、D512；L20 作者记录，同一 shape/实现计时；原标题与打印差异保留 |
| [rtx-3080-laptop/](rtx-3080-laptop/README.md) · E21401 等 | 为什么增一级流水对 H=8 与 H=48 的同一实现得到不同方向？ | split-Q、D64、D512、LeetCUDA、WSL2、HGEMM；按实际命令和打印形状；WSL2 环境只用于注明的 GEMM |
| [rtx-4090/](rtx-4090/README.md) · E21402 等 | 哪些报告值能在同一形状、同一分子下重算？ | LeetCUDA、HGEMM、WMMA、D64、swizzle；只有汇总范围的项目保留范围，区分两项工作负载 |
| [rtx-5080/](rtx-5080/README.md) · E21403 等 | SM120 上的混合 ALU 和矩阵精度与缓存测法各有哪些条件？ | GB203、SM120、Pure INT32、FP32、FP8、CACHE；每种观测独立列论文环境、工作集、功耗单位及缺量 |
| [rtx-5090/](rtx-5090/README.md) · E21404 等 | 哪个归约宽度接近 shared 上限，何时整核仍受别处限制？ | QuACK、Hadamard、B/clk/SM、shared bandwidth；使用同卡原表的算法与物理字节、宽度和时钟 |

## microbench/nvidia/b200/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21001 · E21001-instruction-latency-and-dtype-throughput.md](E21001-instruction-latency-and-dtype-throughput.md) | 混合 ALU、张量核与不同 dtype 的值如何保持原单位和 New/N/A？ | Blackwell、Table VII、MMA、TFLOPS、TOPS；保留论文板型、ILP、精度、稀疏和加速比分母；知识共享署名 |
| [E21002 · E21002-decompression-chunks-and-memory-working-sets.md](E21002-decompression-chunks-and-memory-working-sets.md) | 解压输入/输出字节、chunk 在途量与缓存遍历各测什么？ | LZ4、100 MB、chunk、working set、L1、L2；数据模式、队列深度、原论文表与实验条件各自成节 |
| [E21003 · E21003-flashinfer-fp8-gemm-and-moe-windows.md](E21003-flashinfer-fp8-gemm-and-moe-windows.md) | 给定 shape 与路由、权重格式时 FlashInfer 如何比较后端？ | FlashInfer 0.6.2、FP8、MoE、groupwise、CUPTI；5 次热身、30 次迭代、seed 42；聚合字节不等于 HBM 计数 |
| [E21004 · E21004-flashinfer-normalization-quantization-and-kv-writes.md](E21004-flashinfer-normalization-quantization-and-kv-writes.md) | 融合残差、块 scale 与 RoPE 写入各自用哪些输出与字节？ | RMSNorm、FP4、FP8、RoPE、KV cache、scale；同一例程、形状、布局和输出；保留打印精度及实际缺量 |
| [E21005 · E21005-flashinfer-sampling-primitives-and-vocabulary.md](E21005-flashinfer-sampling-primitives-and-vocabulary.md) | 怎样配对相同 batch/词表下的 top-k、top-p 及组合？ | sampling、top-k、top-p、vocab、FlashInfer；按原语、输入分布与重复数，原零与舍入显示分开 |
| [E21006 · E21006-attention-clock-corrected-mfu-and-matrix-work.md](E21006-attention-clock-corrected-mfu-and-matrix-work.md) | 同一 shape 的两种后端、padding 与 TCA 怎样归一？ | FA2、cuDNN、FlashMLA、clock-corrected MFU、NVML、HMMA；同一负载的时钟和形状，矩阵操作数、每条工作量与整核量分开 |
| [E21007 · E21007-cluster-residency-and-tensor-memory-budget.md](E21007-cluster-residency-and-tensor-memory-budget.md) | tile、寄存器、stage 与 CLC 尾波何时改变实际驻留或时长？ | SM100、cluster、TMEM、TMA、mbarrier、CLC；区分硬件资源、示例编译、具体 launch 和性能图的分母 |

## microbench/nvidia/b300/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [arithmetic/](arithmetic/README.md) · E20001、E20007 等 | 选择依赖等待或独立发射的算术观察 | CREDUX.MAX.F32、REDUX、SHFL、elect.sync、ballot；依赖链或独立累加器、活动 lanes、每 SM 的 warp-inst/clk |
| [measurement/](measurement/README.md) · E20042、E20044 等 | 核实机、计时或曲线单位 | cudaDeviceProp、device__attribute、MIG、SXM6 AC、CC 10.3；同一设备、工具版本及可观测字段；OEM 名和跨卡推断分别处理 |
| [memory/](memory/README.md) · E20002、E20004 等 | 查工作集、逻辑/实测字节与搬运方向 | void**、8 B、clock64、32 位索引、CUDA event；工作集、步数、缓存状态、clock64 cycles/load 与壁钟 ns/load 分开 |
| [models/](models/README.md) · E20101、E20102 等 | 按模型字段和 guard 查来源等级与限制 | tensor.pipe、f16、tf32、f8f6f4、mxf4、mxf4nvf4、mxf8f6f4；含分支谓词、结构值/零、采样登记；不同观测量单独成表 |
| [scheduling/](scheduling/README.md) · E20015、E20016 等 | 查调度、参与者和同步范围 | scheduler sharing、per_scheduler_placement、issue_cost、coexistence；保留 victim/aggressor、活动 warp、掩码、窗覆盖和被测单位 |
| [tensor/](tensor/README.md) · E20003、E20006 等 | 确定参与组、矩阵形状与发起/完成 | tcgen05.mma、UMMA、SS、TS、CTA group、issue、completion；注明 kind、M/N/K、A 来源、批深；每组或每 SM、周期取自哪个 SM |

## microbench/nvidia/b300/arithmetic/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E20001 · E20001-warp-reduction-latency-and-throughput.md](E20001-warp-reduction-latency-and-throughput.md) | CREDUX 的依赖延迟和多条独立归约的发射率分别是多少？ | CREDUX.MAX.F32、REDUX、SHFL、elect.sync、ballot；依赖链或独立累加器、活动 lanes、每 SM 的 warp-inst/clk |
| [E20007 · E20007-fp32-alu-dependencies-and-issue-rate.md](E20007-fp32-alu-dependencies-and-issue-rate.md) | 怎样组合 warp、独立累加器和共跑负载解释 op/cyc/SM？ | FFMA、FADD、FMUL、FP32、ILP、mask；分操作数依赖、活动 warp/调度器、每元素与每指令 |
| [E20008 · E20008-fp64-alu-and-dfma-launch-limits.md](E20008-fp64-alu-and-dfma-launch-limits.md) | DFMA 的依赖斜率与寄存器门槛怎样分别核验？ | DFMA、DMUL、DADD、138 reg32/thread、occupancy；保留 416/448 线程、分配取整、实际失败、未报告错码 |
| [E20009 · E20009-packed-half-and-bfloat-arithmetic.md](E20009-packed-half-and-bfloat-arithmetic.md) | 打包加乘的每指令吞吐怎样换算成元素率？ | HFMA2、HADD2、BFFMA2、BFADD2、HMNMX2、RELU；注明每 op 元素数、两条独立链和生成机器指令 |
| [E20010 · E20010-integer-multiply-add-and-uniform-issue.md](E20010-integer-multiply-add-and-uniform-issue.md) | IMAD 和 uniform XOR+ADD 如何随掩码与调度位置变化？ | IMAD、UIADD、uniform、predicate、warp uniform；整 warp 的相同输入、依赖形态及控制指令计入分母 |
| [E20011 · E20011-bitwise-dequantization-and-permutation.md](E20011-bitwise-dequantization-and-permutation.md) | 移位、位计数和字节重排在哪些链上占用 ALU？ | LOP3、FLO、POPC、PRMT、SHF、dequant；区分单条指令和重排/解码后继续 MMA 的复合操作 |
| [E20012 · E20012-reciprocal-latency-and-noftz-composite.md](E20012-reciprocal-latency-and-noftz-composite.md) | 为什么相关操作会得到约 20.04 和 42.0 cyc/op？ | MUFU.RCP、MUFU.RCP_NOFTZ、FMUL、FSEL、FSETP；普通差分链与含两乘、两选和两比较的链；记录回边直方图 |
| [E20013 · E20013-special-function-and-activation-throughput.md](E20013-special-function-and-activation-throughput.md) | 独立的 SIN、COS、EX2、LG2、RSQ 和 TANH 各受哪种链或共跑限制？ | MUFU、tanh.approx、rsqrt、sin、cos、activation；区分单操作、伴随输入变换和整段激活；记近似/精度与静态指令 |
| [E20014 · E20014-packed-conversion-rounding-and-control.md](E20014-packed-conversion-rounding-and-control.md) | 如何区别单向 FP4/FP8 打包、往返转换和 XOR 对照？ | CVT、F2FP、BF16x2、E2M1、E4M3、E5M2、satfinite；记录源/目标、舍入、方向、编译折叠、静态或实测 |

## microbench/nvidia/b300/measurement/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E20042 · E20042-device-attributes-identity-and-topology.md](E20042-device-attributes-identity-and-topology.md) | 如何从同一实机读出 SM、GPC、数组/纹理属性和 MIG 范围？ | cudaDeviceProp、device__attribute、MIG、SXM6 AC、CC 10.3；同一设备、工具版本及可观测字段；OEM 名和跨卡推断分别处理 |
| [E20044 · E20044-sm103-compiler-target-and-runtime-compatibility.md](E20044-sm103-compiler-target-and-runtime-compatibility.md) | 给定工具链哪些目标能汇编，哪些条件才能运行某个功能？ | sm_103、sm_103a、compute_103a、ptxas、CUDA 13；登记工具与库的版本，区分解析、静态编译、驱动能力和实机 |
| [E20045 · E20045-effective-clock-power-and-active-sm-scaling.md](E20045-effective-clock-power-and-active-sm-scaling.md) | 从同一工作负载取哪个时钟解释周期与整卡吞吐？ | effective clock、power、温度、active SM、DVFS、SM clock；采样窗、设备序号、负载/稳态和多卡干扰就地标出 |
| [E20046 · E20046-roofline-bandwidth-compute-and-stage-budgets.md](E20046-roofline-bandwidth-compute-and-stage-budgets.md) | 如何从所选 HBM/L2、SS/TS 峰值和延迟算脊点及 stage 数？ | FLOP/byte、roofline、arithmetic intensity、ceil、per-SM；设备、频率、精度、计入字节及操作数来源必须匹配 |
| [E20047 · E20047-kernel-launch-events-and-synchronization-time.md](E20047-kernel-launch-events-and-synchronization-time.md) | 同一实例的 launch_us 与 sync_us 为何需要不同时钟和分母？ | noop kernel、CUDA event、wall timer、warmup、gpu004；同轮设备与时钟，记录重复次数、中位/最小和主机同步边界 |
| [E20050 · E20050-dependency-chain-and-independent-issue-windows.md](E20050-dependency-chain-and-independent-issue-windows.md) | 同一个操作在 clock64 链、多个独立操作和整核中各能回答什么？ | clock64、ILP、slope、SASS gate、delta、per warp、missing；保留回边、掩码、warmup、归一和无效启动；同一原试验只计一次 |
| [E20051 · E20051-calibrated-sweep-coordinates-and-unknown-axes.md](E20051-calibrated-sweep-coordinates-and-unknown-axes.md) | 返回下标何时能对应切实的工作点，缺轴或单位时能计算到哪一步？ | sweep、curve、index、latency、units、calibration；保持顺序、单位、能核实的坐标和值，不按下标猜物理轴 |
| [E20052 · E20052-flashkda-phase-and-kernel-timing.md](E20052-flashkda-phase-and-kernel-timing.md) | 为什么行处理的阶段占比不能代入整次 kernel 的时长？ | FlashKDA、phase cycles、row budget、wall time；同一输入/行角色、周期分母、并发与不在行窗内的工作 |
| [E20053 · E20053-probe-family-maxima-coverage-and-repeat-observations.md](E20053-probe-family-maxima-coverage-and-repeat-observations.md) | 如何判断每列最大值是否同一工况，并区别已知回引与独立实验？ | max、有效格数、全族、missing、compute_matrix、重复引用；保留每列分母、未知身份和未报格；未定位最大值注明范围 |
| [E20055 · E20055-reported-workload-observations-and-reproduction-limits.md](E20055-reported-workload-observations-and-reproduction-limits.md) | 哪些工作负载只报告现象，怎样设计对照才可区分机制？ | KV、TMEM、tile、kernel、reported、复核；保留形状、环境、报告者观察、缺失对照与推断边界 |
| [E20110 · E20110-sass-dependency-and-issue-calibration.md](E20110-sass-dependency-and-issue-calibration.md) | 同一操作的 issue interval 和 result latency 各来自哪些参与者？ | CycleScope、wave、cycles/warp-inst/SMSP、OLS、SASS gate；每次拟合的 U、warp 数、独立链与门槛；同一模型登记只计一次 |
| [E20111 · E20111-ublkcp-hot-cache-service-and-burst-completion.md](E20111-ublkcp-hot-cache-service-and-burst-completion.md) | U 与载荷改变时怎样从同一 barrier/OLS 对照提取每操作服务？ | UBLKCP.S.G、bulk copy、service、OLS、L2 hot；注明 dc、载荷、U=0 对照、launch、rep、热 L2 与未采点 |

## microbench/nvidia/b300/memory/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E20002 · E20002-pointer-chase-latency-by-working-set.md](E20002-pointer-chase-latency-by-working-set.md) | 单线程走随机单环穿过 L1、L2、HBM 各需多少？ | void**、8 B、clock64、32 位索引、CUDA event；工作集、步数、缓存状态、clock64 cycles/load 与壁钟 ns/load 分开 |
| [E20004 · E20004-ldgsts-and-tma-pipeline-bandwidth.md](E20004-ldgsts-and-tma-pipeline-bandwidth.md) | 相同 stage 和在途字节下，两种搬运怎样比较？ | LDGSTS、UTMALDG、bytes in flight、payload、stage；同机三轮、工作集、逻辑载荷、整段时长；离散度与配对区间单列 |
| [E20005 · E20005-peer-transfers-and-nvlink-direction.md](E20005-peer-transfers-and-nvlink-direction.md) | 矩阵的行列怎样标出发起端、源、目的和对向吞吐？ | nvbandwidth、NVLink、peer read、peer write、NUMA；区分单向/双向、CE 或 SM、单端或两端合计、同 NUMA |
| [E20017 · E20017-global-vector-access-and-alignment.md](E20017-global-vector-access-and-alignment.md) | 同样的逻辑载荷因偏移、跨距、gather 或 v4/v8 会增加多少事务？ | ld.global.v4、LDG.E.128、v8、sector、rowgather；按自然对齐、层级/冷热、并发及实际字节解释无效启动和带宽 |
| [E20018 · E20018-cache-persistence-eviction-and-partitions.md](E20018-cache-persistence-eviction-and-partitions.md) | 同一工作集重复访问或改变访问策略后可观察何种收益？ | persisting window、discard.global.L2、createpolicy、L2、DRAM；标出工作集、复用次数、策略、观测到的驻留与不同输入限制 |
| [E20019 · E20019-shared-memory-bank-service-and-vector-access.md](E20019-shared-memory-bank-service-and-vector-access.md) | 改变 lane 到行/列的映射怎样区别 bank conflict、广播和向量负载？ | LDS.128、ld.shared.v4、smem_bank、ldmatrix.x1；操作数、bank 数、步幅、每 warp 与每 SM 口径分别保留 |
| [E20020 · E20020-atomic-contention-returned-values-and-reductions.md](E20020-atomic-contention-returned-values-and-reductions.md) | 同址争用、独立地址与返回值参与寻址时分别测到什么？ | ATOM、REDG、atom.global.add、UBLKRED、bulk.add；写回旧值、返回/忽略、地址分布、吞吐与依赖链、批量字节 |
| [E20021 · E20021-tensor-memory-accelerator-bulk-and-prefetch.md](E20021-tensor-memory-accelerator-bulk-and-prefetch.md) | 如何为 tile、在途请求及预取距离选同一组服务和带宽数据？ | cp.async.bulk.tensor、UTMALDG、prefetch、TMA box；载荷、轴长、对齐、冷热、stage、发起或 mbarrier 完成 |
| [E20022 · E20022-tensor-memory-accelerator-gather-and-scatter.md](E20022-tensor-memory-accelerator-gather-and-scatter.md) | 四个离散行的排列、grid 与流水级数如何改变实得带宽？ | gather4、scatter4、random4、tile bytes；四行地址与每行字节、工作集、返回/完成路径；reduce 跨链另列 |
| [E20023 · E20023-cluster-shared-memory-and-multicast.md](E20023-cluster-shared-memory-and-multicast.md) | 同一链访问本地和 peer shared 各多久，向八个目标复制如何计数？ | DSMEM、mapa、cluster、multicast、38.01、201.01；标 local/remote、发起 CTA、cluster 大小、目标数与带宽分母 |
| [E20024 · E20024-copy-engine-endpoints-and-startup.md](E20024-copy-engine-endpoints-and-startup.md) | 如何从 H2D、D2H、D2D 时间区分固定开销与稳态？ | copy engine、DMA、H2D、D2H、D2D、pinned；明确地址类型、stream、方向、数据集大小与单端或双端计数 |
| [E20025 · E20025-packed-payload-scale-and-transfer-bytes.md](E20025-packed-payload-scale-and-transfer-bytes.md) | FP4/FP6、BF16 等格式怎样分别计算 payload、scale 和事务流量？ | MXFP4、0.5 B/元素、scale、Gelem/s、sector；记录组长、对齐、块尾、连续扫描与换算分母 |
| [E20026 · E20026-hardware-decompression-format-and-bytes.md](E20026-hardware-decompression-format-and-bytes.md) | 输入压缩率和 chunk 长度改变哪一个吞吐分母？ | cuMemBatchDecompressAsync、LZ4、DEFLATE、SNAPPY、ANS；驱动接口实际支持集、输入与输出字节、批次数和报错 |
| [E20032 · E20032-asynchronous-per-thread-global-to-shared-copy.md](E20032-asynchronous-per-thread-global-to-shared-copy.md) | 宽度、cache policy 和 stage 如何改变 global→shared 有效带宽？ | cp.async.ca、cp.async.cg、LDGSTS、commit_group、wait_group；注明每线程宽度、来源层、完成方法与流水深度 |
| [E20038 · E20038-instruction-cache-capacity-and-loop-size.md](E20038-instruction-cache-capacity-and-loop-size.md) | 循环展开后每条指令的周期何时出现拐点？ | L0I、icache、instruction fetch、loop body；保留静态码长、工作集与对比基线，避免直接反推未测容量 |
| [E20039 · E20039-constant-cache-broadcast-and-divergent-addresses.md](E20039-constant-cache-broadcast-and-divergent-addresses.md) | 相同常量表改变每 warp 的唯一地址数会产生什么延迟？ | constant cache、uniform、broadcast、LDC；注明工作集、lane 数、依赖链及 cache 热冷 |
| [E20040 · E20040-tlb-reach-page-size-and-address-translation.md](E20040-tlb-reach-page-size-and-address-translation.md) | 什么工作集显示页转换拐点，能否据此判定表项数？ | TLB、MMU、2 MB page、reach、page stride；记录遍历方式和页大小；实测 reach 与推断层数分别列 |

## microbench/nvidia/b300/models/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E20101 · E20101-tensor-pipeline-issue-interval-by-kind.md](E20101-tensor-pipeline-issue-interval-by-kind.md) | 给定 kind、CTA group、A 来源和 N，模型采用哪个准入间隔？ | tensor.pipe、f16、tf32、f8f6f4、mxf4、mxf4nvf4、mxf8f6f4；含分支谓词、结构值/零、采样登记；不同观测量单独成表 |
| [E20101 · E20101-tensor-pipeline-issue-interval-by-kind.tsv](E20101-tensor-pipeline-issue-interval-by-kind.tsv) | 查 kind/group/shape 的准入曲线与字段状态 | tensor.pipe、N、cycles、kind；单行含 kind、cg、A、M/K/稀疏、major/max_shift、N→值；模型字段身份另列，保留零 |
| [E20102 · E20102-tensor-completion-latency-by-kind.md](E20102-tensor-completion-latency-by-kind.md) | 同一形状的完成字段是校准、结构性回退还是未测零？ | tensor.completion、unmeasured completion、structural fallback、CTA group；注明 kind、A、M/N/K、稀疏/正常、字段级证据 |
| [E20102 · E20102-tensor-completion-latency-by-kind.tsv](E20102-tensor-completion-latency-by-kind.tsv) | 查完成曲线与回退点 | tensor.completion、fallback、cycles；同给定 shape/guard；登记仅及字段时不可把每个 N 说成实测 |
| [E20103 · E20103-instruction-service-result-and-completion.md](E20103-instruction-service-result-and-completion.md) | 同一 SASS 拼写和谓词状态怎样选发射组与三个周期字段？ | instruction.service、SASS、predicate、result、completion；保留分类/结构约定、占位和发布值；模型与校准测量分开 |
| [E20104 · E20104-warp-queue-admission-and-release.md](E20104-warp-queue-admission-and-release.md) | 指令入队时哪个资源、容量或释放条件限制下一次准入？ | instruction.warp_queue、queue、inflight、release；按 opcode、分支条件、参数证据和模型版本推断 |
| [E20105 · E20105-cache-dram-capacity-residency-and-service.md](E20105-cache-dram-capacity-residency-and-service.md) | 容量、驻留、服务及分区字段如何依层级和载入/存储选择？ | memory.l1、memory.l2、memory.dram、residency、partition；保留读/写与工作集，区分模型参数和真正设备容量 |
| [E20106 · E20106-data-movement-issue-completion-and-visibility.md](E20106-data-movement-issue-completion-and-visibility.md) | 同一异步请求在 shared、LDGSTS 与 TMA 的哪些模型字段生效？ | storage.shared、storage.ldgsts、storage.tma、visibility、issue；保留指令形态、目的数、方向、实测/估计/结构口径 |
| [E20107 · E20107-control-flow-launch-and-synchronization.md](E20107-control-flow-launch-and-synchronization.md) | 分支、CTA/cluster 释放和 mbarrier 超时如何触发模型参数？ | control.branch、kernel.lifecycle、launch.dispatch、synchronization、blackwell.clc；记录 guard、原时间或周期单位、结构性零、缺登记和实测类 |
| [E20108 · E20108-instruction-fetch-and-register-read-service.md](E20108-instruction-fetch-and-register-read-service.md) | 取指或操作数读服务的守卫、吞吐与占位如何判断？ | instruction.fetch、register_file.operand_read、fetch、RF；发布模型分支及证据级别；不外推为硬件实测 |
| [E20109 · E20109-tensor-memory-allocation-copy-and-service.md](E20109-tensor-memory-allocation-copy-and-service.md) | TMEM 的存活列、加载、复制和存储在何种守卫下计费？ | blackwell.tmem、columns_live、load_stat、store、tensor；按 lane、列、group 和方向查询，缺项保持原状态 |

## microbench/nvidia/b300/scheduling/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E20015 · E20015-warp-placement-and-contended-scheduler-issue.md](E20015-warp-placement-and-contended-scheduler-issue.md) | 同一 SMSP 与分离 SMSP 的施压者如何改变 victim 的发射？ | scheduler sharing、per_scheduler_placement、issue_cost、coexistence；保留 victim/aggressor、活动 warp、掩码、窗覆盖和被测单位 |
| [E20016 · E20016-grid-waves-and-tail-occupancy.md](E20016-grid-waves-and-tail-occupancy.md) | 刚容纳整波和多出一个 CTA 的网格各用多久？ | grid_sched、waves、last CTA、tail；保留 SM 数、每 SM 准入、active SM 时钟、每 CTA/整网格时钟 |
| [E20027 · E20027-asynchronous-resource-occupancy-and-interference.md](E20027-asynchronous-resource-occupancy-and-interference.md) | 怎样利用中性操作、膝点和边际斜率判断 TMA/TMEM 是否竞争？ | async_occupancy、knee、neutral control、containment；保留 burst、probe window、目标资源、缺测、被测资源与中性对照 |
| [E20033 · E20033-special-registers-identities-and-clocks.md](E20033-special-registers-identities-and-clocks.md) | 如何区分虚拟 SM/warp 标识、全局时间和局部周期？ | smid、nsmid、warpid、clock64、globaltimer、S2R；严格区分 SM 与 SMSP、同步范围、每次读取和不同 SM 偏差 |
| [E20034 · E20034-named-barriers-warp-and-cta-participants.md](E20034-named-barriers-warp-and-cta-participants.md) | 到达与等待、部分参与、超时或死锁分别对应哪个窗口？ | bar.sync、bar.arrive、barrier.red、bar.warp.sync；保留参与线程数、barrier 标识范围、编译消除与运行条件 |
| [E20035 · E20035-memory-fence-scope-and-proxy-visibility.md](E20035-memory-fence-scope-and-proxy-visibility.md) | CTA、GPU、SYS 与 async proxy 的 fence 应怎样测？ | fence.sc、fence.acq_rel、proxy.async、scope；标出 observer、同步之前/之后、实际码形与测得或判词 |
| [E20036 · E20036-mbarrier-arrival-transaction-and-parity.md](E20036-mbarrier-arrival-transaction-and-parity.md) | 参与计数、期待字节和阶段翻转满足哪些条件才能脱离等待？ | mbarrier、expect_tx、test_wait、try_wait、parity；记录计数、地址空间、轮询或挂起、局部/远程状态 |
| [E20037 · E20037-persistent-cta-cancellation-and-register-reallocation.md](E20037-persistent-cta-cancellation-and-register-reallocation.md) | 常驻 CTA 如何取得新工作或调整寄存器，哪些尝试会失败？ | CLC、try_cancel、griddepcontrol、setmaxnreg；工作分配与寄存器各有局部对照；CTA/cluster 形状与 SM 目标 |
| [E20043 · E20043-resident-warps-blocks-and-launch-resource-limits.md](E20043-resident-warps-blocks-and-launch-resource-limits.md) | 用函数寄存器、静态/动态 shared、每 CTA 预留如何核对能否 launch？ | 49152、232448、233472、reg32、occupancy、carveout；设备上限、函数请求、分配取整与实际启动分列 |
| [E20054 · E20054-grid-barrier-timing-and-convergence.md](E20054-grid-barrier-timing-and-convergence.md) | 同一网格中屏障的中位、最慢 CTA 和失败窗口怎样读？ | grid barrier、convergence、spin、CTA tail、raw timer；同网格/波次、准入与收敛状态，保留原次与统计量 |

## microbench/nvidia/b300/tensor/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E20003 · E20003-tcgen05-mma-issue-and-completion.md](E20003-tcgen05-mma-issue-and-completion.md) | 相同形状下首发、逐次等待与末次等待应读哪一窗？ | tcgen05.mma、UMMA、SS、TS、CTA group、issue、completion；注明 kind、M/N/K、A 来源、批深；每组或每 SM、周期取自哪个 SM |
| [E20006 · E20006-tensor-memory-load-store-and-wait.md](E20006-tensor-memory-load-store-and-wait.md) | 何时将 x128 的 101 cyc 与 545.81 cyc 分列？ | tcgen05.ld、tcgen05.st、wait::ld、wait::st、LD/TM、x128；保留宽度、依赖返回和旁路操作；区分等待往返、批末等待与 burst 间隔 |
| [E20028 · E20028-tensor-memory-allocation-and-release.md](E20028-tensor-memory-allocation-and-release.md) | 列数、CTA group 与分配权限何时决定延迟、拒绝或唤醒？ | tcgen05.alloc、dealloc、relinquish_alloc_permit、columns；注明查得的合法列数、group、是否有竞争、实测与编译判定 |
| [E20029 · E20029-tensor-memory-copy-and-shift.md](E20029-tensor-memory-copy-and-shift.md) | tcgen05.cp 和 shift 分别复制哪些行，何时计完成？ | UTCCP、tcgen05.cp、shift.down、ashift、128x256b；单 warp 往返与整卡并发，group、宽度、源与目的 |
| [E20030 · E20030-tensor-core-commit-wait-and-fence.md](E20030-tensor-core-commit-wait-and-fence.md) | 提交、可见和完成各由哪个参与者判断？ | tcgen05.commit、wait、fence、multicast、after_thread_sync；记录 group、等待对象、作用域、同步顺序与返回口径 |
| [E20031 · E20031-warp-matrix-instructions-and-fragment-loads.md](E20031-warp-matrix-instructions-and-fragment-loads.md) | 如何按 dtype、矩阵宽度和转置检查 mma.sync、ldmatrix 的实际路径？ | mma.sync、ldmatrix、stmatrix、movmatrix、HMMA、IMMA；编译接受、结果正确、依赖/独立吞吐与实测形状分别记录 |
| [E20041 · E20041-fp4-matrix-operand-layout-and-scale.md](E20041-fp4-matrix-operand-layout-and-scale.md) | 块 scale 和 packed 操作数怎样在参与线程中放置并验证？ | FP4、E2M1、scale、layout、A/B、TCGEN05；注明输入尺寸、类型、线程组、比较的正确性与环境 |
| [E20048 · E20048-whole-kernel-gemm-shape-and-clock.md](E20048-whole-kernel-gemm-shape-and-clock.md) | 不同 M/N/K 的整次 GEMM 应如何与每 SM 的 MMA 发射窗配准？ | GEMM、TFLOP/s、GEMM hot、gpu004、BF16、shape；保留运行批次、M/N/K、精度、算术分子、整核时间 |
| [E20049 · E20049-tensor-peak-by-cta-group-and-operand-source.md](E20049-tensor-peak-by-cta-group-and-operand-source.md) | 怎样在 148 SM 实例、单/双 CTA 和不同精度之间选 MAC/周期的分母？ | tensor.pipe、MAC、UTCOMMA、SS、TS、FP4、SM；标清模型或实测、SM 数、每组工作量与稀疏/块缩放 |

## microbench/nvidia/h100/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21101 · E21101-warp-address-sectors-and-shared-memory-banks.md](E21101-warp-address-sectors-and-shared-memory-banks.md) | 同为 16 sectors 的两种地址图为何需要看半行分布？ | coalescing、half-line、sector、32 banks、transpose；逐 lane 地址、32 B sector、缓存线/事务、访问宽度及实测作用域 |
| [E21102 · E21102-shuffle-shared-memory-and-mixed-reduction.md](E21102-shuffle-shared-memory-and-mixed-reduction.md) | 混合热循环中如何区分每 SM 服务率与每个 warp 的等待？ | SHFL、warp-mix、QuACK、B/clk/SM、softmax；同一循环、参与线程和算法/SECTOR 分子，H100 板型沿用报告 |
| [E21103 · E21103-bandwidth-accounting-spills-and-host-transfer.md](E21103-bandwidth-accounting-spills-and-host-transfer.md) | 怎样比较算法读写、DRAM 字节与 PCIe 端到端传输？ | STREAM、softmax、register spill、constant、PCIe；注明冷热、正反向、主机是否同步和一次采集的范围 |

## microbench/nvidia/h100-pcie/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21104 · E21104-mma-alu-power-and-cache-working-sets.md](E21104-mma-alu-power-and-cache-working-sets.md) | 在同一篇论文的 H100 PCIe 实验中如何按精度和协议读取结果？ | GH100、MMA completion、ILP、power、L1、L2；保留 PCIe，具体实验的 ILP、warp、工作集及字段缺项 |

## microbench/nvidia/h200/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21201 · E21201-tensor-throughput-and-unsupported-dtypes.md](E21201-tensor-throughput-and-unsupported-dtypes.md) | 比较 H200 与 B200 同形状时哪些 dtype 无数据或分母缺失？ | Hopper、Table VII、N/A、New、INT8、TFLOPS；按论文原表头、数值、单位及注记，不给 New 补倍数 |
| [E21202 · E21202-ffpa-attention-forward-and-backward.md](E21202-ffpa-attention-forward-and-backward.md) | D=512 时 8K 与 16K 的时间、主矩阵速率和 SDPA 对照怎样配对？ | FFPA、SDPA、PyTorch 2.11、CUDA 13.0、BF16、FP16；按前向/反向及同输入作比，原表未给重复和离散度 |

## microbench/nvidia/l20/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21301 · E21301-attention-split-q-tiling-and-stages.md](E21301-attention-split-q-tiling-and-stages.md) | 按实际打印的 H、N、D，改变 tiling 或 swizzle 怎样影响时间？ | split-Q、tiling-QKV、swizzle、H48、D512；L20 作者记录，同一 shape/实现计时；原标题与打印差异保留 |
| [E21302 · E21302-gemm-precision-swizzle-and-matched-baseline.md](E21302-gemm-precision-swizzle-and-matched-baseline.md) | FP32、TF32、FP16 三组配置分别能与哪一个 cuBLAS 参考比较？ | SGEMM、HGEMM、cuBLAS、WMMA、Tensor Core、padding；相同 M/N/K 和数学模式，分 shape/聚合范围及 shared bank 地址 |
| [E21302 · E21302-gemm-precision-swizzle-and-matched-baseline.tsv](E21302-gemm-precision-swizzle-and-matched-baseline.tsv) | 查同板 SGEMM 每一个形状和参数组合 | L20、SGEMM、TF32、swizzle；原行的 M/N/K、方法、精度、stage、swizzle、时间与原吞吐分列，未给的数留空 |

## microbench/nvidia/rtx-3080-laptop/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21401 · E21401-attention-shape-pipeline-and-gemm-controls.md](E21401-attention-shape-pipeline-and-gemm-controls.md) | 为什么增一级流水对 H=8 与 H=48 的同一实现得到不同方向？ | split-Q、D64、D512、LeetCUDA、WSL2、HGEMM；按实际命令和打印形状；WSL2 环境只用于注明的 GEMM |

## microbench/nvidia/rtx-4090/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21402 · E21402-attention-and-gemm-shape-throughput.md](E21402-attention-and-gemm-shape-throughput.md) | 哪些报告值能在同一形状、同一分子下重算？ | LeetCUDA、HGEMM、WMMA、D64、swizzle；只有汇总范围的项目保留范围，区分两项工作负载 |

## microbench/nvidia/rtx-5080/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21403 · E21403-alu-tensor-power-and-cache-working-sets.md](E21403-alu-tensor-power-and-cache-working-sets.md) | SM120 上的混合 ALU 和矩阵精度与缓存测法各有哪些条件？ | GB203、SM120、Pure INT32、FP32、FP8、CACHE；每种观测独立列论文环境、工作集、功耗单位及缺量 |

## microbench/nvidia/rtx-5090/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21404 · E21404-reduction-width-and-shared-memory-ceilings.md](E21404-reduction-width-and-shared-memory-ceilings.md) | 哪个归约宽度接近 shared 上限，何时整核仍受别处限制？ | QuACK、Hadamard、B/clk/SM、shared bandwidth；使用同卡原表的算法与物理字节、宽度和时钟 |

## microbench/t-head/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [ppu001/](ppu001/README.md) · E21601 等 | 何种访存模式暴露 bank 冲突，AIU 搬运的端点在哪里？ | AIU、LBM、bank conflict、SM count；使用 PPU001 的原有地址和并发口径 |

## microbench/t-head/ppu001/README.md

| 直接入口 | 主要问题 | 检索词与必要条件 |
| --- | --- | --- |
| [E21601 · E21601-shared-bank-and-aiu-transfer-patterns.md](E21601-shared-bank-and-aiu-transfer-patterns.md) | 何种访存模式暴露 bank 冲突，AIU 搬运的端点在哪里？ | AIU、LBM、bank conflict、SM count；使用 PPU001 的原有地址和并发口径 |

