"""可见 KB 身份、字段、窗口和更正。权限沿批准的读者及单项回引。"""
import re
from collections import defaultdict
from r10_b_common import *
ROUTES=by('r06_a_routes','atom')
CORR=by('r06_b_corrections','主键')
CURVES=by('r06_b_curves','R5开放投影')
WINDOWS=by('r08_a_windows','id')
PRIMARY=by('r09_a_primary','primary_id')
RIGHT='ATH-task：已授权受众可写自述、选定读数/条件、键/源行；不随 Wiki 发布讨论表、原表或日志。'
CASE_ROWS={}
VAR=by('r05_a_variants','atom_id')
INFO=by('r09_a_variants','ATH_key')
TRANSFER=by('r09_a_memory','H2_key')
FIELDSRC=defaultdict(list)
FIND=by('r05_a_findings','atom_id')
extra=by('r05_b_conditions_and_exceptions','id')
MEMF=by('r05_b_findings','id')

def clip(k,key):
    return (PRIMARY[k][key] if k in PRIMARY else '')

def overrides(a):
    if a in {'i:redux.sync.max.f32/merged','f:warp_reduction/M030'}:return W+'credux-max-f32'
    if a in {'c:nvlink_p2p/105a39bd','c:nvlink_p2p/a7903131'}:return M+'local-peer-tma'
    return ROUTES[a]['target_page_anchor'] if a in ROUTES else I+'csv-boundaries'

def correction(a):
    rr=CORR.get(a)
    links=[]
    if a in {'f:tcgen05_shift/M034','f:tcgen05_shift/M035','f:tcgen05_mma/M105','i:tcgen05.mma.ashift/merged'}:links.append('ashift')
    if a in {'f:tcgen05_alloc/M036','f:tcgen05_dealloc/M030','f:tcgen05_dealloc/M031','f:tcgen05_relinquish/M044','i:tcgen05.alloc.cta_group::2/merged'}:links.append('tmem')
    if a in {'d:compute_units_ext/f9baccad','c:compute_units_ext/862ec067','d:compute_units_ext/c440793a','c:compute_units_ext/b2127ce2'}:links.append('dfma')
    if a.startswith('q:arch/issue_cost.tma_load.') or a.startswith('q:arch/issue_cost.bulk_load.'):links.append('issue')
    if a.startswith('u:') and re.search('PR0(17|18|27|28|29|30|38)',a,re.I):links.append('readback')
    return join(rr and join(rr['H4 唯一主结论'],rr['条件、限制与待办'],rr['ref']),
                *[join(clip(k,'主行值或判断'),clip(k,'证据性质与适用界限'),PRIMARY[k]['ref']) for k in links])

def h(part,r,a,**kw):
    rt=ROUTES.get(a,{})
    default=dict(family=rt.get('native_topic',''),key=a,operation=a.split(':',1)[-1],
                 physical_source=rt.get('citation',a),version=ATH,original_device='B300KB；本字段原机未单列',
                 anchor=overrides(a),rights=RIGHT,disposition='授权任务内自写',primary=rt.get('main_atom',a))
    rec=default|kw
    rec['interpretation']=join(correction(a),rec.get('interpretation'))
    return add(part,r['ref'],**rec)

def source_methods(r):
    seen=[]
    for k in decode(r['corroborating_finding_ids']):
        if k in FIND:
            f=FIND[k]
            seen.append(join(k, f['reported_method_or_test_id'], MEMF.get(k,{}).get('engineering_result') or f['condition_result']))
    return '各独立旁证的测法和结果 '+join(*seen) if seen else ''

