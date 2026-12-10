"""Build conditional comparison tables and verify cross-source grid observation equality."""
from r05_b_cells import *
from collections import defaultdict
def structure():
    ctx=read('r05_b_cell_context.tsv')
    m=defaultdict(dict)
    for row in read('r05_b_measurements.tsv'):
        m[row['id']][row['field']]=row['value']
    rows={}
    for r in ctx:
        k=r['id'];f=r['family'];r['axis']=json.loads(r['conditions_by_field']);r['env']=json.loads(r['row_provenance_fields']);r['numeric']=m[k];r['line']=int(r['citation'].rsplit(':',1)[1]);rows[(f,r['line'])]=r
    return rows
def memory_view(rows):
    tab=[]
    for (f,l),r in sorted(rows.items()):
        if r['topic']!='memory' and f not in ('cluster_bulk','format_xbytes'):continue
        a=r['axis'];m=r['numeric'];e=r['env'];roles=json.loads(r['implementation_or_verdict']);primary={k:v for k,v in m.items() if 'txn_bytes' not in k and 'occupancy' not in k}
        tab.append([f,l,r['id'],a.get('D1_pair'),a.get('D8_resid'),a.get('D10_dir'),a.get('D2_instr'),a.get('D3_fmt'),js(a.get('D4_shape')),a.get('D5_pattern'),a.get('D6_align'),a.get('D7_hint'),js(a.get('D9_conc')),a.get('D11_unit'),a.get('D12_sparse'),e.get('host_mem'),e.get('page_gpu') or e.get('gpu') or 'B300/sm_103a；该格未给设备序号',e.get('script') or e.get('probe'),js(primary),r['evidence'],js(roles.get('observed_regime_tags')),r['carrier'],r['citation']])
    emit('transfer',['family','source_line','id','endpoints','residency','direction','instruction','format','working_set_tile','access_pattern','alignment','cache_hint','concurrency','execution_unit','sparsity','host_memory','device','probe','observed_fields_and_values','evidence','qualifiers','carrier','citation'],tab)
def raw_match(rows):
    fieldpairs={'per_bar_cyc':'m_round_trip_cyc','per_bar_us':'m_round_trip_us','bar_cyc_med':'m_bar_cyc_total_med','nobar_cyc_med':'m_neutral_ctrl_cyc_total','cyc_spread_min':'m_cyc_spread_min','cyc_spread_max':'m_cyc_spread_max','wall_us_min':'m_wall_us','wall_us_med':'m_wall_us_med','span_us':'m_span_us','cta_us_med':'m_cta_us_med','cta_us_max':'m_cta_us_max','cta_us_min':'m_cta_us_min','util':'m_util','spearman_rho':'m_dispatch_spearman_rho','wave2_first_bid_frac':'m_wave2_first_bid_frac','nsm_distinct':'m_nsm_distinct','speedup_x':'m_persistent_speedup_x','persist_us':'m_wall_us_persistent','wave_us':'m_wall_us_multiwave','per_launch_bb_us':'m_per_launch_bb_us','per_launch_sync_us':'m_per_launch_sync_us','max_active_clusters':'m_max_active_clusters','max_resident_cta':'m_max_resident_cta'}
    constraints={'block':'block','nCTA':'G2_ncta','nbar':'n_barriers','slots':'resident_slots','occ':'occ_cta_per_sm','dyn_smem':'dyn_smem_b','nlaunch':'n_launches'}
    done=[]
    for (f,line),x in rows.items():
        if f!='grid_sched_raw':continue
        cand=[]
        for (family,_),y in rows.items():
            if family!='grid_sched':continue
            aa=x['axis'];bb=y['axis']
            if any(aa[a]!=bb[b] for a,b in constraints.items() if a in aa and b in bb):continue
            pairs=[(a,b) for a,b in fieldpairs.items() if '/'+a in x['numeric'] and '/'+b in y['numeric']]
            eq=[(a,b) for a,b in pairs if abs(float(x['numeric']['/'+a])-float(y['numeric']['/'+b]))<1e-7]
            if len(eq)>=2 and len(eq)==len(pairs):cand.append((y['id'],eq))
        eq=cand[0][1] if len(cand)==1 else []
        done.append([x['id'],x['citation'],'条件及至少两个量匹配' if len(cand)==1 else '缺唯一匹配；保留原观察',','.join(c[0]for c in cand),','.join(a+'='+b for a,b in eq)])
    emit('sched_links',['source_id','citation','role','matched_processed_id','mutually_confirmed_metric_pairs'],done)
