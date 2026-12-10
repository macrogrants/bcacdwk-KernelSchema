from r15_a_common import *
from r15_a_cards import label
from r15_a_ath_pages import VAR
def interpret():
    cases=tab('r12_a_decisions.tsv')
    for rr in tab('r06_b_curves.tsv'):
        k=rr['R5开放投影'];is_mem='tma' in k or 'tmem_ld' in k or 'smem_ld' in k
        a=BM+'#tma-issue' if is_mem else BI+'#mma-issue'
        if 'tmem_ld' in k:a=BM+'#tmem-load-issue'
        add(a,'calibrated-sweep-points','扫描曲线上的单点怎样归入实际工况','数组下标、窗口与精确配对',('给定工况及原索引','本索引的读数和计量身份','对应测量与边界'),(md(rr['具名工况'])+' · '+code('get '+k),md(rr['核得值']+' · '+rr['可写单位与分母']),md(rr['判定']+'。'+rr['条件与边界'])+' · '+' · '.join(code('get '+v) for v in rr['事实主键'].split(','))),identity=k)
    for x in tab('r09_a_partial34.tsv'):
        v=next(v for v in VAR.values() if v['original_mnemonic']==x['H2_variant'])
        title=v['original_mnemonic']+' 的近邻证据';a=v['anchor']
        add(a,'opcode-'+slug(v['family']),title,'独立实现或原件的适用边界',('变体','邻近测法与未测部分','回源'),(code(v['original_mnemonic']),md(clean(x['independent_evidence_and_remaining_gap'])),code(x['neighbor_or_source_coordinate'])+' · '+code('get '+v['variant'])),identity=v['variant'])

    for x in cases:
        a=x['main_anchor'];slugid=x['id']
        if not a.startswith(('hardware/','microbench/')) or slugid in ('ATH-UID','RIGHTS'):continue
        text=x['reader_text'];scope=x['scope_or_missing']
        if slugid=='SKU-CASE':scope='受众限原授权范围。实际报告缺部署方的 OEM 对照；公开 Moral 实例三项均匹配 SXM6 AC。'
        if slugid=='PAPER-WATTS':scope='原表的输入格式与功耗列分别列于表 VI，§V.C 将 FP4、FP6、FP8 的该项数值解释为 W。'
        text=clean(text);scope=clean(scope)
        if slugid in ('CACHE-OTHER','CREDUX','TMEM-OWNER','TMA-LOCAL','TMA-CONTRACT','TMA-ISSUE','TMA-WINDOWS','MMA-WINDOW','TMEM-LD'):pass
        minor[a].append((text,scope,'reading-'+slug(slugid)))
    u9={r['key']:r['formal_anchors'] for r in tab('r13_a_upstream.tsv.gz') if r['source_line'].startswith('r09_a_primary.tsv:')}
    for x in tab('r09_a_primary.tsv'):
        a=u9.get(x['primary_id']) or x['page_anchor']
        if a not in SECTIONS or not a.startswith(('hardware/','microbench/')):continue
        # Pre-existing main sample pages contain their own concrete source at every question.
        minor[a].append((clean(x['主行值或判断']),clean(join([x['操作与条件'],x['测法及时间窗口'],x['证据性质与适用界限']],'。')),'result-'+slug(x['primary_id'])))
    sources={x['id']:x for x in tab('r09_b_h3_sources.tsv')}
    upstream={x['source_line']:x for x in tab('r13_a_upstream.tsv.gz') if x['source_line'].startswith('r09_b_h3_facts.tsv:')}
    coord=[];b_published={(r['source'],r['key']):r['primary'] for r in tab('r15_b_release_h3.tsv') if r['primary']}
    redirects={r['old_reader_primary']:r['new_reader_primary'] for r in tab('r15_b_A_receipt_redirects.tsv')}
    for i,x in enumerate(tab('r09_b_h3_facts.tsv'),2):
        ur=upstream['r09_b_h3_facts.tsv:'+str(i)];aa=[a for a in ur['formal_anchors'].split(' | ') if a.startswith(('hardware/','microbench/'))]
        origin=sources.get(x['source'],{}).get('origin','')
        info=(clean(x['usable_statement']),clean(x['condition_unit_or_limit']))
        if aa:
            a=aa[0];f=x['evidence_key'];src=ext(origin,'发布者原件') if origin.startswith('http') else cite(origin or x['original_locator'])
            if f in LOC:src=cite('',fid=f)
            b='source-conditions' if a.startswith('microbench/') else ''
            ad=add(a,b,label(a.split('#')[-1]),'原件的适用条件',('可作的判断','原设备、单位或仍缺的证据','原件定位'),(md(info[0]),md(info[1]),src+' '+md(x['original_locator'])),identity='H3:'+str(i))
        else:ad=b_published.get((x['source'],x['evidence_key']),ur['formal_anchors'])
        ad=redirects.get(ad,ad)
        coord.append((i,x['source'],x['evidence_key'],x['use_or_state'],ad,x['original_locator'],x['condition_unit_or_limit']))
    out('r15_a_h3.tsv','source_line source_id field status primary locator condition',coord)
    for r in REC:
        x=RAW[r['row_id']]
        if x.get('view')!='pending':continue
        k=x['key'];native=x['operation'];a=BI+'#timing-windows'
        topics=k.split('/')[0].split(':')[-1];guides['reported-observations']='以下各项属于 ATH 用户上报的 pending-review 带。复现步骤和环境见各自 get 的 repro/hw_context。未通过原探针 harness，报告者的数值只供核查该复现，不计入确证实测。'
        add(a,'reported-observations','使用者上报的条件与待验证现象','待复核',('原主题及设备','报告者观察','原方法与回查'),(md(native+' · '+pretty(x['original_device'])),md(x['value']),md(x['clock_window'])+' · '+code('get '+k)),[r],identity=k,fixed='reported-'+slug(native))
