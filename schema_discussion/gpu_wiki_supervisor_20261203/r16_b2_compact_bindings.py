"""Lossless inverse lookup of tested field formulas; consume no archive-only draft to answer a predicate."""
from r16_b2_type_answers import fieldpages,titles,intro,pg0,short_val,transition
from r16_b2_bindings import *
from r16_b2_collective import outpage,small
from r16_b2_guard import htmlcode
from r16_b2_templates import tdb
from r16_b2_progress import settled
import shutil,html
def trienode(vals):
    # Factor only a common prefix/suffix or an identical continuation language; no Cartesian cross-products are invented.
    if not vals:return ''
    if len(vals)==1:return next(iter(vals))
    prefix=os.path.commonprefix(list(vals));rev=[v[::-1] for v in vals];suffix=os.path.commonprefix(rev)[::-1]
    ml=min(map(len,vals))
    if len(prefix)+len(suffix)>ml:suffix=suffix[len(prefix)+len(suffix)-ml:]
    middle=[v[len(prefix):len(v)-len(suffix) if suffix else None] for v in sorted(vals)]
    if len(middle)>6:
        # Split on a real delimiter, then coalesce buckets only when they have exactly the same set of continuations.
        pat=re.compile(r'(.*?[_.,:<>()/ ×\[\]-])(.*)',re.S);rows=defaultdict(set)
        for v in middle:
            m=pat.fullmatch(v);p,t=m.groups() if m else (v,'');rows[p].add(t)
        if len(rows)>1 and any(t for vs in rows.values() for t in vs):
            inv=defaultdict(set)
            for p,t in rows.items():inv[tuple(sorted(t))].add(p)
            merged=[]
            for tail,head in sorted(inv.items()):merged.append(trienode(head)+trienode(set(tail)))
            return prefix+'〔'+'／'.join(merged)+'〕'+suffix
    return prefix+'〔'+'／'.join(middle)+'〕'+suffix
def hpg(s):return html.escape(s).replace('|','&#124;')
def native_short(ow):
    return re.sub(r'\b(?:cutlass|cute)::','',ow).strip().replace('typename ','')
def basename0(p):return p.split('/')[-1]
@lru_cache(3400)
def all_field_values(repo,bl):
    ss=lines(repo,bl);ls=data(clean('\n'.join(ss).encode()));vs=defaultdict(set)
    for m in re.finditer(r'\busing\s+(\w+)\s*=\s*([^;]{1,14000});',ls,re.S):vs[m[1]].add(canonical_expr(m[2]))
    for m in re.finditer(r'(?m)(?:constexpr|static\s+(?:int|size_t|uint\w+|bool)\s+const|static\s+const)\s+(?:[\w:<>]+\s+)?(\w+)\s*=\s*([^;]{1,1300});',ls):vs[m[1]].add(canonical_expr(m[2]))
    return vs
def rscope(r):
    s=r['native_scope'];s=' / '.join(v for v in s.split(' / ') if v not in ('cutlass','cute','detail',':','test'));return native_short(s[:4300])
