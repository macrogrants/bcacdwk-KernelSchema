"""外部许可、执行窗口、固定模型与独立结果。"""
from collections import defaultdict
from r10_b_common import *
BOARD='NVIDIA B300 SXM6 AC'
CVER='环境声明：driver 580.159.03；nvcc V13.2.78；每次 run 版本依注册'
CR='CycleScope MIT；自写引用固定模型/作者报告；THIRD_PARTY_NOTICES 适用，$A 私有原样本不随发布'
NR='gpu004 MIT 作者运行；nvbandwidth v0.10.0 工具 Apache-2.0/第三方 notices'
MR='Antonio Moral，BSD-3-Clause 发布/数据包；固定版署名及 notices，第三方软件另计'
FR='FlashKDA MIT；项目自写汇总；未发布原报告仅列文件身份'
NA='写边界与缺项'
WINS=by('r08_a_windows','id')
def w(*keys):
    return join(*[join(WINS[k]['what_the_published_source_says'],WINS[k]['fixed_implementation_or_original_table'],WINS[k]['how_to_use_it_in_H4'],WINS[k]['ref']) for k in keys])

def cy(r,part='h3_observations',**kw):
    args=dict(rights=CR,version=CYCLE+'；'+CVER,original_device=BOARD+'（登记环境）',disposition='署名自写及逐行引用')
    return add(part,r['ref'],**(args|kw))

