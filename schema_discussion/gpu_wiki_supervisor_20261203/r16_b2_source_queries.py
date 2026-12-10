"""Read each unmatched finite R11 atom from its own native class/method/line, retaining its independent denominator."""
from r16_b2_workset import *
from r16_b2_collective import outpage,small
from r16_b2_guard import htmlcode,condition,question
from r16_b2_ptx import ranges,decode
from r16_b2_python import getast,guard
from r16_b2_documents import contexts
from r16_b2_progress import settled
from r09_b_common import rows as native_rows
import ast
pages={'型别':'source-type-and-layout-choices','控制':'source-branch-and-validation-choices','虚拟指令':'source-ptx-and-assembly-forms','Python入口':'source-python-call-choices'}
titles={'型别':'由原声明核类型、形状和接口关联','控制':'由源码控制点判断编译门限、运行前提与实际返回','虚拟指令':'区分文档、字符串与实际 PTX 形式','Python入口':'按原 Python 调用、实参和分支核接口'}
def strip(s):return re.sub(r'\s+','',s.replace('typename ','')).strip(';')
def sourceident(q):
    return q.strip().split(' = ')[0].split(' → ')[0].split(' ← ')[0].removeprefix('调用 ')
def record_file(kind,p):
    return ('programming/ptx/' if kind=='虚拟指令' else 'programming/cute-dsl/' if kind=='Python入口' else 'programming/cute-cpp/')+p+'.md'
def existing():
    x={}
    for name in ('r16_b2_R11_nativeapi.tsv.gz','r16_b2_R11_manual.tsv.gz','r16_b2_R11_targets.tsv.gz','r16_b2_R11_embedded.tsv.gz','r16_b2_R11_docsource.tsv.gz','r16_b2_R11_crossrefs.tsv.gz'):
        if (D/name).exists():
            for r in records(name):x[r['table'],r['physical']]=r
    return x
def returns_actions(block):
    effects=[]
    for node in block:
        if isinstance(node,ast.Raise):effects.append('抛 '+(ast.unparse(node.exc) if node.exc else '原异常'))
        elif isinstance(node,ast.Return):effects.append('返回 '+(ast.unparse(node.value) if node.value else 'None'))
        elif isinstance(node,(ast.Assign,ast.AugAssign,ast.AnnAssign)):
            effects.append('设置 '+ast.unparse(node))
        elif isinstance(node,ast.Expr) and isinstance(node.value,ast.Call):effects.append('调用 '+ast.unparse(node.value))
        elif isinstance(node,ast.If):effects.append('再检查 '+ast.unparse(node.test))
        elif isinstance(node,ast.For):effects.append('遍历 '+ast.unparse(node.iter))
    return effects
