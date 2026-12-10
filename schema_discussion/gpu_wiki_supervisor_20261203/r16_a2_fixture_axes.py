"""Tie real parameter decorators to their actual testing function, consumed names and verification path."""
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_python_guards import gate_context,code,flat
from r16_a2_footprints import Visitor
from r16_a2_reference_cases import classify,DOCS,safe_axis
from r16_b2_compact_bindings import trienode
import ast,sqlite3,html
def main():
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row;openids={int(x['member']) for x in rows('r16_a2_h1_open.tsv.gz')} | ({int(x['member']) for x in rows('r16_a2_py_fixture_members.tsv.gz')} if (D/'r16_a2_py_fixture_members.tsv.gz').exists() else set())
    cr=[];taps=[];by=defaultdict(lambda:defaultdict(list))
    for z in db.execute("select * from sources where lang='py' "):
        subset={int(r['lo']):[] for r in db.execute("select * from h where repo=? and path=? and kind='测试参数或设备查询'",(z['repo'],z['path'])) if r['i'] in openids and r['phrase'].startswith('pytest.mark.parametrize')}
        if not subset:continue
        for r in db.execute("select * from h where repo=? and path=? and kind='测试参数或设备查询'",(z['repo'],z['path'])):
            if r['i'] in openids and r['lo'] in subset and r['phrase'].startswith('pytest.mark.parametrize'):subset[r['lo']].append(dict(r))
        src=z['raw'];lines=src.splitlines();tree=ast.parse(src);vis=Visitor();vis.visit(tree);globals_=defaultdict(list)
        for n in ast.walk(tree):
            if isinstance(n,ast.Assign) and not any(isinstance(o,ast.FunctionDef) for o in vis.scopes[n]):
                for a in n.targets:
                    if isinstance(a,ast.Name):globals_[a.id].append(n)
        single={k:a[0].value for k,a in globals_.items() if len(a)==1}
        for fn in ast.walk(tree):
            if not isinstance(fn,ast.FunctionDef) or not fn.name.startswith('test'):continue
            bindings=[];axes=[];physical=[];attrguards=[]
            for dec in fn.decorator_list:
                if not isinstance(dec,ast.Call) or flat(dec.func)!='pytest.mark.parametrize':
                    attrguards.append(flat(dec));continue
                if len(dec.args)<2 or not isinstance(dec.args[0],ast.Constant):continue
                name=dec.args[0].value
                if not isinstance(name,str):continue
                raw=flat(dec.args[1]);vals=safe_axis(dec.args[1],single);dep=[]
                if vals is None:
                    # Unfold genuine source definitions with their control gates; dynamic helpers remain named, not assigned invented values.
                    for k in set(o.id for o in ast.walk(dec.args[1]) if isinstance(o,ast.Name)):
                        for a in globals_.get(k,[])[:8]:
                            val=flat(a.value)
                            if len(val)<=220:dep.append((k,a.lineno,val,gate_context(a,vis)))
                    if not dep and isinstance(dec.args[1],ast.Name):continue
                    vals=raw
                local=[r for r in subset.get(dec.lineno,[]) if name in r['phrase'] or name.replace(' ','') in r['phrase'].replace(' ','')]
                # Account the declared fixture only after verifying its value is read by this test, direct or via fixture injection.
                names=[j.strip() for j in name.split(',')];actual_use={k:sorted({m.lineno for m in ast.walk(fn) if isinstance(m,ast.Name) and isinstance(m.ctx,ast.Load) and m.id==k and m.lineno>=fn.lineno}) for k in names}
                if not all(actual_use.values()):continue
                kw=[flat(v) for v in dec.keywords]
                axes.append((name,vals));bindings.append((name,raw,dep,kw,actual_use));physical+=local
            if not physical:continue
            verified=[];implement=[];skip=[];assertion=[]
            for n in ast.walk(fn):
                if isinstance(n,ast.Assert):
                    x=flat(n.test);assertion.append((n.lineno,x,gate_context(n,vis)));continue
                if not isinstance(n,ast.Call):continue
                op=flat(n.func)
                if re.search(r'(?:^|\.)(assert_\w+|assert[A-Z]\w+|allclose|assert_close|raises|equal)\Z',op) or re.search(r'(?:check_(?:results?|correctness|allclose|output)|compare_[\w]+|_ref_(?:grads|fwd|bwd)|reference_\w+|\w+_reference)\Z',op):
                    verified.append((n.lineno,op,flat(n)[:450],gate_context(n,vis)))
                if op.startswith('pytest.skip') or op=='pytest.xfail':skip.append((n.lineno,gate_context(n,vis),flat(n)[:200]))
                if not op.startswith(('torch.','numpy.','np.','pytest.','random.','math.','os.')) and re.search(r'(attention|attn|mla|gemm|moe|norm|quant|top[_]?k|sampling|decode|cache|rope|softmax|matmul|gdn|linear|flashinfer|launch|infer|fused_|cuda|stf|ssu)',op,re.I):
                    if len(op)<120 and op not in implement:implement.append(op)
            if not verified and not assertion and not implement:continue
            if 'triton' in fn.name.lower() and not implement:continue
            q=classify(z['path']);pg=DOCS[q][0];lo=min([fn.lineno]+[n.lineno for n in fn.decorator_list]);hi=fn.end_lineno;fsha=digest('\n'.join(lines[lo-1:hi]))
            anc='test-axis-'+digest(z['repo']+z['blob']+str(fn.lineno))[:14];ad=pg+'#'+anc
            # Curate axes by exact test, preserving tuples and separate per-argument vs correlated sequences.
            allvals='；'.join(k+'='+v for k,v in axes)
            checks=sorted(set(v[1] for v in verified));results=((' / '.join(checks)) if checks else '原 assert 谓词' if assertion else '函数只列具名调用，未据此确认数值对照')
            if assertion:
                shown=[s for _,s,_ in assertion if len(s)<120];results+=('；实际要求 '+ '；'.join(dict.fromkeys(shown[:2])) if shown else '')
            if len(allvals)>2200:continue
            filt='；'.join(dict.fromkeys(' ∧ '.join(g) if g else s for _,g,s in skip))
            if len(filt)>650:continue
            setup='；'.join(dict.fromkeys(a for a in attrguards if len(a)<180))
            txt='| <a id="'+anc+'"></a>'+html.escape(fn.name).replace('|','&#124;')+' | '+code(allvals)+' | '+code(filt or '无显式运行时 skip')+('；'+code(setup) if setup else '')+' | '+html.escape(', '.join(implement[:6]) or '原测试函数')+'；'+code(results)+' | [原例]('+ref(z['repo'],z['revision'],z['path'],lo,hi)+') |'
            by[pg][z['repo']].append(txt)
            taps.append((ad,z['repo'],z['revision'],z['path'],z['blob'],lo,hi,fsha,fn.name,json.dumps(bindings,ensure_ascii=False),json.dumps(skip,ensure_ascii=False),json.dumps(attrguards,ensure_ascii=False),json.dumps(implement),json.dumps(assertion,ensure_ascii=False),json.dumps(verified,ensure_ascii=False)))
            for r in physical:cr.append((r['i'],ROLE,ad,'pytest 参数是该具名测试的配置输入，实际函数内有读取；原轴精确范围、协同元组、实际调用和验证方式已独立保留。该单独 fixture 不是另一条 GPU 执行证据。',z['repo'],z['revision'],z['path'],z['blob'],r['lo'],r['hi'],fsha))
    for pg,srcs in by.items():
        txt='一个参数同时列出多列（例如 seqlen_q,seqlen_k）时，每一组元组必须一起取；不同装饰器的组合还受原 skip/xfail 与依赖环境限制。只把某种 dtype 放进参数表，不能据此断言已经在该设备跑通。复现时先核真正比较值/参考/异常的步骤；只启动未核数值的路径单列。'
        for rp,ls in sorted(srcs.items()):
            txt+='\n\n<details>\n<summary>'+rp.rsplit('/',1)[-1]+' · '+str(len(ls))+' 个测试入口</summary>\n\n| 测试入口 | 原输入轴 | 运行时筛选与标记 | 实际调用与验证 | 原件 |\n|---|---|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
        wiki_section(pg,'client-test-inputs','改变一个原测试输入时，要与哪些参数一起换？',txt)
    save('r16_a2_py_fixture_members.tsv.gz','member status primary reason repo revision path blob lo hi owner_sha256',cr);save('r16_a2_fixture_consumers.tsv.gz','primary repo revision path blob first last owner_sha256 function axes_and_consumers runtime_skip decorators targets asserts check_calls',taps)
    print(len(cr),'consumed source axes;',len(taps),'test functions')
if __name__=='__main__':main()