def instruction():
    for r in rows('r05_a_csv_facts'):
        a=r['atom_id'];state=r['row_state'];key=r['source_line_key']
        fields=VAR.get(a,{})
        if not a:
            h('instruction',r,key,view='historical_csv',key=key,physical_source=key,metric='原表缺行首',
              evidence='未显示',role='历史行边界',disposition='待原件',interpretation='不按相邻序号恢复助记符或值；旁证见 r06_b_boundaries.tsv。')
            continue
        FIELDSRC[(a,r['metric'])].append(r)
        method=r['source_method'];scope=r['measure_scope']
        if a=='i:redux.sync.max.f32/merged':
            method='clock64；单 warp 1×32，依赖链，重复取最小；f:warp_reduction/M030'
            scope='依赖链'
        notes=source_methods(r)
        method=join(method,notes)
        label=join(fields['classification'],r['row_state'],'CSV 原证据标记 '+r['evidence_status'])
        h('instruction',r,a,view='historical_csv',family=r['row_family'],operation=r['op'],sass=r['sass'],
          original_device='NVIDIA B300（四表平台 README:3）',target='sm_103a',version=ATH+'；平台 CUDA 13.2',
          physical_source=key,role=join(r['measurement_role'],scope),evidence=label,
          metric=r['metric'],value=r['original_value'],unit=r['original_unit'],unit_basis='历史 CSV 原列',
          clock_window=method,conditions=join(r['operand_kind'],r['scope_inputs'],r['row_condition']),
          interpretation=join(r['finding_citations'],r['family_reported_methods'] and '族方法线索 '+r['family_reported_methods']),
          primary='CSV '+key)
    for a,r in VAR.items():
        v=INFO[a]
        h('instruction',r,a,view='variant',family=r['family'],operation=r['formal_opcode_or_probe'],sass=r['recorded_opcode_sass'],
          evidence=r['classification'],role='指令身份；字段在 projection，历史观测在 historical_csv',
          original_device='NVIDIA B300（四表平台 README:3）',target='sm_103a',version=ATH+'；平台 CUDA 13.2',
          conditions=join(r['recorded_operand_kind'],r['summary']),metric='可见字段',value=join(r['measured_metrics'],r['verdict_keys']),
          interpretation=join(v['H4_decision'],v['precise_R8_instance_or_condition'],v['V13.1.115_RC_and_records'],
                              v['selected_103a_PC_if_verdict'],v['independent_observation_and_qualification_if_verdict'],v['pending_keys'],v['ref']))
    for r in rows('r05_a_fields'):
        a=r['atom_id'];v=VAR[a];srcs=decode(r['matching_source_rows'])
        s=[x for x in FIELDSRC[(a,r['metric'])] if x['source_line_key'] in srcs]
        win=join(*[join(x['source_method'],source_methods(x)) for x in s]) or r['row_methods']
        if a=='i:redux.sync.max.f32/merged':win='单 warp 1×32；clock64 依赖链，重复取最小；f:warp_reduction/M030'
        refs=join(*[q['finding_citations'] for q in s])
        h('instruction',r,a,view='projection',family=v['family'],operation=v['formal_opcode_or_probe'],sass=v['recorded_opcode_sass'],
          target='sm_103a',original_device='NVIDIA B300（四表平台 README:3）', version=ATH+'；平台 CUDA 13.2',
          evidence='KB '+r['container']+' 字段；'+v['classification'],role=join(r['container'],*[x['measure_scope'] for x in s]),
          metric=r['pointer'],value=r['projected_value_as_returned'],unit=join(*decode(r['row_units'])) or r['unit_in_atom_projection'],
          unit_basis='CSV 匹配行原单位' if srcs else '仅原子投影；缺可认的匹配历史行',
          clock_window=win,conditions=join(v['recorded_operand_kind'],r['conditions']),
          interpretation=join(r['alternative_finding_citations'],refs,r['source_field_without_matching_csv_row'],INFO[a]['ref']),
          physical_source=join(r['atom_citation']+'#'+r['pointer'],*srcs),primary=join(*['CSV '+q for q in srcs]) or a+'#'+r['pointer'])
    for a,r in FIND.items():
        b=MEMF.get(a,{})
        h('finding',r,a,view='finding',family=r['family'],operation=r['family'],evidence=join(r['confidence_as_returned'],b.get('role')),
          role=r['chain_scope'],metric=r['finding_no'],clock_window=join(b.get('measured_via'),r['evidence_method'],r['reported_method_or_test_id']),
          original_device=b.get('hardware_scope_or_explicit_targets') or 'B300KB 族页范围；变体见本项',
          conditions=join(r['conditions_and_granularity'],b.get('condition_tokens_in_claim')),value=b.get('engineering_result') or r['condition_result'],
          interpretation=join(b.get('counter_evidence'),b.get('overturns'),r['linked_scope_or_counteratoms'],r['condition_source_keys']))

