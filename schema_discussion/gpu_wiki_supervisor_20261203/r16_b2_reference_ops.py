from r16_b2_calls import *
from r16_b2_collective import small
from r16_b2_callees import cindex
from r16_b2_templates import angle_fields
from r16_b2_progress import settled
pg='programming/cuda-cpp/reference-operation-registration.md';ci=cindex()
@lru_cache(1000)
def definition(repo,symbol):
    rows=[r for r in ci.execute("select * from defs where repo=? and name=? and body_end>0 and path like 'tools/library/src/reference/%'",(repo,symbol)) if r['req']<=1<=r['maximum']]
    if not rows:
        from r16_b_duplicates import tree
        for pp,bl in tree(repo).items():
            if not (pp.startswith('tools/library/src/reference/') and pp.endswith(('.h','.hpp'))):continue
            ls=lines(repo,bl);raw='\n'.join(ls).encode();mask=clean(raw,True);mm=re.search(rb'(?m)^\s*void\s+'+symbol.encode()+rb'\s*\(\s*Manifest\s*&\s*manifest\s*\)\s*\{',mask)
            if not mm:continue
            op=mm.end()-1;close=pair(mask).get(op)
            if close is None:continue
            ln=lambda at:mask.count(b'\n',0,at)+1
            rows.append({'repo':repo,'path':pp,'blob':bl,'start':ln(mask.index(symbol.encode(),mm.start())),'body_end':ln(close)})
    if not rows:return None
    base=next((r for r in rows if r['path'].endswith('.h')),rows[0]);ls=lines(repo,base['blob']);a,b=base['start'],base['body_end']
    before='\n'.join(ls[max(0,a-30):a-1]);match=list(re.finditer(r'template\s*<',before));formals=[]
    if match:
        q=before[match[-1].end():].strip()
        if q.endswith('>'):
            for param in angle_fields(q[:-1]):
                t,_,de=param.partition('=');v=re.search(r'\b(\w+)\s*$',t)
                if v:formals.append((v[1],flat(de)))
    return base,formals,flat(data(clean('\n'.join(ls[a-1:b]).encode())))
def template_calls(s):
    # Only named reference factory invocations and manifest.append(new ...) are admitted.
    hits=[]
    for m in re.finditer(r'\b(make_[A-Za-z_]\w*|[A-Za-z_]\w*ReferenceOperation)\s*<',s):
        p=m.end()-1;d=1;i=p+1
        while i<len(s) and d:
            d+=(s[i]=='<')-(s[i]=='>');i+=1
        if d:continue
        fields=angle_fields(s[p+1:i-1])
        if not fields:continue
        hits.append((m[1],tuple(fields)))
    return hits
def subst(s,d):
    return re.sub(r'(?<!:)\b[A-Za-z_]\w*\b',lambda m:d.get(m[0],m[0]),s)
@lru_cache(12000)
def expand(repo,name,inputs,depth=0):
    z=definition(repo,name)
    if not z or depth>7:return None
    row,formals,body=z
    if len(inputs)>len(formals):return None
    d={}
    for i,(n,default) in enumerate(formals):
        if i>=len(inputs) and not default:return None
        d[n]=inputs[i] if i<len(inputs) else subst(default,d)
    deps=[(row['path'],row['blob'],row['start'],row['body_end'],name)];out=[]
    for child,params in template_calls(body):
        fields=tuple(compact(subst(v,d)) for v in params)
        if child.endswith('ReferenceOperation'):
            if 'manifest.append' not in body:return None
            out.append((child,fields))
        elif child!=name:
            nxt=expand(repo,child,fields,depth+1)
            if not nxt:return None
            dp,leaves=nxt;deps.extend(dp);out.extend(leaves)
    return (tuple(dict.fromkeys(deps)),tuple(out)) if out else None
