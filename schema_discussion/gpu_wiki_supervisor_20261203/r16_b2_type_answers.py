"""Publish meaningful type/value choices; direct renames are attributed to an actual producer or template slot."""
from r16_b2_bindings import *
from r16_b2_collective import outpage,small,esc
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
from r16_b2_templates import arglist
import math
fieldpages={'types':'element-and-output-bindings','layout':'view-and-access-bindings','operation':'operator-selection-bindings','pipeline':'pipeline-and-resource-bindings','fragments':'fragment-storage-bindings','other':'template-association-bindings'}
titles={'types':'乘数、累加与输出在原生接口里取什么类型','layout':'布局、步幅、访问宽度与分区怎样从构建输入导出','operation':'原生 kernel、collective 与回写操作如何选择实现','pipeline':'pipeline、warp、cluster 和 shared-storage 的取值来源','fragments':'原生 atom 和迭代器怎样表示各自的 fragment','other':'模板接口暴露的关联类型与计算量'}
intro={'types':'先区分输入、内部计算、累加与写回。一个局部 ElementOut 的声明只有经实际 epilogue 消费才会决定 D；以下原生接口明确写出关联类型或计算值，使用方与可改变它的输入分别保留。','layout':'同样的逻辑 shape 可以对应不同 stride、lane 映射、向量装载与 padding。先确定是整个 workspace、单个 operand，还是每线程视图，再查看实际构造。','operation':'从调用的 device adapter 或 kernel 回到其 mainloop、epilogue 与真正的 operator 类型。别名可以转发上游决定，conditional 或 builder 则会按模板输入选择不同实现。','pipeline':'资源量属于具体参与者、方向和阶段。stage 自动计算、编译期枚举、每 CTA 大小及各组参与者需要分别核实，源配置不能代替实际 occupancy。','fragments':'区分每 lane 的寄存器/逻辑元素、描述符及输出原位累加。A/B/C/D/E 和 scale fragment 取自各自的 atom 或迭代器，单个接口的数组大小不能当作整个 kernel 的寄存器数。','other':'在固定类、函数或特化中核定该项的输入与结果。读类型时保留可选模板参数；看常量时先辨其单位、作用域和实际消费表达式。'}
def owner_token(r):
    owner=r['owner'] or r['test'] or Path(r['path']).stem
    if r['test'] and r['unitkind']=='test':return r['test']
    bits=owner.split(' / ')
    # Source family is grouped by file and scope. Preserve every specialization's actual template argument text.
    return ' / '.join(flat(e).split('(')[0] if '(' in e and not e.startswith('operator') else flat(e) for e in bits if e not in ('cutlass','cute','detail','test','cuda','std','experimental')).strip() or owner
def fixture_src():
    out={};known=defaultdict(set)
    for name in ('r16_b2_native_test_witness.tsv.gz','r16_b2_collective_witness.tsv.gz'):
        for r in records(name):
            out[r.get('case') or r['case_id']]=r['primary'];known[r['repo'],r['blob'],r['path']].add((int(r['first']),int(r['last']),r['primary']))
    return known
def short_val(s):
    v=re.sub(r'\b(?:cutlass|cute)::','',s).replace('typename ','').replace('template ','')
    v=re.sub(r'\s*([<>,:()\[\]])\s*',r'\1',v)
    return v
def transition(name,v,form):
    if form=='conditional selection':
        g=re.search(r'(?:conditional_t|conditional)<',v);q=arglist(v[g.start():]) if g else None
        if q and len(q[1])==3:return '若 '+htmlcode(short_val(q[1][0]))+' 选 '+htmlcode(short_val(q[1][1]))+'；否则选 '+htmlcode(short_val(q[1][2]))+'。'
    if form=='register/array ABI' and (m:=re.fullmatch(r'(.+?)\[(\d+)\]',v)):
        return f'由 {m[2]} 个 '+htmlcode(short_val(m[1]))+' 槽组成。'
    if form=='integer/enum literal':return '该固定实例取 '+htmlcode(v)+'。'
    if form=='derived view or expression type':return '由 '+htmlcode(short_val(v))+' 的表达式类型取得；更改输入布局或所选重载后应重新实例化。'
    if form=='dependent constant':
        return htmlcode(short_val(v))+'。'
    if form=='template application':
        op=arglist(v)
        if op and op[0].split('::')[-1] in ('Array','AlignedArray') and len(op[1])>=2:
            return '逻辑元素 '+htmlcode(short_val(op[1][0]))+'，共有 '+htmlcode(short_val(op[1][1]))+' 个'+('，显式对齐 '+htmlcode(short_val(op[1][2])) if len(op[1])>2 else '')+'。'
    return htmlcode(short_val(v))+'。'
def user_condition(r):
    g=r['branch'];return g.strip() if g else ''