def cellrows():
    defs={(r['family'],r['field_pattern']):r for r in rows('r05_b_metric_definitions')}
    for fn in ['r05_b_cell_context','r06_a_supp_cell']:
        for r in rows(fn):
            a=r.get('id') or r['atom']; fam=r['family']; t=TRANSFER.get(a,{})
            cond=decode(r.get('conditions_by_field') or r.get('conditions') or '{}')
            env=decode(r.get('row_provenance_fields') or r.get('methods') or '{}')
            impl=decode(r.get('implementation_or_verdict') or r.get('qualifier_fields') or '{}')
            scope=join(cond.get('U6_dep_shape'),cond.get('D5_pattern'),cond.get('G4_form'),cond.get('A3_prober'))
            geom={k:v for k,v in cond.items() if k in {'D9_conc','U5_conc','A4_scale','G2_ncta','block','nCTA','occ','slots','cluster','n_on_issuer_sched','S2_victim_warps','S1_issuer_warp','occ_cta_per_sm'}}
            level=join(cond.get('D1_pair'),cond.get('D8_resid'),cond.get('D10_dir'),cond.get('D7_hint'),cond.get('A2_resource_probed'))
            if a=='c:nvlink_p2p/105a39bd':level='local DRAM → CTA SMEM；原 D8=peer-DRAM 与 D1/mode=tmalocal/peer=0 冲突'
            qualifiers=join(impl,extra.get(a,{}).get('reported_qualification'))
            # The old labels on the rejected DFMA cases cite an arithmetically false cause.
            if a in {'c:compute_units_ext/862ec067','c:compute_units_ext/b2127ce2'}:qualifiers='原 launch 失败，原因判断见 R7 分配模型及 R9 主行'
            envnotes={k:v for k,v in env.items() if k not in {'correctness','confidence','dataset','series_or_schema_environment'}}
            op=cond.get('D2_instr') or cond.get('U2_instr') or cond.get('A1_tested_instr') or cond.get('probe') or cond.get('victim_kind') or fam
            device=join(t.get('original_device') or env.get('dataset') or 'B300KB 系列范围',env.get('page_gpu'),env.get('series_or_schema_environment'), ('GPU'+str(env['gpu'])) if 'gpu' in env else '',env.get('GPU'))
            args=dict(family=fam,operation=op,sass=join(impl.get('m8_sass/static/opcodes'),impl.get('m8_sass/target_opcode'),impl.get('m8_sass/tested')),
                      original_device=device,evidence=r.get('evidence') or r['coverage_role'],role=scope,
                      clock_window=join(env.get('clock'),env.get('method'),env.get('run'),env.get('reps')),
                      target='sm_103a（系列范围）',geometry=geom or t.get('concurrency'),working_set=cond.get('D4_shape') or '',
                      access=level,conditions=join({k:v for k,v in cond.items() if k not in {'D1_pair','D2_instr','D4_shape','D8_resid','D10_dir','D7_hint','A5_delta_sweep_cyc'} and k not in geom},envnotes),
                      interpretation=join(qualifiers,t.get('why_joint_or_separate'),t.get('other_source_to_compare')),
                      anchor=overrides(a) if a not in TRANSFER or 'local-peer' in overrides(a) else t['anchor'])
            h('cases',r,a,view='case',metric='原格工况',**args)
            CASE_ROWS[a]=args
            for p in decode(r.get('explicit_null_pointers') or r.get('null_fields') or '[]'):
                h('cell_fields',r,a,**(args|dict(view='explicit_null',metric=p,value='null',evidence='显式空值；'+args['evidence'],disposition='写缺项/可用条件')))
    for fn,view in [('r05_b_measurements','measurement'),('r06_a_supp_metrics','measurement_r6'),('r05_b_additional_measures','additional_measure'),('r05_b_counters','counter')]:
        for r in rows(fn):
            a=r.get('id') or r['atom']; args=CASE_ROWS[a]; fam=args['family'];p=r['field'];unit=r.get('original_unit_or_field_semantics') or r.get('original_unit') or r.get('measure')
            d=defs.get((fam,re.sub(r'/\d+(?=/|$)','/[i]',p)),defs.get((fam,p),{}))
            basis='原字段含义/单位释义；R5/R6 单位词典' if view!='additional_measure' else '原标记'
            if a=='c:mma_shape_ext/35988d47' and p.startswith('/m_slope_points/'):
                unit='cyc / 增发一条 MMA';basis='R6 更正原 R5 推断的 R (fit point)；差分点'
            role=join(d.get('role'),r.get('scope'),args['role'])
            if view=='counter':role='静态/动态诊断计数；'+r['interpretation']
            support='注明分子、目标及实测性质' if view!='counter' else '核查循环与执行'
            if 'dram_saving' in p:support='按收件 CTA 数折算；硬件 DRAM 字节需计数器';role='流量模型'
            if '/m_slope_points/' in p and a=='c:mma_shape_ext/35988d47':role='小 burst 一阶差分'
            h('cell_fields',r,a,**(args|dict(view=view,metric=p,value=r['value'],unit=unit,unit_basis=basis,role=role,
                      interpretation=join(args['interpretation'],d.get('interpretation'),support),primary=ROUTES[a]['main_atom']+'#'+p)))
    for r in rows('r10_b_sweep_points'):
        a=r['atom']; args=CASE_ROWS[a]
        h('cell_fields',r,a,**(args|dict(view='sweep_point',metric='/curve/'+r['index']+'/probe_cyc',value=r['probe_cyc'],unit='cyc',
           unit_basis='原字段 probe_cyc',role='时间错位探针读数',conditions=join(args['conditions'],'dch='+r['dch'],'delta_cyc='+r['delta_cyc']),
           primary=a+'#/curve/'+r['index'])))

