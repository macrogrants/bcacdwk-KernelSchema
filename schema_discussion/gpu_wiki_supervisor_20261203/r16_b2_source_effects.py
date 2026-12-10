from r16_b2_workset import *
from r16_b2_casegraph import include_rx
from r16_b2_calls import direct,fdata,definition_sources
from r16_b2_callees import cindex
from r16_b2_symbol_index import sydb
from r16_b2_deep_symbols import ddb
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
from r16_b_duplicates import tree
from functools import lru_cache
D0=ddb();S0=sydb();C0=cindex();PG='programming/cuda-cpp/specialization-inputs-and-consumers.md'
def ident(s):
    mark=re.split(r'\s*←|；|\s*→',s)[0].strip().lstrip(':')
    p0=mark.split('<')[0].split('(')[0];t=re.findall(r'[A-Za-z_]\w*',p0)
    return mark,t[-1] if t else ''
def splitargs(txt):
    if not txt.strip():return []
    buf=('void f(){ __r16_call('+txt+'); }').encode();tr=cpp.parse(buf);stack=[tr.root_node]
    while stack:
        t=stack.pop()
        if t.type=='call_expression':
            f=t.child_by_field_name('function');a=t.child_by_field_name('arguments')
            if f and data(f.text)=='__r16_call' and a:
                out=[flat(data(n.text)) for n in a.named_children]
                if out and all(z.type!='ERROR' for z in a.named_children):return out
        stack.extend(t.named_children)
    return [txt]
def templates(repo,bl,n,leaf):
    if not leaf:return []
    ss,buf,src,mask,br,starts=fdata(repo,bl);lo=starts[n-1];hi=starts[n] if n<len(starts) else len(buf);out=[]
    for m in re.finditer(rb'(?<!\w)'+re.escape(leaf.encode())+rb'\s*<',mask[lo:hi]):
        a=lo+m.end()-1
        if mask[a:a+2]==b'<<':continue
        j=a+1;d=1
        while j<len(mask) and j<a+3600 and d:
            d+=(mask[j:j+1]==b'<')-(mask[j:j+1]==b'>');j+=1
        if d:continue
        if b';' in mask[a:j]:continue
        out.append((flat(data(src[a+1:j-1])),bisect.bisect_right(starts,j-1)))
    return out
@lru_cache(50000)
def includes(repo,p):
    import posixpath
    tr=tree(repo)
    if p not in tr:return ()
    ss=lines(repo,tr[p]);base=('include/','libcudacxx/include/','thrust/','cub/','cudax/include/','tools/util/include/','tools/library/include/','c2h/include/','test/unit/','nvbench_helper/');res=[]
    for z in include_rx.findall('\n'.join(ss)):
        opts=[posixpath.normpath(posixpath.join(posixpath.dirname(p),z)),*(b+z for b in base),z];loc=next((w for w in opts if w in tr),None)
        if loc:res.append(loc)
    return tuple(res)
@lru_cache(5000)
def hdrs(repo,path):
    todo=[path];visited=set()
    while todo:
        p=todo.pop()
        if p in visited:continue
        visited.add(p);todo.extend(n for n in includes(repo,p) if n not in visited)
    return visited
def aliases_for(repo,bl,n,name):
    ss=lines(repo,bl);t=name.split('::')[0];ns='\n'.join(ss[:n])
    marks=list(re.finditer(r'\bnamespace\s+'+re.escape(t)+r'\s*=\s*([\w:]+)\s*;',ns));return (marks[-1][1]+name[len(t):]).lstrip(':') if marks else name
