"""Read real Python assignments/returns as input-to-output relations with the original scope, guards and consumers."""
import ast,sqlite3,html
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_footprints import Visitor,target_name
from r16_a2_python_guards import gate_context,code,flat
from r16_a2_reference_cases import classify,DOCS
def explanation(target,expr,value):
    low=(target+' '+expr).lower()
    if isinstance(value,ast.IfExp):return '条件为 '+code(flat(value.test))+' 取 '+code(flat(value.body))+'，其余取 '+code(flat(value.orelse))+'。'
    if isinstance(value,(ast.Tuple,ast.List)):return '按所列顺序组装各槽；复用调用时应保持轴或返回位置顺序。'
    if isinstance(value,ast.Subscript) and '.shape' in expr:return '从输入 shape 的所列轴取 extent；跨布局先重新确认 axis。'
    if isinstance(value,(ast.Call,ast.BinOp)) and any(s in low for s in ('scale','sqrt','rsqrt')):return '按所列分子和因子得到 scale；若源式有 reciprocal 或平方根，保留其方向。'
    if any(s in low for s in ('ceil_div','cdiv','round_up','align_up')):return '为覆盖终点向上取整；计算分块数与有效元素数分开。'
    if isinstance(value,ast.BinOp) and isinstance(value.op,ast.FloorDiv):return '按原正整数域取商，余量是否另行处理须看后续消费者。'
    if isinstance(value,ast.BinOp) and isinstance(value.op,ast.Mult):return '乘积由这些实际轴、元素宽度或线程分组构成；不要另乘已经合并过的维度。'
    if isinstance(value,ast.Call) and re.search('empty|zeros|ones|full|rand|new_tensor|as_tensor',expr):return '形状、dtype、device 与填充值由这次构造决定；随机/未初始化存储还不是参考输出。'
    if 'dtype' in low or 'float' in low or 'int32' in low:return '区分输入精度、运算中间量与输出类型；这条赋型只覆盖所列槽。'
    if any(s in low for s in ('block','tile','thread','warp','cluster','stage','head','seq_len','seqlen')):return '这是该函数的配置或索引输入；哪个分支真正使用它，回到同一函数的后续调用。'
    if isinstance(value,ast.Call) and ('device' in low or 'capability' in low):return '从调用所选设备查询，不以编译 target 或产品别名代填。'
    if isinstance(value,ast.Name) or isinstance(value,ast.Attribute):return '转接当前来源对象的这个值；取值来自上游实参或绑定。'
    if isinstance(value,ast.Constant):return '固定分支内给出的源值。外部调用可覆盖的缺省值与硬件限制分开。'
    if isinstance(value,(ast.Compare,ast.BoolOp,ast.UnaryOp)):return '该表达式生成控制或筛选值，按原短路与比较边界读取。'
    if isinstance(value,ast.Call):return '取具名调用的结果作为本层输入或输出，保留参数顺序与关键字。'
    return '在当前函数的输入与控制条件下，按原表达式构造该值。'