def quantities():
    other=defaultdict(list)
    for r in rows('r05_b_quantities'):other[r['id']].append(r)
    aq=by('r05_a_quantities','atom_id');sup=by('r06_a_supp_quantity','atom');notes=by('r06_a_quantity_notes','atom')
    parent=by('r06_a_curve_points','atom');misc=by('r05_a_support','id')
    for a,rt in ROUTES.items():
        if rt['kind']!='quantity':continue
        ar=aq.get(a,{});sr=sup.get(a,{});cr=CURVES.get(a,{});p=parent.get(a,{})
        # Some per-ID B views share A's scalar. Retain B's named axis and method as support.
        rr=([ar] if ar else other.get(a)) or [sr or misc[a]]
        for r in rr:
            if ar:
                val=ar['value'];orig='' if ar['explicit_unit']=='未给' else ar['explicit_unit']; hint=ar['unit_named_in_field_only']
                evidence=ar['physical_quantity'];role=ar['disposition'];window=ar['method_conditions']
                geom=join(ar['structured_conditions_from_source'],ar['probe_parameters_in_record'],ar['probe_parameters_in_provenance'])
                board=join(*decode(ar['scope_device_labels_in_provenance']))
            elif a in other:
                val=r['value_or_semantics'];orig=r['unit'];hint=r['unit_basis'];evidence=r['evidence_class'];role=r['presence']
                geom=r['source_conditions'];window=r['environment_and_method'];board=''
            elif sr:
                val=sr['factual_value'];orig=sr['original_unit'];hint='';evidence=sr['confidence'];role=sr['value_presence']
                geom=sr['scope_signals'];window=sr['method_signals'];board=''
                if 'text_chars' in val:val=notes.get(a,{}).get('使用时的技术含义','文字定义，按键回显')
            else:
                val=r['value_or_structured_relation'];orig=r['unit'];hint='';evidence='软件约定/量';role='默认量'
                window=r['method'];geom=r['probe_conditions'];board=''
            if a.startswith('q:xarch/'):board=a.split('/')[1]+'（原命名空间）'
            conf=rt['confidence']
            state=join(conf,evidence)
            if not val or val in {'null','None','无单一 value'} or role in {'absent','missing value'}:state='无单标量；'+state
            if conf in {'unknown','reference-derived','vendor-spec','blocked','proxy'}:state+='；须按原证据身份使用'
            if a.startswith(('q:code/','q:xarch/')):state+='；代码/跨架构表'
            if '占位' in evidence:state='占位；'+state
            basis='独立 unit 字段' if orig else join('原字段未单列',hint and '字段名线索 '+hint)
            if a in other and not ar:basis=r['unit_basis']
            if p and not orig:orig=p['parent_unit'];basis='具名父项单位；原子未单列'
            if a.endswith('bulk_load.default.completion_latency_cyc'):
                orig='GB/s';basis='按 provenance 的原量；命名 completion_latency_cyc 是占位'
            alt=join(cr.get('具名工况'),cr.get('可写单位与分母'),cr.get('判定'),cr.get('事实主键'),cr.get('条件与边界'),cr.get('ref'))
            h('quantity',r,a,view='quantity',evidence=state,role=role,
              original_device=board or 'B300KB 所收条目；型号按本条源作用域',
              operation=a.partition('/')[2],metric=r.get('field','/value'),value=val,unit=orig,unit_basis=basis,
              geometry=join(geom,p.get('axis')),clock_window=window,
              conditions=join(p.get('parent_citation'),ar and join(*[x['source_conditions'] for x in other[a]])),
              interpretation=join(alt,ar.get('method_conditions'),notes.get(a,{}).get('使用时的技术含义')))
    older=by('r05_a_also_measured','atom_id')
    for r in rows('r06_a_also'):
        a=r['atom']; ar=older.get(a,{})
        h('quantity',r,a,view='alternate_source',role=r['role'],evidence=ar.get('confidence','旧模型假设'),metric=r['pointer'],
          value=r['projected_value'],unit=r['independent_unit'],physical_source=r['independent_citation'],
          conditions=join(ar.get('probe_parameters'),ar.get('evidence_relation')),interpretation=r['retained_citation'],primary=r['independent_citation'])
    for r in rows('r05_b_derived'):
        q=r['query'];h('quantity',r,q,view='derive',operation=q,role='派生接口',metric=r['quantity'],value=r['value'],unit=r['unit'],
          evidence='计算/存储上限',physical_source=join(q,r['atoms_cited']),conditions=r['inputs_and_source'],interpretation=r['formula'],access=r['level'],anchor=M+'bandwidth-model')
    for r in rows('r05_a_derived'):
        q=' '.join(decode(r['argv']));fields=decode(r['result_and_input_pointers'])
        vals={k:v for k,v in fields.items() if not k.startswith('/inputs/') and not any(k.endswith(x) for x in ('/from','/source','/confidence','/unit')) and isinstance(v,(int,float)) and not isinstance(v,bool)}
        h('quantity',r,q,view='derive_request',operation=q,role='派生接口',metric=r['quantity'] or 'list',value=vals,evidence=r['state'],
          physical_source=join(q,r['input_atom_ids']),conditions=join(r['precision'],r['cap_reductions']),interpretation=r['summary'],anchor=I+'mma-operand-supply')
    for r in rows('r06_a_aggregates'):
        key=r['argv'];h('quantity',r,key,view='family_aggregate',operation=r['family'],family=r['family'],metric=r['metric'],
           physical_source=ATH+' '+key,value=r['value'],role='族聚合',evidence=r['response'],
           conditions=join('numeric_count='+r['n_numeric_family'],'total_matches='+r['total_matched'],'bounded_showing='+r['bounded_showing']),
           interpretation=r['interpretation'],anchor=I+'aggregate-method')