@lru_cache(50000)
def options(repo,path,leaf):
    rows0=[]
    for r in S0.execute('select * from syms where repo=? and symbol=?',(repo,leaf)):rows0.append((r['path'],r['first'],r['last'],r['kind'],r['signature'],r['output'],r['namespace_evidence'],r['req'],r['maximum']))
    for r in D0.execute('select * from paths where repo=? and leaf=?',(repo,leaf)):rows0.append((r['path'],r['line'],r['line'],r['cat'],r['source'],r['preview'],r['ns'],-1,-1))
    for r in C0.execute('select * from defs where repo=? and name=?',(repo,leaf)):rows0.append((r['path'],r['start'],r['body_end'] or r['end'],r['bodykind'],r['formal'],r['source_effect'],r['owner']+' '+r['qualifier'],r['req'],r['maximum']))
    # Cache all actual definition candidates rather than requiring a file-name match or fabricating a result for an unresolved overload.
    return rows0
def ranked(repo,path,bl,n,leaf,name,what,arity,scope):
    qs=options(repo,path,leaf)
    if not qs:return []
    qname=aliases_for(repo,bl,n,name);namespace=qname.split('::')[:-1];prefix=namespace[-1] if namespace else '';score=[];matchs=hdrs(repo,path) if qs else set()
    grp=tree(repo);stem=Path(path).parent
    for p,a,b,kind,sig,eff,ns,req,mx in qs:
        if what=='macro' and kind!='macro':continue
        if what=='call' and kind in ('alias','associated type alias','macro','type','type declaration','type definition'):continue
        if what=='template' and kind=='macro':continue
        if what=='call' and req>=0 and not req<=arity<=mx:continue
        classdecl=kind in ('type','type declaration','type definition','alias','associated type alias')
        if classdecl and what!='template':continue
        score0=9 if p==path else 5 if p in matchs else 0
        if p==path and a<=n<=b and kind in ('definition','source body') and b-a>2:score0-=9
        if prefix:
            if prefix in ns.split('::') or prefix in ns.split() or prefix.lower() in ns.lower():score0+=6
            elif re.search(r'(^|[/_])'+re.escape(prefix.lower())+r'([/_\.]|$)',p.lower()):score0+=3
            elif namespace and namespace[0].lower() in p.lower().split('/') and len(namespace)==1:score0+=2
            elif p not in matchs:continue
        elif p!=path and p not in matchs and str(Path(p).parent)!=str(stem):continue
        if kind in ('definition','source body'):score0+=3
        elif what=='template' and classdecl:score0+=3
        elif what=='macro' and kind=='macro':score0+=4
        if not sig or score0<4:continue
        score.append((score0,(p,a,b,kind,sig,eff,ns,req,mx)))
    if not score:return []
    best=max(s for s,q in score);chosen=[];seen=set()
    for k,q in sorted(score,key=lambda x:(-x[0],x[1][0],x[1][1])):
        if k!=best:break
        ident=q[0],q[1],q[3]
        if ident not in seen:chosen.append(q);seen.add(ident)
    return chosen
def typed_alias(text):
    m=re.search(r'\busing\s+(\w+)\s*=\s*(.*?);',text,re.S)
    if m:return m[1],flat(m[2])
    m=re.search(r'\btypedef\s+(.+?)\s+(\w+)\s*;',text,re.S)
    if m:return m[2],flat(m[1])
    return None
def context_effect(repo,bl,n,ub,statement,leaf):
    ss=lines(repo,bl);st=statement;ret=re.search(r'\breturn\s+(.+?);',st)
    if ret:return '返回给上层',flat(ret[1])
    a=typed_alias(st)
    if a:return '产生局部或公开关联类型',a[0]+' = '+a[1]
    m=re.search(r'\b(?:assert|EXPECT_\w+|ASSERT_\w+|CUDAX_REQUIRE|_CCCL_ASSERT|static_assert)\s*\((.*)\)',st,re.S)
    if m:return '验证或拒绝',flat(m[1])
    m=re.search(r'(?:^|[;{}])[^;={}]{0,100}?\b([A-Za-z_][\w.>\[\]-]*)\s*=(?!=)\s*(.+?);',st)
    if m:return '写到或初始化 '+m[1],flat(m[2])
    if re.match(r'\s*#\s*(?:if|ifdef|elif|define|include|undef)',ss[n-1]):return '编译或头选择',flat(ss[n-1])
    nearby=' '.join(ss[n-1:min(ub,n+3)])
    if re.search(r'\bmanifest\.append\s*\(',nearby):return '登记到 manifest',flat(nearby)[:220]
    if re.search(r'\b(?:bool|void|static|constexpr|const|cudaError_t|CUresult|typename)\s+',st) and re.search(r'\)\s*(?:const|noexcept|;|\{)',st):
        if any(x in st for x in (' noexcept','decltype','const&','const &','typename')):return '签名中的类型或形参',st
    return '', ''