def render(rows):
    text=['# B300 访存实测的可比工况','', '讨论稿使用 B300KB 单项查询。表内序号是指向同族精确格的 JSONL 源行，各列均可逆查。工作集和 tile 以实际字节换算为 KiB/MiB，GB/s 沿用原值。逐格的指令、缓存策略、源/目的、对齐、并发、环境和完整查询键见 [367 个传输工况](r05_b_transfer.tsv)。', '']
    def heading(t,description,columns):
        text.extend(['','## '+t,'',description,'','| '+' | '.join(columns)+' |','| '+' | '.join('---' for _ in columns)+' |'])
    def put(row):text.append('| '+' | '.join(str(x).replace('|','／') for x in row)+' |')
    def lines(rs):return ', '.join(str(r['line']) for r in rs)
    def val(r,p):return r['numeric'].get('/'+p,'—')
    def group(f):return [r for (name,l),r in sorted(rows.items()) if name==f]
    heading('依赖访存的工作集曲线','单线程随机指针链，SM clock64，取重复中的最小值。全局路径用地址直接指向下一个地址；最后一行是独立的共享内存路径。工作集固定时，字节宽度与每次加载等待周期是两个指标。',['工作集 KiB','格内层级','访问步数','load-to-use，cyc','精确 cell · 原字段 m5_latency_cyc'])
    for r in group('latency'):
        a=r['axis'];put([a['D4_shape']['working_set_bytes']//1024,a['D8_resid'],a['D4_shape']['steps'],val(r,'m5_latency_cyc'),r['id']+' @'+str(r['line'])])
    heading('常量路径与普通只读路径','GPU3。三个周期列依次对应单 lane 统一地址 LDC、32 lane 地址分散 LDC 和一条活跃 lane 的 ld.global.nc。分散列同时改变了活跃 lane 数。每列的字段均为 m5_latency_cyc。',['工作集 B','统一 LDC，cyc','分散 LDC，cyc','ld.global.nc，cyc','constant_cache 源行，依列顺序'])
    rr=group('constant_cache')
    for i in range(4):
        rs=[rr[j] for j in (i,i+4,i+8)];put([rs[0]['axis']['D4_shape']['wsBytes']]+[val(r,'m5_latency_cyc') for r in rs]+[lines(rs)])
    heading('8 KiB tile 从 DRAM 搬到 SMEM','592 CTA×256 线程；cp.async.cg 为 16 B、每线程两片、每 CTA 64 tile。TMA 是 2D 64×64、每 CTA 221 tile。两列来自各自的深度扫描，移动总量和发射单位不同。字段为 m2_bw_gbps；两组都在 4 stages 左右进入高吞吐区，12 stages 消耗更多 SMEM。',['stages','cp.async.cg，GB/s','2D TMA，GB/s','源行 cp_async / tma_bulk'])
    aa={r['axis']['D9_conc']['stages']:r for r in group('cp_async') if 1<=r['line']<=5};bb={r['axis']['D9_conc']['stages']:r for r in group('tma_bulk') if 9<=r['line']<=14}
    for n in sorted(set(aa)|set(bb)):
        left=aa.get(n);right=bb.get(n);put([n,val(left,'m2_bw_gbps') if left else '本组未测',val(right,'m2_bw_gbps') if right else '本组未测',str(left['line'] if left else '—')+' / '+str(right['line'] if right else '—')])
    heading('SMEM→TMEM 的在途数','每次 tcgen05.cp 搬 4096 B（128×256 bit），grid=296，2 warp/SM。在一次 commit 与等待前发出的 cp 数由 1 增至 128。',['每组在途 cp','整卡有效 GB/s','tcgen05_cp 源行 · m2_bw_gbps'])
    for r in group('tcgen05_cp'):
        if 3<=r['line']<=10:put([r['axis']['D4_shape']['in_flight_batch'],val(r,'m2_bw_gbps'),r['line']])
    heading('单流 DMA 的主机内存类型和方向','GPU3；cudaMemcpyAsync 与 CUDA event，取重复中的最小值。H2D/D2H 的内存类型是 host buffer 属性。D2D 是卡内拷贝。多 stream 是另一个 sweep，保留在逐格表。字段为 m2_bw_gbps。',['大小 KiB','H2D pinned','H2D pageable','D2H pinned','D2H pageable','D2D','各值 GB/s · copy_engine 源行'])
    rr=group('copy_engine')
    for i in range(7):
        rs=[rr[i+j] for j in (0,7,14,21,28)];put([rs[0]['axis']['D4_shape']['bytes']//1024]+[val(r,'m2_bw_gbps') for r in rs]+[lines(rs)])
    heading('GPU4 与 GPU6 的对端访问','同 NUMA1，GPU 之间 NV18。对端核函数用 128-bit 向量，592 CTA×256 线程；双向 DMA 是两个相反方向的 stream。双向列用两边合计字节，末列源行按数据列排列。',['大小 MiB','单向 DMA','双向 DMA 合计','peer 读','peer 写','GB/s · nvlink_p2p 源行'])
    rr=group('nvlink_p2p')
    for i in range(4):
        rs=[rr[i+j] for j in (2,7,11,15)];put([rs[0]['axis']['D4_shape']['bytes']//1048576]+[val(r,'m2_bw_gbps') for r in rs]+[lines(rs)])
    heading('解压吞吐随 batch 增长','GPU3，cuMemBatchDecompressAsync，4 MiB 输出/块。GB/s 均按解压后字节计；DEFLATE、SNAPPY、LZ4 在此组的压缩比分别为 25.28、4.88、5.45。该 Driver API 无 ANS。字段为 m2_bw_gbps。',['batch','DEFLATE','SNAPPY','LZ4','GB/s · decompression_engine 源行'])
    rr=group('decompression_engine')
    for i in range(4):
        rs=[rr[i+j] for j in (4,12,20)];put([rs[0]['axis']['D9_conc']['batch']]+[val(r,'m2_bw_gbps') for r in rs]+[lines(rs)])
    heading('相同元素数的低精度流式读','每行 1,073,741,824 个元素，1184 CTA×512 线程；连续、16 B 对齐、冷 DRAM。在有效字节相近的速率下，打包及所需 scale 改变每秒可服务的元素数。',['格式','数据 B','scale B','GB/s','Gelem/s','format_xbytes 源行'])
    for r in group('format_xbytes'):
        a=r['axis'];put([a['D3_fmt'],a['D4_shape']['data_bytes'],a['D4_shape']['scale_bytes'],val(r,'m2_bw_gbps'),val(r,'m2b_elem_throughput_Gelem_s'),r['line']])
    heading('SMEM 标量 bank 重放','单 warp 32 lane，8192 个 word，共享内存 b32 读。探针的循环不变量被提升；使用实际执行的单条负载上的冲突指标。结构对照保留不同 stride 和 swizzle。',['stride，word','模式','bank_conflicts','N_way_replay','smem_bank 源行'])
    for r in group('smem_bank'):
        if r['line']<=8:put([r['axis']['D4_shape']['elem_stride'],r['axis']['D5_pattern'],val(r,'m4_conflict/bank_conflicts'),val(r,'m4_conflict/N_way_replay'),r['line']])
    text+=['','其余工况详见[完整传输表](r05_b_transfer.tsv)，包括 TMA 预取距离、gather4、全局 stride/偏移、原子争用、MMU/TLB、指令取数、DSMEM、cluster bulk 及 TMEM 读写。单个 CTA 的 TMA-peer 在途数只有 1，该格的 GB/s 随单次完成时间变化。m2_bw_gbps 对解压是输出字节，对跨设备双向拷贝是两个方向的合计，对联合表的 bulk reduce 是单向有效 payload。','']
    (D/'r05_b_访存实测.md').write_text('\n'.join(text))
if __name__=='__main__':
    rows=structure();memory_view(rows);raw_match(rows);render(rows)