def compact(s):return re.sub(r'\s+','',s)
def run():
    c=sql();done={i:v for i,v in settled().items() if v[3]!='r16_b2_reference_factory_members.tsv.gz'};groups=defaultdict(list);out=[];fail=Counter()
    for r in c.execute("select c.*,s.before,s.statement from corpus c join sites s on s.i=c.i where c.path like 'tools/library/src/reference/%' and c.kind in ('模板选取/显式参数','C++ 调用的实参') order by c.blob,c.i"):
        if r['i'] in done:continue
        name=r['phrase'].split(' ← ')[0];sz=leafname=name.split('::')[-1]
        if not re.fullmatch(r'make_[a-zA-Z_0-9]+',sz):continue
        try:n=int(r['lo'])
        except ValueError:continue
        fp=direct(r['repo'],r['blob'],n,sz)
        if len(fp)!=1:fail['native call syntax']+=1;continue
        a,b,tpl,args,*_=fp[0]
        if not(tpl and args.strip()=='manifest'):fail['nonstandard manifest call']+=1;continue
        inp=tuple(compact(v) for v in angle_fields(tpl[1:-1]));v=expand(r['repo'],sz,inp)
        if not v:fail['factory specialization not fully reconstructed']+=1;continue
        deps,leaves=v
        schema=definition(r['repo'],sz)[1];actual={k:inp[j] if j<len(inp) else subst(df,{kk:inp[ii] for ii,(kk,_) in enumerate(schema[:len(inp)])}) for j,(k,df) in enumerate(schema)}
        key=(sz,tuple(actual.items()),leaves);groups[key].append((dict(r),a,b,deps))
    docs=defaultdict(list);w=[]
    for (sz,inputs,outputs),xs in sorted(groups.items()):
        tag='ref-'+hash_text(repr((sz,inputs,outputs)))[:13];dest=pg+'#'+tag;r,a,b,deps=xs[0];providers=sorted({y[1][0] for y in outputs});layouts=sorted({tuple(z for z in arr if 'layout::' in z or z in ('RowMajor','ColumnMajor')) for _,arr in outputs});raw='；'.join(htmlcode(n.strip('_')+'='+small(v)) for n,v in inputs);tables='、'.join('/'.join(small(t) for t in l) for l in layouts)
        docs[sz].append('| <a id="'+tag+'"></a>'+raw+' | '+', '.join(small(v) for v in providers)+' | '+str(len(outputs))+'；'+tables+' | [实际注册]('+url(r['repo'],r['revision'],r['path'],a,b)+') · [终端工厂]('+url(r['repo'],r['revision'],deps[-1][0],deps[-1][2],deps[-1][3])+') |')
        for z,aa,bb,dep in xs:
            out.append((z['i'],READ,dest,z['repo'],z['revision'],z['path'],z['blob'],aa,bb,sz,repr(inputs),repr(dep),repr(outputs),'逐版原工厂按完整形参和默认值展开到 manifest.append 的 provider、类型/scale/布局；属于 reference operation 登记。'))
    body=['[清单与硬件候选的区别](cutlass-library-registration.md) · [Wiki 入口](../../README.md#by-problem)']
    for nm,v in sorted(docs.items()):body+=['## '+nm,'<details>\n<summary>按原选择的类型与精度核实际参考 provider/布局</summary>\n','| 发起工厂的输入与默认项 | 真实 provider | append 次数与实际布局组 | 原件 |\n|---|---|---|---|\n'+'\n'.join(v),'</details>']
    outpage(pg,'CUTLASS 注册的是主机参考、设备参考，还是要计时的候选','从实际模板实例化沿工厂逐层代入类型、复数变换、scale 与默认 ConvertOp，直到 Manifest.append。ReferenceHost/ReferenceDevice 给数学比较或参考执行；被登记为 reference 不证明它是目标卡上最终选择的高性能实现。表中每个布局组合是实际终端模板的有序布局槽。','\n\n'.join(body));patch('programming/cuda-cpp/target-selection.md',[('r16-reference-providers','### 在操作清单看到 GEMM 类型，怎么区分 reference 和目标候选\n\n沿注册工厂核实际 Provider::kReferenceHost / kReferenceDevice 及输入、布局与转换类型。 [追到最终 append 的参考实现](reference-operation-registration.md)')])
    dump('r16_b2_reference_factory_members.tsv.gz','member status primary repo revision path blob first last source_factory actual_inputs_and_defaults full_call_chain emitted_reference_operations reason',out);print(len(out),len(groups),fail)
if __name__=='__main__':run()
