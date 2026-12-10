"""Decode assertions and refusals in their actual Python branch, including real test-only controls."""
import ast,sqlite3,html
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_footprints import Visitor
from r16_a2_reference_cases import DOCS,classify
def esc(v):return html.escape(v).replace('|','&#124;')
def code(v):return '<code>'+esc(v)+'</code>'
def flat(n):return ' '.join(ast.unparse(n).split())
def gate_context(node,visitor):
    ctr=[];cur=node
    while cur in visitor.parents:
        par=visitor.parents[cur]
        if isinstance(par,ast.If):
            ctr.append(('¬(' + flat(par.test)+')') if cur in par.orelse else flat(par.test))
        elif isinstance(par,ast.ExceptHandler):ctr.append('捕获 '+(flat(par.type) if par.type else 'exception'))
        elif isinstance(par,ast.For):ctr.append(flat(par.target)+' ∈ '+flat(par.iter))
        elif isinstance(par,ast.While):ctr.append('while '+flat(par.test))
        elif isinstance(par,ast.FunctionDef):break
        cur=par
    return list(reversed(ctr))
def category(expr):
    x=expr.lower()
    for name,words in [('类型/设备',('dtype','device','sm_version','arch','compute_capability','is_cuda','is_available')),('形状/数量',('shape','dim','ndim','numel','stride','contiguous','len(','batch','seqlen','seq_len','head','size(','divisible','%')),('数值与参考',('allclose','array_equal','isinf','isnan','isfinite','error','torch.equal','expected','atol','rtol','max(','abs(')),('可选状态/接口',('is none','is not none','hasattr','isinstance','not in',' in (',' in [','getattr')),('顺序/配置',('stage','backend','role','group','layout','scale'))]:
        if any(a in x for a in words):return name
    return '其他具体条件'