def cycle():
    special=by('r09_a_tma','model_coordinate')
    for k,r in special.items():
        tag=r['unique_window']
        cy(r,view='tma_corrected',key=k,family='CycleScope UBLKCP',operation='UBLKCP.S.G '+tag,sass='UBLKCP.S.G',
           physical_source=CYCLE+':configs/mechanism_tree/blackwell/'+r['exact_model_pointer'],role=tag.rsplit('-',1)[1],metric=tag,value=r['value'],unit=r['unit'],
           unit_basis='作者窗口',clock_window=r['window_and_repeats'],geometry=join(r['operation_and_observer'],r['U_sweep']),working_set=tag.split('-')[1]+' payload，热 L2',
           evidence=r['status'],access='global → shared',conditions=r['registry_primary_and_quality'],interpretation=join(r['origin_boundary'],r['prior_row']),anchor=M+'tma-issue')
    for r in rows('r08_a_observations'):
        k=r['published_coordinate_id'];tag=r['fact_id']
        if k in special:continue
        form=r['quantity_or_form']
        anchor=M+'tmem-access' if tag.startswith(('TMEM-','tmem-')) else M+'tma-issue' if 'service' in tag or 'completion' in tag else I+'instruction-windows'
        cy(r,view='published_observation',key=r['registry_key']+' '+tag,family='CycleScope',operation=form,physical_source=r['original_line'],
           evidence=r['status'],role=join(tag,r['unit']),metric=tag,value=r['value'],unit=r['unit'],unit_basis='来源注册/发布坐标',
           clock_window=r['window_and_conditions'],conditions=join(k,r['registry_key']),interpretation=r['boundary'],original_device=r['device'],anchor=anchor)
    for r in rows('r09_a_wave'):
        cy(r,view='wave',key=r['source_key'],family='CycleScope wave',operation=r['operation'],sass=r['SASS_and_card_values'],metric=r['metric'],
           value=r['value_or_pair'],unit=r['unit'],unit_basis='作者协议及注册',clock_window=r['timer_or_fit'],role=r['metric'],original_device=r['original_device_version'],
           physical_source=join(CYCLE+':'+r['registry_line'],r['original_artifact_locator']),evidence=r['registry_quality'],conditions=r['probe_revision'],
           interpretation=r['what_this_evidence_supports'],anchor=r['destination'])
    for r in rows('r07_b_source_rows'):
        tag=r['id']
        if tag not in {'C-L1','C-L2','C-DRAM','C-ALLOC','C-RCP'}:continue
        windows={'C-L1':['W01'],'C-L2':['W01','W03'],'C-DRAM':['W01','W02'],'C-ALLOC':['W09'],'C-RCP':[]}[tag]
        cy(r,view='registry_observation',key=tag,family='CycleScope',operation=r['quantity'],metric=r['quantity'],role='注册摘要',
           value=r['value'],unit=r['unit'],unit_basis='来源摘要',physical_source=r['fixed_source']+' '+r['original_coordinate'],
           evidence='作者摘要；原次 JSONL 未提供',clock_window=('作者依赖追址结果；协议与实现详见条件' if tag in {'C-L1','C-L2','C-DRAM'} else r['method_and_boundary']),
           conditions=w(*windows),interpretation=r['link_to_prior_or_limits'],anchor=M+'pointer-chase' if tag in {'C-L1','C-L2','C-DRAM'} else I+'instruction-windows')
    for r in rows('r09_a_registry'):
        k=r['source_key'];cy(r,part='model_registry',view='registered_source',key=k,family='CycleScope registry',operation=k,
           metric='来源身份',value=r['author_class'],role='字段级来源登记',evidence=r['classification_limit'],physical_source=CYCLE+':'+r['original_position'],
           conditions=r['artifact_locator_as_published'],interpretation=join(r['r8_observation_rows'],r['r9_observation_rows']),anchor=I+'model-provenance',
           disposition='逐字段回源；仅据注册陈述')
    for r in rows('r08_a_cycle_coordinates.tsv.gz'):
        k=r['coordinate_id'];field=r['quantity'];base=r['intended_page'].split('#')[0]
        if not base.startswith('microbench/'):base=I.split('#')[0]
        typ=r['disposition'];op=r['root_key'];unit='cycles' if field=='cycles' or field.endswith('_cycles') else ''
        guard=r['parent_guards'];extra=''
        if k in {'fc0f02e1fd95972f','03bbba5b4c108905'}:extra='W08：旧注册 beat 80.0、r3 对照 82.4/82.3、发布 pipe 168.73471069335938 与 completion 结构 0；原实机归属未决。'
        if k in {'75b95ee5347a3fdf','4eb9ecd1e108e2dc','1c1b5a1766a0f264','f804c6be769de636'}:extra='W07：completion 是扣除 beat 的残差；ws/max_shift 轴不能证明融合 .ashift。'
        cy(r,part='model',view='published_model_coordinate',key=k,family=r['file_under_blackwell'],operation=op,metric=field,
           value=r['published_value'],unit=unit,unit_basis='模型字段名；保留原 quantity',role=r['model_type'],evidence=typ,
           geometry=join(r['axis_order'],r['coordinate']),conditions=join(guard,r['scope']),physical_source=CYCLE+':configs/mechanism_tree/blackwell/'+r['file_under_blackwell']+'#'+r['json_pointer'],
           interpretation=join(extra,r['registered_source_ids'],r['registered_evidence_classes'],'每点仅证同版模型值；核 register 与原次记录。'),
           anchor=(M+'tma-issue' if k in special else base+'#model-coordinates'),primary='published '+k,disposition='单列模型格/来源条件')
    for r in rows('r09_a_reference'):
        # 仅 NCU 汇总目标，保留源外前端使用边界。
        cy(r,part='reference',view='ncu_reference',key=r['case'],family=r['suite'],operation=r['kernel'],metric='sm__cycles_active.max',
           value=r['sm__cycles_active.max_median'],unit='cycles',unit_basis='NCU active.max 三次中位',role='全 kernel 窗口',clock_window=join('min='+r['min'],'max='+r['max'],'n='+r['repeats'],'SM clock '+r['sm_clock_khz']+' kHz'),
           physical_source=CYCLE+':'+r['reference_source_line'],geometry=r['grid_block_cluster'],conditions=join(r['case_manifest_path_and_pointer'],r['probe_identity_and_input'],'ordinal='+r['ordinal'],'cache='+r['cache_control'],'clock='+r['clock_control']),
           evidence='作者公开 NCU 汇总',interpretation=join(r['evidence_scope'],r['disposition_and_primary']),
           anchor='profile/nsight-compute/nvidia-sm103/2026.1.1.0/b300-reference.md#active-cycles',disposition='转 R11B；微测只互引')

def nvband():
    for r in rows('r08_b_nvbandwidth'):
        k=r['testcase'];p=r['json_pointer'];n=r['original_value']
        add('h3_observations',r['ref'],view='nvbandwidth',key=p,physical_source=NAP+':profiles/nvbandwidth/b300x2/nvbandwidth.json#'+p,original_device=BOARD+' ×2',
            family='nvbandwidth',operation=k,metric=k,value=n,unit=r['unit'],unit_basis='矩阵原格',role='依赖追址' if 'latency' in k else '单格链路吞吐',
            evidence='对角 N/A' if n in {'N/A','','null','NA'} else '原运行有效格',access=r['payload_direction_or_load_endpoints'],working_set=r['byte_window'],
            clock_window=r['statistic'],geometry=join('row='+r['row'],'col='+r['col'],'发起/访问='+r['initiator_or_accessing_GPU']),
            conditions=join('原输出轴 '+r['author_axis'],r['printed_label_direction']),interpretation=join(r['label_vs_payload'],r['original_test_sum_not_simultaneous'] and 'sum 为先后格之和，非双向同时测量',r['r7_cell']),
            version=NAP+'；nvbandwidth v0.10.0 @82fc4e8c6afa0babb8687793678f615b3b8d793e',rights=NR,disposition='按载荷/访问端自写',
            anchor=M+('p2p-latency' if 'latency' in k else 'p2p-matrix'))

