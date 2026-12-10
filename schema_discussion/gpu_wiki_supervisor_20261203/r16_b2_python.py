from r16_b2_core import *
from r16_b2_generator import structure,guard
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
import ast,html
pages={'验收':'python-fixture-and-oracle-conditions','选择':'python-dispatch-and-rejection-conditions','形状':'python-input-and-layout-conditions','生成':'python-generation-inputs'}
titles={'验收':'Python CUDA 测试怎样构造输入、对照结果与计时','选择':'Python 入口何时拒绝类型、布局、目标或运行选项','形状':'原 Python 入口的形状、stride、scale 与输出怎样绑定','生成':'生成器和 FFI 注册怎样选择实际传递的配置'}
@lru_cache(200)
def getast(repo,bl):
    ss=lines(repo,bl);src='\n'.join(ss)
    try:t,par=structure(src)
    except SyntaxError:return None,None,{},{}
    by=defaultdict(list);fn_nodes=defaultdict(list)
    memberships={}
    for node in ast.walk(t):
        if not hasattr(node,'lineno'):continue
        if isinstance(node,(ast.stmt,ast.Call,ast.comprehension,ast.keyword,ast.Dict,ast.Constant,ast.Compare,ast.Attribute,ast.List,ast.Tuple,ast.arg)):
            if node.end_lineno-node.lineno<=220:
                for n in range(node.lineno,node.end_lineno+1):by[n].append(node)
        if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):fn_nodes[node.name].append(node)
    return t,par,by,fn_nodes
def compact(s):
    return ' '.join(s.split())
def name_of(node):return ast.unparse(node.func) if isinstance(node,ast.Call) else ''
def closure(node,func,par):
    ids={z.id for z in ast.walk(node) if isinstance(z,ast.Name) and isinstance(z.ctx,ast.Load)}
    dl=[]
    if func is None:return dl
    for a in ast.walk(func):
        if isinstance(a,(ast.Assign,ast.AnnAssign)) and a.lineno<node.lineno:
            ys=a.targets if isinstance(a,ast.Assign) else [a.target]
            ns={z.id for x in ys for z in ast.walk(x) if isinstance(z,ast.Name)}
            if ns&ids:
                val=ast.unparse(a.value) if a.value is not None else ''
                dl.append((a.lineno,','.join(sorted(ns&ids)),val[:700],guard(a,par)[1]))
    return dl
def safe_repr(x):
    if not x:return ''
    # Literal candidate lists are finite; retain every value, grouping exact repeats, instead of transcribing a constructor loop.
    if isinstance(x,(ast.List,ast.Tuple)) and len(x.elts)>5:
        if all(isinstance(q,ast.Call) for q in x.elts):
            kinds={name_of(q) for q in x.elts}
            if len(kinds)==1:return next(iter(kinds))+' 输入集合 '+repr([tuple(ast.unparse(i) for i in q.args)+tuple((v.arg,ast.unparse(v.value)) for v in q.keywords) for q in x.elts])
    return ast.unparse(x)