def run():
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row
    done={int(r['member']) for r in rows('r16_a2_reference_members.tsv.gz')};done.update(int(r['member']) for r in rows('r16_a2_confirmed_dispositions.tsv') if r['axis']=='H1')
    buf={};docs=defaultdict(lambda:defaultdict(dict));receipts=[];ledger=[]
    for sr in db.execute("select * from sources where lang='py'"):
        items=list(db.execute("select * from h where repo=? and path=? and (kind in ('Python assertion','Python rejection','Python 测试谓词','Python boolean gate','测试/运行检验片段','reference check','测试参数或设备查询'))",(sr['repo'],sr['path'])))
        if not items:continue
        tr=ast.parse(sr['raw']);src=sr['raw'].splitlines();v=Visitor();v.visit(tr);positions=defaultdict(list)
        for n in ast.walk(tr):
            if isinstance(n,(ast.Assert,ast.Raise)):positions[n.lineno].append(n)
            if isinstance(n,ast.Call) and flat(n.func) in ('pytest.mark.skipif','pytest.skip','pytest.xfail','unittest.skipIf','pytest.importorskip'):positions[n.lineno].append(n)
        for r in items:
            i=r['i'];loc=r['lo']
            if i in done or loc not in positions:continue
            ops=positions[loc]
            if len(ops)!=1:continue
            n=ops[0];levels=v.scopes[n];fname='.'.join(o.name for o in levels) or '<module>';fn=next((o for o in reversed(levels) if isinstance(o,(ast.FunctionDef,ast.AsyncFunctionDef))),None)
            if fn is None and not isinstance(n,ast.Call):continue
            # Stack classification follows the real frontend. A named external baseline in a mixed test is not itself an admitted frontend implementation.
            if '/triton/' in sr['path'].lower() or 'triton_' in fname.lower() or sr['path'].startswith('triton/'):continue
            conds=gate_context(n,v);q=classify(sr['path']);test=any(o.name.startswith('test_') for o in levels) or '/test_' in sr['path'] or sr['path'].startswith('tests/')
            if isinstance(n,ast.Assert):
                expr=flat(n.test);st='测试要求' if test else '入口或内部要求';msg=flat(n.msg) if n.msg else ''
            elif isinstance(n,ast.Raise):
                if not n.exc or not conds:continue
                ex=n.exc.func if isinstance(n.exc,ast.Call) else n.exc
                if not isinstance(ex,(ast.Name,ast.Attribute)) or len(conds[-1])>400:continue
                expr=conds.pop();st='触发 '+flat(ex);msg=flat(n.exc.args[0]) if isinstance(n.exc,ast.Call) and n.exc.args else ''
            else:
                f=flat(n.func)
                if f in ('pytest.mark.skipif','unittest.skipIf') and n.args:expr=flat(n.args[0]);st='条件满足时跳过测试'
                elif f=='pytest.importorskip' and n.args:expr='无法导入 '+flat(n.args[0]);st='跳过该套件'
                elif conds:expr=conds.pop();st='跳过/预期失败（测试）'
                else:continue
                msg=next((flat(kw.value) for kw in n.keywords if kw.arg=='reason'),'')
            if len(expr)>660 or sum(map(len,conds))>550 or len(msg)>420:continue
            if isinstance(n,ast.Assert) and isinstance(n.test,ast.Constant) and n.test.value is False and not conds:continue
            lo,hi=n.lineno,n.end_lineno;ssha=digest('\n'.join(src[lo-1:hi]));first=fn.lineno if fn else lo;last=fn.end_lineno if fn else hi;fsha=digest('\n'.join(src[first-1:last]))
            # Preserve fully qualified tests, enclosing branches and typed signature; separately retain dependency definitions for local names.
            ids={a.id for a in ast.walk(n) if isinstance(a,ast.Name)}
            if fn and fn not in buf:
                defs=defaultdict(list)
                for a in ast.walk(fn):
                    if isinstance(a,ast.Assign) and len(a.targets)==1 and isinstance(a.targets[0],ast.Name):defs[a.targets[0].id].append((a.lineno,flat(a.value)))
                    elif isinstance(a,ast.AnnAssign) and a.value and isinstance(a.target,ast.Name):defs[a.target.id].append((a.lineno,flat(a.value)))
                buf[fn]=defs
            dep=[]
            if fn:
                for nm in sorted(ids):
                    above=[a for a in buf[fn][nm] if a[0]<lo]
                    if len(above)==1 and len(above[0][1])<=135:dep.append((nm,*above[0]))
            zone='编译/安装' if '/setup' in sr['path'] or sr['path']=='setup.py' else category(expr)
            pg=DOCS[q][0];key=(sr['repo'],sr['blob'],fname,tuple(conds),st,expr,msg);tag='py-guard-'+digest(repr(key))[:13];adr=pg+'#'+tag
            collection=docs[q][(sr['repo'],zone)]
            if tag not in collection:
                label=code(fname)+('；在 '+code(' ∧ '.join(conds)) if conds else '')
                detail=st+' '+code(expr)+('；诊断 '+code(msg) if msg else '')
                deps='；'.join(esc(nm)+'='+code(val) for nm,_,val in dep[:2])
                txt='| <a id="'+tag+'"></a>'+label+' | '+detail+' | '+(deps or '沿该函数输入')+' | ['+Path(sr['path']).name+' L'+str(lo)+']('+ref(sr['repo'],sr['revision'],sr['path'],lo,hi)+') |'
                collection[tag]=txt
            receipts.append((i,READ,adr,'从完整 Python 表达式、原函数与守卫复核；断言、跳过和真实异常分别登记，不作设备测试已执行的声明。',sr['repo'],sr['revision'],sr['path'],sr['blob'],lo,hi,ssha))
            ledger.append((i,adr,fname,first,last,fsha,flat(fn.args) if fn else 'module',json.dumps(conds,ensure_ascii=False),st,expr,msg,json.dumps(dep,ensure_ascii=False)))
        buf.clear()
    for q,cases in docs.items():
        base='比较正常调用和失败分支时，首先区分算子运行路径上的 assert/raise 与测试框架的 skip/xfail。下面的条件来自各自固定版的原函数，预处理步骤、可选结果和调用环境决定是否会到达该行。查询一个维度时保留等号、顺序、dtype 与其他参与字段；一个通过该项的输入仍需满足同一路径的其余条件。'
        for (repo,zone),grp in sorted(cases.items()):
            base+='\n\n<details>\n<summary>'+repo.rsplit('/',1)[-1]+' · '+zone+'（'+str(len(grp))+' 项）</summary>\n\n| 原函数及已进入的分支 | 准入、拒绝或测试动作 | 本地单一定义（如有） | 出处 |\n|---|---|---|---|\n'+'\n'.join(grp.values())+'\n\n</details>'
        wiki_section(DOCS[q][0],'source-python-conditions-'+q,DOCS[q][1]+'的形状变化会触发哪些入口检查、测试条件或例外？',base)
    save('r16_a2_py_contract_members.tsv.gz','member status primary reason repo revision path blob first last sha256',receipts)
    save('r16_a2_py_contract_evidence.tsv.gz','member primary qualified_owner first last scope_sha256 arguments guards action condition diagnostic local_input_definitions',ledger)
    print(len(receipts),'signed Python physical gates')
if __name__=='__main__':run()