NAP_CLOCK={
 'hbm_latency_ns':'1 GiB uint32 Sattolo 单环，1 thread，1,000,000 hops，3 次预热/每轮 3 kernel，CUDA event，7 轮中位；另核完整环。',
 'g2g_latency_us':'4 B GPU0→GPU1 peer copy + stream sync；wall timer，5 次预热/每轮 20 次。',
 'g2g_forward_gbps':'GPU0→GPU1 cuMemcpyPeerAsync，dst 的 stream/event，单向 payload。',
 'g2g_reverse_gbps':'GPU1→GPU0 cuMemcpyPeerAsync，dst 的 stream/event，单向 payload。',
 'g2g_gbps':'两个各自计时方向的较慢者。',
 'hbm_gbps':'设备拷贝 kernel；2×copy_bytes，读写之和 / CUDA-event 时间。',
 'elementwise_gbps':'向量加，读两数组写一数组；3×数组字节 / CUDA event。',
 'sync_us':'wall timer，noop launch + stream synchronize，10 次热身/每轮 50 次。',
 'launch_us':'CUDA events 的 noop launch 循环；20 次热身。',
 'host_copy_gbps':'主机多线程复制，按读写之和；不代表 GPU 流量。'}
def napkin():
    runs=by('r08_b_napkin_runs','source')
    for r in rows('r08_b_napkin_fields.tsv.gz'):
        src=r['local_relative_to_napkin'];p=r['json_pointer']; val=decode(r['value'])
        if src not in runs:continue
        run=runs[src]; rel=p.removeprefix(run['json_base']);is_sample='/samples_ms/' in rel
        if is_sample: op=rel.split('/samples_ms/')[1].split('/')[0];metric='samples_ms';unit='ms';role='单轮原时间'
        elif re.fullmatch(r'/[a-z0-9_]+_(ns|us|gbps)',rel):op=rel[1:];metric=op;unit={'ns':'ns','us':'µs','gbps':'GB/s'}[op.split('_')[-1]];role='作者原次汇总'
        elif re.fullmatch(r'/compute_tflops/\w+',rel):op=rel;metric='compute_tflops';unit='TFLOPS';role='作者原次汇总'
        else:continue
        vel=r['own_driver_or_inherited'];conditions=NAP_CLOCK.get(op,'按具名测试的单轮或汇总；测试函数在 crates/napkin-bench/src/cuda.rs，不能与其他操作混窗。')
        if op.startswith(('h2d','d2h')):conditions='主机 pinned buffer 与 GPU0；'+('短拷贝和同步的 host wall timer' if 'latency' in op else 'CUDA-event，单向 payload')
        anch=M+('pointer-chase' if op=='hbm_latency_ns' else 'peer-copy' if op.startswith('g2g') else 'napkin-methods')
        add('h3_observations',r['ref'],view='napkin_round' if is_sample else 'napkin_run',key=src+'#'+p,physical_source=NAP+':'+src+'#'+p,
            original_device=run['name'],version=join(NAP,'driver '+vel,'CUDA '+run['cuda']),family='napkin',operation=op,metric=metric,value=val,unit=unit,unit_basis='原 JSON 字段',
            role=role,clock_window=conditions,conditions=join(r['own_capture_time_or_inherited'],run['rounds']+' rounds；嵌套 GEMM 使用自己的 driver 与时间'),
            evidence='原机作者结果',interpretation='当前仓 runner 可核测法，本次 executable 的哈希未公布。',rights=NR,
            disposition='署名按具体运行写',anchor=anch)
    for r in rows('r08_b_napkin_shapes'):
        src=r['source']+'#'+r['pointer']
        add('h3_observations',r['ref'],view='napkin_gemm_shape',key=src,physical_source=NAP+':'+src,original_device=r['device'],
            family='napkin cuBLASLt',operation=r['name'],metric='作者形状吞吐',value=r['author_TFLOPS'],unit='TFLOPS',evidence='嵌入的独立运行',role='整 kernel',
            geometry='×'.join(r[i] for i in ['m','n','k']),version=join(NAP,r['own_driver'],r['cuda'],r['library']),conditions=join(r['captured_at'],r['dtype'],r['check']),
            rights=NR,disposition='归固定 shape 的独立工况',anchor=I+'gemm-shape-controls')

