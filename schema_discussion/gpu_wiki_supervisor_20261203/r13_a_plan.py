"""Rebuild the R13 discussion index from physical rows. No inputs are copied into the Wiki."""
import csv
import gzip
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CARD = 'hardware/nvidia/B300_hardware_datasheet.md#'
BENCH = 'microbench/nvidia/B300/'
INS = BENCH + 'instructions.md#'
MEM = BENCH + 'memory.md#'
WARP = BENCH + 'warp-collectives.md#'
H100MIX = 'microbench/nvidia/H100/warp-collectives.md#warp-mix'
PTX = 'programming/ptx/b300-blockscaled-mma.md#'
PUB = 'profile/nsight-compute/nvidia-sm103/2025.4.0.0/'
A_INPUTS = ['b300','historical','records','secondary','ath','historical_notes','arch_sections','private_attributes','archive','paper_hardware']
B_INPUTS = ['cases','cell_fields','finding','h1','h3_observations','h3_samples','instruction','model','model_registry','quantity','reference','support']

def rows(file):
    path = ROOT / file
    with (gzip.open if path.suffix == '.gz' else open)(path, 'rt', encoding='utf-8', newline='') as fh:
        yield from csv.DictReader(fh, delimiter='\t')

def write(file, headers, records):
    path = ROOT / file
    with (gzip.open if path.suffix == '.gz' else open)(path, 'wt', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=headers.split(), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(records)

def slug(s):
    return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')

def uniq(xs):
    return ' | '.join(dict.fromkeys(v for v in xs if v))

def source_refs(s):
    return re.findall(r'r\d\d_[ab]_[\w.-]+\.tsv(?:\.gz)?:\d+', s)

def idx(file, key):
    return {r[key]: (f'{file}:{i}',r) for i,r in enumerate(rows(file),2)}

def b_alias(anchor):
    from r13_b_catalog import norm
    fixes={INS+'mma-window':INS+'mma-issue',MEM+'memory-paths':MEM+'ldgsts-tma',INS+'INDEX':INS+'instruction-catalog',MEM+'tma-multicast':MEM+'multicast',MEM+'p2p-latency':MEM+'p2p',MEM+'async-copy':MEM+'ldgsts-tma'}
    return norm(fixes.get(anchor,anchor)) if anchor else ''

dec = idx('r12_a_decisions.tsv','id')
binds = {f"{r['source_table']}:{r['physical_line']}": (f'r12_a_bindings.tsv:{i}',r) for i,r in enumerate(rows('r12_a_bindings.tsv'),2)}
cross = idx('r11_a_r10_resolution.tsv','id')
excluded = idx('r12_b_exclusions.tsv','id')
model = idx('r12_a_model.tsv.gz','coordinate')
static34 = idx('r08_a_34.tsv','native_key')
variants = idx('r10_b_variants.tsv','key')
var_names = {r['raw_name']:key for key,(_,r) in variants.items()}
transfers = idx('r10_b_transfer.tsv','id')
paper = idx('r10_a_paper_routes.tsv','row')
native_a = idx('r10_a_ath_routes.tsv','native_atom')
native_b = idx('r11_a_ath.tsv','atom')
ineq = idx('r12_b_inequalities.tsv','cell')
ineq_dead = {v[1]['same_source_dead']:v for v in ineq.values()}
p2p = idx('r12_a_p2p.tsv','json_pointer')
report = idx('r12_a_moral_reports.tsv','public_report')
tma_by_prior=defaultdict(list)
for n,tr in enumerate(rows('r09_a_tma.tsv'),2):
    tma_by_prior[tr['prior_row']].append((f'r09_a_tma.tsv:{n}',tr))
moral_groups = {}
for i,r in enumerate(rows('r12_a_moral_groups.tsv'),2):
    moral_groups[r['method'],int(r['stages_or_N']),int(r['in_flight_KiB_or_depth'])] = (f'r12_a_moral_groups.tsv:{i}',r)
migr = idx('r12_a_migration.tsv','r10_record')
source_edges = idx('r13_a_source_edges.tsv','id') if (ROOT/'r13_a_source_edges.tsv').exists() else {}
h1limits = idx('r12_a_h1_limits.tsv','key')
syntax = defaultdict(list)
for sn,sr in enumerate(rows('r12_a_h1_syntax.tsv'),2):
    syntax[sr['record']].append((sn,sr))

def var_anchor(r):
    if r['raw_name']=='redux.sync.max.f32':
        return WARP+'credux-max-f32'
    return r['anchor'].split('#')[0]+'#'+slug(r['raw_name'])

def c_anchor(r):
    a = r['anchor']
    if r['key'] in ineq and ineq[r['key']][1]['recomputed_sign']=='<':
        return INS+'dfma-launch-gate'
    if r['key']=='c:mma_shape_ext/35988d47':return INS+'mma-issue'
    if r['family']=='async_occupancy' and r['operation']=='tcgen05.ld': return MEM+'tmem-load-issue'
    if r['family']=='latency':return MEM+'pointer-chase'
    if r['family']=='nvlink_p2p' and 'tma' in r['operation'].lower():return MEM+'local-peer-tma'
    if r['family'] in ('compute_units_ext','compute_matrix','smem_bank','global_ld','async_occupancy','sched_issue','tcgen05_ldst','atomic'):
        return a+'-'+slug(r['operation'])
    return a

def geom_slot(r):
    return uniq([r['operation'],r['key'],r['role'],r['access'],r['geometry'],r['working_set'],r['conditions'].split(' | ')[0],r['metric']])

def group_for(r):
    g=json.loads(r['geometry'])
    if r['operation'] in ('ldgsts','tma'):
        return moral_groups[r['operation'],int(g.get('stages',g.get('S',0))),int(g['bytes_in_flight_per_sm'])//1024 if 'bytes_in_flight_per_sm' in g else int(g.get('bytes_in_flight_KiB_SM',g.get('bif_kib',0)))]
    return moral_groups[r['operation'],int(g.get('n',g.get('N',0))),int(g['depth'])]

def measure_slot(r):
    return uniq([r['operation'],r['metric'],r['unit'],r['key']])

def moral_packet(r):
    if r['view']=='moral_group':
        key=r['key']
        link,gr=next((ref,v) for ref,v in moral_groups.values() if v['source']==key)
    else:
        link,gr=group_for(r)
    a=MEM+'ldgsts-tma' if gr['method'] in ('ldgsts','tma') else INS+'mma-issue'
    tag = f"{gr['method']} / {'stages、KiB/SM' if 'memory_' in gr['source'] else 'N、depth'}={gr['stages_or_N']},{gr['in_flight_KiB_or_depth']}"
    value=f"{float(gr['mean_of_three_medians']):.6g} {gr['original_unit']}，活跃 SM 分母 {gr['active_sm_divisor']}。"
    return a,tag,value,link

# Per-family classification is retained through the physical R10 record. The slot addresses
# a particular question, metric and configuration within the named paragraph or small table.
def plan_b(f,i,r):
    loc=f'{f}:{i}'; v=r['view']; k=r['key']; a=r['anchor']; raw=r['physical_source']
    slot=measure_slot(r); action='收录'; claim=uniq([r['operation'],r['metric'],r['value'],r['unit']]); link=r['input_record']; rights=r['rights']
    if v in ('variant','projection','historical_csv'):
        vk=k if k in variants else var_names.get(r['operation'])
        if vk:
            vl,vr=variants[vk]; a=var_anchor(vr); slot=uniq([vr['raw_name'],r['metric'],r['unit'],k]);link=uniq([link,vl])
            if v=='variant':claim=uniq([vr['raw_name'],vr['per_field_readouts'],vr['reading']]);action='变体主行'
            else:action='原行互引' if v=='historical_csv' else '字段并入变体'
        elif not r['value']: a='';action='缺原始行';claim=r['role']+'，'+r['metric']
    elif v in ('case','explicit_null','measurement','measurement_r6','additional_measure','sweep_point','counter'):
        a=c_anchor(r);slot=geom_slot(r); claim=uniq([r['operation'],r['metric'],r['value'],r['unit']])
        if v=='explicit_null':action='原格缺值';claim=f"{r['metric']} 在 {k} 明示 null，其余工况和有效字段按同键读取。"
        if v=='case':action='工况主行';claim=uniq([r['operation'],r['access'],r['role'],r['interpretation']])
        if v=='counter':action='执行证据';claim+=f"；{r['role']}"
        if v=='sweep_point':action='曲线采样';slot=uniq([r['operation'],k,r['geometry'],r['metric']]);claim+='；与同 cell 的偏移和探针读数配对。'
        if k in ineq: link=uniq([link,ineq[k][0]])
    elif v=='finding':
        slot=uniq([r['family'],r['metric'],r['role'],r['clock_window']]);claim=r['value']
    elif v=='quantity':
        if k in native_a and native_a[k][1]['relationship']=='原硬件路由': a=native_a[k][1]['original_anchor']
        slot=uniq([r['operation'],r['metric']]);claim=uniq([r['operation'],r['value'],r['unit'],r['role']])
        if r['value'].lower() in ('','null','none','{}','[]'):action='原量限制'
    elif v=='published_model_coordinate':
        mr,mm=model[k]; link=uniq([link,mr]); stem=r['family'].rsplit('/',1)[1].removesuffix('.json'); a=(MEM if any(x in stem for x in ('memory.','storage.','tmem.')) else INS)+'model-'+slug(stem)
        slot=uniq([r['operation'],r['metric'],r['role'],mm['pointer']]);action='模型坐标';claim=uniq([r['metric'],r['value'],mm['published_evidence'],mm['decision'],mm['source_ids']])
    elif v=='registered_source':
        a=INS+'timing-windows';action='模型来源登记';slot=k;claim=uniq([k,r['value'],r['evidence']])
    elif v in ('moral_sample','moral_group'):
        a,tag,val,gr=moral_packet(r);slot=tag+' / '+r['metric'];link=uniq([link,gr]);claim=tag+'，三轮各 30 样本的中位数均值 '+val
        if v=='moral_sample':action='重复样本归组'
        else:claim=uniq([r['metric'],r['value'],r['unit'],claim]);action='工况统计列'
    elif v=='ncu_reference':
        a=PUB+'b300-bf16-gemm.md#active-cycles';action='跨引工具';slot=uniq([k,r['operation']]);claim=uniq([r['operation'],r['value'],r['unit'],r['role']])
    elif v=='moral_ncu':
        rp,rv=report[k]; link=uniq([link,rp]);slot=uniq([rv['report_scoped_id'],r['metric']]);action='跨引工具'
        a=PUB+('b300-bf16-gemm.md#gemm-hot' if ('gemm' in rv['method'].lower() or 'gemm-profile' in k and 'calibration' not in k) else 'b300-async-copy.md#traffic-window')
    elif v=='nvbandwidth':
        a=MEM+'p2p';rp,p=p2p[k];link=uniq([link,rp]);slot=uniq([p['testcase'],p['row']+','+p['col'],p['payload_or_request_target']]);claim=uniq([p['raw'],p['unit'],p['payload_or_request_target'],p['statistic'],p['bytes_or_accesses']]);action='工况主行' if p['raw']!='N/A' else '无同端点读数'
    elif v in ('napkin_round','napkin_run','napkin_gemm_shape'):
        a=(INS+'gemm-shape-controls' if 'gemm' in r['operation'] or v=='napkin_gemm_shape' else a)
        slot=uniq([r['operation'],k.split('#')[0],r['geometry'],r['metric']]); action='原运行重复' if v=='napkin_round' else '工况主行'
    elif v=='flash_record':
        if r['value'] in ('','null','None'):action='原文件结构或空值';claim=uniq([k,r['role'],r['interpretation']])
        slot=uniq([k,r['metric']])
    elif v=='h1_paper_cell':
        p=paper[r['input_record'].split(':')[-1]][1]; slot=uniq([p['version'],p['element'],p['original_cell'],r['operation']]);link=uniq([link,paper[p['row']][0]])
        if '排除' in p['action'] or ('图' in p['action'] and not r['value']):a='';action='排除';claim=p['action']
        if r['family']=='S5.T6':
            if r['metric']=='Data Formats': action='表头合并';claim='原 dtype 标签 '+r['value']+'，并入同物理行的板型数值。'
            elif r['value']=='n/a':action='原表未给';claim=r['operation']+'，原格 n/a。'
            else:action='收录';claim=r['operation']+f" 实验功耗 {r['value']} W。"
        elif '无值' in p['action'] or '源未提供' in p['action']:action='原表未给'
        elif '跨工具链' in p['action']:action='作者映射有条件';claim=uniq([claim,'未取得该论文原 cubin，作者报告的拼法和构建映射等级分开。'])
    elif v in ('mapping','technique','family_method_line','memory_section','schema'):
        action='方法或条件';slot=uniq([k,r['metric']]);claim=r['value'] or r['role']
    elif v=='section_locator':
        action='段落索引';a='';claim=f"原页 {k} 的 {r['metric']} 是段落定位，本条没有独立读数。";slot=k+' '+r['metric']
    elif v=='pending':
        a='';action='未验证上报';slot=k;claim='尚未过 probe harness；'+r['metric']+' 的上报只供对应原键复查。'
    elif v=='family_aggregate':
        action='查询方法' if r['value'] else '聚合无值';slot=k;claim=uniq([k,r['value'],r['conditions']])
    elif v=='csv_gap':
        a='';action='原历史窗缺件';slot=k;claim=uniq([r['evidence'],r['interpretation'],r['conditions']])
    elif v=='deadpath' and k in ineq_dead:
        il,ir=ineq_dead[k];link=uniq([link,il]);a=INS+'dfma-launch-gate' if ir['recomputed_sign']=='<' else a
    elif v in ('wave','published_observation','tma_corrected','registry_observation'):
        slot=uniq([r['operation'],r['role'],r['metric'],r['key']]);claim=uniq([r['operation'],r['value'],r['unit'],r['evidence']])
    if a.endswith(('#instruction-measurements','#memory-parameters')) and v=='quantity':
        a=quantity_anchor(r['operation'],a)
    if k=='p:data/knowledge/nvjet-kernel-naming.md' and v=='section_locator':
        a='profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#kernel-name-decoding';action='工具命名原段定位';claim='此行指向命名约定的 '+r['metric']+'。只能解读原名的编码字段；实测仍按报告模块、函数和 launch 匹配。'
    if 'r10_b.md#unassigned' in a:a=H100MIX
    return [a,slot,action,claim,link,raw,rights]

def quantity_anchor(name,a):
    x=name.split('.')
    if x[0]=='gpu':
        return CARD+'instance-'+slug('-'.join(x[1:3])) if len(x)>2 else CARD+'instance-query'
    if x[0]=='capacity':return CARD+'resource-'+slug(x[1]) if len(x)>1 else CARD+'execution-limits'
    if x[0]=='per_scheduler_placement':return WARP+'scheduler-placement'
    if x[0] in ('smem_bandwidth','smem_read_ceiling','tmem_bandwidth','global_layout','smem_layout','tmem_layout','memory_system','tmem_access_model'):return MEM+slug(x[0])
    if x[0] in ('dependency_shape','coexistence','predication_divergence'):return WARP+slug(x[0])
    return a.split('#')[0]+'#'+slug(x[0])

def plan_a(f,i,r):
    k=r['id']; a=r['main_anchor'];action=r['action'];slot=uniq([r['original_subject'],r['field']]);claim=uniq([r['field'],r['source_value'],r['original_unit']]);link=r['source_row'];raw=r['source_coordinate']
    if not a.startswith(('hardware/','microbench/','programming/','profile/')):a=''
    if action.startswith(('排除','仅定位')) or action in ('检索关系','导航','排除作实测','原值仅定位','内部版式／测法定位'):
        a='';claim=uniq([action,r['reader_use']])
    if k in excluded and not a:
        ll,ex=excluded[k];link=uniq([link,ll]);action='来源排除';claim=uniq([ex['source_owner'],ex['implementation'],ex['source_eligibility'],ex['actual_line_role']])
    elif k in cross and not a:
        ll,x=cross[k];a=x['proposed_resolution'] if x['proposed_resolution'].startswith(('programming/','profile/')) else '';link=uniq([link,ll]);action='跨引实现' if a else x['disposition'];claim=uniq([r['field'],x['actual_field'],r['reader_use']])
    if k in migr:
        ll,mm=migr[k];a='';link=uniq([link,ll]);action='排除迁移错列';claim=uniq([mm['migrated_field'],mm['error_origin'],mm['source_id']])
    if not a and not claim:claim=uniq([action,r['reader_use']])
    if a.endswith('#software-target-presets'):
        a+='-'+slug(r['field']);slot=uniq([r['original_subject'],r['field']]);claim=uniq([r['original_subject'],claim,'该修订软件预设'])
    if a.endswith(('#instruction-measurements','#memory-parameters')) and f=='r10_a_ath.tsv':
        a=quantity_anchor(r['field'].split(' /')[0],a)
    if (not a and r['action'].startswith(('交给','交叉','实现示例','排除作卡资源'))) and k not in excluded:
        claim=uniq([r['action'],r['reader_use'],claim])
    return [a,slot,action,claim,link,raw,r['rights']]
# Promoted amendments apply to the original physical field, not every member of an issue.
def packet(f,i,r,side):
    a,slot,act,claim,link,raw,rights=(plan_a if side=='A' else plan_b)(f,i,r)
    source=f'{f}:{i}'
    amended=[]
    for ref in [source]+source_refs(link):
        if ref in binds and binds[ref][0] not in [t[0] for t in amended]:
            amended.append(binds[ref])
    ds=list(dict.fromkeys(x for _,p in amended for x in p['decision_ids'].split('|')))
    # Restrict operative amendments to the exact field. Compound links remain issue-level context.
    original = r.get('original_subject') if side=='A' else r['original_device']
    if side=='B' and r['key'] in native_b and r['view'] in ('finding','mapping','technique','quantity'):
        pl,pr=native_b[r['key']];a=pr['main_anchor'];link=uniq([link,pl]);act='跨引编程';claim=uniq([pr['reader_statement'],pr['value_or_mapping'],pr['original_unit'],pr['condition']])
    if 'QUACK-H100' in ds and (r['id'] in ('DEV-8','DEV-9','DEV-10','DEV-11') or (side=='B' and f=='r10_b_h1.tsv.gz' and i in range(9,13))):
        a=H100MIX;act='收录';original='H100 / SM90（首版具名，板型未细分）'
        claim=next((p['specific_statement'] for _,p in amended if p['specific_statement']),'') or claim
        link=uniq([link,'r12_a_quack.tsv:2–7']);slot=uniq([r.get('field') or r.get('metric'),original])
    if r.get('family')=='S5.T6':
        if 'PAPER-WATTS' not in ds:ds.append('PAPER-WATTS')
        link=uniq([link,'r12_a_paper.tsv:4–5'])
    if r['id']=='PCI-CASE':
        claim=dec['SKU-CASE'][1]['reader_text']+' 原受众的三态见 '+dec['SKU-CASE'][1]['scope_or_missing']
        a=CARD+'identity';act='原受众就地核';link=uniq([link,'r12_b_questions.tsv:2','r12_a_official.tsv:28–29'] )
    if 'H1-ILLUSTRATION' in ds and r['id'] in ('HIT-104','HIT-105','HIT-440','HIT-441'):
        a='hardware/nvidia/H100_hardware_datasheet.md#on-chip-memory' if r['id'].startswith('HIT-44') else ''
        act='教材适用边界' if a else '缺具名板型';claim=amended[0][1]['specific_statement']
    if r['id'] in source_edges:
        er,edge=source_edges[r['id']];a=edge['anchor'];act=edge['role'];claim=edge['reading'];link=uniq([link,er,edge['source_file']])
        slot=edge['source_slot'] if r['id']=='CONST-7' else uniq([slot,edge['source_slot']]);rights=uniq([rights,edge['file_license']])
    if r['id'] in syntax:
        hl,hr=h1limits[r['id']];a=PTX+'operands';act='历史拼法与独立汇编';ss=syntax[r['id']]
        claim=uniq([hr['historical_spelling'],hr['compile_scope'],hr['use']])
        link=uniq([link,hl]+[f'r12_a_h1_syntax.tsv:{n}' for n,_ in ss])
    if side=='B' and r['family']=='S5.T6' and r['metric'] in ('Blackwell','Hopper'):
        original='RTX GeForce 5080 / GB203' if r['metric']=='Blackwell' else 'H100 PCIe / GH100'
    if side=='B':
        k=r['key']
        if k in ineq or k in ineq_dead:
            ln,ir=(ineq if k in ineq else ineq_dead)[k]
            link=uniq([link,ln])
            note=f"{ir['regs']} × {ir['threads']} = {ir['product']} {ir['recomputed_sign']} {ir['source_limit']}，{ir['scope']}。"
            if r['view'] in ('case','deadpath') or 'fail' in r['metric'] or '>' in claim:claim=note
            if ir['recomputed_sign']=='<':
                a=INS+'dfma-launch-gate'
                if 'DFMA' not in ds:ds.append('DFMA')
        for issue, fragment in [('TMA-LOCAL',MEM+'local-peer-tma'),('MMA-WINDOW',INS+'mma-issue'),('TMEM-LD',MEM+'tmem-load-issue')]:
            if issue in ds and r['view'] in ('measurement','measurement_r6','case','scope_correction','quantity','additional_measure') and (k.startswith(('c:','q:')) or r['view']=='scope_correction'):
                if issue=='MMA-WINDOW' and k!='c:mma_shape_ext/35988d47':continue
                a=fragment
                if r['metric'].startswith('/m_slope_points/'):
                    claim=f"{r['operation']} {r['metric']} = {r['value']} cyc/新增 MMA，单项拟合另列。"
                if issue=='TMA-LOCAL':claim=uniq([claim,'D8 与端点/运行 mode 冲突，local/peer 由端点、mode 及 peer 位合核。'])
        if r['view']=='published_model_coordinate':
            ds.extend(model[k][1]['decision'].split('|'));ds=list(dict.fromkeys(ds))
        if r['view']=='csv_gap':ds=list(dict.fromkeys(ds+['ATH-CSV']))
        if r['view']=='pending':ds=list(dict.fromkeys(ds+['ATH-PENDING']))
        if r['view']=='scope_correction':link=uniq([link,'r12_a_decisions.tsv（下列命题 ID）'])
    fieldfix=binds.get(source)
    if fieldfix and r.get('view') in ('quantity','alternate_source','scope_correction') and r.get('value') and set(ds)&{'ATH-AXIS','TMEM-LD','TMA-ISSUE','TMEM-OWNER','ASHIFT'}:
        claim=uniq([claim,fieldfix[1]['operation']])
    if not a and not claim:raise ValueError((source,'no disposition'))
    if a:a=b_alias(a)
    return {'row_id':r['id'],'source_line':source,'original_label':original or '', 'role':act,'formal_anchor':a,'paragraph_or_table_row':slot or r['id'],'supported_statement_or_reason':claim,'primary_id':r.get('main_id') or r['id'],'short_evidence':uniq([link,raw]),'r12_decisions':'|'.join(ds),'r12_binding':uniq([u for u,_ in amended]),'rights':rights}

def build():
    allrec={}; positions={}; bysource=defaultdict(list); bykey=defaultdict(list); idef={}
    for side,fs in (('A',[f'r10_a_{n}.tsv' for n in A_INPUTS]),('B',[f'r10_b_{n}.tsv.gz' for n in B_INPUTS])):
        for f in fs:
            for i,r in enumerate(rows(f),2):
                p=packet(f,i,r,side);k=p['row_id'];assert k not in allrec
                allrec[k]=p;positions[p['source_line']]=k
                for src in source_refs(r.get('source_row') or r.get('input_record','')):bysource[src].append(k)
                if r.get('key'):bykey[r['key']].append(k)
                idef[k]=r.get('view','')
    groupmain={}
    for rr in rows('r10_b_h3_observations.tsv.gz'):
        if rr['view']=='moral_group' and rr['metric']=='arithmetic_mean':
            groupmain[rr['key']]=rr['id']
    for rr in rows('r10_b_h3_samples.tsv.gz'):
        _,gr=group_for(rr)
        allrec[rr['id']]['primary_id']=groupmain[gr['source']]
    def merge(k,main,why):
        if k not in allrec or main not in allrec or k==main:return
        p,m=allrec[k],allrec[main]
        p['primary_id']=main;p['formal_anchor']=m['formal_anchor'];p['paragraph_or_table_row']=m['paragraph_or_table_row']
        p['role']=why
    for k,p in allrec.items():
        if p['primary_id'] in allrec and p['primary_id']!=k and p['role']!='重复样本归组' and not ('排除' in p['role'] or p['role']=='原受众就地核'):
            merge(k,p['primary_id'],'合并原字段及条件')
    for rr in rows('r10_a_cross_r10b.tsv'):
        k=rr['A_id'];bb=[z for z in re.split(r'[ |,;]+',rr['B_ids']) if z in allrec]
        if k not in allrec or not bb:continue
        take=rr['main_treatment']
        if idef[bb[0]]=='h1_method' and k.startswith('SUP-') and allrec[bb[0]]['supported_statement_or_reason'].split(' | ')[0] not in ('SMEM banks','bank width'):
            merge(k,bb[0],'合并原程序测法')
        elif take.startswith('计量主行在') or (take.startswith('沿原计量') and len(bb)==1):
            merge(k,bb[0],'合并同源计量')
        elif take.startswith('原卡主段'):
            for z in bb:
                if idef[z] in ('case','quantity') and len(bb)==1:merge(z,k,'合并同源卡字段')
        elif take.startswith('并入原卡字段'):
            for z in bb:merge(z,k,'合并论文同行条件')
        elif take.startswith('相同来源'):
            if allrec[k]['formal_anchor'].startswith('microbench/'):
                merge(k,bb[0],'合并原机测量')
            elif allrec[k]['formal_anchor'].startswith('hardware/'):
                for z in bb:merge(z,k,'合并同源卡字段')
    # Some aliases refer to an older alias. Keep the terminal destination unless a genuine
    # non-alias record (e.g. a migration error) retains a different disposition.
    for k,p in allrec.items():
        seen={k}; m=p
        while m['primary_id'] in allrec and m['primary_id']!=m['row_id']:
            if m['primary_id'] in seen: raise ValueError(('alias cycle',k,seen,m['primary_id']))
            seen.add(m['primary_id']);m=allrec[m['primary_id']]
        if p['role'].startswith('合并') and m is not p:
            p['formal_anchor']=m['formal_anchor'];p['paragraph_or_table_row']=m['paragraph_or_table_row'];p['primary_id']=m['row_id']
            if not m['formal_anchor']:p['supported_statement_or_reason']=uniq([p['supported_statement_or_reason'],m['supported_statement_or_reason']])
    write('r13_a_records.tsv.gz','row_id source_line original_label role formal_anchor paragraph_or_table_row supported_statement_or_reason primary_id short_evidence r12_decisions r12_binding rights',allrec.values())
    return allrec,positions,bysource,bykey

def bench_indexes(allrec,positions):
    vv=[]
    roster=idx('r09_a_variants.tsv','ATH_key')
    for key,(ref,r) in variants.items():
        _,rr = static34.get(key,('',{})); static=rr.get('precise_static_instance','')
        vr=r['primary_variant'];p=allrec[positions[vr]]
        rr9,y=roster[key]
        exact=y['precise_R8_instance_or_condition'] or '原条目未给对应独立实编操作数；读原拼法、判词和工况。'
        build=uniq([y['V13.1.115_RC_and_records'],y['other_versions_if_same_form']])
        vv.append(dict(anchor=p['formal_anchor'],family=r['family'],variant=key,original_mnemonic=r['raw_name'],author_sass=r['raw_sass'],evidence=r['evidence'],fields=r['per_field_readouts'],what_reader_can_use=r['reading'],window_and_independent_context=r['windows_from_source_or_independent_findings'],independent_operands=static,exact_build_condition=exact,versioned_static_checks=build,static_103_103f_103a='/'.join(rr[x] for x in ('rc_103','rc_103f','rc_103a')) if rr else '',boundary=rr.get('evidence_boundary','依原返回字段；同族 finding 或旁证各有自己的操作数与工况。'),short_link=uniq([ref,rr9,vr,r['source'],static34.get(key,('',))[0],r['distinct_external_context']])))
    write('r13_a_variants.tsv','anchor family variant original_mnemonic author_sass evidence fields what_reader_can_use window_and_independent_context independent_operands exact_build_condition versioned_static_checks static_103_103f_103a boundary short_link',vv)
    tt=[]
    for key,(ref,r) in transfers.items():
        p=allrec[positions[r['R10_case']]]; src_loc=p['source_line'];src_row=int(src_loc.rsplit(':',1)[1]); case=case_by_key[key]
        tt.append(dict(anchor=p['formal_anchor'],family=r['family'],case_key=key,operation=r['original_operation'],direction_layer=r['access'],geometry=r['geometry'],work_set=r['working_set'],operand_pattern_alignment=case['conditions'],method=r['clock'] or case['clock_window'] or '原格未给具体计时边界',result_with_units=r['readouts'],state=r['evidence'],r12=p['r12_decisions'],short_link=uniq([ref,src_loc,r['R9_peer_or_limit'],r['source']])))
    write('r13_a_transfers.tsv.gz','anchor family case_key operation direction_layer geometry work_set operand_pattern_alignment method result_with_units state r12 short_link',tt)

case_by_key={r['key']:r for r in rows('r10_b_cases.tsv.gz')}
def upstream(allrec,positions,bysource,bykey):
    rr=[]
    def emit(ref,key,anchors,slot,what,limit,origin):
        aa=uniq([b_alias(a) for a in anchors if a and a.startswith(('hardware/','microbench/','programming/','profile/'))])
        rr.append(dict(source_line=ref,key=key,formal_anchors=aa,section_row=slot,usable_statement_or_disposition=what,scope_or_missing=limit,primary_key_or_evidence=origin))
    def trace(ref,ids,field,lim):
        if not ids:raise ValueError((ref,field,'no R10 row'))
        pp=[allrec[k] for k in ids];p=pp[0]; emit(ref,field,[q['formal_anchor'] for q in pp],uniq(q['paragraph_or_table_row'] for q in pp),uniq(q['supported_statement_or_reason'] for q in pp),lim,uniq(q['primary_id']+' @ '+q['source_line'] for q in pp))
    for i,r in enumerate(rows('r09_b_h1_knowledge.tsv.gz'),2):
        trace(f'r09_b_h1_knowledge.tsv.gz:{i}',bysource[r['evidence']],r['evidence'],r['concrete_rights_or_limit'])
    for i,r in enumerate(rows('r09_b_h1_board_cells.tsv'),2):
        trace(f'r09_b_h1_board_cells.tsv:{i}',bysource[r['source_evidence']],r['source_evidence'],r['rights'])
    for i,r in enumerate(rows('r10_b_h2_coverage.tsv.gz'),2):
        key=r['atom'];ids=bykey[key]
        if r['R9_owner']=='R10A':
            ids=[native_a[key][1]['first_evidence_id']]
        if r['R9_owner']=='R11A':
            ref,p=native_b[key];emit(f'r10_b_h2_coverage.tsv.gz:{i}',key,[p['main_anchor']],p['value_or_mapping'] or p['reader_statement'],p['reader_statement'],p['boundary'],uniq([ref,r['source']]));continue
        if ids:
            primary=sorted(ids,key=lambda k:(0 if allrec[k]['source_line'].startswith(('r10_b_cases','r10_b_finding','r10_a_','r10_b_quantity')) else 1,0 if allrec[k]['role'] in ('变体主行','工况主行') else 1))[0]
            trace(f'r10_b_h2_coverage.tsv.gz:{i}',[primary],key,uniq([r['source'],r['R6_evidence']]))
        else:
            rrref=r['R6_evidence'];more=bysource[rrref]
            if more:trace(f'r10_b_h2_coverage.tsv.gz:{i}',more,key,r['source'])
            else:raise ValueError((key,'H2 missing'))
    for file,k in [('r09_a_variants.tsv','ATH_key'),('r09_a_memory.tsv','H2_key')]:
        for i,r in enumerate(rows(file),2):
            key=r[k];loc=variants[key][1]['primary_variant'] if file.endswith('variants.tsv') else transfers[key][1]['R10_case']
            trace(f'{file}:{i}',[positions[loc]],key,r.get('H4_decision') or r['why_joint_or_separate'])
    for i,r in enumerate(rows('r09_a_primary.tsv'),2):
        ln=f'r09_a_primary.tsv:{i}';d=binds[ln][1]
        emit(ln,r['primary_id'],[r['page_anchor']],r['操作与条件'],r['主行值或判断'],uniq([r['证据性质与适用界限'],d['decision_ids']]),r['主证据'])
    for i,r in enumerate(rows('r09_b_h3_facts.tsv'),2):
        ln=f'r09_b_h3_facts.tsv:{i}';key=r['evidence_key'];d=binds[ln][1];a=r['proposed_anchor']
        if key in allrec:a=allrec[key]['formal_anchor']
        if 'ncu-reference' in r['source']:a=PUB+'b300-bf16-gemm.md#active-cycles'
        answer=r['usable_statement'];lim=r['condition_unit_or_limit'];proof=r['evidence'];slot=uniq([r['source'],r['original_locator']])
        if proof in tma_by_prior:
            pp=tma_by_prior[proof];key=uniq(t['unique_window'] for _,t in pp);a=MEM+'tma-issue'
            slot=uniq(t['exact_model_pointer'] for _,t in pp);answer=uniq(uniq([t['unique_window'],t['value'],t['unit'],t['operation_and_observer']]) for _,t in pp)
            lim=uniq(uniq([t['U_sweep'],t['window_and_repeats'],t['status'],t['origin_boundary']]) for _,t in pp);proof=uniq([proof]+[uniq([tl,t['registry_primary_and_quality']]) for tl,t in pp])
        elif a==MEM+'timing-windows':
            if key.startswith('TMEM-wait-'):a=MEM+'tmem-load-wait-consume'
            elif key.startswith('tile-'):a=MEM+'tma-issue'
            elif key.startswith('tmem-st'):a=MEM+'tcgen05-st'
            elif key.startswith('tmem-ld'):a=MEM+'tmem-load-issue'
            elif 'alloc' in key:a=INS+('tcgen05-dealloc' if 'dealloc' in key else 'tcgen05-alloc')
        emit(ln,key,[a],slot,answer,uniq([lim,d['decision_ids']]),proof)
    pr_keys={r['primary_id']:r['page_anchor'] for r in rows('r09_a_primary.tsv')}
    for i,r in enumerate(rows('r09_a_candidates.tsv'),2):
        n=int(r['R7_ordinal']); keys=r['where_primary_ids'].split();aa=[pr_keys[x] for x in keys if x in pr_keys] if n<=6 or n==11 else []
        emit(f'r09_a_candidates.tsv:{i}',str(n),aa,r['original_position'],r['R9_disposition'],uniq([r['scope'],r['rights_and_retention']]),uniq([r['pinned_origin'],r['prior_records']]))
    for i,r in enumerate(rows('r06_a_topic_coverage.tsv'),2):
        n=int(r['still_without_native_ID'] or 0)
        if n:emit(f'r06_a_topic_coverage.tsv:{i}',f"{r['topic']} / {r['kind']}",[],r['topic']+' / '+r['kind'],f"接口差 {n} 个实名。只登记该组计数，无法给这些位置分别命名或派生数值。",r['meaning'],'r12_b_atoms.tsv；r12_a_ath_topics.tsv')
    write('r13_a_upstream.tsv.gz','source_line key formal_anchors section_row usable_statement_or_disposition scope_or_missing primary_key_or_evidence',rr)
    return rr

def correction_index(allrec,positions):
    out=[]
    for ref,(bind,p) in binds.items():
        direct=allrec.get(positions.get(ref,''))
        for ident in p['decision_ids'].split('|'):
            l,r=dec[ident];a=r['main_anchor']
            status=r['status'];specific=p['specific_statement']
            if direct and len(p['decision_ids'].split('|'))==1:
                a=direct['formal_anchor'];specific=direct['supported_statement_or_reason']
            if ident=='PAPER-WATTS':
                if 'H100-PCIe' in p['target_anchors']:a='microbench/nvidia/H100-PCIe/instructions.md#paper-s5-t6'
                elif 'RTX-5080' in p['target_anchors']:a='microbench/nvidia/RTX-5080/instructions.md#paper-s5-t6'
            if p['source_table']=='r10_a_paper_routes.tsv' and ident=='PAPER-LIMIT':
                old=next((x for x in source_refs(p['evidence_or_replacement'])),None)
                p3=paper[p['physical_line']][1]
                if '排除' in p3['action'] or '图' in p3['action']:a=''
            if direct and not direct['formal_anchor']:a=''
            out.append(dict(binding=bind,original=ref,original_key=p['source_key'],decision=ident,status=status,relevant_anchor=b_alias(a),field_statement=specific or r['reader_text'],applies_to=r['scope_or_missing'],amendment=uniq([p['operation'],p['audience_or_disposition']]),primary_proof=uniq([l,p['evidence_or_replacement'],r['evidence']])))
    write('r13_a_corrections.tsv.gz','binding original original_key decision status relevant_anchor field_statement applies_to amendment primary_proof',out)
    return out

if __name__=='__main__':
    A,P,S,K=build()
    bench_indexes(A,P)
    u=upstream(A,P,S,K);c=correction_index(A,P)
    print(len(A),'R10 physical rows;',len(u),'upstream entries;',len(c),'issue / physical row pairs')
