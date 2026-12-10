"""Trace actual helper, fixture and property calls through their consuming statement; keep host-only metadata out of measured results."""
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_footprints import Visitor
from r16_a2_python_guards import gate_context,code,flat
from r16_a2_reference_cases import classify,DOCS
from r16_b2_compact_bindings import trienode
import ast,sqlite3,html
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;active={int(r['member']) for r in rows('r16_a2_h1_open.tsv.gz')}|({int(r['member']) for r in rows('r16_a2_py_helper_members.tsv.gz')} if (D/'r16_a2_py_helper_members.tsv.gz').exists() else set());by=defaultdict(list);rec=[];audit=[]
    for z in c.execute("select * from sources where lang='py'"):
        items=[r for r in c.execute("select * from h where repo=? and path=?",(z['repo'],z['path'])) if r['i'] in active and r['kind'] in ('Python 工具/测试调用','测试参数或设备查询','参数或形状绑定','Python boolean gate','Python assertion','Python 的返回量','Python 测试谓词','reference check','CUDA operation','CUDA timing','配置常量','CUDA trace/runner')]
        if not items:continue
        tr=ast.parse(z['raw']);v=Visitor();v.visit(tr);ls=z['raw'].splitlines();fnmap=defaultdict(list);other=defaultdict(list)
        for n in ast.walk(tr):
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)):fnmap[n.name].append(n)
            if isinstance(n,(ast.Assign,ast.AugAssign,ast.AnnAssign,ast.Return,ast.If,ast.Assert,ast.For)):other[n.lineno].append(n)
        for r in items:
            n=r['lo'];hint=r['phrase'];desired=hint.split(' ← ')[0].split('；')[0].strip();q=node=None;kind='';name=''
            if r['kind'] in ('参数或形状绑定','配置常量','Python 的返回量','Python boolean gate','Python assertion','Python 测试谓词'):
                group=other[n];poss=[]
                for a in group:
                    if isinstance(a,ast.Assign):nm=', '.join(flat(t) for t in a.targets);ex=flat(a.value);tp='原赋型'
                    elif isinstance(a,ast.AugAssign):nm=flat(a.target);ex=flat(a);tp='更新源位置'
                    elif isinstance(a,ast.AnnAssign) and a.value:nm=flat(a.target);ex=flat(a.value);tp='原赋型'
                    elif isinstance(a,ast.For):nm=flat(a.target);ex=flat(a.iter);tp='原迭代域'
                    elif isinstance(a,ast.Return) and a.value:nm='return';ex=flat(a.value);tp='返回给上层'
                    elif isinstance(a,(ast.If,ast.Assert)):nm='condition';ex=flat(a.test);tp='分支谓词' if isinstance(a,ast.If) else '必要断言'
                    else:continue
                    if len(ex)>850:continue
                    if (r['kind']=='Python 的返回量')!=(tp=='返回给上层'):continue
                    if r['kind'] in ('Python boolean gate','Python assertion','Python 测试谓词') and tp not in ('分支谓词','必要断言'):continue
                    if r['kind'] in ('配置常量','参数或形状绑定') and tp not in ('原赋型','更新源位置','原迭代域'):continue
                    poss.append((a,nm,ex,tp))
                if len(poss)==1:node,name,ex,kind=poss[0]
            else:
                cs0=[a for a in v.calls[n] if flat(a.func)==desired or flat(a.func).replace(' ','')==desired.replace(' ','') or desired.startswith('pytest.mark.parametrize ') and flat(a.func)=='pytest.mark.parametrize']
                if len(cs0)==1:
                    node=cs0[0];ex=flat(node);name=flat(node.func);kind='原调用'
                    if name=='pytest.mark.parametrize':kind='测试轴'
            if node is None or len(ex)>850:continue
            levels=v.scopes[node];own='.'.join(t.name for t in levels) or '<module>';fn=next((a for a in reversed(levels) if isinstance(a,ast.FunctionDef)),None)
            if fn and any('triton.jit' in flat(d) or 'gluon.jit' in flat(d) for d in fn.decorator_list):
                rec.append((r['i'],OUT,'','该实际函数由非准入 JIT 前端编译，此位置仅是前端内部局部分配、调用或条件，无新的独立工具结果。',z['repo'],z['revision'],z['path'],z['blob'],n,r['hi'],digest(ex)));continue
            vguard=gate_context(node,v);stmt=v.until(node,lambda t:isinstance(t,ast.stmt));use=''
            if isinstance(stmt,ast.Assign):use=', '.join(flat(t) for t in stmt.targets)
            elif isinstance(stmt,ast.AnnAssign):use=flat(stmt.target)
            elif isinstance(stmt,ast.Return):use='返回调用者'
            elif isinstance(stmt,ast.Assert):use='断言检查'
            elif isinstance(stmt,ast.If):use='选择分支'
            elif isinstance(stmt,ast.For):use='确定迭代域'
            if node is stmt and kind in ('分支谓词','必要断言') and isinstance(node,ast.If):
                payload=node.body[0];use=(flat(payload) if not isinstance(payload,(ast.If,ast.For,ast.FunctionDef,ast.While)) else type(payload).__name__+' 分支')
            if len(use)>260:use=type(stmt).__name__+'（见后续原范围）'
            if len(''.join(vguard))>850:continue
            if kind=='测试轴':
                if not fn or not node.args or not isinstance(node.args[0],ast.Constant):continue
                args=str(node.args[0].value).split(',');read={u.id for u in ast.walk(fn) if isinstance(u,ast.Name) and isinstance(u.ctx,ast.Load) and u.lineno>=fn.lineno}
                if any(k.strip() not in read for k in args):continue
                use=fn.name;context='实际测试函数读入这些参数；它们本身不是一次正确性/性能运行。'
            elif 'manual_seed' in name or 'set_default_dtype' in name:context='该调用配置原随机源、设备或数值环境。种子重放/缺省 dtype 不等于被测算子结果。'
            elif re.search(r'cuda\.get_device|device_capability|device_properties',name):context='从被指定的设备取 capability/属性。静态源码能确认查询对象，不能凭 ordinal 填型号。'
            elif re.search(r'assert|allclose|equal|all_match',name,re.I) or '谓词' in kind or '断言' in kind:context='按完整布尔条件、比较值和约束域核对分支/误差，测试条件与设备执行分别保留。'
            elif 'synchronize' in name or 'event' in name.lower():context='该同步/事件属于原设备和 stream，记录它相对调用的位置，不把宿主等待或准备工作自动计为 kernel 时长。'
            elif re.search(r'Tensor|torch\.|\.cuda\(|zeros|contiguous|empty|device|dtype',name+ex):context='依据实际 shape、dtype、设备或内存布局构造/更新的数据。原操作的类型转换与在何处消费都影响可比性。'
            elif kind=='返回给上层':context='返回具有原类型/结构的对象或状态；沿原入口和守卫复核，而不是从变量名推成已运行。'
            else:context='这里的实参/绑定只对其真实函数和分支负责。改变外部回调、上游输入或后端后需重走正常入口。'
            loc_start=fn.lineno if fn else node.lineno;loc_end=fn.end_lineno if fn else min(node.end_lineno,n+1);fsha=digest('\n'.join(ls[loc_start-1:loc_end]));first=n;hi=node.end_lineno if not isinstance(node,(ast.If,ast.For)) else max(n,node.body[0].lineno-1)
            if hi-first>45:continue
            local=fnmap.get(name.split('.')[-1],[]);support=(local[0].lineno,local[0].end_lineno) if len(local)==1 and local[0] is not fn else None
            # Host workflows for rendering/searching project metadata remain catalog relations, not GPU performance questions.
            admin=bool(z['path'].startswith(('gpu-wiki/tools/','gpu-wiki/skills/session-trace-mining/','gpu-wiki/skills/opt-trace-mining/')) and not re.search(r'\b(?:ncu|nsys|cuda\w*|metric|tensor|warp|sm_\d+)\b',ex,re.I))
            if admin:
                rec.append((r['i'],ROLE,'','此原表达式处理档案格式、检索、脱敏或展示；真实函数与是否有设备/采集操作已核，保留为来源角色。',z['repo'],z['revision'],z['path'],z['blob'],first,hi,digest(ex)));continue
            pg=DOCS[classify(z['path'])][0];state=ROLE if kind=='测试轴' or 'manual_seed' in name else READ
            key=(pg,kind,name,ex,tuple(vguard),use,context);by[key].append((r,z['repo'],z['revision'],z['path'],z['blob'],own,first,hi,loc_start,loc_end,fsha,support,state))
    output=defaultdict(lambda:defaultdict(list))
    for key,srcs in sorted(by.items(),key=lambda q:repr(q[0])):
        pg,kind,name,ex,guard,use,ctx=key;tg='helper-'+digest(repr(key))[:14];ad=pg+'#'+tg;r,rp,v,p,b,own,n,h,a,e,sh,sp,st=srcs[0];domain=defaultdict(set)
        for rr,rp1,v1,p1,b1,who,lo,hi,sa,se,sha,support,status in srcs:
            domain[rp1.split('/')[-1]+'@'+v1[:8]].add(Path(p1).name+':'+str(lo));rec.append((rr['i'],status,ad,ctx,rp1,v1,p1,b1,lo,hi,sha));audit.append((rr['i'],ad,who,sa,se,sha,kind,name,ex,guard,use,support or ()))
        src='；'.join(html.escape(k)+' '+html.escape(trienode(d)) for k,d in domain.items());links='[固定行]('+ref(rp,v,p,n,h)+')'
        if sp:links+=' · [同文件唯一具名定义]('+ref(rp,v,p,*sp)+')'
        output[pg][ctx].append('| <a id="'+tg+'"></a>'+code(name)+' | '+code(ex)+' | '+code((' ∧ '.join(guard)+' → ' if guard else '')+(use or own))+' | '+src+' '+links+' |')
    for pg,groups in output.items():
        body='数据设置、运行态检查和结果比较分别看同一函数的实际输入。重复一个 seed、一个 device query 或同一测试轴不增加独立测量次数。'
        for k,ls in groups.items():body+='\n\n<details>\n<summary>'+html.escape(k)+'</summary>\n\n| 原接口或结果 | 输入/关系 | 条件与消费位置 | 版本/出处 |\n|---|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
        wiki_section(pg,'source-python-helper-contracts','宿主工具与测试包装器到底准备、查询或核对了什么？',body)
    save('r16_a2_py_helper_members.tsv.gz','member status primary reason repo revision path blob lo hi scope_or_expression_sha256',rec);save('r16_a2_py_helper_witness.tsv.gz','member primary native_scope first last native_sha256 kind symbol expression guards consuming_target same_file_definition',audit);print(len(rec),Counter(x[1] for x in rec))
if __name__=='__main__':run()