def variant_intro(a,p):
    vs=[z for z in VAR.values() if z['anchor']==a]
    if not vs:return ''
    z=vs[0];s=z['fields'].replace('/measured/','').replace('/verdict/','判词 ').replace(' | ','；')
    return code(z['original_mnemonic'])+(' 对应原作者 '+code(z['author_sass']) if z['author_sass'] else '')+'。本变体的原字段为 '+md(s)+'。'
def collapse_book(book,title,cat,page):
    if book.startswith('parameters-derive-'):
        return 'derived-quantities','峰值、带宽、占用率与分母选择'
    if book.startswith('parameters-'):
        x=book.removeprefix('parameters-')
        if x in ('issue-cost','grid-sched','per-scheduler-placement','dependency-shape','coexistence','sched-remaining','mma-handshake'):return book,title
        if any(y in x for y in ('mem','cache','dram','ld','store','atomic','prefetch','bank','bandwidth','mmu','decompress','cluster-bulk','alignment','cp-async','p2p','nvlink','copy','transfer','latency','storage','tma','nvb')):return 'memory-parameters','存储、搬运与缓存参数'
        if any(y in x for y in ('barrier','wave','grid','sync','warp','sched','cluster','fence','branch')):return 'scheduling-parameters','同步与调度参数'
        return 'arithmetic-parameters','算术、格式与操作数参数'
    if book.startswith('method-notes-'):return 'probe-methods-'+Path(page).stem,'读'+{'instructions':'指令','memory':'访存','warp-collectives':'warp'} .get(Path(page).stem,'设备')+'探针的条件'
    if book.startswith('model-') and not any(n in book for n in ('tensor-pipe','tensor-completion','instruction-service','instruction-warp-queue','sources-')):
        if any(n in book for n in ('synchronization','control','launch','lifecycle','umma','blackwell-clc')):return 'control-and-synchronization-models','控制流与同步模型'
        if any(n in book for n in ('tmem','instruction-fetch','register-file')):return 'on-chip-models','片上资源模型'
        if 'memory-' in book:return 'cache-and-dram-models','缓存和 DRAM 模型'
        return 'data-movement-models','访存发射与完成模型'
    return book,title
def static_example(s):
    start=s.index('### 附表 · 在原归档复核静态对象')
    stop=s.index('[quack]:',start)
    src=(Path.home()/'gpu_wiki_collect_20261203/h3/local/r8-sm103/sm_103a/redux_sync_max_f32/probe.ptx').read_text()
    block='''### 用相同的 PTX 复核 CREDUX

保存下面的独立入口为 `probe.ptx`。取 ptxas / nvdisasm 13.1.115 对同一目标编译，`test` 的相对 PC 0x40 应为 `CREDUX.MAX.F32`。这是静态编译检查，吞吐与延迟仍各回本页实际计时窗。[PTX 编译版本](../../../programming/ptx/b300-blockscaled-mma.md#build-target)

```ptx
'''+src+'''```

```bash
ptxas -O3 -arch=sm_103a probe.ptx -o probe.cubin
nvdisasm probe.cubin > probe.sass
sha256sum probe.cubin
rg -n 'Function|\\.text\\.test|0040.*CREDUX' probe.sass
```

'''
    return s[:start]+block+s[stop:]