def run():
    db0=jobsdb();done=settled();resolved=existing();groups=defaultdict(list);r11=defaultdict(list);h1=[];needs=Counter()
    names0={'类型关联','类型声明','绑定','编译期类型绑定','具名类型关系','编译期类型门类','配置常量','编译门禁','条件编译','运行前提','compile assertion','PTX','PTX spelling','Python assertion','Python boolean gate','API','实参合同','具名 API','Python 工具/测试调用','参数或形状绑定'}
    for row in db0.execute('select * from jobs order by blob,n,axis'):
        q=dict(row);axis=q['axis'];k=q['k'];p=q['path'];bl=q['blob'];rp=q['repo'];n=q['n'];ty=q['kind'];s=q['subj']
        if axis=='H1' and int(k) in done or axis=='R11' and (q['table_name'],str(q['physical'])) in resolved:continue
        if ty not in names0 or not n:continue
        ex=Path(p).suffix.lower();ls=lines(rp,bl)
        if n>len(ls):continue
        line=ls[n-1].strip();subject=sourceident(s);raw=q['statement'];a=q['claim_lo'] or n;b=q['claim_hi'] or n
        if not 1<=a<=n<=b<=len(ls):a=b=n
        scope=q['caller'];control=q['control'];op='';rhs='';detail='';kind='';grade=READ
        if ex=='.py':
            t,par,by,_=getast(rp,bl)
            if not t or n not in by:continue
            cands=by[n];chosen=None
            if ty in ('API','实参合同','具名 API','Python 工具/测试调用'):
                pp=subject.split('(')[0];mx=[x for x in cands if isinstance(x,ast.Call) and (ast.unparse(x.func)==pp or pp.rsplit('.',1)[-1]==ast.unparse(x.func).rsplit('.',1)[-1])]
                if mx:chosen=min(mx,key=lambda x:x.end_lineno-x.lineno);op=ast.unparse(chosen.func);rhs='，'.join([ast.unparse(z) for z in chosen.args]+[(v.arg or '**')+'='+ast.unparse(v.value) for v in chosen.keywords]);detail='实际调用原参数；编译/测试配置与运行证据等级分开。'
                elif re.search(r'(?<!\w)'+re.escape(pp)+r'(?!\w)',line) and re.match(r'^\s*(?:import|from|def|class)\s',line):
                    chosen=next((x for x in cands if isinstance(x,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.ClassDef))),None);op=pp;rhs=line;grade=ROLE;detail='该处仅导入或声明这一定名实体，没有实际调用。'
            elif ty in ('条件编译','运行前提','Python assertion','Python boolean gate','编译门禁'):
                nodes=[x for x in cands if isinstance(x,(ast.If,ast.Assert,ast.IfExp))]
                if nodes:
                    chosen=min(nodes,key=lambda x:(strip(ast.unparse(x.test))!=strip(s),x.end_lineno-x.lineno));op=ast.unparse(chosen.test);rhs='；'.join(returns_actions(chosen.body)[:5]) if isinstance(chosen,ast.If) else '断言必须为真' if isinstance(chosen,ast.Assert) else ast.unparse(chosen.body)+' / '+ast.unparse(chosen.orelse)
                    if isinstance(chosen,ast.If) and chosen.orelse:rhs+='；其余：'+'；'.join(returns_actions(chosen.orelse)[:3])
                    detail='在进入原判断时，所示谓词决定实际执行/返回的选择。'
            elif ty in ('类型声明','类型关联','绑定','参数或形状绑定'):
                nodes=[x for x in cands if isinstance(x,(ast.Assign,ast.AnnAssign)) and any(subject==ast.unparse(targ) for targ in (x.targets if isinstance(x,ast.Assign) else [x.target]))]
                if nodes:chosen=nodes[0];op=subject;rhs=ast.unparse(chosen.value);detail='按此版本设置，技术结果沿实际消费者。'
            if not chosen:continue
            fn,g=guard(chosen,par);scope=fn.name if fn else 'module';control=' / '.join(st for x,st in g);a=chosen.lineno;b=chosen.end_lineno if not isinstance(chosen,(ast.If,ast.FunctionDef,ast.ClassDef)) else min(chosen.end_lineno,chosen.lineno+7);kind='Python入口'
        elif ty in ('类型关联','类型声明','绑定','编译期类型绑定','具名类型关系','编译期类型门类','配置常量'):
            nm=subject
            if not re.fullmatch(r'\w+',nm):continue
            code=raw if ex not in ('.md','.rst') else ' '.join(ls[n-1:min(len(ls),n+15)])
            m=re.search(r'\busing\s+'+re.escape(nm)+r'\s*=\s*([^;]{1,2800});',code)
            if not m:m=re.search(r'\btypedef\s+([^;]{1,1400}?)\s+'+re.escape(nm)+r'\s*;',code)
            if m:op=nm;rhs=flat(m[1]);kind='型别';detail='该实际作用域中的类型关联。仅在给定模板、布局或输入条件下取所列类型。'
            else:
                m=re.search(r'\b(?:static\s+)?(?:constexpr|const)\s+[^;=]{0,120}?\b'+re.escape(nm)+r'\s*=\s*([^;]{1,1100});',code)
                if m:op=nm;rhs=flat(m[1]);kind='型别';detail='该成员的固定初始化/派生量，单位与取值由真实表达式给定。'
                else:
                    m=re.search(r'\b(struct|class|enum(?:\s+class)?)\s+'+re.escape(nm)+r'\b\s*(?:final\b\s*)?(?:(?::(?!:))\s*([^;{]{1,425}))?\s*([;{,>=])',code)
                    if m:
                        op=nm;rhs=m[1]+(' 基类/底层表示 '+m[2].strip() if m[2] else ' 名称');kind='型别';detail='原名和继承/声明在同一源范围核实；普通类型名或模板形参本身不构成一个 GPU 算法选择。';grade=READ if m[2] else ROLE
                    elif nm in line and re.fullmatch(r'(?:typename|class)\s+\w+\s*[,>]?\s*',line):
                        op=nm;rhs=line;kind='型别';grade=ROLE;detail='只是定义当前模板的类型参数，不给出固定实例类型。'
                    else:continue
        elif ty in ('编译门禁','运行前提','条件编译','compile assertion'):
            cond=condition(raw) or condition(' '.join(ls[n-1:min(n+14,len(ls))]))
            if cond:op=cond[1];rhs=question(op) or ('原检查拒绝违反该谓词的实例。'+cond[2]);kind='控制';detail='按原始编译表达式与所在特化检查，真值不能替代完整编译或设备运行。'
            elif re.match(r'\s*#\s*(if|elif|ifdef|ifndef|define|endif)',line):
                op=line;rhs='原分支后紧邻 '+' / '.join(flat(s) for s in ls[n:min(n+4,len(ls))] if s.strip() and not s.strip().startswith('//'));kind='控制';detail='原预处理选择，仅代表相应翻译单元。'
            else:continue
        elif ty in ('PTX','PTX spelling'):
            sp=s.split('；')[0];ss,starts,blocks=ranges(rp,bl);j=bisect.bisect_right(starts,n)-1;aa=blocks[j] if j>=0 and n<=blocks[j][1] else None
            if aa:
                asm=aa[3];tokens=re.findall(r'(?<![\w.])([A-Za-z][\w]*(?:\.[A-Za-z0-9_:]+)+)',asm);need=sp.split('.')
                choices=list(dict.fromkeys(v.rstrip('.') for v in tokens if v==sp or v.startswith(sp+'.') or v.startswith(need[0]+'.') and all(x in v.split('.') for x in need)))
                if len(choices)==1:op=choices[0];a,b=aa[0],aa[1];_,rhs=decode(op,asm);rhs=rhs or '只核定出现的虚拟指令及操作数。';kind='虚拟指令';detail='实际原内联字符串，机器码和动态测量分别取证。'
            elif sp in line:
                op=sp;kind='虚拟指令';rhs=line;grade=ROLE;detail='该文档、诊断或声明出现拼写；未在同源原位置辨出对应 asm 发射。'
        if not kind or not op or not rhs or max(len(op),len(rhs),len(control))>2500:continue
        if grade==ROLE:
            rec=(axis,k,q['table_name'],q['physical'],n,grade,'',rp,q['rev'],p,bl,a,b,op,rhs,scope,control,detail)
            if axis=='H1':h1.append((k,grade,'',rp,q['rev'],p,bl,a,b,op,rhs,scope,control,detail))
            else:r11[k].append(rec)
            continue
        key=(kind,op,rhs,control,scope.split(' / ')[-1].split('(')[0] if kind=='型别' else '',detail);groups[key].append((q,n,a,b,scope,control))
    d=defaultdict(list)
    for key,xs in sorted(groups.items()):
        kind,op,rhs,ctl,subject,desc=key;file=record_file(kind,pages[kind]);tag='source-'+hash_text(repr(key))[:13];dest=file+'#'+tag;q,n,a,b,sc,ctrl=xs[0];src=url(q['repo'],q['rev'],q['path'],a,b).replace('.md#','.md?plain=1#')
        d[kind].append('| <a id="'+tag+'"></a>'+htmlcode(op)+' | '+htmlcode(rhs)+' | '+htmlcode(ctl or subject or sc.split(' / ')[-1].split('(')[0] or '此固定位置')+' | ['+Path(q['path']).name+']('+src+') |')
        for q,n,a,b,sc,st in xs:
            rec=(q['axis'],q['k'],q['table_name'],q['physical'],n,READ,dest,q['repo'],q['rev'],q['path'],q['blob'],a,b,op,rhs,sc,st,desc)
            if q['axis']=='H1':h1.append((q['k'],READ,dest,q['repo'],q['rev'],q['path'],q['blob'],a,b,op,rhs,sc,st,desc))
            else:r11[q['k']].append(rec)
    for k,rs in d.items():
        f=record_file(k,pages[k]);outpage(f,titles[k],'这些补充问题从原选择器的实际物理行重开。对照类型或操作、输入和真实控制条件；具名出现、源分支与实机执行各用自己的证据。','[返回编程问题](../../README.md#by-problem)\n\n<details>\n<summary>查看具体条件和所选结果</summary>\n\n| 符号或谓词 | 结果/实际参数 | 原特化或分支 | 原件 |\n|---|---|---|---|\n'+'\n'.join(rs)+'\n\n</details>')
    anchor='programming/cute-cpp/manual-implementation-decisions.md';links=' · '.join('['+titles[k]+'](../'+record_file(k,pages[k]).split('/',1)[1]+')' for k in sorted(d))
    patch(anchor,[('r16-grounded-source-questions','### 原章与源码选择器还对应哪些具体类型、拒绝条件与 PTX\n\n按物理语句读各自的结果。 '+links)])
    want=defaultdict(set)
    for q in db0.execute("select k,n from jobs where axis='R11'"):want[q['k']].add(q['n'])
    d2=[];w=[]
    for k,vs in r11.items():
        w.extend(vs)
        if {v[4] for v in vs}!=want[k]:continue
        d2.append((vs[0][2],vs[0][3],'read' if all(v[5]==READ for v in vs) else 'catalog',' | '.join(dict.fromkeys(v[6] for v in vs if v[6])),'每个原位置实际恢复固定结构、完整表达式或纯签名/引用角色。'))
    dump('r16_b2_special_query_members.tsv.gz','member status primary repo revision path blob source_first source_last symbol native_result owner controls reason',h1)
    dump('r16_b2_R11_source_queries.tsv.gz','table physical status primary reason',d2);dump('r16_b2_source_query_witness.tsv.gz','axis key table physical original_line status primary repo revision path blob first last subject native_result owner controls reason',w)
    print('R11 new',len(d2),'H1',len(h1),'features',len(groups))
if __name__=='__main__':run()
