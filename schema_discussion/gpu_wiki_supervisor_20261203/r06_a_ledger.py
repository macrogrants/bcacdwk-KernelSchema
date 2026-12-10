"""Join the native atoms, observations, superseded measurements and non-atom evidence."""
import csv
import shlex
from collections import Counter, defaultdict
from r06_a_classify import *
from r04_a_catalog import digest
import r05_b_views as views

def indexed(name):
    with (D/(name+'.tsv')).open() as f:
        rd=csv.DictReader(f,delimiter='\t');rd.fieldnames;prev=rd.line_num
        for r in rd:
            yield r,name+'.tsv:'+str(prev+1);prev=rd.line_num
def anchor(k):
    if '#' not in k:return k
    page,heading=k.split('#',1);return page+'#'+re.sub(r'[^a-z0-9-]+','-',heading.lower()).strip('-')
def b_loc(k):
    prefix,sep,h=k.partition('#');mb='microbench/nvidia/B300/'
    filenames={'memory':'memory.md','async':'memory.md','scheduling':'warp-collectives.md','instruction-probes':'instructions.md','tensor-cores':'instructions.md'}
    if prefix in ('steady-state','runtime-environment'):return 'hardware/nvidia/B300_hardware_datasheet.md#'+h
    return mb+filenames.get(prefix,'instructions.md')+'#'+h
def norm_derive(a):
    return js([a[0],a[1],*sorted((a[i],a[i+1])for i in range(2,len(a)-1,2))])
