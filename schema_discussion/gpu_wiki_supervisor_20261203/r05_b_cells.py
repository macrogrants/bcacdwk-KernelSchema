"""Project factual cell fields from exact published get keys, with separate roles and conditions."""
import csv
import json
import os
from pathlib import Path
import re
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

D = Path(__file__).resolve().parent
Q = Path.home() / 'athanor/b300kb/tools/query.sh'
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PATH='/opt/venv/python3.13.12/bin:' + os.environ['PATH'])
def read(name):
    with (D/name).open() as f: return list(csv.DictReader(f,delimiter='\t'))
def emit(name,fields,rows):
    with (D/('r05_b_'+name+'.tsv')).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields)
        w.writerows(rows)
def js(x): return json.dumps(x,ensure_ascii=False,separators=(',',':')) if isinstance(x,(list,dict,bool)) or x is None else str(x)
def ask(*args):
    r=json.loads(subprocess.check_output(['bash',str(Q),*args],env=ENV))
    if args[0]=='get': assert r['id']==args[1],(args[1],r.get('id'))
    return r
def get(key): return ask('get',key)
def leaves(value,prefix=''):
    if isinstance(value,dict):
        for k,v in value.items():yield from leaves(v,prefix+'/'+k.replace('~','~0').replace('/','~1'))
    elif isinstance(value,list):
        for i,v in enumerate(value):yield from leaves(v,prefix+'/'+str(i))
    else:yield prefix,value

def prefix_object(s):
    # Decode only complete key/value tokens before the truncation marker, recursively.
    dec=json.JSONDecoder()
    s=s.lstrip()
    if not s.startswith('{'): return {}
    pos=1;out={}
    while pos<len(s):
        while pos<len(s) and s[pos] in ', \r\n\t':pos+=1
        try:
            k,pos=dec.raw_decode(s,pos)
            if not isinstance(k,str):break
            pos=s.index(':',pos)+1
            while pos<len(s) and s[pos].isspace():pos+=1
            try:
                v,pos=dec.raw_decode(s,pos);out[k]=v
            except ValueError:
                child=prefix_object(s[pos:])
                if child:out[k]=child
                break
        except (ValueError,IndexError):break
    return out
def extract(data):
    claim=data['claim'];span=data.get('source_text',{});dec=json.JSONDecoder()
    for label,body in (('claim',claim),('claim after ||',claim.partition(' || ')[2]),('source_text.text',span.get('text',''))):
        try:
            obj,n=dec.raw_decode(body)
            if isinstance(obj,dict) and (not body[n:].strip() or re.fullmatch(r'\s*\[_seq=\d+\]\s*',body[n:])):return obj,label
        except ValueError:pass
    if span.get('excerpt') and span['text'].startswith('{'):return prefix_object(span['text']),'source_text.text/complete visible fields only'
    return {},'compact claim'