def support():
    for r in rows('r05_a_support'):
        a=r['id']
        if a.startswith('q:'):continue
        st=r['kind'];role='待复核上报' if st=='pending' else '独立负例或其同源格' if st=='deadpath' else '方法/导航'
        h('support',r,a,view=st,metric=st,evidence=join(role,r['confidence']),role=role,
           value=r['selfwritten'],conditions=join(r['probe_conditions'],r['qualifier'],r['hardware_conditions_intended_scope']),original_device=r['reported_hw_terms'] or 'B300KB 对应原件',
           clock_window=r['method'],interpretation=join(r['value_or_structured_relation'],r['source_related_ids']),
           disposition='写原环境及复核状态' if st=='pending' else '并入相应技术段')
    for r in rows('r05_a_pages'):
        if r['state'] not in {'语义实取','条件/纠正/局限实取','含条件的章节定位'}:continue
        a=r['page_id'];h('support',r,a,view='family_method_line',family=r['family'],metric=r['line'],role=r['state'],evidence='族页自述/方法',
          physical_source=r['source'],value=r['technical_summary'],conditions=join(r['tools_targets_in_line'],r['source_numeric_conditions']),
          interpretation=r['related_marker_ids'],anchor=r['proposed_anchor'])
    for r in rows('r05_b_page_sections'):
        a=r['id'];h('support',r,a,view='memory_section',metric=r['claim_start']+'-'+r['claim_end'],role=r['evidence_class'],
          evidence='原页可见段',physical_source=r['source_coordinate'],value=r['engineering_fact'])
    for r in rows('r05_b_schemas'):
        h('support',r,r['id'],view='schema',metric=r['field'],role='工况模式定义',evidence='方法',value=r['interpretation'])
    for r in rows('r06_a_page_sections'):
        a=r['atom'];h('support',r,a,view='section_locator',metric=r['start']+'-'+r['end'],role='段定位，数值按该段事实获取',
            evidence='段主题与行号',physical_source=ROUTES[a]['citation']+' /claim '+r['start']+'-'+r['end'],
            conditions=join(r['mentioned_units'],r['numeric_lines']),interpretation=r['evidence_purpose'],disposition='并入同窗原子；新增陈述须回该段')
    for r in rows('r06_b_corrections'):
        a=r['主键'];h('support',r,a,view='scope_correction',metric='修订',value=r['H4 唯一主结论'],role='更正',
          evidence='已复查来源；后续版本另列',physical_source=r['复核入口'],interpretation=r['条件、限制与待办'],anchor=r['草拟主落点'])
    for r in rows('r06_b_boundaries'):
        k=r['原表']+':'+r['原行'];h('support',r,k,view='csv_gap',metric=k,role='独立旁证；原位置仍部分/缺失',value=r['可独立引用'],
          physical_source=r['证事实取坐标'],evidence=r['原表可见界限'],conditions=r['精确指令键'],anchor=I+'csv-boundaries',disposition='写已有旁证，原行待取')

def build():
    instruction();cellrows();quantities();support()