def main():
    seen,nt=gather();exact={r['atom']:r for r in read('r06_a_exact')};assert seen==set(exact),(len(seen-set(exact)),len(set(exact)-seen))
    basenames=['r05_a_findings','r05_b_findings','r05_a_variants','r05_a_quantities','r05_b_quantities','r05_b_components','r05_a_support','r05_b_schemas','r05_b_cell_context','r05_a_pages','r05_b_page_sections','r06_a_supp_quantity','r06_a_supp_cell','r06_a_supp_topology','r06_a_page_sections','r06_b_corrections']
    fk={'r05_a_findings':'atom_id','r05_a_quantities':'atom_id','r05_a_variants':'atom_id','r05_a_pages':'page_id','r06_b_corrections':'主键'}
    sheets={};allref=defaultdict(list)
    for table in basenames:
        idx={}
        for r,l in indexed(table):
            k=r[fk.get(table,'atom' if table.startswith('r06_a_') else 'id')];idx.setdefault(k,(r,l))
            if not any(v.split(':',1)[0]==l.split(':',1)[0] for v in allref[k]):allref[k].append(l)
        sheets[table]=idx
    celltopic={r['family']:r['topic']for r in read('r05_b_family_coverage')}
    for k in exact:
        if k.startswith('c:'):nt[k].add(celltopic[k[2:].split('/')[0]])
    assert not any(len(nt[k])>1 for k in exact)
    # Native object subjects and three strictly certified cross-atom equivalences.
    coords=defaultdict(list)
    for k,r in exact.items():
        if '@'in r['citation']:coords[r['citation'].partition('@')[2]].append(k)
    merges={};relations=[]
    for r in read('r05_b_dead_cell_links'):
        k=r['deadpath_atom'];related=[h for h in coords[exact[k]['citation'].split('@',1)[1]] if h.startswith('c:compute_units_ext/')]
        assert len(related)<=1
        if related:merges[k]=(related[0],'负例判词及实测格共用同一完整物理源行')
        relations.append(['dead-cell',k,related[0] if related else '',exact[k]['citation'],'同一物理源行' if related else '只定位判词，尚未取得对应格 ID'])
    components=sheets['r06_a_supp_topology']
    for k,(v,l) in components.items():
        canon=v['canonical_node_or_edge']
        if k!=canon and canon in components and v['relationship']!='node':
            other=components[canon][0];assert all(v[x]==other[x]for x in ('subject','relationship','target'))
            merges[k]=(canon,'不同源行重复声明方向、关系、端点均相同的拓扑边')
            relations.append(['repeated-topology',k,canon,exact[k]['citation'],merges[k][1]])
    # Rerun R5's documented match criteria with every newly acquired scheduling configuration.
    raw=views.structure();m=defaultdict(dict)
    for x in read('r06_a_supp_metrics'):m[x['atom']][x['field']]=x['value']
    for x in read('r06_a_supp_cell'):
        if x['family'] not in ('grid_sched_raw','grid_sched'):continue
        k=x['atom'];line=int(x['citation'].rsplit(':',1)[1]);raw[(x['family'],line)]={'id':k,'citation':x['citation'],'axis':json.loads(x['conditions']),'numeric':m[k]}
    original_emit=views.emit
    def capture(name,header,data):
        out('sched_pairs',' '.join(header),data)
    try:
        views.emit=capture;views.raw_match(raw)
    finally:views.emit=original_emit
    for v in read('r06_a_sched_pairs'):
        k=v['source_id'];to=v['matched_processed_id']
        if to and ','not in to and v['mutually_confirmed_metric_pairs']:
            merges[k]=(to,'原始与整理格同配置、至少两个同值测项，现有格唯一匹配')
            relations.append(['sched-raw',k,to,v['citation'],v['mutually_confirmed_metric_pairs']])
    def body(k):
        kind=exact[k]['kind'];topic=next(iter(nt[k]),'');p=path_anchor(k,topic)
        order={'instr':['r05_a_variants'],'finding':['r05_b_findings','r05_a_findings'],'quantity':['r05_a_quantities','r05_a_support','r05_b_quantities','r06_a_supp_quantity'],'cell':['r05_b_cell_context','r06_a_supp_cell'],'component':['r05_b_components','r06_a_supp_topology'],'page':['r05_a_pages','r05_b_page_sections','r06_a_page_sections'],'schema':['r05_b_schemas']}.get(kind,['r05_a_support'])
        for f in order:
            if k not in sheets[f]:continue
            x,l=sheets[f][k]
            if f=='r05_b_findings':p=b_loc(x['target_anchor'])
            elif f=='r05_a_findings':p=x['proposed_page_anchor']
            elif f=='r05_a_quantities':p=x['anchor']
            elif f=='r05_a_support':p=x['target']
            elif f=='r05_a_variants':p=x['scope']
            elif f=='r05_b_cell_context':p=b_loc(x['target_anchor'])
            elif f=='r06_a_supp_cell':
                fam=x['family'];s={'compute_units_ext':'instruction-probes#units','grid_sched':'scheduling#grid','grid_sched_raw':'scheduling#grid','sched_issue':'scheduling#issue','async_occupancy_gpu_log':'runtime-environment#gpu-gates'};p=b_loc(s[fam])
            elif f=='r05_a_pages':p=x['proposed_anchor']
            if kind=='page' and 'nvjet-kernel-naming' in k:p='profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#kernel-name-decoding'
            if kind=='page' and 'tmem-lifecycle' in k:p='programming/ptx/b300-blockscaled-mma.md#tmem-lifecycle'
            if kind=='page' and 'reference_notes' in k:p='programming/ptx/b300-blockscaled-mma.md#reference-notes'
            if kind=='page' and 'compute/compute.md' in k:p='microbench/nvidia/B300/instructions.md#compute-method'
            if f=='r05_b_page_sections':p='microbench/nvidia/B300/memory.md#'+slug(k.rsplit('/',1)[1].replace('.md',''))
            return l,p
        raise KeyError(k)
    quantity_notes={r['atom']:l for r,l in indexed('r06_a_quantity_notes')}
    corr=dict(sheets['r06_b_corrections']);curvefix={r['R5开放投影']:(r,l) for r,l in indexed('r06_b_curves')}
    for k in ('f:tcgen05_alloc/M036','f:tcgen05_dealloc/M030'):corr[k]=corr['p:data/gap_spec_v2.md#T-5-E7']
    for k in ('d:compute_units_ext/f9baccad','d:compute_units_ext/c440793a'):
        if k in merges:corr[merges[k][0]]=corr[k]
    overlap={r['id']for r in read('r05_b_quantities')}&{r['atom_id']for r in read('r05_a_quantities')}
    for k in sorted(overlap):relations.append(['A-B-quantity',k,k,exact[k]['citation'],'相同原子在两轮表重现；字段明细各保留'])
    also=[]
    for k,x in exact.items():
        for i,(cit,v,u) in enumerate(json.loads(x['other_observations'])):
            role='该线性模型被实测两档形式取代；历史假设在此留轨' if k=='q:arch/droop_model.form' else '另源观察有独立条件；相同下标或数值不能证明测法相同'
            also.append([k,f'/also_measured/superseded/{i}',cit,js(v),u,x['citation'],role])
    out('also','atom pointer independent_citation projected_value independent_unit retained_citation role',also)
    subjects={}; basecontext={x['atom_id'] for x in read('r05_a_quantity_open')}
    rows=[]
    for k,x in sorted(exact.items()):
        own,p=body(k);main,why=merges.get(k,(k,''));mainloc,page=body(main)
        if main in corr:mainloc=corr[main][1];page=corr[main][0]['草拟主落点']
        if k in corr and main!=k:allref[k].append(corr[k][1])
        state=why or ('待复核自报；单列环境与复现，未晋级探针带' if k.startswith('pr:') else ('原投影缺轴或单位，另查 R6 A/B 同向格' if k in basecontext else '已精确回查；按记录的证据性质在主段转写'))
        if k in corr:state+='；用 B 的更正及指定条件'
        if k in ('f:tcgen05_dealloc/M030','f:tcgen05_alloc/M036'):allref[k].extend(l for r,l in indexed('r06_b_corrections') if r['主键'].startswith('p:data/gap_spec_v2'));state+='；按每个实际申请方核整 warp 配对释放及后续分配测试'
        if k=='f:tcgen05_mma/M105':allref[k].append(corr['f:tcgen05_shift/M034'][1])
        if k in quantity_notes:allref[k].append(quantity_notes[k]);mainloc=quantity_notes[k]
        if k in curvefix:
            v,mainloc=curvefix[k];allref[k].append(mainloc);state+='；R6 独立交叉判断 '+v['判定']
        if k in basecontext:allref[k].append('r06_a_partial_axes.tsv:'+str(2+[r['atom'] for r in read('r06_a_partial_axes')].index(k)))
        topics=next(iter(nt[k]),'待主题归属')
        subjects[k]=[k,x['kind'],topics,x['citation'],x['confidence'],state,main,mainloc,anchor(page),own,js(list(dict.fromkeys(allref[k])))]
        rows.append(subjects[k])
    out('routes','atom kind native_topic citation confidence state main_atom main_evidence target_page_anchor own_evidence reviewed_references',rows)
    # Source rows and projections are deliberately separate incidences. A true many-to-one
    # mapping keeps separate source observations even when the instruction verb merged them.
    fields=[];csv_to=defaultdict(list)
    for r,l in indexed('r05_a_fields'):
        k=r['atom_id'];p=r['pointer'];m=r['metric'];container=r['container'];versions=json.loads(exact[k]['metric_digests'])
        assert versions[container][m]==digest(r['projected_value_as_returned']),(k,p)
        for src in json.loads(r['matching_source_rows']):csv_to[src].append((k,p))
        fields.append(['instr-field',k+p,k,subjects[k][8],l,p,js(json.loads(r['matching_source_rows'])),r['disposition']])
    for r,l in indexed('r05_a_csv_facts'):
        src=r['source_line_key'];k=r['atom_id'];coverage=r['row_state']
        fields.append(['csv-row',src,k,subjects[k][8] if k else 'microbench/nvidia/B300/instructions.md#historical-csv-boundaries',l,js(csv_to[src]),r['carrier_get_id'],coverage])
    for name,kfield,field in [('r05_b_measurements','id','field'),('r06_a_supp_metrics','atom','field'),('r05_b_additional_measures','id','field'),('r05_b_counters','id','field'),('r05_b_quantity_also_measured','id','field'),('r05_a_also_measured','atom_id','pointer'),('r05_b_quantities','id','field'),('r05_a_pages','page_id','line'),('r05_b_page_routes','id','claim_line'),('r06_a_page_sections','atom','start'),('r05_b_occupancy_sweep','id','source_fields'),('r05_b_conditions_and_exceptions','id','source_fields'),('r05_b_transfer','id','source_line')]:
        for r,l in indexed(name):
            k=r[kfield];s=subjects[k];fields.append([name,k+' '+r[field],s[6],s[8],l,r[field],k,'数值、条件、来源行或章节视图；沿同键主行及更正解释'])
    for r,l in indexed('r04_a_attached_pending'):
        k=r['atom_id'];fields.append(['pending-attachment',r['variant']+' '+k,k,subjects[k][8],l,r['instr_json_pointer'],r['variant'],'附挂待复核；总数一次'])
    for r,l in indexed('r05_a_extra_routes'):
        k=r['id'];fields.append(['r5-extra-citation',k,k,subjects[k][8],l,r['first_visible_query'],k,'已显露的二次引文；按同一精确键归位'])
    deriv={}
    for name in ['r05_a_derived','r05_b_derived']:
        for r,l in indexed(name):
            a=json.loads(r['argv'])if 'argv'in r else shlex.split(r['query']);key=norm_derive(a);origin=deriv.setdefault(key,l)
            fields.append(['derive',key,origin,'hardware/nvidia/B300_hardware_datasheet.md#derived-limits',l,'/inputs /atoms_cited',r.get('input_atom_ids',r.get('atoms_cited','')),'同一请求引用一处；派生和实测分别计'])
    for r,l in indexed('r05_b_recipes'):fields.append(['recipe',r['task']+' step '+r['step'],r['task'],'programming/cuda-cpp/b300-mxfp4-gemm.md#measurement-queries',l,r['documented_commands'],r['locator'],'任务导航和核验命令'])
    for r,l in indexed('r04_b_recipes'):fields.append(['recipe-command',r['recipe']+' step '+r['step']+' '+r['public_command'],r['recipe'],'programming/cuda-cpp/b300-mxfp4-gemm.md#measurement-queries',l,r['public_command'],'r05_b_recipes.tsv','每步可能含多个正式请求；62 个命令的明细'])
    for r,l in indexed('r06_a_aggregates'):
        fam=r['family'];member=next(k for k in subjects if k.startswith('c:'+fam+'/'))
        fields.append(['aggregate',r['argv'],r['argv'],subjects[member][8],l,'/value /n_cells /total_matched',fam,r['interpretation']])
    for r,l in indexed('r05_b_metric_definitions'):
        fam=r['family'];member=next(k for k in subjects if k.startswith('c:'+fam+'/'))
        fields.append(['metric-definition',fam+' '+r['field_pattern'],fam,subjects[member][8],l,r['field_pattern'],r['unit'],r['role']])
    for r,l in indexed('r04_b_refs'):
        if r['type']!='source-coordinate':continue
        fields.append(['source-coordinate',r['key'],r['key'],'microbench/nvidia/B300/memory.md#measurement-sources',l,r['fields_or_replay'],r['locator_or_atoms'],'仅来源定位；该路径无原件读取授权'])
    out('observations','view observation main_atom_or_source target_page_anchor row_locator metric_pointer_or_command source_or_link disposition',fields)
    out('source_merges','relation observed_key canonical_or_observation citation criterion',relations)
    counts=Counter((s[2],s[1])for s in rows); native=read('r05_b_topic_routes'); groups=[]
    for x in native:
        topic,kind=x['native_topic'],x['kind'];tot=int(x['native_total']);v=counts[topic,kind];assert v<=tot
        groups.append([topic,kind,tot,v,tot-v,x['r5_count_or_assigned'],sum(s[1]==kind and s[2]=='待主题归属' for s in rows),'R6 实见及正式 get；未归主题者另列，不摊配'])
    out('topic_coverage','topic kind native certified_native still_without_native_ID r5_claim known_ids_without_native_topic_across_kind meaning',groups)
    fam=[]
    for x in read('r05_b_family_coverage'):
        key=x['family'];r5=int(x['reviewed']);now=sum(k.startswith('c:'+key+'/') for k in exact);tot=int(x['native_count'])
        fam.append([x['topic'],key,tot,x['r4_distinct'],r5,now-r5,now,tot-now,'cells c:'+key+'/', '正式接口所报差额由 ATH 维护者提供有界 ID 清单；R10 用已见精确格' if now<tot else '实见格已对齐'])
    out('cell_families','topic family native r4 r5 r6_new r6_seen unseen formal_query owner',fam)
    fam=[]
    for v in read('r04_a_shards'):
        f=v['shard'];fi=[x for x in read('r05_a_findings')if x['family']==f];ii=[x for x in read('r05_a_variants')if x['family']==f];ff=[x for x in read('r05_a_fields') if x['family']==f]
        assert len(fi)==int(v['F_get_rows']) and len(ii)==int(v['I_get_rows'])
        fam.append([f,v['page_id'],len(fi),len(ii),sum(r['container']=='measured'for r in ff),sum(r['container']=='verdict'for r in ff),v['visible_CSV_rows_by_source_family'],v['I_with_only_verdict'],v['I_blocked'],subjects[fi[0]['atom_id']][8]])
    out('instruction_families','family source_page distinct_findings distinct_i measured_fields verdict_fields csv_starts_by_origin only_verdict blocked proposed_anchor',fam)
    print('visible',len(rows),'observational incidences',len(fields),'derived request keys',len(deriv),'distinct alternate obs',len(also),flush=True)
if __name__=='__main__':main()