MCLK='CUDA events 包整个搬运 kernel；32 passes；有效输入字节 / 时间'
UCLK='elected thread clock64；每轮发 depth 个 BF16 UMMA 后 commit/wait；globaltimer 给同窗时钟；双 SM rank0 还含 CTA/cluster 同步，读回在窗外'
def moral():
    # One source line is one sample. Time, effective byte rate and instruction window have different units.
    for r in rows('r08_b_study_rows.tsv.gz'):
        member=r['member']; raw='/raw/' in member;name=member.split('/')[-1]
        if name not in {'memory_paths.csv','umma_throughput.csv','umma_device_scaling.csv','umma_power.csv'}:continue
        a=decode(r['fields_as_original_strings'])
        if 'method' not in a:continue
        mem=name=='memory_paths.csv'; issue=name=='umma_throughput.csv';power=name=='umma_power.csv';clk=MCLK if mem else UCLK if issue else '10 s 预热，约 30 s 传感器窗；单独功耗 campaign' if power else '作者全设备/隔离 event；loop 与 SM 采样时钟分列'
        ref=member+':'+r['original_line'];geom={k:a[k] for k in ('stages','bytes_in_flight_per_sm','bytes_in_flight_kib','m','n','depth','cta_group','iterations','active_sms','work_units','scale','issuing_smid','sm_count') if k in a}
        if mem:geom|={'grid':148,'threads_per_CTA':128}
        elif issue:geom|={'K':16,'dtype':'BF16'}
        units={'effective_gbps':'GB/s','kernel_time_ms':'ms','cycles_per_umma':'cycles/UMMA','elapsed_cycles':'cycles','loop_elapsed_ns':'ns','flops_per_cycle':'FLOP/cycle (active group)','effective_sm_clock_mhz':'MHz',
               'useful_bytes':'B','mean_power_w':'W','mean_sustained_tflops':'TFLOPS','mean_sm_clock_mhz':'MHz','mean_temperature_c':'°C','mean_tflops':'TFLOPS','mean_kernel_time_ms':'ms','mean_effective_sm_clock_mhz':'MHz','mean_tflops_per_sm':'TFLOPS/SM','smi_mean_sm_clock_mhz':'MHz','mean_loop_flops_per_cycle_sm':'FLOP/cycle/SM','mean_loop_total_tflops':'TFLOPS','minimum_gpu_duty_fraction':'fraction'}
        if not raw and (mem or issue):continue # Campaign aggregates and their exact raw ranges are below.
        if raw and not (mem or issue):continue # per-round maps remain in R8 raw source, group summary below.
        for field,unit in units.items():
            if field not in a:continue
            add('h3_samples' if raw else 'h3_observations',r['ref'],view='moral_sample' if raw else 'moral_scaling_power',
                key=ref,physical_source=MORAL+' data/study-20261021T202311Z.tar.gz!'+ref,original_device=BOARD,version=MORAL+'；nvcc V13.1.80',
                operation=a['method'],family=name,metric=field,value=a[field],unit=unit,unit_basis='原列及采集源码',
                evidence='作者原机单样本' if raw else '作者三轮汇总',role='原时间/有效带宽/负载计数依各列' if mem else '循环发射并等待' if issue else '传感器窗或 event',
                clock_window=clk,geometry=geom,working_set=a.get('working_set_bytes',''),access='global→shared' if mem else '',
                conditions=join({k:a[k] for k in ('sample_index','passes','correctness','total_flops','timer_bracket_ns','warmup_ms','duration_ms') if k in a}),
                rights=MR,disposition='按样本或已复算分组选择引用',anchor=M+'ldgsts-tma' if mem else I+'mma-issue' if issue else 'hardware/nvidia/B300_hardware_datasheet.md#effective-clock')
    for r in rows('r08_b_aggregate_audit'):
        mem=r['method'] in {'ldgsts','tma'};k=r['author_row'];fields=[('arithmetic_mean',r['unit']),('sample_sd',r['unit'])]+[('campaign'+str(i)+'_median',r['unit']) for i in (1,2,3)]
        if not mem:fields.extend([('mean_of_campaign_median_cycles_per_UMMA','cycles/UMMA'),('author_twoSM_to_oneSM_total_work_rate_ratio','ratio')])
        else:fields.append(('author_selected_DRAM_to_useful_ratio','ratio（另一 counter campaign）'))
        for field,unit in fields:
            if not r[field]:continue
            add('h3_observations',r['ref'],view='moral_group',family='Moral campaigns',key=k,physical_source=MORAL+' data/study-20261021T202311Z.tar.gz!'+k,
                original_device=BOARD,version=MORAL+'；nvcc V13.1.80',operation=r['method'],metric=field,value=r[field],unit=unit,unit_basis='作者字段/独立 CPU 复算',
                clock_window=MCLK if mem else UCLK,geometry=({'grid':148,'threads_per_CTA':128,'stages':r['stages_or_N'],'inflight_KiB_per_SM':r['inflight_KiB_or_depth']} if mem else {'N':r['stages_or_N'],'depth':r['inflight_KiB_or_depth'],'M':128*int(r['sm_divisor']),'K':16,'iters':1000}),
                working_set='目标 512 MiB；每份实际分配见原样本 working_set_bytes' if mem else '',conditions='每次 30 个样本；3 轮先各取中位，再求均值与样本标准差；分组原行见 '+r['ref'],
                evidence='原机分组；表内独立复算',role='有效输入字节吞吐' if mem else '发射 + commit/wait，FLOP/cycle/SM 按活跃 SM 数归一',rights=MR,disposition='署名写分组/窗口',anchor=M+'ldgsts-tma' if mem else I+'mma-issue')
    for r in rows('r08_b_launches'):
        for field,orig,unit in [('dram_read_byte','dram__bytes_read.sum','byte'),('dram_write_byte','dram__bytes_write.sum','byte'),('gpu_ns','gpu__time_duration.sum','ns'),
            ('tma_byte','l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum','byte'),('sm_hz','sm__cycles_elapsed.avg.per_second','Hz'),('derived_dram_GBps','(dram read + write)/duration','GB/s')]:
            val=r[field]
            add('h3_observations',r['ref'],view='moral_ncu',family=r['family'],key=r['report'],operation=r['kernel'],metric=orig,value=val,unit=unit,unit_basis='NCU 原指标或注明公式',
                physical_source=MORAL+' '+r['report']+' sha256='+r['sha256'],original_device=r['gpu'],target='CC '+r['cc'],version=join('collector '+r['collector'],'importer '+r['importer'],'driver '+r['driver']),
                evidence='同一份真实 NCU 报告' if val else '原报告未采该量',role='同一 launch 字节/时长/速率；公式由同窗值导出',clock_window=join('replay='+r['replay'],'cache='+r['cache_control'],'clock='+r['clock_control'],r['pipeline_boost'],r['preprofile_warmup']),
                geometry=join(r['grid'],r['block'],r['shape_or_config']),conditions=join('context='+r['context'],'stream='+r['stream'],'id='+r['launch_id'],r['joined_author_row']),
                rights=MR,disposition='微测引用同一次；工具页 R11B',anchor='profile/nsight-compute/nvidia-sm103/2025.4.0.0/'+('b300-bf16-gemm.md#dram' if 'gemm' in r['family'] else 'b300-async-copy.md#traffic-window'))

