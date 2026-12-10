from r16_b_common import *
from subprocess import check_output
P='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md'
K='programming/cuda-cpp/kernel-optimization.md'
G='gpu-wiki/docs/generic/ref-docs/gpu-application-optimization.md'
N='gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md'
S='gpu-wiki/docs/nvidia/common/ref-docs/nsight-profiling-practice.md'
V='programming/cute-cpp/hopper-mma-operands.md'
Q='programming/cuda-cpp/grouped-tile-scheduling.md'
def original(path,a,b):return stable('alibaba/atrex-kernel-agent',old,path,a,b)
ranges=[]
def add(page,tag,title,body,matches,manual=''):
    links=[]
    for file,lo,hi in matches:
        ranges.append((file,lo,hi,page+'#'+tag))
        links.append(f'[{Path(file).stem} {lo}–{hi} 行]({original(file,lo,hi)})')
    if manual:links.append(manual)
    append(page,tag,title,body.strip()+' '+' · '.join(links))
def run():
    official='[Nsight Compute 2025.4 CLI](https://docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#command-line-options)'
    add(P,'select-action','我需要第二次 foo，还是进程的第二次 launch','假设实际序列为 warmup、foo、bar、foo。匹配 foo 后再用 `-s 1 -c 1` 会选末尾的 foo；`--launch-skip-before-match 1 -k foo -c 1` 会先跳过 warmup，再选第一个 foo。还可用 `--kernel-id "::foo:2"`；名字和调用次数在相应上下文、stream 作用域内解释。对多个 GPU 分别计跳过/采集数可以选 per-gpu；要分别考察每种 grid、block 和 shared-memory 配置则选 per-launch-config。global 对所有符合条件的 launch 共用计数。指定设备可用 `--devices 0,2`。同次 NVTX push/pop 范围写成 `--nvtx --nvtx-include "A_range/"`，有 domain 时加 `Domain-A@`。kernel 名可用 `-k regex:"foo|bar"`。需要提前结束的用户可另指定 `--kill yes`。',[(N,43,90)],official)
    add(P,'report-pages','要核 06 号 BF16 的 DRAM 字节、采集过程和 PC，选哪一页','`ncu -i report.ncu-rep --page raw --csv` 导出原计数、设备属性和 launch 配置；details 面向 section 的量、单位与规则分析，session 面向本次采集设置和进程/设备，source 提供可用的 SASS、PTX、CUDA 关联。遇 source 页缺 CUDA 行表时，仍可从 raw 核同一 action 的字节数，另查生产 cubin 的 line info。采集时 `ncu ./app` 将基本报告写到终端，`-o report` 保存可离线导入的原件；`--set full` 会请求更多 section，也可能增加重放。',[(N,7,41)],official)
    add(P,'filter-section','应该先采哪些 section 才能区分内存、发射与占用','先用 SpeedOfLight 看 compute / memory 两个容量比例。MemoryWorkloadAnalysis 可区分带宽、存储单元忙与发射通路繁忙，ComputeWorkloadAnalysis 用于定位 SM 管线和指令率。LaunchStats 给 grid/block；Occupancy 给驻留 warp 与上限；SchedulerStats 分开 active、eligible、issued。WarpStateStats 解释等待，InstructionStats 给 SASS 分布，SourceCounters 给有采样依据的源码分支与停顿；PM Sampling 按时间看计数变化。先列当前安装的 `ncu --list-sets`、`--list-sections`，再按芯片 `--query-metrics --chips gh100 --query-metrics-mode all`。basic 默认以高层吞吐和启动/占用为主，full 收集所有可用 section。',[(N,100,128)],official)
    add(P,'replay-which-state','kernel 依赖 CPU，或者两个 kernel 必须并发，该如何重放','单核 kernel replay 在多个 pass 之间恢复该 kernel 写过的内存；单 pass 可省去保存与恢复。kernel 需要主机介入时，可用 application replay 多次执行程序，保证输入、kernel 匹配与执行次序可重现。range replay 捕获限定范围内受支持的 CUDA API 和 kernel，可保留范围内必要的并发。app-range 重跑程序中的范围，依赖可重复的应用行为。用 NVTX 或 profiler start/stop 标定同一个范围。若 CUDA Graph 含必须并发的节点，按 graph 采集可保留整个工作负载和跨节点缓存效应；若需单一 kernel 节点，则按 node 采。[九个 B300 BF16 单独 action](b300-bf16-gemm.md#gemm-hot)',[(N,161,180),(N,183,197),(N,357,364)],official)
    add(P,'sampling-subject','PM 采样与 warp 采样能分别回答什么','PM Sampling 在 kernel 内按时间观测性能计数变化；warp sampling 周期性抽取 warp 状态，可按 PC 和 stall reason 做分布。单个静态地址的反汇编不能证明在该次报告中被采到。要报告 PC 的停顿比例，需要同一 action、采样命中次数及其分母。调节 warp sampling 参数时，固定该版采用的周期编码；分析报告时记录实际采样间隔。',[(N,366,370),(N,377,379)],official)
    add(P,'window-drift','命中率超过正常范围，怎样复查跨 pass 偏差','若命中数与请求数需多个 pass 采集，短 kernel 的工作分配变化就可能影响比值。并发显示、copy 或其他引擎也会使用共享 L2/DRAM/PCIe。保留原分子与分母，尽量减少同时采的指标、控制旁路工作，再用足够长的稳定输入重复；旧指南建议以超过 20 µs 的工作负载试验。这是降低方差的经验值。',[(N,470,476)],official)
    add(P,'timeline-to-kernel','一轮训练时间长，先排 CPU 提交、拷贝还是 kernel 内停顿','从时间线把 NVTX 标记的阶段和底层 CUDA 事件对应。两次 kernel 之间的空隙先看 CPU 提交、Python/GIL 与 launch 时延，连续小提交可试 graph；HtoD/DtoH 与计算完全串行则检查 stream、pinned buffer 和依赖事件。宿主在 cudaDeviceSynchronize 或 cudaStreamSynchronize 长时间阻塞时，确认实际需要等待的 producer，用事件限定依赖。随后只对时间占比高的实际 launch 做 NCU 采集。',[(S,91,108)])
    add(K,'transfer-or-reuse','搬运和重新分配占主导时，先改数据流的哪一段','让连续 kernel 共享留在 GPU 上的中间张量，避免来回经过主机。小传输可按同一依赖批量提交；用 pinned host buffer 和独立 stream 时，确认 copy 与计算确有重叠，再以 pipeline 完成时间比较。反复分配与释放可先改复用缓冲、内存池或按 stream 排序的分配。多路 CPU 主机上，固定 CPU/内存 NUMA 节点并核对 GPU 所在 PCIe 根，再复测传输吞吐。',[(G,35,41),(G,48,61)])
    add(K,'reduction-fusion-hierarchy','归约和融合各能省去哪些访问','分块计算时，每 CTA 负责输出 tile，协作将输入搬到 shared 并重复消费，最后写回输出；选 tile 时同时核可合并访存和片上空间。归约先在单线程局部累加，再以 warp shuffle 合并 lane，跨 warp 走 shared 暂存及对应同步，跨 CTA 可另发规约 kernel 或用该算法允许的 atomic。融合可把中间结果留在寄存器或 shared，从而减少 launch 和临时全局读写；应同时核资源及真实整段时长。',[(G,75,109)])
    add(K,'output-and-async-errors','数值偏差与启动失败如何区分','记录实际计算、累加、写回 dtype，用独立参考与相应容差检查。FMA 与归约重排会改变浮点舍入，FP16/BF16 的量化会引入另一个误差源。为每个运行时 API 核返回状态；launch 后核即时配置错误，再在刻意选择的同步点检查延迟报告的异步执行错误。',[(G,111,121)])
    add(K,'portable-image','现有原生目标和未来 CUDA 设备如何定位编译产物','为当前支持的目标保留相应原生 cubin，需要前向兼容时另保留符合驱动支持的 PTX，实际加载的目标镜像和 JIT 路径要在目标设备上核实。多架构 fatbinary 可以同时携带多套镜像。',[(G,123,129)])
    ranges.extend([(G,5,21,K+'#fixed-work-speedup'),('gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-epilogue-visitor-tree.md',365,389,V+'#split-tree-aux'),('gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-tile-scheduling.md',227,249,Q+'#problem-visitor-boundary')])
    hist=list(records('r15_b_release_old_intervals.tsv.gz'));proj={int(r['r13_line']):r for r in records('r15_b_release_old_projection.tsv.gz')};ext=[];objs=Objects(LIVE);cache={}
    for r in hist:
        i=int(r['r13_line']);p=r['path'];lo,hi=int(r['start']),int(r['end'])
        if not (proj[i]['status'].startswith(('①','③'))):continue
        for path,a,b,primary in ranges:
            if p!=path or not (a<=lo<=hi<=b):continue
            if p not in cache:cache[p]=objs.read(old+':'+p).splitlines()
            excerpt='\n'.join(cache[p][lo-1:hi]);assert hash_text(excerpt)[:16]==r['digest']
            # Secondary examples that add literal alternatives or full CLI strings are not claimed by a conceptual paragraph.
            if p==N and lo<=67<=hi: continue
            if p==N and (lo<=75<=hi or lo<=181<=hi):continue
            if p.endswith('visitor-tree.md') and hi>=389:continue
            ext.append((i,old,p,lo,hi,r['digest'],primary,'原段复核至同一问题、同一输入、操作与边界'));break
    objs.close();dump('r16_b_historical_facts.tsv','r13_line rev path start end source_fingerprint primary decision',ext);print('old',len(ext))
if __name__=='__main__':run()
