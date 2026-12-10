from r16_a2_old_storylib import *
PG='programming/cuda-cpp/kernel-optimization.md';VA='programming/cuda-cpp/vector-copy-tail.md'
def run():
    h=Historical('generic_concepts');pre='gpu-wiki/docs/generic/ref-docs/'
    h.chapter(pre+'gpu-application-optimization.md',PG,'application',[
    (1,21,'scale','并行比例相同时，为什么两种加速上界不同？','固定工作量下 Amdahl 加速为 1/[(1−P)+P/N]；P=0.9、N=10 得约 5.26，N 趋于无穷也只到 10。若同一比例是扩规模作业中的并行份额，Gustafson 的 N−(1−P)(N−1) 给 9.1。必须先说清固定工作量还是固定运行时间。'),
    (22,61,'copy-and-allocation','传输、分配与 NUMA 怎样进入端到端模型？','多次往返时保留中间数据在 GPU，比较原 CPU 执行节省与跨总线复制加同步代价。旧表对 PCIe Gen3/4/5 x16 给约 16/32/64 GB/s，GPU 互联给 50–900 GB/s 的跨度：使用时需设备、代际、方向及单向/双向口径，并用本部署链路验证。批量传输可摊销固定费用，pinned host memory 能配合异步 DMA；原泛化的 2–3× 没有同窗不能移植。预分配/内存池、stream-ordered 生命周期与多 socket 的 NUMA/PCIe 亲和同时影响 wall。'),
    (62,74,'library','选择已有库时先比哪一种输出合同？','BLAS 处理矩阵代数，DNN 处理卷积/归一化，FFT、Sparse 和 scan/reduce/sort 各有自身形状和读写语义。GEMM 可定制 epilogue 时要核 alpha/beta、输出类型和已有输入 C，不能仅看矩阵大小。'),
    (75,110,'operator-patterns','怎样区分 tiling、分级归约和融合的收益？','一个 CTA 对一个输出 tile，先合并装入 shared，再复用数据后写输出；原操作不需要的 global 往返才是理论节省。归约依次在每线程、warp shuffle、shared 跨 warp、全 grid 原子或多 pass 合并。融合省 launch 或中间写回，却可能增加寄存器、shared 与依赖；以相同最终输出、精度和时间窗复核。'),
    (111,142,'deploy','上线时哪些验证依赖实际目标与异步错误？','用数值参考核完整输出及容差，FP16/BF16、FMA、归约次序会影响舍入。launch 后的提交错误和之后才暴露的设备错误应分别读取。发布原目标的 cubin 并保留合适虚拟架构 PTX，可为后续 JIT 留路径；并非任意跨架构 PTX/驱动组合都能工作。计算模式决定进程共享/独占能力，需部署侧真实配置信息。')])
    h.chapter(pre+'gpu-execution-model.md',PG,'simt',[
    (1,26,'coordinates','线程、warp、CTA 与 grid 的索引能否直接当作性能？','CUDA 线性线程可取 blockIdx.x×blockDim.x+threadIdx.x；二维 row/col 分别用 y/x 维。CUDA warp 为 32 lanes，多个 warp 组成 CTA，多个 CTA 组成 launch grid。多维形状本身只是坐标组织，但 x 最快变化，所以改变 blockDim 会改变每 warp 实际地址。AMD wave 宽度要查具体架构/模式，不能把 64 推给所有 AMD。'),
    (27,55,'branches','怎样区分 warp 内分歧、整 warp 选路与 predication？','threadIdx.x%2 将相邻 lane 分到不同路径；(threadIdx.x/32)%2 按整个典型 CUDA warp 选路，仍需核实际 block 与活跃 mask。短分支可被 predication 降低控制开销，但被谓词屏蔽的结果与可合法访问的地址不同，不能声称所有 lane 安全执行两次访存。'),
    (56,84,'occupancy','128、256 个线程是必须的 block 大小吗？','理论 occupancy 是可驻留 warp 数/SM 上限，受寄存器、动态/静态 shared、线程、CTA 限额及分配粒度共同约束。128/256 只是候选；非 32 的整数倍可合法 launch，但末 warp 有空 lane。特定 WGMMA 的 128 线程参与条件属于该指令，不是 Hopper 的通用 block 约束。ILP 与 TLP 可能互换，应核实际 occupancy API、grid 与相同输出的时间。'),
    (85,97,'latency','“800 cycles 除以 32 等于 25 个 warp”是否成立？','按 Little 定律，所需在途工作=延迟×目标发射率，但单位必须相同。若 800 cycles × 1 条 warp 指令/cycle，则需 800 条在途 warp 指令；只有发射率按 lane 操作计量且每条都覆盖 32 个有效 lane 时，才能用 32 做相应的单位变换。每 warp 能维持几条独立指令、scoreboard 及有效 warp 数均需另证。'),
    (98,118,'concurrency','不同 stream 的 kernel 何时能重叠？','同一 stream 内有顺序，不同 stream 在无依赖且资源允许时可重叠。legacy 默认 stream 与 per-thread 默认 stream 的隐式同步规则不同，不能一概判断。上下文、硬件资源与调度也会限制并发。多个 context 可能有切换/时间片代价；用同一上下文的独立 streams 时仍应从时间线核实。')])
    h.chapter(pre+'gpu-instruction-optimization.md',PG,'instruction',[
    (1,47,'arithmetic','更换数学函数、FMA 或整数除法时，怎样保住数值合同？','float x×3.14 和 x×3.14f 的字面量精度不同；先核生成代码。fast sin/cos/exp/log/pow/rsqrt 可能交换精度、特殊值或舍入；某些消费卡 FP64 峰值仅约 FP32 的 1/32 或 1/64，不能推广到其他卡。FMA 单次舍入、计 2 FLOP，不表示所有代码自动快两倍。无符号除以 2^k 可右移、取模可掩码，带符号负数需比较截断/算术右移规则。常数除法可能由编译器展开，动态除数需在同目标 SASS 核是否真的昂贵。'),
    (48,86,'control','何时不能用乘零去掉分支？','把分支改为 flag×expensive_compute(x)，未选路径仍会算；其副作用、非法地址、NaN×0 都可能破坏结果。仅在成本、异常值与写回合同允许时才适合，按 warp 排输入也能减少分歧。对 4 次 dot 循环可展开减少回边和提供 ILP；过度展开会加长活区、增寄存器和指令缓存压力。'),
    (87,109,'dtype','float4、FP16/BF16 和 FP32 累加分别改变什么？','4 个 FP32 连续值可用对齐到 16 B 的向量访问；有尾部时需掩码或标量余项，两端的 layout 和长度都要匹配。输入压为 FP16/BF16 可减小流量并改变可用算术路径，仍可保留 FP32 累加，最后输出转换和溢出/舍入条件单列。'),
    (110,145,'attribution','算术强度怎样同单卡带宽和峰值比较？','AI=有效 FLOP/实际约定的字节，转折点=同卡同精度峰值 FLOP/s ÷ 带宽 B/s。AI 低于该值只说明理想模型是带宽受限；需同窗采集 DRAM/L2/warp 活动和实际执行指令才能归因。旧表的 occupancy >50% 或 SM 活动接近 100% 是调研经验，不是可以跳过正确性与独立 wall 的门禁。')])
    h.finish()
if __name__=='__main__':run()
