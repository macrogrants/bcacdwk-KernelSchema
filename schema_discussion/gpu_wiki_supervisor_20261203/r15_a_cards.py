from r15_a_common import *
def quickunit(u):
    if u.startswith(('原字段无独立单位','原格无独立单位','原字段','∅','无独立','本行','文档')):return ''
    return u
def label(z):
    return {'architecture-comparison':'架构和指令形态','execution-limits':'执行资源与启动上限','identity':'芯片与实例身份','compute':'执行单元与算术精度','tensor-core':'矩阵计算与乘加','eight-gpu':'八卡系统','roofline':'计算访存比与脊点','roofline-model':'软件使用的 roofline 分母','library-capacity':'库按计算能力选用的容量','on-chip-memory':'片上存储','power-thermal':'功耗、稳态和温度','memory':'显存与带宽','instance-query':'实例设备查询','comparison':'原架构对照','synchronization':'同步与参与条件','numeric-behavior':'精度、数值转换与输入宽度','toolchain':'编译与采集版本','interconnect':'互联与方向','mig':'MIG 实例配置','occupancy':'驻留与资源分配','gpu-gates':'采集环境和同机干扰','clock-power':'时钟与功耗工况','shared-memory':'共享存储与 bank','array-limits':'数组与纹理资源上限'}.get(z,z.replace('software-target-presets-','软件预设 / ').replace('instance-','实例 / ').replace('-',' '))
def hardware():
    allrows=[(r,RAW[r['row_id']]) for r in REC if r['source_line'].startswith('r10_a_') and r['formal_anchor'].startswith(('hardware/','microbench/'))]
    from r15_a_refine import historic_group,identity_group,dev_aliases,eqnum,topology_graph,component_pages,preset_bundles
    dev=dev_aliases()
    sets=defaultdict(list);defer=[];hist=defaultdict(list);ident=defaultdict(list);graph=[];component_docs=[];presets=[]
    for r,x in allrows:
        fid=x['id'];a=r['formal_anchor'];frag=a.split('#')[1];cat=label(frag)
        # Metadata-only occurrences of the very same frozen line or record are references.
        same=r['primary_id'];isalias=(fid.startswith(('HIT-','CONST-')) and same in BY and same!=fid and (r['role'].startswith('合并') or x['action'].startswith('合并')))
        isdup=(fid.startswith('AKA-') and same.startswith('OLD-') and same in BY and x['action'].startswith('合并'))
        if (isalias or isdup) and BY[same]['formal_anchor'].startswith(('hardware/','microbench/')):
            defer.append((r,x,same));continue
        if fid.startswith('DEV-'):
            admitted=[(br,bx) for br,bx in dev.get(x['source_row'],[]) if x['field']==bx['metric'] and eqnum(x['source_value'],bx['value']) and (quickunit(x['original_unit'])==quickunit(bx['unit']))]
            if len(admitted)==1:
                rr,y=admitted[0];ad=routes[rr['row_id']][0];track(r,ad,x['field']+'='+x['source_value'],'相同原始测量行、字段、数值与单位；按同一原卡的实验设置读取');nav[a].add((ad.split('#')[0],'原作者同一工况','原机实测',ad.split('#')[1]));continue
        if fid.startswith(('OLD-','NOTE-')) and ' col ' in x['source_coordinate']:
            hist[(a,x['source_coordinate'].split(' col ')[0],r['original_label'])].append((r,x));continue
        if fid.startswith('AKA-') and '#/identity/' in x['source_coordinate']:
            blob=x['source_coordinate'].split('.json:')[0]+'.json'
            ident[(a,blob)].append((r,x));continue
        if 'software-target-presets-' in frag and fid.startswith('MODEL-'):
            presets.append((r,x));continue
        src=x['source_coordinate'];key=re.match(r'b300kb://([^@ ]+)',src);k=key[1] if key else ''
        field=x['field'];value=x['source_value'];u=quickunit(x['original_unit']);cond=x['conditions'];who=r['original_label']
        if k.startswith(('c:','q:','i:','f:')) and k in ids_by_uid and bool(ids_by_uid[k]):
            # Original A projection has sometimes a second scale/gate. Merge only if field/value match.
            others=[(RAW[y],ad) for y,(ad,_,_) in field_account.get(k,[]) if (RAW[y].get('metric','').lstrip('/')==field.lstrip('/') or (k.startswith('q:') and ((RAW[y].get('operation')+' '+RAW[y].get('metric',''))==field or (RAW[y].get('metric')=='/value' and RAW[y].get('operation')==field)))) and RAW[y].get('value')==value]
            if others:
                ad=others[0][1];track(r,ad,field+'='+value,'同一 ATH 原键及同名同值原字段');nav[a].add((ad.split('#')[0],'对应工况的测量字段','回源',ad.split('#')[1]));continue
        if k.startswith('n:'):graph.append((r,x));continue
        if k.startswith('p:data/arch/layer2_components/'):component_docs.append((r,x));continue
        if k.startswith('c:') and x['field'].startswith('环境门禁'):
            others=[(row_y,ad) for row_y,(ad,_,_) in field_account.get(k,[]) if RAW[row_y].get('view')=='case']
            if len(others)==1:
                row_y,ad=others[0]
                match=RAW[row_y]['conditions'];srcgate=obj(match.split(' | ')[0])
                origgate=srcgate.get('environment_gate',{}) if isinstance(srcgate,dict) else {}
                source_assert=x['source_value'].split('=',1)[-1].lower()
                if source_assert==str(origgate.get('clean','原格未给')).lower():
                    track(r,ad,'同一 GPU log / 环境门禁 '+x['source_value'],'同一个正式采集格；clean 的值或原格未给状态已列在该格');nav[a].add((ad.split('#')[0],'采集环境门禁','原采集的门禁',ad.split('#')[1]));continue
        if fid=='PCI-CASE':value=r['supported_statement_or_reason'];cond='原案例五次 capture；PCI 产品映射仅回授权原包核对';u=''
        if fid.startswith('ENV-CASE'):cond='历史 MXFP4 测量环境；原显示名 NVIDIA L20D'
        if fid.startswith('HIT-') and value.startswith('条件或关系'):
            if same in BY and same!=fid and BY[same]['formal_anchor'].startswith(('hardware/','microbench/')):defer.append((r,x,same));continue
        if fid.startswith('ATH-') and (k.startswith('p:') or x['field'].endswith('.md')):value=clean(x['reader_use']);cond=join([who,cond]);u=''
        if fid.startswith('OLD-') or fid.startswith('NOTE-'):who+='（固定历史资料，依原列）'
        if fid.startswith('OLD-') and r['r12_decisions']:
            cond=join([cond,clean(x['reader_use'])])
            if 'HISTORY-RIDGE' in r['r12_decisions']:u='FLOP/byte'
            if fid.startswith('OLD-b300') and 'ATH-PEAK' in r['r12_decisions']:cond+='；历史峰值口径，厂商当前单卡列见本页计算节'
        if fid.startswith(('HIT-','SUP-','MODEL-','CONST-')):who+='（库或项目条件）'
        evidence=x['evidence'];ct=join([who,pretty(cond)],'；')
        if fid.startswith('MOR-') and not fid.startswith('MOR-SCALE'):
            ct='Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。'+(' '+clean(cond) if ('采集' not in cond and len(cond)<95) else '')
        vals=(md(field),md(pretty(value)+(' '+u if u and not str(value).rstrip().lower().endswith(u.lower()) else '')),md(ct),cite(src,k,fid))
        book=''
        if fid.startswith('ATH-'):category='ATH 原授权实例与模型'
        elif fid.startswith(('OLD-','NOTE-','AKA-','ARCH-')):category='固定历史资料的原卡与字段'
        elif fid.startswith(('MOR-','NAP-','CYCLE-','FLASH-','ENV-')):category='采集实例或工作负载'
        elif fid.startswith(('SUP-','HIT-','CONST-','MODEL-')):category='固定软件选型或实现条件'
        else:category=clean(evidence)
        cols=('参数或技术问题','值与原单位','适用范围','证据')
        # Identical identity+field/value/units/reference get one body statement.
        sets[(a,book,cat,category,cols,vals)].append((r,x))
    historic_group(hist);identity_group(ident);topology_graph(graph);component_pages(component_docs);preset_bundles(presets)
    for key,rows2 in sets.items():
        a,book,cat,category,cols,vals=key
        add(a,book,cat,category,cols,vals,[r for r,x in rows2],identity=str(key))
    for i in range(4):
        for r,x,k in list(defer):
            if k in routes:
                ad=routes[k][0];track(r,ad,x['field']+' ↔ '+RAW[k].get('field',k),'同源派生索引；以固定原字段、原卡和具名主行回查');nav[r['formal_anchor']].add((ad.split('#')[0],'原件所指的字段','同源字段',ad.split('#')[1]));defer.remove((r,x,k))
    for r,x,k in defer:
        adr=add(r['formal_anchor'],'','原卡与软件条件','条件',('字段','观察与范围','源'),(md(x['field']),md(join([x['source_value'],x['reader_use'],x['conditions']])),cite(x['source_coordinate'])),[r],identity=x['id'])
