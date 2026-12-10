from r15_a_common import *
from statistics import median
MODEL={x['coordinate']:x for x in tab('r12_a_model.tsv.gz')}
def models():
    from r15_a_refine import model_services,collapse_tensor
    packed=defaultdict(list);services=[]
    for r,x in rawrows('r10_b_model.tsv.gz'):
        fam=Path(x['family']).stem
        if fam=='instruction.service':services.append((r,x));continue
        c=x['conditions'].split(' | ');g=obj(c[0]);guards={a['axis']:a['value'] for a in g} if isinstance(g,list) and g and isinstance(g[0],dict) and 'axis' in g[0] else {}
        axes,dims=('','');geo=x['geometry'].split(' | ')
        if len(geo)==2 and isinstance(obj(geo[0]),list):axes,dims=obj(geo[0]),obj(geo[1])
        reg=MODEL[x['key']];role=reg['published_evidence']
        book='model-'+slug(fam);title='CycleScope · '+fam
        lab=x['operation'].partition('.root')[2].lstrip('/') or x['operation']; extra=compact(guards) or pretty(x['conditions'])
        origins=reg['source_ids'];src=ext(CY+'configs/mechanism_tree/blackwell/'+x['family'],Path(x['family']).name)
        if fam in ('tensor.pipe','tensor.completion') and guards:
            suf=slug(str(guards.get('umma_kind','other')))+'-cg'+str(guards.get('cta_group','x'))
            book+='-'+suf;title+=' · '+str(guards.get('umma_kind',''))+' / CTA group '+str(guards.get('cta_group',''))
        guides[book]=('先按模型分支选 kind、CTA group 和 A 的来源，再匹配列出的形状。pipe 表达管线准入间隔，completion 表达完成字段。源登记只到字段级时，同一曲线的每个点只作为发布模型值使用。零、占位符和未登记来源均按字段原级别保留。' if fam.startswith('tensor.') else '按操作、守卫条件和请求的字段查模型。constant 是本版固定值，离散点只在列明的坐标有值；依赖时延、发射成本和结构约定各归各自字段。')
        if isinstance(dims,list) and len(dims)==6 and axes[:3]==['tensor_m','tensor_n','tensor_k']:
            m,n,k,op,major,shift=dims
            row=(r['formal_anchor'],book,title,str(guards.get('a_src','')),m,k,op,major,shift,x['metric'],x['unit'],role,origins,src,extra)
            packed[row].append((n,x['value'],r))
        else:
            # Same condition/field value may apply to many distinct opcodes. Retain the exact set.
            cond=join([extra,('，'.join(str(k)+'='+compact(v) for k,v in zip(axes,dims)) if axes and dims else '')])
            row=(r['formal_anchor'],book,title,x['metric'],x['unit'],x['value'],role,origins,src,cond)
            packed[row].append((lab,r))
    model_services(services,MODEL)
    for row,seq in collapse_tensor(packed).items():
        a,book,title=row[:3]
        if len(row)==15:
            _,_,_,operand,m,k,op,major,shift,metric,u,role,origins,src,extra=row
            cols=('固定形状及操作','N → '+metric+'（'+(u or '原量纲')+'）','来源与解释')
            ordered=sorted(seq,key=lambda s:s[0]);data='，'.join(dict.fromkeys(f'{n}→{v}' for n,v,_ in ordered))
            vals=(md(f'A={operand}，M={m}，K={k}，{op}，(major, max_shift) ∈ {major}'),md(data),md(role)+' · '+src+' · '+md(origins))
            members=[r for n,v,r in ordered];cat='按 N 查发布模型'
        else:
            _,_,_,metric,u,value,role,origins,src,cond=row;conds=join([lab for lab,r in seq],'；')
            cols=('适用操作或分支','守卫和坐标','模型字段与值','字段证据')
            vals=(md(conds),md(cond),md(join([metric+' = '+value,u],' ')),md(role)+' · '+src+' · '+md(origins));members=[r for lab,r in seq];cat='模型参数'
        add(a,book,title,cat,cols,vals,members,identity=str(row),specific='模型字段、分支与所列离散坐标')
    from r15_a_refine import model_sources
    model_sources(MODEL)
def moral():
    from r15_a_refine import moral_tables
    moral_tables()
def observations():
    zs=rawrows('r10_b_h3_observations.tsv.gz')
    from r15_a_refine import gpu004_tables,peer_matrix
    gpu004_tables([(r,x) for r,x in zs if x['view'] in ('napkin_run','napkin_round','napkin_gemm_shape')]);peer_matrix([(r,x) for r,x in zs if x['view']=='nvbandwidth'])
    flash=defaultdict(list)
    for r,x in zs:
        a=r['formal_anchor'];v=x['view'];
        if v in ('moral_group','nvbandwidth','napkin_run','napkin_round','napkin_gemm_shape'):continue
        ref=cite(x['physical_source'],x['key']);op=x['operation']
        if v=='flash_record':
            path=x['metric'];m=re.match(r'(/(?:phase_profile/cells|budget_table/(?:api_instances/[^/]+|compiled/[^/]+)|[^/]+/[^/]+)/(?:\d+))(?:/(.*))?$',path)
            if m:root,key=m[1],m[2] or 'value'
            else:root,_,key=path.rpartition('/')
            flash[a,root].append((r,x,key));continue
        if v=='moral_scaling_power':
            cat='设备规模与持续工作';book='umma-power';title='隔离与全设备 UMMA 的算力、时钟及功耗';scope='按 active SM、work units、scale 和采集窗口配对各个物理量。'
        else:cat='实测与登记';book='cycle-'+slug(x['family']).replace('cyclescope-','');title='CycleScope · '+x['family'].removeprefix('CycleScope ');scope='原作者对本条件、操作和窗口报告的观察。以同次操作与计时器确定分母，模型的常量及结构回退另列。'
        guides.setdefault(book,scope)
        vals=(md(join([op,pretty(x['geometry']),pretty(x['working_set'])])),md(join([x['metric'],x['value'],x['unit']],' ')),md(join([pretty(x['clock_window']),pretty(x['conditions']),clean(x['role']),clean(x['interpretation'])])),ref)
        add(a,book,title,cat,('对象与配置','原统计量及值','计时、分母及证据','原件'),vals,[r],identity=x['id'])
    from r15_a_refine import flash_tables
    for (a,root),vs in flash.items():flash_tables(a,root,vs)