def main():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;done=set()
    for f in ('r16_a2_h1_signed.tsv.gz','r16_a2_py_contract_members.tsv.gz'):
        if (D/f).is_file():done.update(int(r['member']) for r in rows(f) if r.get('witness')!='r16_a2_py_values_members.tsv.gz')
    docs=defaultdict(lambda:defaultdict(lambda:defaultdict(list)));receipts=[];proof=[]
    for z in c.execute("select * from sources where lang='py'"):
        src=z['raw'];ss=src.splitlines();tr=ast.parse(src);v=Visitor();v.visit(tr);defs=defaultdict(list);uses=defaultdict(lambda:defaultdict(list));contexts={}
        for node in ast.walk(tr):
            lv=v.scopes.get(node,());fn=next((n for n in reversed(lv) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))),None)
            if isinstance(node,(ast.Assign,ast.AnnAssign,ast.Return)):defs[node.lineno].append(node)
            k=target_name(node)
            if k and isinstance(getattr(node,'ctx',None),(ast.Store,ast.Load)):uses[fn][k].append((node.lineno,isinstance(node.ctx,ast.Store),node))
        for by in uses.values():
            for k,rs in by.items():rs.sort(key=lambda u:(u[0],u[1]))
        for r in c.execute("select * from h where repo=? and path=? and kind in ('参数或形状绑定','Python 的返回量','配置常量','具名枚举的声明值')",(z['repo'],z['path'])):
            i=r['i'];lo=r['lo']
            if i in done or lo not in defs:continue
            p=z['path'];repo=z['repo'];nodes=defs[lo]
            if len(nodes)!=1:continue
            n=nodes[0];lv=v.scopes[n];fn=next((o for o in reversed(lv) if isinstance(o,(ast.FunctionDef,ast.AsyncFunctionDef))),None);who='.'.join(o.name for o in lv) or '<module>';val=n.value
            if val is None:continue
            ret=isinstance(n,ast.Return);target='return' if ret else ', '.join(flat(a) for a in n.targets) if isinstance(n,ast.Assign) else flat(n.target)
            if (ret and r['kind']!='Python 的返回量') or (not ret and r['kind']=='Python 的返回量'):continue
            if not ret and r['phrase'].split(' = ')[0] not in (target,*target.strip('()').split(', ')) and r['kind']=='参数或形状绑定':continue
            expr=flat(val);conds=gate_context(n,v)
            if len(expr)>760 or sum(map(len,conds))>700 or 'lambda ' in expr:continue
            if len(expr)>270 and isinstance(val,(ast.Dict,ast.JoinedStr)):continue
            if re.search(r'AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{20}|BEGIN (?:RSA |EC )?PRIVATE KEY',expr):continue
            sourcescope=(fn.lineno,fn.end_lineno) if fn is not None else (lo,n.end_lineno);fu=digest('\n'.join(ss[sourcescope[0]-1:sourcescope[1]]));sha=digest('\n'.join(ss[n.lineno-1:n.end_lineno]));cons=[]
            if not ret:
                tz=[k for k in uses[fn] if k in target.strip('()').split(', ')]
                for nm in tz:
                    for pl,store,user in uses[fn][nm]:
                        if pl<=n.end_lineno:continue
                        if store:break
                        st=v.until(user,lambda q:isinstance(q,ast.stmt));frag=flat(st.test) if isinstance(st,(ast.If,ast.While)) else flat(st.iter) if isinstance(st,ast.For) else flat(st) if st and not isinstance(st,ast.ClassDef) else ''
                        if frag:cons.append((pl,frag))
            adm=bool(re.search(r'(?m)^\s*(?:from cutlass\b|import cutlass\b)|@cute\.(?:kernel|jit)',src));is_triton=bool(fn and any('triton.jit' in flat(t) or 'triton.autotune' in flat(t) for t in fn.decorator_list))
            if is_triton:
                receipts.append((i,OUT,'','原函数带 Triton JIT/autotune 装饰器；所选行仅定义该前端的局部参数/返回，未包含独立工具、目标卡或报告读数。',repo,z['revision'],p,z['blob'],lo,n.end_lineno,sha))
                continue
            if (p.startswith('gpu-wiki/tools/') or p in ('setup.py','build_backend.py')) and re.search('PATH|DIR|ROOT|FILE|WIKI|SEED|URL',target,re.I) and re.search(r'Path\(|\.parent|os\.path|\.resolve\(|https?://',expr) and 'arch' not in target.lower() and not ret:
                receipts.append((i,ROLE,'','固定工具查找输入来源/工作目录的路径表达式，实际使用方见本范围；无设备运算、测量或变体选择。',repo,z['revision'],p,z['blob'],lo,n.end_lineno,sha));continue
            if fn is None and not adm and not re.search(r'(dtype|arch|tile|shape|cfg|config|block|cluster|support|align|warp|stage|device)',target,re.I):continue
            if not cons and not ret and fn and not target.startswith('self.'):continue
            if not adm and not ret and not re.search(r'(?i)(scale|dtype|\bN\b|\bK\b|\bM\b|batch|head|shape|size|chunk|len|block|warp|tile|align|device|red|quant|mode|kernel|backend|num_|rank|sm_|epilogue|stage|layout|axis|stride|dim)',target):continue
            q=classify(p);pg=('programming/cute-dsl/operator-entry-points.md' if adm and q!='math' else 'programming/cute-dsl/layout-and-pipelines.md' if adm else DOCS[q][0])
            st=READ;role='输出' if ret else '局部配置'
            ky=(repo,z['blob'],who,target,expr,tuple(conds));anc='binding-'+digest(repr(ky))[:13];adr=pg+'#'+anc;why=explanation(target,expr,val);sm=Path(p).name
            consumer='调用方收到返回值' if ret else code(cons[0][1][:130])+' [消费 L'+str(cons[0][0])+']('+ref(repo,z['revision'],p,cons[0][0])+')' if cons else '在对象成员或模块导出；本处未证明设备发射'
            # Abbreviate a long consumer *label* only; the condition and complete native consumer are preserved below.
            line='| <a id="'+anc+'"></a>'+code(target)+' | '+(code(' ∧ '.join(conds))+' → ' if conds else '')+code(expr)+' | '+why+' '+consumer+' | [L'+str(lo)+']('+ref(repo,z['revision'],p,lo,n.end_lineno)+') |'
            docs[pg][repo][(sm,who)].append((anc,line))
            receipts.append((i,st,adr,'已核 '+role+'的源表达式、控制条件与消费身份；声明/测试值不冒充实测。',repo,z['revision'],p,z['blob'],lo,n.end_lineno,sha))
            proof.append((i,adr,who,*sourcescope,fu,flat(fn.args) if fn else '',target,expr,json.dumps(conds,ensure_ascii=False),json.dumps(cons,ensure_ascii=False)))
    for pg,rs in docs.items():
        text='先选原调用函数，再按本次输入代入其 shape、精度或可选参数。局部名字相同的值可能分别控制布局、CTA 数、scale 或返回状态。原分支中的缺省值、经 API 计算的值与原作者的运行实测各按证据层级读。'
        for repo,spec in sorted(rs.items()):
            text+='\n\n<details>\n<summary>'+repo.rsplit('/',1)[-1]+' · 按文件与实际函数查</summary>\n'
            for (sm,own),cs in sorted(spec.items()):
                text+='\n**'+html.escape(sm)+' · '+html.escape(own)+'**\n\n| 结果 | 何时取何值 | 如何使用 | 固定原件 |\n|---|---|---|---|\n'+'\n'.join(dict(cs).values())+'\n'
            text+='\n</details>'
        wiki_section(pg,'python-value-contracts','同一实现中的 shape、类型、缩放或返回值是哪一层决定的？',text)
    save('r16_a2_py_values_members.tsv.gz','member status primary reason repo revision path blob lo hi sha256',receipts)
    save('r16_a2_py_values_evidence.tsv.gz','member primary qualified_owner owner_start owner_end owner_sha256 signature target actual_value guards consumers',proof)
    print(len(receipts),Counter(r[1] for r in receipts))
if __name__=='__main__':main()