def flash():
    rr=list(rows('r08_b_flash_fields'))
    groups=defaultdict(dict)
    for r in rr:
        p=r['pointer'];m=re.search(r'(.*/(?:cells|b300)/\d+)',p)
        if m:groups[m[1]][p.removeprefix(m[1]+'/')]=decode(r['value'])
    for r in rr:
        p=r['pointer'];k='FlashKDA@ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0:'+r['source']+'#'+p;group=next((g for g in groups if p.startswith(g+'/')),'')
        ctx=groups.get(group,{});f=p.split('/')[-1];unit='cycles' if 'phase_cycles/' in p or f=='kernel_cycles' else '%' if 'percent' in p else 'CTA/SM' if f=='ctas_per_sm' else 'regs/thread' if f=='registers' else 'B' if f in {'static_smem','dynamic_smem'} else ''
        phase=r['family'].startswith('phase profile');evidence='作者分阶段 instrumentation 汇总' if phase else '作者编译/预算/occupancy API，具体属 '+r['family']
        add('h3_observations',r['ref'],view='flash_record',family=r['family'],key=k,physical_source=k,original_device=r['device'],
            operation=ctx.get('name') or group or r['family'],metric=p,value=decode(r['value']),unit=unit,unit_basis='仅对原字段明示量填写',version='FlashKDA ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0',
            evidence=evidence,role=r['use'],geometry={k:v for k,v in ctx.items() if k in {'threads','group','n','name','static_smem','dynamic_smem','registers','ctas_per_sm'}},
            interpretation='六份作者 NCU 输入另有文件名和散列，发布树无报告。',rights=FR,disposition='署名写作者字段/结构来源',
            anchor=I+'flashkda-phase' if phase else 'hardware/nvidia/B300_hardware_datasheet.md#occupancy')

def build():
    cycle();nvband();napkin();moral();flash()