def cmp_version(r):
    return (r['repo']!='reference-projects/cutlass' and not r['repo'].endswith('/cccl'),r['revision'],r['path'],r['n'])
def signature(x):
    # Restrict scope compression to explicit syntax families with identical RHS and identical class/semantic consumer role.
    return re.sub(r'\b(?:cutlass|cute)::','',x).strip()
def run():
    src=bdb();done=settled();owners=defaultdict(list);evidence=[];maps=[];docs=defaultdict(list);canon=defaultdict(list);left=Counter();known=fixture_src()
    for r0 in src.execute('select * from fields order by repo,path,ua,n,i'):
        r=dict(r0);r['revision']=r['rev']
        if r['i'] in done:continue
        consumers=json.loads(r['consumer']);q=r['kind'];name=r['name'];val=r['value']
        loc=r['repo'],r['path'],r['blob'],r['uid']
        owners[loc].append(r)
    for loc,rs in owners.items():
        byname=defaultdict(list)
        for r in rs:byname[r['name']].append(r)
        for r in rs:
            k=r['kind'];name=r['name'];v=r['value'];site=(r['repo'],r['path'],r['blob'],r['n'],r['e']);hits=json.loads(r['consumer']);owner=owner_token(r)
            if not v or not owner or '...' in v and 'sizeof...' not in v and 'Args...' not in v and not re.search(r'\w+\.\.\.',v):left['unresolved actual expression']+=1;continue
            if not hits and r['unitkind']=='test' and r['form'] in ('named type','scalar or local type') and re.fullmatch(r'(?:(?:cutlass|cute)::)?(?:float|double|bool|u?int\d+_t|half_t|bfloat16_t)',v):
                # Verify exact identifier count throughout the complete test body, avoiding pre-declaration uses or qualified references.
                ss=lines(r['repo'],r['blob']);expr=data(clean('\n'.join(ss[r['ua']-1:r['ub']]).encode(),True))
                if len(re.findall(r'\b'+re.escape(name)+r'\b',expr))==1:
                    maps.append((r['i'],ROLE,'',str(site),r['repo'],r['revision'],r['path'],r['blob'],r['n'],r['e'],r['uid'],'无消费者标量别名','完整固定测试有效 token 中仅一次出现，声明 RHS 是无副作用的具体标量类型；实际测试驱动通过同一 source case 保留。'));continue
            # A type re-export is source-role only when its upstream binding is in this exact same scope with an explicit materialized answer below.
            parent=None
            if namereg.fullmatch(v) and v!=name:
                available=[t for t in byname.get(v,[]) if t['n']<r['n'] and t['uid']==r['uid'] and t['guard']==r['guard'] and t['branch']==r['branch']]
                if len({t['value'] for t in available})==1 and available:
                    parent=max(available,key=lambda z:z['n']);r['_parent']=parent['i']
            srcfile=Path(r['path']).name;zone=r['category'];key=(zone,srcfile,owner,r['branch'],name,v,r['form'])
            canon[key].append(r)
    # Group every static input by its result, with native scope partitions. Repeated source slots in the same region share one primary.
    allr={x['i']:x for group in canon.values() for x in group};ids={};bodies=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    for (zone,filename,owner,cond,name,v,form),xs in canon.items():
        for x in xs:
            if '_parent' in x and x['_parent'] not in allr:x.pop('_parent')
        independent=[r for r in xs if '_parent' not in r]
        if not independent:continue
        logical='type' if all(r['kind']!='配置常量' for r in independent) else 'value'
        # The semantic result formula and its input bindings are evaluated in this particular native scope.
        # If the formula refers to a symbol which changes across revisions, retain the defining expressions separately.
        def scalars(r):
            ls=lines(r['repo'],r['blob']);first=max(r['ua'],r['n']-180,1)
            pattern=re.compile(r'\b(?:using\s+([A-Za-z_]\w*)\s*=|(?:static\s+)?(?:constexpr|const)\s+(?:auto|int|bool|size_t)\s+([A-Za-z_]\w*)\s*=)\s*([^;]+);')
            sy=set(re.findall(r'\b[A-Za-z_]\w*\b',v))
            return tuple((m[1] or m[2],flat(m[3])) for m in pattern.finditer('\n'.join(ls[first-1:r['n']-1])) if (m[1] or m[2]) in sy and len(m[3])<=190)
        sub=defaultdict(list)
        for r in independent:
            # Direct literals cannot acquire a different value through a local binding. For derived rules local sources are part of the fact identity.
            dep=scalars(r) if form in ('dependent constant','derived view or expression type','conditional selection','template application') else ()
            sub[dep].append(r)
        for dep,pts in sub.items():
            readable=transition(name,v,form);key=(zone,filename,owner,cond,name,v,form,dep);tag='binding-'+hash_text(repr(key))[:14];page=pg0(zone)
            orig=sorted(pts,key=cmp_version)[0];hits=json.loads(orig['consumer']);selected=hits[:1]
            witnesslink=url(orig['repo'],orig['revision'],orig['path'],orig['n'],orig['e']);consumerlink=url(orig['repo'],orig['revision'],orig['path'],selected[0][0],selected[0][0]) if selected else ''
            deptext='；其中 '+ '，'.join(htmlcode(short_val(k))+'='+htmlcode(short_val(s)) for k,s in dep) if dep else ''
            # Keep association names and conditions as the reader's actual lookup key. Local use is representative, never a device-run claim.
            body=(tag,logical,name,readable+deptext,cond,witnesslink,consumerlink,orig['n'])
            bodies[zone][filename][owner].append(body)
            for r in pts:
                ids[r['i']]=page+'#'+tag
                hs=json.loads(r['consumer']);p=ids[r['i']]
                maps.append((r['i'],ROLE if r['kind']=='编译期类型门类' else READ,p,str(key[:6]),r['repo'],r['revision'],r['path'],r['blob'],r['n'],r['e'],r['uid'],form,'按该 native scope 的完整声明、操作数和本地使用读取静态关联；不把局部别名推成未证的实际发射。'))
                evidence.append((r['i'],p,owner,r['ua'],r['ub'],r['unit_hash'],r['guard'],cond,name,v,repr(dep),r['consumer'],form))
    for group in canon.values():
        for r in group:
            if '_parent' not in r:continue
            k=r['_parent'];seen=set()
            while k not in ids and k in allr and '_parent' in allr[k] and k not in seen:seen.add(k);k=allr[k]['_parent']
            if k not in ids:continue
            ids[r['i']]=ids[k];maps.append((r['i'],ROLE,ids[k],str(k),r['repo'],r['revision'],r['path'],r['blob'],r['n'],r['e'],r['uid'],'同域同值重命名','同一原 scope、相同控制条件、唯一可达上游赋型；用 '+r['name']+' 重命名 '+r['value']+'，另有上游具体主行。'))
    for zone,files in bodies.items():
        blocks=['[从张量与流水问题进入](layout-and-pipelines.md) · [Wiki 入口](../../README.md#by-problem)']
        for file,scopes in sorted(files.items()):
            # One line per actual result group within a scope, avoiding a standalone page per alias or per fixture.
            output=[]
            for own,xs in sorted(scopes.items()):
                output.append('**'+esc(signature(own))+'**')
                by=defaultdict(list)
                for tag,lg,name,result,cond,link,us,n in xs:by[cond].append((tag,name,result,link,us,n))
                for cond,vals in by.items():
                    if cond:output.append('在 '+htmlcode(cond)+' 的源分支内。')
                    for tag,name,result,link,us,n in sorted(vals,key=lambda z:(z[1],z[5])):
                        target='[定义 L'+str(n)+']('+link+')'+(' · [本地消费处]('+us+')' if us else '')
                        output.append('- <a id="'+tag+'"></a>'+htmlcode(name)+'　'+result+' '+target)
                    output.append('')
            blocks+=['## '+file,'<details>\n<summary>按原类型或函数查看关联结果与消费位置</summary>\n','\n'.join(output),'</details>']
        contain='这些值是实际声明所在类、模板或函数的静态关系。存在本地消费时另给坐标。没有本地消费链接的公开关联类型/源成员只证明其声明；调整目标卡、调度或精度后，要重新走对应构建与运行门禁。'
        outpage(pg0(zone),titles[zone],intro[zone]+contain,'\n\n'.join(blocks))
    patch('programming/cute-cpp/layout-and-pipelines.md',[('r16-associated-types','### 从原类找到输入、输出与派生布局\n\n变量名相近时先核声明所在的模板/函数，再看是固定类型、直接转发、条件选择还是由布局操作求得。可以沿实际消费处定位后续使用。 '+' · '.join('['+titles[z]+']('+fieldpages[z]+'.md)' for z in sorted(bodies)))])
    dump('r16_b2_binding_members.tsv.gz','member status primary actual_proposition_or_parent repo revision path blob first last scope kind reason',maps)
    dump('r16_b2_binding_evidence.tsv.gz','member primary native_scope scope_first scope_last complete_scope_sha256 active_preprocessor source_branch field actual_result local_input_definitions actual_consumers conditional_form',evidence)
    print('static bindings',len(maps),'published field-groups',sum(len(x) for v in bodies.values() for vv in v.values() for x in vv.values()),'by status',Counter(q[1] for q in maps),'exceptions',left)
def pg0(z):return 'programming/cute-cpp/'+fieldpages[z]+'.md'
if __name__=='__main__':run()
