"""Factor only checked identical contracts. Preserve all old anchor identities and exact per-case actuals."""
from r16_b2_core import *
from r16_b2_guard import htmlcode
from posixpath import basename
def code(s):return '<code>'+html.escape(str(s)).replace('[','&#91;').replace(']','&#93;').replace('|','&#124;').replace('\n',' ')+'</code>'
def bounded(s):return ' '.join(str(s).split())
def pagefile(n):return W/'programming/cuda-cpp'/(n+'.md')
def preserve(n):
    f=pagefile(n);snap=D/('r16_b2_before_results_'+n+'.md.gz')
    if not snap.exists():
        data=f.read_bytes()
        with gzip.open(snap,'wb') as out:out.write(data)
    with gzip.open(snap,'rt') as src:return src.read()
def write(n,s):
    dest=pagefile(n)
    with (D/'r16_b2_publish.lock').open('a') as l:
        fcntl.flock(l,fcntl.LOCK_EX);f,nm=tempfile.mkstemp(dir=dest.parent)
        with os.fdopen(f,'w') as o:o.write(s)
        os.chmod(nm,0o644);os.replace(nm,dest)
row_id=re.compile(r'^\| (<a id="([^"]+)"></a>)')
def links(cell):return re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',cell)
def link(word,u):return '['+word+']('+u+')'
def reg(s):return re.sub(r'\s+','',s)
def sx(r):return url(r['repo'],r['revision'],r['path'],int(r['first']),int(r['last'])).replace('//blob/','/blob/').replace('.md#','.md?plain=1#')
def compact_deep():
    n='native-inputs-and-selected-effects';old=preserve(n);rows=defaultdict(list);recs=list(records('r16_b2_deep_receipts.tsv.gz'));ledger=[];num=Counter();effects_by_source={};more=defaultdict(set)
    for r in recs:rows[r['primary'].partition('#')[2]].append(r)
    def variants(items):
        displayed={};detail=set()
        for r in items:
            dd=ast.literal_eval(r['candidate_definitions']);fam=defaultdict(list)
            for p,a,b,ty,sig,eff in dd:fam[p,a,b].append((ty,sig,eff))
            if not dd:continue
            if not re.search('种不同声明或返回',r['reason']):continue
            vals=[];forms=[];rr=set()
            for (p,a,b),options in fam.items():
                oe=[(ty,sig,e) for ty,sig,e in options if ty=='source body'] or options
                term=oe[0][2]
                normalized=[re.sub(r'^(?:本体原返回 |返回式 )','',e) for _,_,e in options]
                congruent=(len(set(map(reg,normalized)))==1)
                # A second index can record declaration parameters and a syntax-tree return from the very same physical body.
                if len(options)>1 and congruent:
                    term=normalized[0];vals.append(('返回 '+term) if all(e.startswith(('本体原返回 ','返回式 ')) for _,_,e in options) else term)
                elif len(fam)==1 and any(ty=='source body' and e.startswith('本体原返回 ') for ty,sig,e in options):
                    vals.append('原函数返回 '+next(e.removeprefix('本体原返回 ') for ty,sig,e in options if ty=='source body' and e.startswith('本体原返回 ')))
                else:vals.append(term)
                forms.append((p,a,b,tuple((x[0],x[1],x[2]) for x in options)));rr.add((p,a,b))
            if r['symbol'].split('::')[-1] in ('make_shape','make_stride') and len(fam)==1 and all(p=='include/cute/layout.hpp' for p,_,_ in fam) and all('{t...}' in op[-1] for vv in fam.values() for op in vv):
                word='shape 的 extent' if r['symbol'].endswith('shape') else 'stride 的步长';answer='原顺序构造 '+word+' 元组。';kind='tuple'
            elif len(fam)==1:answer=vals[0];kind='one'
            elif len(set(vals))==1:answer=vals[0];kind='same-return'
            else:answer='同名候选有 '+str(len(fam))+' 个不同源码位置，具体形参和调用者实参决定选择。';kind='multiple'
            if r['axis']=='H1':effects_by_source[r['key']]=answer
            displayed[answer]=None;detail.add((r['repo'],r['revision'],r['path'],r['blob'],r['first'],r['last'],r['template_arguments'],r['native_arguments'],r['use_kind'],r['outer_result'],r['branch'],repr(forms),kind,answer))
        return list(displayed),detail
    def block(m):
        lines0=m[0].splitlines();sources=[];drows=[];contract=defaultdict(list);headers=[]
        for ln in lines0:
            mm=row_id.match(ln)
            if not mm:headers.append(ln);continue
            cols=ln.split(' | ');a=mm[2];answers,full=variants(rows[a])
            if not answers:drows.append(ln);continue
            for rr in full:ledger.append((a,*rr));num[rr[-2]]+=1
            kinds={x[-2] for x in full}
            if len(answers)==1 and kinds=={'tuple'}:term=answers[0]
            elif len(answers)>4:term='不同固定调用者或修订有 '+str(len(answers))+' 项独立定义条件；需沿本行的实际类型选择。'
            else:term=' ／ '.join(answers)
            # The input may occur at multiple targets; preserve every distinct branch and use context if the pre-existing row omitted it.
            ctx=sorted({bounded(r['branch']) for r in rows[a] if r['branch']})
            if ctx:cols[1]+='；条件 '+ ' / '.join(code(k) for k in ctx)
            if len(answers)>4:
                term='；'.join(answers)
            key=term;contract[key].append((a,cols));drows.append((a,key,cols))
        if not any(isinstance(x,tuple) for x in drows):return m[0]
        pre=headers[:next(i for i,v in enumerate(headers) if v.startswith('| '))];suffix=['','</details>']
        before=[];cd={}
        for term,sub in contract.items():
            if len(sub)>1 and len(term)>12:
                i=len(cd)+1;cd[term]='条件 '+str(i);before.append('**'+cd[term]+'**　'+code(term))
        tab=['| 实际参数 | 调用者中的使用及分支 | 固定原定义 | 源码 |','|---|---|---|---|'];last={}
        for x in drows:
            if isinstance(x,str):tab.append(x);continue
            a,k,cols=x;cols[2]=cd.get(k,code(k));tab.append(' | '.join(cols))
        return '\n'.join(pre+before+['']+tab+suffix)
    out=re.sub(r'<details>.*?</details>',block,old,flags=re.S)
    # Unaltered fixture macros may have been captured across #define boundaries. Keep only the physical macro body, handling continuations.
    for tag,arr in rows.items():
        if not any(r['symbol'].endswith(('ASSERT_EQ','ASSERT_NEQ')) and '#define' in r['reason'] for r in arr):continue
        raw=arr[0];dd=ast.literal_eval(raw['candidate_definitions']);which=next((x for x in dd if x[3] in ('macro','actual macro definition')),None)
        if which:
            p,lo,hi,*_=which;rr=raw['repo'];rv=raw['revision'];blob=subprocess.check_output(['git','-C',POOL/rr,'rev-parse',rv+':'+p],text=True).strip();ss=lines(rr,blob);a=lo;b=a
            while b<len(ss) and ss[b-1].rstrip().endswith('\\'):b+=1
            exact=bounded(' '.join(ss[a-1:b]));rx=re.compile(r'^\| <a id="'+re.escape(tag)+r'"></a>.*$',re.M)
            def rewrite(mm):
                v=mm[0].split(' | ');v[2]=code(exact);v[1]=code('检查左、右操作数的比较并报告失败');return ' | '.join(v)
            out=rx.sub(rewrite,out)
    # Fix the only mutable explanatory text in the B2 dossiers; append-only source positions and raw extraction remain saved separately.
    fname='r16_b2_deep_call_members.tsv.gz';mr=list(records(fname));save_as='r16_b2_before_deep_reasons.tsv.gz'
    if not (D/save_as).exists():dump(save_as,'member prior_reason',[(r['member'],r['reason']) for r in mr])
    for r in mr:
        if r['member'] in effects_by_source:r['reason']=effects_by_source[r['member']]
    dump(fname,' '.join(mr[0]),[r.values() for r in mr]);write(n,out)
    dump('r16_b2_checked_definition_sites.tsv.gz','anchor repo revision path blob first last tpl arguments use result branch physical_definitions class conclusion',ledger)
    print('definitions',len(ledger),num,len(old.encode()),len(out.encode()),flush=True)