def produce():
    c=jobsdb();done=settled();openq={r['table']+'@'+r['physical'] for r in records('r16_b2_R11_unresolved.tsv.gz') if r['owner']=='B'};extra={}
    for t in ('r16_b2_R11_cuteapi.tsv.gz','r16_b2_R11_native_primitives.tsv.gz','r16_b2_R11_project_docs.tsv.gz','r16_b2_R11_enum.tsv.gz'):
        if (D/t).exists():extra.update({r['table']+'@'+r['physical']:1 for r in records(t)})
    h=[];R=defaultdict(list);g=defaultdict(list);groupby=Counter();unknown=Counter();bank=[]
    for r in c.execute('select * from jobs order by repo,path,blob,n'):
        axis,orig=r['axis'],r['k'];k=r['kind'];p=r['path'];rp=r['repo'];bl=r['blob'];n=r['n'];rv=r['rev']
        if axis=='H1' and int(orig) in done or axis=='R11' and (orig not in openq or orig in extra):continue
        if k not in ('C++ 调用的实参','模板选取/显式参数','API','具名 API','实际调用的入口','实参合同','类型关联','返回对象合同','API 参数声明','显式特化参数'):continue
        if Path(p).suffix.lower() not in ('.cpp','.h','.hpp','.cu','.cuh','.inl','.hh','.c','.cc','.ipp') or n<=0:continue
        nm,leaf=ident(r['subj']);ss=lines(rp,bl);st=r['statement'];owner=r['caller'];a=r['claim_lo'] or n;b=r['claim_hi'] or n
        if not leaf or not 1<=n<=len(ss):unknown['no identifier']+=1;continue
        dcall=direct(rp,bl,n,leaf);tpl=templates(rp,bl,n,leaf)
        mode='';args='';args_tpl='';count=0;binds=[];effect='';decl='';stat=READ;source=ss[n-1];valid=False
        if k in ('模板选取/显式参数','显式特化参数') and tpl:mode='template';args_tpl=tpl[0][0];b=tpl[0][1];a=n
        elif dcall:
            mode='call';a,b,args_tpl,args,*_=dcall[0];ar=splitargs(args);count=len(ar)
            if len(dcall)>1:
                raw=r['subj'].partition(' ← (')[2].removesuffix(')')
                fit=next((v for v in dcall if stripspace(v[3])==stripspace(raw)),None)
                if fit:a,b,args_tpl,args,*_=fit;ar=splitargs(args);count=len(ar)
                elif axis=='H1':continue
            binds=definition_sources(rp,bl,max(1,r['ua']),n,[v for v in ar if re.fullmatch(r'[A-Za-z_]\w*',v)])
        elif tpl:mode='template';args_tpl=tpl[0][0];b=tpl[0][1];a=n
        elif re.match(r'\s*#\s*(?:if|include|define|elif|undef)',source):mode='macro';args=flat(source);a=b=n
        else:
            q=typed_alias(st);lex=flat(data(clean(st.encode(),True)))
            if q and re.search(r'(?<!\w)'+re.escape(leaf)+r'(?!\w)',lex):mode='nested type';args=q[0]+' = '+q[1]
            elif re.search(r'\b(?:class|struct|enum|template|typedef|decltype|using)\b',lex) and leaf in lex:mode='named declaration';args=st
            elif re.search(r'\b(?:return|if|case|throw)\b',lex) and re.search(r'(?<!\w)'+re.escape(leaf)+r'(?!\w)',lex):mode='returned/guard operand';args=st
            else:unknown['no verified syntax']+=1;continue
        if max(len(args),len(args_tpl))>1800:unknown['large compound']+=1;continue
        scope_kind,scope_result=context_effect(rp,bl,n,r['ub'],st,leaf)
        # A named source argument may be a type associated with a template, rather than a constructor call.
        if mode in ('template','nested type','named declaration') and scope_kind=='产生局部或公开关联类型':
            decl=scope_result
        options=ranked(rp,p,bl,n,leaf,nm,'call' if mode=='call' else 'template' if mode in ('template','nested type','named declaration') else 'macro',count,owner)
        if not options and mode=='call' and re.fullmatch(r'_[A-Z][A-Z_0-9]*|[A-Z][A-Z0-9_]+',leaf):
            options=ranked(rp,p,bl,n,leaf,nm,'macro',count,owner)
        if len(options)>35:unknown['multiple unrelated same-name roles']+=1;continue
        if options:
            defs=[]
            for op in options:
                pp,lo,hi,ty,sig,effect0,namespace,req,mx=op
                # A native-index preview is source text, not another function's postcondition. Use only explicit return, macro expansion, alias or body interval.
                if ty in ('macro','actual macro definition'):eff=sig
                elif ty=='associated type alias':eff='类型为 '+effect0
                elif ty in ('source body','definition') and effect0 not in ('[]',''):
                    if effect0.startswith('['):
                        try:ee=json.loads(effect0);eff='返回式 '+', '.join(str(v) for v in ee)
                        except ValueError:eff='本体原返回 '+effect0
                    else:eff='本体原返回 '+effect0
                elif ty in ('type','type definition','type declaration','type declaration candidate'):eff='类型原声明 '+sig
                elif ty=='alias':eff='公开关联 '+sig
                else:eff='有序原声明 '+sig
                defs.append((pp,lo,hi,ty,sig,eff))
            uni=set(d0[5] for d0 in defs)
            if len(uni)==1:effect=next(iter(uni))
            else:effect='需按实参类型/模板实例选择；兼容的原重载有 '+str(len(uni))+' 种不同声明或返回。'
            source_ref=defs[0]
            valid=True
        else:defs=[];source_ref=None
        standardcast=leaf in ('reinterpret_cast','static_cast','const_cast','dynamic_cast','bit_cast','addressof','move','forward') or nm.startswith(('reinterpret_cast<','static_cast<','const_cast<'))
        if standardcast:
            effect='reinterpret/bit_cast 与数值转换要区分：前者使用指定表示/地址，static_cast 按被选类型转换，const_cast 调整 cv 资格；move/forward 是值类别转换，实际是否发生资源移动取下游构造。';valid=True
        if decl and not valid:
            # The queried item is an explicit template slot of the *fully reconstructed* declaration. The enclosing named type/output is preserved.
            effect='此类型表达式实际成为 '+decl+'；它没有在这里调用一个同名构造函数。';valid=True
        if not valid and mode=='returned/guard operand' and scope_kind in ('返回给上层','验证或拒绝'):
            effect=scope_kind+' '+scope_result;valid=True
        if not valid and mode in ('named declaration','nested type') and leaf in st:
            # This role is limited to an unevaluated type/declared parameter, proven by lexical syntax in the exact native statement.
            if re.search(r'\b(?:using|typedef|template\s*<|class|struct|decltype)\b',st):effect='在所列原声明内用于类型、基类或模板槽；此语句不自行执行设备操作。';valid=True;stat=ROLE
        if not valid:unknown['needs real callee or data-flow proof']+=1;continue
        if len(effect)>1300:unknown['large result']+=1;continue
        # Do not produce an architecture/result claim for namespaces, forwarding tags, or a compile-only member.
        if mode=='macro' and re.search(r'include|NAMESPACE|COMPILER|REGISTER',effect,re.I):stat=ROLE
        desc=(mode,leaf,args_tpl,args if mode!='macro' else '',scope_kind,scope_result if scope_kind and len(scope_result)<280 else '',effect)
        group=(rp.split('/')[-1],*desc);tag='use-'+hash_text(repr(group))[:13];dest='programming/cuda-cpp/native-inputs-and-selected-effects.md#'+tag
        g[group].append((rp,rv,p,bl,a,b,owner,r['control'],source_ref))
        rec=(axis,orig,r['table_name'],r['physical'],n,stat,dest,rp,rv,p,bl,a,b,nm,args_tpl,args,scope_kind,scope_result,repr(binds),repr(defs),owner,r['control'],effect)
        bank.append(rec);R[axis,orig].append(rec);groupby[mode]+=1
    blocks=defaultdict(list)
    for key,vv in sorted(g.items(),key=lambda q:repr(q[0])):
        project,mode,leaf,tp,args,sk,sr,eff=key;tag='use-'+hash_text(repr(key))[:13];rp,rv,p,bl,a,b,who,ctrl,z=vv[0];link='[调用/声明]('+url(rp,rv,p,a,b)+')'
        if z:link+=' · [候选原定义]('+url(rp,rv,z[0],z[1],max(z[1],min(z[2],z[1]+10)))+')'
        blocks[project,leaf].append('| <a id="'+tag+'"></a>'+htmlcode(tp or args or mode)+' | '+htmlcode(sk+(' '+sr if sr else '') or mode)+' | '+htmlcode(eff)+' | '+link+' |')
    p0='programming/cuda-cpp/native-inputs-and-selected-effects.md';body=['[运行与验证](stream-event-and-validation.md) · [Wiki 入口](../../README.md#by-problem)']
    for (proj,leaf),ls in sorted(blocks.items()):body+=['<details>\n<summary>'+html.escape(proj+' · '+leaf)+'</summary>\n','| 实参或显式类型 | 正常消费位置 | 实际原定义给出的边界 | 原件 |\n|---|---|---|---|\n'+'\n'.join(ls),'</details>']
    outpage(p0,'从实际参数追返回、重载与编译期类型消费','先查所选接口的真实输入与使用上下文，再读固定候选的定义。若原数据仍是泛型参数，能判断的是实际传递的形式和各重载边界；调用者选择实例后再核设备编译与输出。','\n\n'.join(body));patch('programming/cuda-cpp/target-selection.md',[('r16-typed-consumers','### 显式模板参数是否真正作为运行构造参数使用\n\n[按真实声明、原消费者和重载结果区分](native-inputs-and-selected-effects.md)')])
    expected=defaultdict(set)
    for z in c.execute("select k,n from jobs where axis='R11'"):expected[z['k']].add(z['n'])
    h1=[];rr=[]
    for (axis,k),v in R.items():
        if axis=='H1':
            row=v[0];h1.append((k,row[5],row[6],*row[7:]))
        elif {r[4] for r in v}==expected[k]:
            rr.append((v[0][2],v[0][3],'read' if all(r[5]==READ for r in v) else 'catalog',' | '.join(dict.fromkeys(r[6] for r in v)),'全部源位置按相同作用域的真实模板/调用和原形参、可见结果核验；多重载按适用类型限定。'))
    dump('r16_b2_deep_call_members.tsv.gz','member status primary repo revision path blob first last symbol template_arguments original_arguments use_kind enclosing_expression original_bindings definition_evidence caller controls reason',h1);dump('r16_b2_R11_deep_calls.tsv.gz','table physical status primary reason',rr);dump('r16_b2_deep_receipts.tsv.gz','axis key table physical selected_line status primary repo revision path blob first last symbol template_arguments native_arguments use_kind outer_result bindings candidate_definitions caller branch reason',bank)
    print('H1',len(h1),'R11',len(rr),'source uses',len(bank),'groups',len(g),'exceptions',unknown)
def stripspace(s):return re.sub(r'\s+','',s)
if __name__=='__main__':produce()
