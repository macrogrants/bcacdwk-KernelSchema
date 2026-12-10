from r16_a2_core import *
from r16_a2_db import DB
import sqlite3
def table(ls,num,end):
    return '\n'.join(l for l in ls[num-1:end] if l.strip().startswith('|'))
def run():
    case1=next(r['path'] for r in rows('r16_scope_arbiter_old_446.tsv') if 'orin-profiling-decode' in r['path']);case2=next(r['path'] for r in rows('r16_scope_arbiter_old_446.tsv') if 'tca-51-mfu' in r['path'])
    prog='programming/cuda-cpp/attention-measurement-windows.md';hw='hardware/nvidia/B200_hardware_datasheet.md';rows_out=[]
    def publish(p,page,spans):
        b,s=original('@old',OLD,p);notes=[]
        for a,e,slug,title,body,ts in spans:
            if body is None:notes.append((a,e,'',OUT,title));continue
            text=body.strip()
            for lo,hi in ts:
                t=table(s,lo,hi);assert t and '|' in t
                # Reuse only the factual axes and values. Row descriptions are explicitly bounded by the cited experiment.
                text+='\n\n'+t
            text+='\n\n[固定旧章与原条件]('+ref('@old',OLD,p,a,e)+')'
            adr=wiki_section(page,'history-'+slug,title,text);notes.append((a,e,adr,READ,title))
        for z in rows('r16_scope_max2_old_tasks.tsv.gz'):
            if z['path']!=p:continue
            lo,hi=int(z['start']),int(z['end']);matches=[(a,e,ad,st,desc) for a,e,ad,st,desc in notes if a<=lo<=hi<=e]
            if len(matches)!=1:raise ValueError((p,lo,hi,len(matches)))
            a,e,ad,st,desc=matches[0];t='\n'.join(s[lo-1:hi]);assert digest(t)==z['source_sha256']
            if len(t.strip())<3 or t.strip().endswith(':') and len(t.split())<=5:st=ROLE
            rows_out.append((z['r13_id'],p,b,lo,hi,z['source_sha256'],st,ad,desc,ref('@old',OLD,p,lo,hi)))
    publish(case1,prog,[
        (1,68,'orin-build','怎样定位 Orin 上罕见的 no kernel image？','这份 wall-x 笔记所述设备是 Jetson AGX Orin（SM8.7、aarch64），沿用 FA2 v2.8.3。作者当时未找到可直接安装的 aarch64 wheel，其 setup 的缺省架构串为 80/90/100/120。实际报 no kernel image 时先检查当前 fatbin 中 cubin/PTX 和平台 ABI。作者为 87 加 compute_87→sm_87 的 gencode，在缺少可导入的 Triton 时改用 PyTorch rotary；以 FLASH_ATTN_CUDA_ARCHS=87、强制源码构建、MAX_JOBS=6、NVCC_THREADS=2 构建 73 个 .cu，约 50 分钟。该错误属作者具体包，不能从一次失败推出所有同主版本小版本 cubin 的兼容性，也不能推出 aarch64 永远不支持 Triton。旧章后文另有 3.6.0 可运行的记录。',[]),
        (70,113,'orin-whole-vs-tiles','420 token 的端到端响应与单个 attention tile 该如何配对？','wall-x 3B BF16、640×480 的一张图、VQA、最多生成 64 token，3 次热身、10 次测量、GPU 1300.5 MHz。SDPA→FA2 的时延 8681±109→6360±25 ms，吞吐 7.4→10.1 tok/s，峰值显存 8.19→8.14 GB。RTX 5090 的 59.8 tok/s 是另一系统；不能拿跨卡速度比证明某种 tile 或缓存的贡献。原章按 Orin 的 16 SM、4 MB L2 与约 204 GB/s 规格讨论 420×420 个 FP16 分值（约 344.5 KiB），以及多模态 RoPE 生成的非连续 Q/K 可能多一次 contiguous 拷贝。以下依次是作者报告的 L2 read hit、SM throughput 和 occupancy，生产工具版本与原报告未提供。',[(103,107)]),
        (115,141,'orin-decode-bytes','decode 的权重带宽和 kernel 总时长有哪些不同分母？','作者的 GEMM 总和是 6,264 次、1,643 ms，排名列出的四项只是一部分。独立缓冲大小为 64 MB、256 MB、1 GB 时分别给 178.9、168.9、168.1 GB/s。decode 读约 4.3 GB 有效权重的模型用 168 GB/s 得下界约 25.60 ms，25.7 ms 对应约 167.32 GB/s、为 168 的 99.59%；文中另写的 72% 缺少能复算的不同峰值或字节分子。不要以显式读量取代采集的 DRAM 事务。',[(119,124)]),
        (143,155,'orin-quant-path','量化在这份 Orin 案例中做到哪一步？','当前 BF16 走 cuBLAS s16816。旧作者对 INT8 cublasLt、INT4 权重配 FP16 计算列出的约 2×、3–4×属流量模型或计划，INT4 还需要对应 Marlin 实现；原文另列 FP8 的理论约 2×但该卡缺相应 FP8 Tensor Core。作者的 torch.compile 改动只快 1.7%，将其归因于自定义 CUDA op 的 graph break；torch._int_mm 在这个 M=1 GEMV 路径未被支持，bitsandbytes 缺对应预编译核而崩溃。这些失败不等于其他包或以后版本的普遍上限。',[]),
        (157,172,'orin-wall-breakdown','67.5 ms 的差值能证明 Python 独占了多少时间？','每步 97.2 ms wall 减 GPU kernels 的 29.7 ms 是 67.5 ms，约为 69.44%；乘 64 为 4,320 ms。32.7% 是旧文另一个利用率，不能不加区分地取补数。作者记每轮 52,280 次 launch、20.7 µs 调度时延，列 generate 调度、动态 KV、GIL/回收等可能因素；需要同一进程流与 kernel 的时间线才能给每项分摊。',[]),
        (174,204,'orin-mask-backend','切换 mask 与编译后端时，哪个 prefill 数能复用？','作者称 TRT-LLM 包含 180 个 SM8.7 专用 cubin，开源 FA2 v2.8.3 采用通用 sm8x 模板，两个来源的编译方式和布局优化不同。隔离 B=1、16 heads、D=128、S=420 时，TRT-LLM FMHA / cuDNN SDPA / 开源 FA2 分别 0.075/0.127/0.306 ms。去掉 attn_mask 并设 is_causal=True 时另报 0.076 ms。FlashInfer 只列通过架构环境变量尝试的 Python 入口，时长 TBD。作者称整轮 attention 仅占 GPU 时间约 1.4%，并估计单换 cubin 节省约 20 ms；全模型 27% 的下降不能仅按这组单核数归因。',[]),
        (206,228,'orin-full-model-scope','wall-x 的运行时迁移缺哪些部件？','该代 wall-x 包含标准 Qwen2.5 视觉编码器和带 GQA 的文本 decoder，另外还有 TokenTypeRouter、自定义 CUDA 算子、Flow Matching 的 Euler 更新和动态 KV 截断。旧文称 TRT-LLM 的 VQA 需要 MoE 插件，原集成中静态图缺 ODE 动态替换，llama.cpp 对当时六个自定义操作及路由也缺直接路径。这限定到当时的方案，不能宣布一般运行时永远不可实现。旧文按 C++ 运行时、INT8、CUDA Graph 的顺序列约 4320、800、260 ms 的预估；GEMM 占 GPU 时间 78.8% 与 GPU 时间占 wall 32.7% 的分母不同，三项节省不能相加为实测速度。',[]),
        (230,242,'','Triton 3.6.0 与 PyTorch 的五项编程性能排名，仅保留其与开头运行环境说法的历史冲突；不把跨前端性能榜作 CUDA 微测。',None,[]),
        (244,264,'orin-load-state','高 CPU 负载时 GPU 响应的变化属于什么证据？','同一旧案例 FA2 的系统负载均值 <5 时为 6360±25 ms，约 18 时为 16289±1410 ms，均值约 2.56 倍。作者提出统一内存带宽竞争和 launch doorbell 等解释；没有进程级时间线/硬件计数将它们逐项归因。本例可把 CPU 负载、编译路径和 mask 后端列为复测条件，并分别测吞吐/延迟；自述的总体最优路线和未实施的估计不充当跑分。',[])])
    publish(case2,hw,[
        (1,66,'b200-mfu-model','TCA、MFU 和每条矩阵指令的工作量该怎样归一？','原笔记用 Tensor Core 忙周期占观测周期定义 TCA，用模型有效 FLOP/(时间×选定峰值) 定义 MFU。FMA 按 2 FLOP，矩阵乘有效工作 2MNK；涉及 attention 训练还应报告是否额外重算 score。在作者的 B200 模型中每 SM 四个 SMSP，各列 16,384 个 32-bit 寄存器（64 KiB/SMSP），SM 层列 TMA 和 256 KB L1/shared。原章混用 Tensor Core 个数、warp 投递和微架构归因；应分别核对应 MMA 的实际发射粒度、tile 和指令，不能从 active/elapsed 单列推出额定忙槽数。',[]),
        (68,99,'b200-clock-sampling','NVML 与内核时钟的时间窗怎样影响 MFU？','低负载 1024³ 原表列 409 W、1965 MHz、MFU 9.66%、TCA 9.6%；重负载作者见到 1643 MHz、1 kW 并引空冷 1.2 kW 参照。在峰值随时钟线性且指令路径不变的模型下，名义分母换成实际频率要乘 f_ref/f_actual。原式写成相反方向，按原两格的 1939、1586 MHz 复算结果与印出的 47.26%、72.48% 一致。原文自述 200 Hz 的 NVML 采样与另一个 clock64/时间窗不同，表中保留各原值。',[(84,88),(94,97)]),
        (101,116,'b200-tile-padding','padding 对计量的影响能否从同一形状复算？','作者的 4096³、tile 256×128 中，tensor_active 与 FLOPs/FPC 理论数同为 134,217,728；16384×4K×16K 的 320×128 tile 中，两列为 2,181,038,080 和 2,147,483,648，比例约 1.01563。较大 tile 的复用收益与尾部浪费可并存；同一有效 FLOP 分子不包含被填充的元素。该表把第二格另报为 corrected MFU 94.52%、gap 0.18 点，与前一时钟表 93.07%、1.63 点应各留其窗。',[(109,112)]),
        (118,156,'b200-attention-counts','不同比例列能否直接证明 HMMA 只用四分之一资源？','不要。下面三组分别是模型层统计、分离的两次 batch matmul 和单 attention 的作者表。原 7.63%/51%≈0.150，并非印出的 0.254。第一张表的某些印数接近 MFU/TCA，虽表头写 MFU/(TCA×0.588)，不能由所有行一致复算。除非给出各次相同的时钟口径、有效工作和实际执行路径，不可从这些数量推广为所有 D、S、B、H 的常数。',[(122,127),(133,137),(143,152)]),
        (158,212,'b200-mma-issue-data','相同 FLOP 数为何对应不同指令条数和驻留形态？','旧 FA2 launch 的 block 128 threads、255 regs/thread 得裸乘 32,640 regs/block，按 65,536 regs/SM 至多二块；66,560 B/CTA 按 233,472 B/SM 给三块，因此此简化模型由寄存器先限。原文另用 256 块、160 SM×2 槽，与本章其他位置的 148 SM 矛盾，不能据此标定具体板卡。两组各给相同 34,359,738,368 FLOP，除以对应指令数得 4096 和 524288 FLOP/instruction，除相应 active cycles 得 512 和 2048 FLOP/active-cycle。同窗比较另列 65.25% 的 Tensor Inst Rate 与 TCA 相等；单凭两个派生指标无法识别物理内部闲置 lane。',[(174,179),(185,188),(192,197),(203,208)]),
        (214,241,'b200-clock-inverse','由指令数反推时钟需要哪些额外假设？','在 F=2,250 TFLOP/s、148×4 个等价单元、2,048 FLOP/active-cycle 且全活跃的假设下，反算时钟约 1,856 MHz；与 1,965 MHz 的差值还需实机和指令调度条件解释。旧文将 HMMA 与 UTCHMMA 归因为不同“lane”利用率，是作者解释；不能从两次实测推导普适代际效率。0.200、0.180、0.100、0.425 ms/step 的四条路径各有自己的 MFU/TCA/ratio，保留适用范围。',[(232,237)]),
        (243,287,'b200-porting-operand','为什么跨代 MMA 不能只替换助记符？','m16n8k16 若按满 tile 计每条 2×16×8×16=4096 FLOP。旧文用 A100 的 warp 协作、Hopper 的四 warp WGMMA、Blackwell 的 tcgen05/TMEM 解释布局与同步变更。Blackwell 的 tcgen05 需要区分单线程发射、CTA group、A/B 的实际来源与 D 放在 TMEM；不能把“4 个 warp 协作”当所有 SM100 单条指令的 issuer。示意中 256 KB TMEM、寄存器、32/128 线程或约 30 cycles 要分别核对应规格/实测。FP64 GEMM 的 80.7% 与 H200 的 55.6% 来自另一报告的 workload，约 25.1 个百分点，与 attention 的速度不同。章内所列 100%、约 63%、约 25% 是未给同源码/同窗的历史概括。',[]),
        (288,336,'b200-method-choice','同一后端的形状、耗时和 MFU 应怎样配对？','以原文相同的 S、D 配对时间与 MFU，可把形状变化和换后端分开。以 cuDNN 为例，四形状 S512/D64、S1024/D128、S2048/D128、S4096/D128 的耗时依次 0.064/0.037/0.035/0.064 ms，MFU 23.98/40.98/43.80/47.64%；FA4 为 0.091/0.091/0.090/0.091 ms 和 16.84/16.82/16.90/33.53%。该组不列 Hopper-specific FA3 的 B200 执行。作者还报告 fused 路径峰值显存为 224–225 MB 或 12–64 MB，未融合 math 为 160–1272 MB，需原 shape 对齐。整组按作者的计算与内核身份读，其他前端的名次和“代际普适”概括不作设备常数。由三个源头分别核实频率与功耗、实际指令、padding 的无效工作。',[(294,302),(306,314)])])
    save('r16_a2_old_case_dispositions.tsv','r13_line path blob lo hi sha256 status primary reason source_url',rows_out);print(len(rows_out))
if __name__=='__main__':run()