ANCH={'latency':'memory#pointer-chase','global_ld':'memory#global-load-store','cache_control':'memory#cache-policy','l0i_icache':'memory#instruction-fetch','mmu_tlb':'memory#tlb','tma_bulk':'memory#tma','atomic':'memory#atomic','format_xbytes':'memory#format','steady_thermal':'steady-state#clock-power','async_occupancy':'async#occupancy','compute_matrix':'memory#cross-references','compute_units_ext':'instruction-probes#units','grid_sched':'scheduling#grid','grid_sched_raw':'scheduling#grid','sched_issue':'scheduling#issue','mma_shape_ext':'tensor-cores#shapes'}
GATES={'async_occupancy_gpu_log','sched5_gpu_log','steady_thermal_gpu_log'}
INDEXED={'steady_thermal':{'temp_c','f_eff_ghz','power_w','f_eff_short_ghz','f_eff_steady_ghz','tau_thermal_s','power_steady_w','temp_steady_c','clk_sm_smi_mhz'},'async_occupancy':{'delta_floor_cyc','excess_area_cyc2','neutral_control_x','origin_skew_cyc','containment_ratio_probe_over_window'}}
RAWCOND={'_stage','tag','impl','base_iters','nCTA','block','resident_slots','slots','nbar','nlaunch','reps','inner_iters','mode','probe','occ','grid','scope','dyn_smem','occ_wave','occ_persist','cluster','ntiles','nwave'}
def unit(field,path):
    s=path.lstrip('/').split('/')[-1];names=(s,field)
    if 'points_chain_vs_cyc_per_iter' in path or 'points_nacc_vs_cyc_per_iter' in path:
        return ('dependent-chain instructions' if 'points_chain_' in path else 'independent accumulators') if s=='0' else 'cyc/iteration'
    extra={'L1_hit%':'%','L2_hit%':'%','r2':'R²','physical_floor':'cyc/warp-instr','regs_used_of_65536':'reg32','regs_per_thread':'reg32/thread','elem_per_32B_sector':'elem/32 B sector','elem_per_txn128':'elem/128-bit txn','m2b_Bcyc_singlewarp':'B/cyc (1 warp)','burst_throughput_cyc_per_st':'cyc/st','cyc_per_op_burst':'cyc/op (burst)','slope_cyc_per_op':'cyc/op','coex_cyc_per_unit':'cyc/unit','solo_cyc_per_unit':'cyc/unit','window_overlap':'ratio','summed_vs_best_solo':'ratio','util':'ratio','m_endtime_dispersion':'ratio','m_endtime_dispersion_p90':'ratio','rel_change':'ratio','max_active_clusters':'clusters','max_resident_cta':'CTA','timeouts':'count','spin_iters_per_bar_med':'spin iterations/barrier','m_spin_iters_per_bar':'spin iterations/barrier','m_eff_K':'effective K','m_knee_R':'in-flight count','m_slope_points':'R (fit point)','m6_issue_per_op_cyc':'cyc/op','m6_issue_occupancy_marginal_slope_cyc':'cyc/op','m5_resource_occupancy_per_op_cyc':'cyc/op','m5_resource_occupancy_per_op_marginal_slope_cyc':'cyc/op','m1c_useful_lane_op_per_cyc_sm':'useful lane-op/cyc/SM','m3_victim_cyc_per_instr':'cyc/instr'}
    if s in extra:return extra[s]
    if field in extra:return extra[field]
    for n in names:
        nl=n.lower()
        for pat,u in [('gbps','GB/s'),('gatom_s','Gatom/s'),('gincr_s','Gincr/s'),('gelem_s','Gelem/s'),('bcyc','B/cyc'),('b_per_cyc','B/cyc'),('op_per_cyc_sm','op/cyc/SM'),('elem_per_cyc_sm','elem/cyc/SM'),('cyc_per_unit_per_warp','cyc/unit/warp'),('cyc_per_warp_instr','cyc/warp-instr'),('cyc_per_loop_instr','cyc/loop-instr'),('cyc_per_mma','cyc/mma'),('cyc_per_inst','cyc/instr'),('pipe_cyc','cyc/tile-mma'),('cyc_per_burst','cyc/burst'),('cyc2','cyc²'),('cyc','cyc'),('bytes_per_elem','B/elem'),('bytes_per_op','B/op'),('bytes','B'),('_pct','%'),('_us','µs'),('_ms','ms'),('_ghz','GHz'),('_mhz','MHz'),('temp_c','°C'),('temp_steady_c','°C'),('power_steady_w','W'),('power_w','W'),('_thermal_s','s'),('flop_per_mma','FLOP/mma')]:
            if pat in nl:return u
        if re.search(r'_x$|ratio|frac|slowdown|degradation|spearman|containment|_util$|replay|_speedup',nl):return 'ratio'
        if nl in ('n_way_replay','bank_conflicts','shared_ld_inst','contention_c','sectors_per_req','regs_per_thread','threads','nops','n_pages','nsm_distinct','m_nsm_distinct','m_prev_ncta','m_timeouts','m_max_resident_cta','m_max_active_clusters'):return 'count' if nl!='sectors_per_req' else 'sector/request'
    return '见原字段，未标独立单位'