def resolve(r,t,par,by):
    n=int(re.match(r'\d+',str(r['lo']))[0]) if re.match(r'\d+',str(r['lo'])) else 0
    if not n or n not in by:return None
    nodes=by[n];kind=r['kind'];phr=r['phrase'];base=phr.split('；')[0].split(' = ')[0].split(' ← ')[0]
    def choose(cls):
        q=[x for x in nodes if isinstance(x,cls)]
        return min(q,key=lambda x:(abs(x.lineno-n),x.end_lineno-x.lineno,-x.col_offset)) if q else None
    source=label=outcome='';status=READ;selection=None
    if kind in ('Python assertion','Python 测试谓词'):
        node=choose(ast.Assert)
        if node:selection=node.test;label='要求为真';outcome='原 Python 在此表达式为假时触发断言。'
        else:
            node=choose(ast.Call)
            if not node:return None
            selection=node;label='测试上下文';outcome='以原比较/预期异常或参数化控制验证。'
    elif kind=='Python rejection':
        node=choose(ast.Raise)
        if not node:return None
        selection=node.exc;label='拒绝';outcome='命中此分支抛出 '+(name_of(node.exc) if isinstance(node.exc,ast.Call) else ast.unparse(node.exc) if node.exc else '当前异常')+'。'
    elif kind in ('Python boolean gate','Python 的返回量'):
        node=choose(ast.Return)
        if not node:return None
        selection=node.value;label='返回值';outcome='当前分支的函数结果。'
    elif kind=='参数或形状绑定':
        matches=[a for a in nodes if isinstance(a,(ast.Assign,ast.AnnAssign,ast.AugAssign))]
        node=next((a for a in matches if any(ast.unparse(x)==base for x in (a.targets if isinstance(a,ast.Assign) else [a.target]))),None)
        if not node:node=choose((ast.Assign,ast.AnnAssign,ast.AugAssign))
        if not node:return None
        selection=node.value
        lhs=node.targets if isinstance(node,ast.Assign) else [node.target];label='、'.join(ast.unparse(x) for x in lhs)
        if isinstance(node,ast.AugAssign):label+=type(node.op).__name__+'='
        outcome='该调用路径在使用 '+label+' 前以此式建立配置。'
    elif kind in ('Python 工具/测试调用','测试参数或设备查询','测试/FFI 入口','CuTe DSL operation'):
        cand=[z for z in nodes if isinstance(z,ast.Call)]
        node=next((z for z in sorted(cand,key=lambda x:x.end_lineno-x.lineno) if name_of(z)==base or name_of(z).endswith('.'+base.split('.')[-1])),None)
        if not node:
            node=choose(ast.Call)
            if not node:return None
        selection=node;label='调用 '+ast.unparse(node.func);outcome='给定的输入和选项传入该辅助函数/编译或测试入口；代码本身不是一次设备测量。'
    else:
        node=choose((ast.Assign,ast.Return,ast.Call,ast.Assert,ast.Raise,ast.If,ast.Expr,ast.FunctionDef))
        if not node:return None
        if isinstance(node,ast.FunctionDef):selection=None;label='入口 '+node.name;outcome='固定源函数/注册名；真实适用性与运行独立核。';status=ROLE
        elif isinstance(node,ast.Expr) and isinstance(node.value,ast.Constant) and isinstance(node.value.value,str):
            return ('docstring',node,'源文档/命令示例','结构/定位，原字面内容不当作实际 launch。',None,ROLE)
        elif isinstance(node,ast.If):selection=node.test;label='分支条件';outcome='原项目进入所示分支的条件；标签本身不是发生过的采集。'
        elif isinstance(node,ast.Assign):
            selection=node.value;label=', '.join(ast.unparse(x) for x in node.targets);outcome='原代码记录/配置的值，投影不额外证明设备执行。'
        elif isinstance(node,ast.Return):selection=node.value;label='功能返回';outcome='源函数选择此结果。'
        elif isinstance(node,ast.Raise):selection=node.exc;label='异常';outcome='该分支拒绝。'
        else:selection=node;label='源入口';outcome='按原静态调用和实参解释。'
    return label,node,label,outcome,selection,status