def h1():
    cases=defaultdict(list)
    for r,x in rawrows('r10_b_h1.tsv.gz'):
        a=r['formal_anchor'];v=x['view'];op=x['operation'];k=x['key'];m=x['metric'];val=x['value'];who=r['original_label']
        if 'paper' in v or 'paragraph_readout' in v:
            coords=re.search(r'tr=([^ ]+)',x['physical_source']);group=x['physical_source'].split(' td=')[0]
            if v=='h1_paper_cell':
                cases[(a,group,x['version'],x['family'])].append((r,x));continue
            src=cite(x['physical_source']);cat='作者实验方法与正文观察'
        else:src=cite(x['physical_source']);cat='固定实验或项目说明'
        fname=label(a.split('#')[1]);cols=('原操作、字段或问题','数值、原单位或判断','原卡、方法及输入','原件')
        vals=(md(op or m),md(join([m if m!=op else '',val,x['unit']],' ')),md(join([who,x['clock_window'],pretty(x['conditions']),x['role']])),src)
        add(a,'',fname,cat,cols,vals,[r],identity=r['row_id'])
    for (a,co,ver,fam),rx in cases.items():
        cells={};win=[]
        for r,x in rx:
            k=x['metric'];value=x['value'];u=x['unit'];role=r['role']
            if fam=='S5.T6' and ver=='2507.10789v2' and k in ('Blackwell','Hopper'):
                u='W';win=['§V.C 的功耗。'+x['conditions'].split('；')[0]]
            else:win.append(x['conditions'])
            if not value and k==fam:continue
            cells[k]=value+(' '+u if u and value not in ('n/a','—','') else '')
        r,x=rx[0];vals=(md(join([fam,x['version'],r['original_label']])),md('；'.join(k+' = '+v for k,v in cells.items()) or ('作者原格未给数值。'+x['operation'])),md(join(win)),cite(co))
        add(a,'',label(a.split('#')[1]),'Aaron Jarmusch 等论文的固定行',('版本与原卡','字段与结果','原操作数及条件','署名来源，CC BY 4.0'),vals,[r for r,x in rx],identity=co+a)
def prepare_account():
    global field_account
    field_account=defaultdict(list)
    for y,rr in routes.items():
        k=RAW[y].get('key');field_account[k].append((y,rr))