def series_context(fam):
    return {
        'grid_sched':'GPU5 (gap_spec_v2.md:408)',
        'grid_sched_raw':'GPU5 (gap_spec_v2.md:408)',
        'sched_issue':'GPU2；schema 默认 grid=1, nrep=64000, nunit=400；单条自报值优先',
        'sched5_gpu_log':'GPU5 (s:sched5_gpu_log._schema)',
        'compute_units_ext':'GPU1 (gap_spec_v2.md:186)',
        'async_occupancy':'GPU2 (gap_spec_v2.md:612)',
        'async_occupancy_gpu_log':'GPU2 (gap_spec_v2.md:612)',
        'mma_shape_ext':'GPU5 (s:mma_shape_ext._schema)',
    }.get(fam)
def select_env(row):
    prov=row.get('provenance',{})
    if isinstance(prov,dict):
        return {k:v for k,v in prov.items() if k in {'gpu','device','sm','arch','host_mem','clock','clock_mhz','reps','method','probe','script','driver','stage','phase','correctness','artifact','source_family','run','confidence','bit_exact','env'} and (not isinstance(v,str) or len(v)<200)}
    if isinstance(prov,str):
        return {'GPU':re.findall(r'GPU\s*[0-9]+',prov),'clock':re.findall(r'clock64/cudaEvent|clock64|cudaEvent|smi -lms200',prov),'reps':re.findall(r'nrep=\d+',prov),'probe':prov.split()[0]} 
    return {}
def status_for(fam,r,d):
    p=r.get('provenance',{});p=p if isinstance(p,dict) else {}
    if fam in GATES:return '环境门禁日志，仅回引'
    if fam=='compute_matrix':return '综合矩阵，重引 '+str(p.get('source_family','来源见行'))
    if fam=='grid_sched_raw':return '调度底层观测（可与整理格配对）'
    if r.get('contaminated'):return '外部干扰，限定该次运行'
    if r.get('contained') is False:return '窗口未包住被测工作，只支持下界'
    if d['confidence']=='blocked' or p.get('confidence')=='blocked':return '阻塞或无有效目标数'
    return js(p.get('confidence') or d['confidence'])
def compact_facts(r,fam,d):
    if fam in GATES:return {'environment_gate': {k:v for k,v in r.items() if k in {'clean','idx','contaminated','cfg','verdict','event','n_gate_polls'}}}
    extra={}
    if isinstance(r.get('m8_sass'),dict):
        sa=r['m8_sass']
        for k in ('target_opcode','tested','prober','confirmed','confirmed_via'):
            if k in sa:extra['m8_sass/'+k]=sa[k]
        if isinstance(sa.get('static'),dict):extra['m8_sass/static/opcodes']=list(sa['static'])
    for k in ('status','p4_verdict','contained','contaminated'): 
        if k in r:extra[k]=r[k]
    if fam=='compute_matrix':
        reg=r.get('m7_regime','')
        extra['m7_regime/quantitative_labels']=re.findall(r'(?<![A-Za-z])(?:~|≈)?[\d.]+(?:\s*[-~–]\s*[\d.]+)?\s*(?:[TG]B/s(?:/SM)?|B/cyc(?:/SM)?|op/cyc/SM|cyc(?:/op)?|%|x)(?![A-Za-z])',str(reg))
    return extra