def run():
    c=sql();done=settled();groups=defaultdict(list);out=[];miss=Counter()
    for r in c.execute("select * from corpus where path like '%.py' order by blob,i"):
        if r['i'] in done:continue
        t,par,by,_=getast(r['repo'],r['blob'])
        if not t:miss['syntax']+=1;continue
        z=resolve(r,t,par,by)
        if not z:miss['source role/statement kind']+=1;continue
        what,node,label,outcome,selection,status=z;fn,sc=guard(node,par);caller=fn.name if fn else 'module'
        if fn:
            ancestor=fn;names=[]
            while ancestor in par:
                ancestor=par[ancestor]
                if isinstance(ancestor,(ast.FunctionDef,ast.ClassDef)):names.append(ancestor.name)
            if names:caller='.'.join([*reversed(names),caller])
        expr=safe_repr(selection);near=' / '.join(st for ln,st in sc);p=r['path'];rv=r['revision'];bl=r['blob'];n=node.lineno;e=node.end_lineno;sl=lines(r['repo'],bl)
        if what=='docstring' or selection is None:
            out.append((r['i'],ROLE,'',r['repo'],rv,p,bl,n,e,caller,label,'',near,'','','只由固定字面说明/注册得到入口，不据此增加设备结果；独立适用和输入回实际函数。'));continue
        init=closure(selection,fn,par);uses=[]
        if isinstance(node,(ast.Assign,ast.AnnAssign,ast.AugAssign)):
            names={v.id for a in (node.targets if isinstance(node,ast.Assign) else [node.target]) for v in ast.walk(a) if isinstance(v,ast.Name)}
            which=fn or t
            for c1 in ast.walk(which):
                if isinstance(c1,(ast.Call,ast.Return,ast.If)) and getattr(c1,'lineno',0)>=e and any(isinstance(v,ast.Name) and isinstance(v.ctx,ast.Load) and v.id in names for v in ast.walk(c1)):
                    uses.append((c1.lineno,name_of(c1) if isinstance(c1,ast.Call) else type(c1).__name__))
        if re.search(r'(?:Path\(__file__\)|os\.path\.|logging\.getLogger|argparse\.ArgumentParser|sys\.path\.|open\([^)]*\))',expr) and not re.search(r'CUDA|SM\d|kernel\(|profile|[nt]cu|metrics|target|arch\b',expr,re.I):
            out.append((r['i'],ROLE,'',r['repo'],rv,p,bl,n,e,caller,label,expr,near,repr(init),repr(uses),'此表达式只选择文件/目录、日志或参数解析对象。已保留实际调用者和后续引用，不从该位置推算 GPU 行为。'));continue
        if len(expr)>6500:miss['large fixture/registration value']+=1;continue
        cat='验收' if '/test' in '/'+p or r['kind'] in ('Python assertion','Python 测试谓词','Python 工具/测试调用') and 'test' in caller.lower() else '选择' if what in ('拒绝','要求为真','分支条件','功能返回','返回值','异常') else '生成' if 'generator' in p or 'cutlass_library/' in p or '/jit/' in p or '/cppgen/' in p else '形状'
        # Local defs characterize inferred inputs; verbatim numeric measurements are never imported from these static settings.
        defs=tuple((nm,val) for _,nm,val,_ in init if len(val)<140);key=cat,caller,label,expr,near,defs,outcome
        groups[key].append((dict(r),n,e,repr(init),repr(uses),caller,expr,near,outcome))
    docs=defaultdict(lambda:defaultdict(list))
    for key,xs in sorted(groups.items()):
        cat,caller,label,expr,near,defs,outcome=key;page='programming/cute-dsl/'+pages[cat]+'.md';tag='input-'+hash_text(repr(key))[:13];d=page+'#'+tag;r,n,e,init,uses,*_=sorted(xs,key=lambda a:a[0]['repo']!='reference-projects/cutlass')[0];orig=url(r['repo'],r['revision'],r['path'],n,min(e,n+22))
        msg=htmlcode(expr);ctx=htmlcode(near) if near else '到达该处'
        if defs:ctx+='；'+ '、'.join(htmlcode(k+'='+v) for k,v in defs)
        docs[cat][caller].append('| <a id="'+tag+'"></a>'+htmlcode(label)+' | '+msg+' | '+ctx+' | [L'+str(n)+']('+orig+') |')
        for r,n,e,init,uses,who,source,control,why in xs:out.append((r['i'],READ,d,r['repo'],r['revision'],r['path'],r['blob'],n,e,who,label,source,control,init,uses,why))
    for cat,fn in docs.items():
        page='programming/cute-dsl/'+pages[cat]+'.md';b=['[编程接口入口](layout-and-pipelines.md) · [GPU Wiki](../../README.md#by-problem)']
        for caller,rows0 in sorted(fn.items()):b+=['<details>\n<summary>'+html.escape(caller)+'</summary>\n','| 设置、检查或返回 | 实际表达式 | 外层条件或本地定义 | 原件 |\n|---|---|---|---|\n'+'\n'.join(rows0),'</details>']
        outpage(page,titles[cat],'本页给锁定 Python 调用端的控制流。先确定函数、分支和输入，再看它是改变数值/布局、只构造编译参数、返回一个 host 布尔，还是在实际输出上作比较。条件以执行到该语句为前提。','\n\n'.join(b))
    links=' · '.join('['+titles[k]+']('+pages[k]+'.md)' for k in sorted(docs));patch('programming/cute-dsl/layout-and-pipelines.md',[('r16-cutlass-python-entry','### 从 Python 形状、注册或验证入口追下一步\n\n保留逐调用的实际输入与外层条件。构造 dtype/shape 或生成注册对象与执行设备 kernel 分开核。 '+links)])
    dump('r16_b2_python_members.tsv.gz','member status primary repo revision path blob first last native_scope role actual_expression enclosing_conditions source_input_defs uses reason',out);print('python',len(out),len(groups),miss)
if __name__=='__main__':run()