def collect():
    copies=[('r16_b2_binding_members.tsv.gz','r16_b2_binding_linear_draft.tsv.gz'),('r16_b2_binding_evidence.tsv.gz','r16_b2_binding_sources_first.tsv.gz')]
    for source,save in copies:
        if not (D/save).exists():shutil.copyfile(D/source,D/save)
    facts={int(r['member']):r for r in records('r16_b2_binding_sources_first.tsv.gz')}
    ds={int(r['member']):r for r in records('r16_b2_binding_linear_draft.tsv.gz')};copyreg=tdb()
    fdb=bdb();fields={r['i']:dict(r) for r in fdb.execute('select * from fields')}
    # Only a same-scope or exact native template parameter can absorb an alias. Template application, choice and numeric material never match this role.
    known=defaultdict(set)
    for r in copyreg.execute('select repo,path,symbol,params from defn'):
        known[r['repo'],r['path'],r['symbol']].update(v[0] for v in json.loads(r['params']))
    bundle=defaultdict(list);universe=defaultdict(set);backs={};roles=[];kindct=Counter()
    for i,z in facts.items():
        meta=ds[i];r=fields[i];v=r['value'];field=r['name'];zone=r['category'];addr=(r['repo'],r['path'],r['blob']);ow=rscope(z);scopeid=r['uid'];grp=zone,field
        base=r['owner'].split(' / ')[-1].split('<')[0].split('(')[0].split('::')[-1].strip()
        nativepar=known.get((*addr[:2],base),set())
        direct=re.fullmatch(r'(?:typename )?(\w+)(?:::(\w+))?',v);readable=meta['primary']
        if direct and direct[1] in nativepar and r['consumer_count'] and r['unitkind'] in ('class_specifier','struct_specifier') and r['form'] not in ('integer/enum literal','dependent constant'):
            roles.append((i,ROLE,'programming/cute-cpp/selecting-a-collective.md#r16-association-or-choice',direct[1],r['repo'],r['rev'],r['path'],r['blob'],r['n'],r['e'],r['uid'],'原模板形参/同一类型的关联成员转发','从该修订的同名原类声明恢复模板形参 '+direct[1]+'，本关联式 '+field+'='+v+' 仅转发已给定类型；实际消费、选择或资源另归其原事实。'));continue
        # A useful native choice is retained as an actual answer, grouped only if the expression AND the local definitions feeding it agree.
        dep=z['local_input_definitions'];branch=z['source_branch'];key=(zone,field,v,r['form'],dep)
        bundle[key].append((i,r,z,ow,branch));universe[addr,field].add((v,dep,branch));kindct[r['form']]+=1
    # For one file, fields with identical formulas across its complete raw declarations need not enumerate every template occurrence.
    complete={};by_blob=defaultdict(list)
    for key,xs in bundle.items():
        for i,r,z,ow,branch in xs:by_blob[r['repo'],r['blob']].append((r['name'],r['value'],r['path']))
    for (rp,bl),vs in by_blob.items():
        inventory=all_field_values(rp,bl)
        for field,v,p in set(vs):complete[(rp,bl,field,v)]=inventory.get(field,set())=={v} and len(universe[(rp,p,bl),field])==1
    # Reverse qualifying-only source domains without reproducing local declarations in the reader text.
    links=defaultdict(lambda:defaultdict(list));new=[];out=[];headerzones=defaultdict(set);positions={};pgall=defaultdict(list);scopedproof=[]
    # A basename is contextual only when it uniquely identifies the source path in this field's cohort.
    names=defaultdict(set)
    for data0 in by_blob.values():
        for field,v,path in set(data0):names[field,basename0(path)].add(path)
    for key,xs in sorted(bundle.items()):
        zone,field,v,form,dep=key;page=pg0(zone);tag='choice-'+hash_text(repr(key))[:13];dest=page+'#'+tag;domain=defaultdict(set);sources=defaultdict(set);checker={}
        for i,r,z,ow,branch in xs:
            repo,p,bl=r['repo'],r['path'],r['blob'];complete_all=complete[repo,bl,field,v]
            qualifier=p if len(names[field,basename0(p)])>1 else basename0(p)
            if complete_all:
                exprdom=('全文件同名声明一致',qualifier);domain[exprdom].add('');sources[exprdom].add((repo,r['rev'],p,r['n'],r['e']))
            else:
                # Preserve actual owner; for an unqualified/missing owner or a field varying within the same scope, specify the real source line too.
                native=ow or basename0(p)
                if r['unitkind'] in ('statement','namespace_definition') or not r['owner'] or len(universe[(repo,p,bl),field])>1:
                    native=native+'@'+str(r['n'])
                if branch:native+='，条件 '+branch
                exprdom=('所列原作用域',qualifier);domain[exprdom].add(native);sources[exprdom].add((repo,r['rev'],p,r['n'],r['e']))
            positions[i]=dest;old=ds[i];stat=old['status'];new.append((i,stat,dest,old['actual_proposition_or_parent'],repo,r['rev'],p,bl,r['n'],r['e'],r['uid'],form,'以该完整表达式和其输入定义判断关联结果。全文件缩并须逐实际声明同值；否则保留固定原作用域或源行见证。'))
            scopedproof.append((i,dest,field,v,dep,branch,'all declarations for this name have identical source expression' if complete_all else native,repo,r['rev'],p,bl,r['n'],r['e']))
        domain_text=[]
        for (type0,p),scopevals in domain.items():
            vs=sources[type0,p];rr=sorted(vs,key=lambda z:z[0]!='reference-projects/cutlass')[0];domain_text.append((type0,p,trienode(scopevals) if scopevals!={''} else '',rr))
        r0=sorted(xs,key=lambda x:x[1]['repo']!='reference-projects/cutlass')[0][1]
        # Absolute original links are stored once per distinct answer, with a precise representative interval. All other positions remain in the signed proof.
        orig=url(r0['repo'],r0['rev'],r0['path'],r0['n'],r0['e']);brief=[]
        full={p for typ,p,sc,rr in domain_text if not sc};partial=[(p,sc) for typ,p,sc,rr in domain_text if sc]
        if full:brief.append(hpg(trienode(full))+'（原文件该名声明均取此式）')
        for p,sc in sorted(partial):brief.append(hpg(p)+' · '+hpg(sc))
        dv=__import__('ast').literal_eval(dep);dependency=('；其中 '+'，'.join(htmlcode(short_val(k))+'='+htmlcode(short_val(val)) for k,val in dv)) if dv else ''
        msg=transition(field,v,form)+dependency
        links[zone][field].append((tag,msg,'；'.join(brief),orig,len(xs)))
    # Retain direct source-role relations from the earlier graph, now to the compressed genuine upstream or explicit forwarding rule.
    roleby={int(v[0]):v[2] for v in roles}
    for i,r in ds.items():
        if i in positions or i in roleby:continue
        parent=r['actual_proposition_or_parent']
        if parent.isdigit():
            par=int(parent);dest=positions.get(par) or roleby.get(par)
            if dest:row=r.copy();row['primary']=dest;new.append(tuple(row.values()));positions[i]=dest;continue
        if not r['primary']:new.append(tuple(r.values()));continue
        raise AssertionError((i,parent,r['primary']))
    new.extend(roles)
    for z,by in links.items():
        blocks=['[返回张量与流水](layout-and-pipelines.md#r16-associated-types) · [GPU Wiki](../../README.md#by-problem)','查表时先选择与原接口一致的字段。在同一原文件中，只有逐一核到该名的全部原声明同值、且本批所涉局部输入定义一致时才用文件名表示全域。其余给具体 native 作用域或定义行。〔甲／乙〕表示原名称中实际出现的备选拼法。来源列仅列一个可直接复查的定义，作用域保留原版本差异。']
        for field,rows0 in sorted(by.items()):
            # Group repeated native scopes first, so the actual differences between outputs remain the readable content.
            blocks+=['<details>\n<summary>'+hpg(field)+' · '+str(len(rows0))+' 种已核结果</summary>\n','| 静态类型、值或选择式 | 该结果实际出现的原件或作用域 | 定版示例 |\n|---|---|---|\n'+'\n'.join('| <a id="'+tag+'"></a>'+msg+' | '+ctx+' | [原定义]('+u+') |' for tag,msg,ctx,u,n in rows0),'</details>']
        outpage(pg0(z),titles[z],intro[z]+' 这页按真正不同的结果归并输入；同一原型的局部重命名、重复测试注册与没有下游的标量留在来源见证。','\n\n'.join(blocks))
    patch('programming/cute-cpp/selecting-a-collective.md',[('r16-association-or-choice','### 什么时候关联类型只传递输入，什么时候必须重做选择\n\n若当前类的声明直接把某个已给模板参数或其同一关联成员转成内部名字，替换内部拼法不会选择另一个 atom。先回该类真正的模板实参和后续消费位置；涉及 conditional、element 位宽变换、scale 类型、布局重排或另一个 builder 时要单独检验。SM90 dgrad 中未消费的 ElementOut=float 与 epilogue 实际 C/D 的半精度是一个可比较的例子。[卷积的实际消费槽](selecting-a-collective.md#r16-conv-types)')])
    hdr='member status primary actual_proposition_or_parent repo revision path blob first last scope kind reason'
    assert len(new)==len(ds) and len(set(int(v[0]) for v in new))==len(ds),(len(new),len(ds))
    dump('r16_b2_binding_members.tsv.gz',hdr,new);dump('r16_b2_binding_domains.tsv.gz','member compressed_primary field expression inputs branch domain_proof repo revision path blob lo hi',scopedproof)
    print('source slots',len(new),'readable expressions',len(bundle),'forwarded',len(roles),'formal bytes',sum((W/pg0(z)).stat().st_size for z in links))
if __name__=='__main__':collect()