def pick_inputs(rows):
    bag=defaultdict(set)
    for r in rows:
        if r['role']!='实参绑定':continue
        tpl,args=ast.literal_eval(r['native_inputs'])
        if isinstance(args,list):bag[tpl].add(tuple(args))
    return bag
def compact_api():
    n='library-call-and-template-inputs';old=preserve(n);rs=defaultdict(list)
    for r in records('r16_b2_api_source_receipts.tsv.gz'):
        if r['primary'].startswith('programming/cuda-cpp/'+n+'.md#'):rs[r['primary'].partition('#')[2]].append(r)
    lookup={};proof=[];num=Counter()
    def group(m):
        ln=m[0].splitlines();sym=html.unescape(re.search(r'<summary>(.*?)</summary>',m[0],re.S).group(1));table0=next((j for j,v in enumerate(ln) if v.startswith('| ')),None)
        if table0 is None:return m[0]
        items=[];cases=defaultdict(list);input_only={}
        for l in ln[table0+2:]:
            mm=row_id.match(l)
            if not mm:continue
            tag=mm[2];cols=l.split(' | ');xs=rs[tag]
            if not xs:raise ValueError(tag)
            def forms(z):
                a=ast.literal_eval(z['candidate_definitions'])
                return tuple(sorted({(tuple(t),tuple(v),e) for path,bl,first,last,hi,t,v,e in a if t or v or e},key=repr))
            total=set()
            for r in xs:total.update(forms(r))
            bundle=tuple(sorted(total,key=repr));cases[bundle].append(tag);bag=pick_inputs(xs);modes=sorted(bag)
            if len(modes)>1 or modes and modes[0]!='':
                cols[0]+='；显式模板 '+ ' / '.join(code(k or '无显式选择') for k in modes)
            items.append((tag,cols,bundle,bag));proof.append((tag,sym,len(xs),repr(modes),repr(bundle)))
        if not items:return m[0]
        formtags={};shared=[];head=ln[:table0]
        if sym in ('size','cute::size','cosize','make_layout','make_shape','make_stride','make_tensor','composition','coalesce','flat_divide'):
            help0={'size':'size 依输入类型取逻辑大小。对 IntTuple 默认将 extents 连乘；size<I...> 只求所选嵌套 mode。Tensor 委托其 layout，TiledMMA 使用线程布局，ZipLayout 取第一个已约束相容的 layout。','cute::size':'size<I...> 选择相应 mode，未选 mode 时按该类型的逻辑域求大小。','cosize':'Layout 对相应 mode 取 coshape 大小。固定算例 (2,3):(1,4) 的 size 为 6，cosize 为 10；若用于分配，还要换成实际存储类型的字节数。','make_layout':'输入显式 shape 和 stride 时保留二者构造映射。仅给 shape 默认用 LayoutLeft；给 LayoutRight 时从另一端生成紧凑 stride；输入两个 Layout 时把 shape 和 stride 分别成对组合。','make_tensor':'首项是指针或迭代器时以该数据引擎和后续布局建视图；显式元素类型及静态 shape 的 owning 形式另有存储。swizzle 指针特化可把布局的 swizzle 部分移到 engine。','make_shape':'以实参原顺序组合 extent，不分配储存。M,K,L 与 N,K,L 适用于不同输入。','make_stride':'以原顺序组合步长；0 允许广播，1 表示每个该轴单位推进一个地址单位。','composition':'外布局先保留，坐标先经过内布局，按 A(B(c)) 映射。','coalesce':'只对不改坐标到地址映射的 mode 合并；给 profile 时保留其子结构。','flat_divide':'按 tiler 对各 mode 分块，再按 flat_divide 合同展开 tile 与剩余 mode；不能用拼成的一维大小恢复原分片。'}[sym]
            head+=['',help0,'']
        for b,tags in cases.items():
            if not b or len(tags)<2:continue
            kk='returns-'+hash_text(repr((sym,b)))[:12];formtags[b]=kk;ss=[]
            for types,rets,eff in b:
                if not rets and not eff:continue
                ss.append(code(', '.join(types))+' → '+code(' / '.join(rets) or eff))
            if not ss:continue
            shared.append('<a id="'+kk+'"></a>\n\n'+(' **按形参类型选择**　'+'；'.join(ss)).strip());num['shared dictionary']+=1
        tab=['| 类型和有序实参 | 生效条件 | 返回或声明 | 原件 |','|---|---|---|---|']
        for tag,cols,b,bag in items:
            if b in formtags and any(ret or eff for t,ret,eff in b):
                cols[2]='[按参数类型读返回](#'+formtags[b]+')';num['factored']+=1
            tab.append(' | '.join(cols))
        return '\n'.join(head+shared+['']+tab+['','</details>'])
    out=re.sub(r'<details>.*?</details>',group,old,flags=re.S);write(n,out)
    dump('r16_b2_type_directed_returns.tsv.gz','anchor name source_uses template_modes formal_return_pairs',proof);print('API',len(proof),num,len(old.encode()),len(out.encode()),flush=True)
if __name__=='__main__':compact_deep();compact_api()