def main():
    seen=read('r04_b_cell_fields.tsv');fam_topic={i['family']:i['topic'] for i in read('r04_b_families.tsv')}
    original={x['id'] for x in seen}
    for q in read('r05_b_semantic_hits.tsv'):
        if q['kind']=='cell' and q['id'] not in original:
            seen.append({'id':q['id'],'family':q['id'][2:].split('/')[0]});original.add(q['id'])
    cells=[];metrics=[];extras=[]
    with ThreadPoolExecutor(max_workers=8) as pool:
        for old,d in zip(seen,pool.map(get,[x['id'] for x in seen])):
            key=old['id'];fam=old['family'];r,carrier=extract(d);cit=d['citation'];span=d.get('source_text',{})
            st=status_for(fam,r,d);env=select_env(r)
            pref={k:v for k,v in r.items() if re.match(r'^[DUGSA]\d',k) or k in {'axis','E','load','tensor_duty','cell','time_s','dur_s','n_waves','n_waves_frac','occ_cta_per_sm','resident_slots','dyn_smem_b','work_iters_ffma','block','n_barriers','n_launches','victim_kind','n_on_issuer_sched','nrep','contained','contaminated'}}
            if fam=='grid_sched_raw':pref.update({k:v for k,v in r.items() if k in RAWCOND})
            if fam in GATES:pref.update(compact_facts(r,fam,d))
            if not r and carrier=='compact claim':
                pref.update({k:v.strip() for k,v in re.findall(r'\b(\w+)=([^\s]+)',d['claim']) if k not in {'ts','procs'}})
            roles=compact_facts(r,fam,d)
            reg=str(r.get('m7_regime',''));p=r.get('provenance',{});p=p if isinstance(p,dict) else {}
            env['dataset']='B300 / sm_103a (series scope)'
            if series_context(fam):env['series_or_schema_environment']=series_context(fam)
            if fam=='nvlink_p2p':env['page_gpu']='GPU4↔GPU6, NUMA1 NV18 (memory.md:299)'
            if fam in {'cache_control','tma_prefetch','mmu_tlb','v8_align','l0i_icache'}:env['page_gpu']='GPU2 (memory.md:320)'
            if fam in {'copy_engine','tma_gather4','cluster_bulk','constant_cache','decompression_engine'}:env['page_gpu']='GPU3 (memory.md:358)'
            reason=str(p.get('reason',''))+' '+reg
            roles['observed_regime_tags']=[label for term,label in [('misalign','错位会失败'),('box dim','box 维度上限'),('SMEM capacity','超过动态共享容量'),('ANS not exposed','当前 driver API 无 ANS'),('cross-NUMA','未取得跨 NUMA 设备'),('not exposed','接口不能直接读出几何信息'),('single.*in.flight','单请求在途'),('completion','完成窗口'),('issue.bound','受发射限制'),('cold','冷访问'),('L2.resident','L2 驻留'),('fixed.cost','固定开销'),('saturat','接近平稳吞吐'),('reference','含旧结果重引'),('dependency|dependent','依赖链'),('contaminat|pollut','混入旁路工作'),('conflict','涉及冲突/重放'),('register.pressure','寄存器压力'),('multi.issue','同源码操作拆成多条'),('steady','稳态'),('latency.bound','受时延限制'),('折叠|强度削减|目标 opcode 条数','回边的目标指令被折叠，伪吞吐无效'),('寄存器超|寄存器.*闸门|resource.*launch','寄存器不足或 launch 资源超额'),('uniform datapath|URF','无法强制选用 uniform 数据通路'),('blocked','受阻'),('slope','斜率估计')] if re.search(term,reason,re.I)]
            if fam=='tcgen05_cp' and 'm8_correctness'in r:roles['correctness_scope']='本格线性回读不证明整 tile 布局；另见 f:tcgen05_cp/M003 和 memory.md:155–159 的后续校验。'
            if fam=='compute_matrix' and '79.5' in reg:roles['later_review']='gap_spec_v2.md:298–301；该整数量已被异质指令与 NCU 管线归属对照反证。'
            if fam=='cluster_bulk' and 'multicast' in str(r.get('D2_instr')):roles['comparison']='由目标数和传输字节折算的倍率；需对照 f:cp_async_bulk_tensor/M030 的硬件 DRAM 计数。'
            if fam=='atomic':roles['bandwidth_scope']='单向有效或单次原子载荷字节。保留 D10 的 RMW 标签，不据此将 m2 翻倍。'
            if fam=='tcgen05_ldst':roles['latency_scope']='burst 取 m4_conflict/cyc_per_op_burst；真正依赖链取 m5_latency_cyc。宽读另核寄存器消费。'
            if fam=='cluster_bulk' and 'store(peer)'==r.get('D10_dir'):roles['latency_scope']='m5 是成对 expect_tx + 异步 peer 拷贝的连续发射间隔。'
            extra_units={'GB_per_dir/s':'GB/s per direction','GB_agg/s':'GB/s bidirectional aggregate','per_call_ns':'ns/call','cyc_per_hop':'cyc/hop','cyc_per_load':'cyc/load','cyc_per_tile':'cyc/tile','cyc_per_gather4':'cyc/gather4','issue_cyc_per_op':'cyc/op issue','B_per_cyc':'B/cyc','Bcyc':'B/cyc','GB/s_out':'GB/s output','dram_saving':'x (reported traffic model)','GB/s':'GB/s','ms':'ms','us':'µs','cyc_per_cp':'cyc/cp'}
            if fam_topic[fam] in {'memory','formats'} or fam=='cluster_bulk':
                for name,unit0 in extra_units.items():
                    m=re.search(r'(?<![A-Za-z0-9_/])'+re.escape(name)+r'=([-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?)(?=x?\s|x?$)',str(p.get('clean_raw','')),re.I)
                    if m and name not in {'GB/s','ms','us'}: extras.append([key,cit,carrier,'/provenance/clean_raw token '+name,m[1],unit0,st,'单独抽取的标记数；计时范围随相应格'])
                if isinstance(p.get('dram_saving_x'),(int,float)):extras.append([key,cit,carrier,'/provenance/dram_saving_x',p['dram_saving_x'],'x (reported traffic model)',st,'送达 CTA 数口径；与直接 DRAM 计数分列'])
            dest=ANCH.get(fam,'memory#'+fam.replace('_','-'));dest='runtime-environment#gpu-gates' if fam in GATES else dest
            null=[p for p,v in leaves(r) if v is None and not p.startswith('/provenance/')]
            fullkeys=','.join(r)
            data=[key,cit,carrier,fam,fam_topic[fam],st]
            cells.append(data+[dest,js(pref),js(env),js(roles),js(null),fullkeys,span.get('excerpt',False),span.get('chars',''),len(span.get('text','')) if span else '',d['confidence']])
            if fam in GATES:continue
            for k,v in r.items():
                m=bool(re.match(r'm(?:\d+[a-z]?)?_',k)) or k in INDEXED.get(fam,set()) or (fam=='grid_sched_raw' and k not in RAWCOND|{'_argv'} and isinstance(v,(int,float)))
                if not m or k in {'m8_sass','m8_correctness','m7_note','m2_note','m7_regime'}:continue
                for path,val in leaves(v,'/'+k):
                    if isinstance(val,(float,int)) and not isinstance(val,bool):
                        u=unit(k,path)
                        metrics.append(data+[path,val,u,dest])
    emit('cell_context',['id','citation','carrier','family','topic','evidence','target_anchor','conditions_by_field','row_provenance_fields','implementation_or_verdict','explicit_null_pointers','visible_top_fields','source_excerpt','source_chars','shown_source_chars','top_confidence'],cells)
    emit('measurements',['id','citation','carrier','family','topic','evidence','field','value','original_unit_or_field_semantics','target_anchor'],metrics)
    emit('additional_measures',['id','citation','carrier','field','value','original_unit','evidence','scope'],extras)
    print(len(cells),len(metrics),Counter(r[2] for r in cells))
if __name__=='__main__':main()
