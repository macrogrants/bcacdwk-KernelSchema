"""Resolve bounded historical ranges and record their own text hashes separately from R13 identifiers."""
from r16_a_research import *
MEM='gpu-wiki/docs/generic/ref-docs/gpu-memory-hierarchy.md'
BW='gpu-wiki/docs/nvidia/blackwell/ref-docs/blackwell-architecture-instruction-analysis.md'
paths={MEM:'microbench/nvidia/H100/memory.md',BW:'hardware/nvidia/B200_hardware_datasheet.md'}
segments=defaultdict(list)
def section(path,lo,hi,key,title,prose):
    primary=paths[path];source='https://github.com/alibaba/atrex-kernel-agent/blob/'+OLD+'/'+path+'?plain=1#L'+str(lo)+'-L'+str(hi)
    inject(primary,'<a id="'+key+'"></a>\n\n## '+title+'\n\n'+prose+' [前史具名原节]('+source+')','id="'+key+'"')
    segments[path].append((lo,hi,primary+'#'+key))
def main():
    section(MEM,36,68,'sector-geometry','连续、跨距和错位如何改变一个 warp 的有效流量？','以全活跃 32 lanes、每 lane 读一个 4 B 值、32 B sector 为例。起点按 32 B 对齐且地址连续时，128 B 负载覆盖 4 个 sector。起点错开一个 float 就跨 5 个，sector 利用率为 128/160=80%。步长为 2 个 float、首地址对齐时覆盖 8 个 sector，为 50%；每两个活跃地址相隔至少 32 B 时覆盖 32 个 sector，只用 128/1024=12.5%。这里计请求的各异 sector，HBM 实际访问还受缓存、合并和重放影响。二维布局选择相邻线程沿连续维取数时可用上述算法验算。若字段在结构体中有大步距，可按 SoA 分列或先合并读入 shared 后转置。分配起点的对齐不保证子视图偏移后的向量地址对齐；8 B 或 16 B 宽访问需单独验证。')
    section(MEM,80,99,'smem-bank-pad','32 位 shared 转置为什么会从 32 路冲突变成互异 bank？','在 32 banks、4 B 为一个 bank word 的模型里，32 个线程访问不同 word、地址为 float tile[lane][0]，对 float tile[32][32] 得到 bank=(lane×32) mod 32，全部落在 0。行距 padding 为 33 后得到 bank=lane，各走一个 bank。同地址读可广播。padding 每个 tile 多用 32×4=128 B，应代入本次 CTA 的动态 shared 配额和活跃 CTA 上限；AMD 的 bank 数须回到相应型号。')
    section(MEM,144,152,'logical-rate','用哪一种带宽分子解释读写循环？','按逻辑输入与输出计算有效带宽时，用 (读有用字节+写有用字节)/耗时秒/10⁹ 得十进制 GB/s。例如整张 1 GB 输入读一次并写 1 GB，持续 1 ms，得到 2,000 GB/s。读写齐计、只读负载和原始 DRAM 计数必须各给其分子与窗口；出现缓存命中时模型带宽可与 DRAM 计数显著不同。')
    section(BW,9,18,'historical-b200-labels','旧 B200 资料的芯片名和板型如何核？','前史标题写 GB202，内文将 GB200 与 dual-die B200 混列，其中的 148 SM、18,944 个 FP32/INT32 核、256 KB 统一缓存、228 KB 可配置 shared、178/180 GB HBM3E、7,680-bit、4,000 MHz、126 MB L2 和 64 KB constant 只能带这条历史身份。尤其 178/180 的容量与 SKU/显示口径不能凭该文定型。估算单 die 3.84 TB/s 和两 die 7.68 TB/s 亦需明确每方向、有效数据率与实际系统。选参数时回具名原设备或厂商同栏。')
    section(BW,24,32,'historical-b200-throughput','从旧笔记的时钟和 MAC 数能复算哪一层峰值？','在 18,944 核、1.97 GHz、每核每周期做一次 FP32 FMA 的假设下，18,944 × 1.97×10⁹ × 2 = 74.63936 TFLOP/s。该笔记将按 148 SM、4 SMSP/SM、每 SMSP 的 MAC/cycle 参数给出的 FP16/BF16、FP8、FP4 估计写为约 4.8、9.55、19.1 PFLOP/s；复算还要声明 FMA=2 FLOP 及稀疏模式。原式没有标明 sparse／dense 和 operand form，不能选作另一 GPU 实测的峰值分母。')
    section(BW,34,41,'historical-b200-cache','旧笔记的远近 L2 延迟有哪几项缺测条件？','前史按 V100、A100、H100、所称 Blackwell 依次列 6、40、50、126 MB，并以两个约 63 MB 分区解释最后一项。该笔记给近/远访问约 300/800 cycles，H200 远端约 700，A100 近/远约 200/550。原节缺工作集、指针链、发起 SM、频率及逐点报告，且标题与内文的设备身份冲突。这些只作历史估算。若要复现分区差异，需先固定设备与首发 SM，控制工作集、访问模式和命中层级，成对记录依赖 load 的原始周期。')
    section(MEM,9,16,'historical-memory-spaces','源程序的可见范围和访存路径怎样区分？','历史教材把寄存器写作线程私有、shared 写作 block 内共享、L1 按 SM 自动缓存、L2 供设备访问，全局数据由应用管理。local 同样是线程私有寻址，底层由设备内存承载、可经缓存；constant 对设备只读且同地址访问可广播，texture 的缓存路径利于局部性。教材举的寄存器约 1 cycle、最多 255 个/线程、shared 约 5 cycles 和 64–228 KB/SM、global 约 400–800 cycles、local 512 KB/thread、constant 64 KB 均未绑定设备与工况。H100 热循环或缓存层级问题应使用本页原机的计时或设备字段。')
    section(MEM,20,32,'historical-registers','限制寄存器前，要怎样区分占用率和 spilling？','教材以每 SM 通常 64K 个 32 位寄存器说明预算。更多每线程寄存器可能降低活跃 warp；强行压低上限又可能把活值写入 local。--maxrregcount 和 __launch_bounds__ 对编译资源选择产生约束，结果应同时记录实际寄存器、spill load/store、常驻 CTA 数和同输入时长。相依指令等待可由同线程的其他独立指令（ILP）或其他就绪 warp（TLP）覆盖，分别用链数和活跃 warp 控制变量。')
    section(MEM,72,78,'historical-shared','什么时候值得把全局数据搬到 shared？','同一 CTA 的多线程重复用一份数据时可复用一次搬入；需要转置的访问可由连续地址搬入、在片上重排；线程之间传递读写结果时，消费者读取前须满足参与线程范围内的同步。每种安排应同时核实际全局事务、同步时间和新增的每 CTA shared 占用。')
    section(MEM,103,116,'historical-local-constant','私有数组和常量表为什么不具有相同的延迟？','动态索引的线程私有数组、无法装入寄存器的大结构，以及编译器溢出都可能使用 local 空间。设备内存提供后备存储，命中 L1/L2 时不能把每个 local load 一律按 DRAM 延迟计。constant 的典型 64 KB 地址空间对设备代码只读；同一 warp 各 lane 取相同常量地址时可广播，分歧地址会拆为多个请求。校验时区分源代码变量的作用域、编译结果以及 cache 命中层。')
    section(MEM,122,142,'historical-host-copy','怎样构造可区分 PCIe 与计算开销的复制窗口？','旧教材以约 16 GB/s 的 PCIe 对照设备带宽，未给代际、宽度或方向。中间结果留在 GPU 可以省去往返；判断是否有收益要把转存、计算和同步分别计时。page-locked host buffer 可作异步拷贝源或目的，大量固定内存会占用不能换出的系统页。将数据分块，每条 stream 内按 H2D、依赖 kernel、D2H 排序，再用不同 stream 让独立块重叠。以事件或时间线确认实际重叠程度，记录 copy engine、方向和整段 wall。')
    section(MEM,160,160,'historical-bank-architecture','32-bank 转置算例能否跨架构照搬？','旧文的 CDNA4 更正注明 64 banks。做地址余数计算时要先选对应架构、bank 宽和 wave 内参与方式。MI355X 的 64 banks 同样保留为该架构资料所述，其访问延迟需要独立实测。[CDNA4 具名原卡资料](../../../hardware/amd/MI355X_hardware_datasheet.md#v-0673faec3494)')
    old={r['r13_line']:r for r in rows('r15_b_release_old_projection.tsv.gz')}
    texts={p:g(repo_old,'show',OLD+':'+p).decode().splitlines() for p in segments}
    blobs={p:g(repo_old,'rev-parse',OLD+':'+p).decode().strip() for p in segments}
    answer=[]
    for r in rows('r15_b_release_old_intervals.tsv.gz'):
        p=r['path'];lo=int(r['start']);hi=int(r['end']);i=r['r13_line']
        if p not in segments or not old[i]['status'].startswith('③'):continue
        for a,b,ad in segments[p]:
            if a<=lo<=hi<=b:
                s='\n'.join(texts[p][lo-1:hi]);assert s.strip()
                answer.append((i,p,OLD,blobs[p],lo,hi,r['digest'],hashlib.sha256(s.encode()).hexdigest(),ad,'Apache-2.0 固定前史；作者归纳/公式/设备身份限于正文条件'))
    out('r16_a_old_intervals.tsv','r13_line path commit blob start end inherited_digest source_text_sha256 reader_primary disposition',answer)
    print('bound historical intervals',len(answer))
if __name__=='__main__':main()
