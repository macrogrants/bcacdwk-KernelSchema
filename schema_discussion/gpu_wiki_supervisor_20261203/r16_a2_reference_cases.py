"""Recover complete pytest axes and compare-sites, without implying a GPU execution or a test not present in the source."""
import ast,sqlite3,itertools
from r16_a2_core import *
from r16_a2_db import DB
PC='programming/cuda-cpp/'
DOCS={'attention':(PC+'attention-and-gemm-dispatch.md','注意力'),'state':(PC+'recurrent-state-contracts.md','递归状态'),'math':(PC+'grouped-and-quantized-gemm.md','矩阵乘与量化'),'moe':(PC+'moe-routing-and-combine.md','MoE 路由'),'norm':(PC+'vector-copy-tail.md','逐行与向量运算'),'runtime':(PC+'stream-event-and-validation.md','运行时验证')}
def classify(path):
    s=path.lower()
    for key,words in [('state',('delta_rule','/gdn/','/mamba/','/ssu','kda','lightning_attn','recurrent')),('moe',('/moe/','moe_','routing','experts','trtllm_moe')),('attention',('attention','_attn','ffpa','paged','mla','prefill','decode','kv_cache','rope','fmha')),('math',('gemm','linear','group_mm','bmm','blockscale','quant','fp4','fp8')),('norm',('norm','topk','top_k','softmax','activation','reduce','hadamard','rotary'))]:
        if any(w in s for w in words):return key
    return 'runtime'
def fmt(n):return ' '.join(ast.unparse(n).split())
def safe_axis(n,tree_names):
    # Value forms with direct, finite membership. Unknown generators intentionally do not enter this class.
    if isinstance(n,ast.Constant):return repr(n.value)
    if isinstance(n,(ast.Tuple,ast.List)):
        vs=[safe_axis(x,tree_names) for x in n.elts]
        if any(v is None for v in vs):return None
        l,r=('(',')') if isinstance(n,ast.Tuple) else ('[',']')
        return l+', '.join(vs)+r
    if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id in ('torch','np','cutlass'):return fmt(n)
    if isinstance(n,ast.Name) and n.id in tree_names:return safe_axis(tree_names[n.id],{}) 
    if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub) and isinstance(n.operand,ast.Constant):return fmt(n)
    if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='range' and all(isinstance(x,ast.Constant) and isinstance(x.value,int) for x in n.args):
        v=range(*(a.value for a in n.args));return repr(list(v)) if len(v)<=50 else None
    return None
def technical(call):
    return not any(call.startswith(x) for x in ('torch.','np.','numpy.','math.','pytest.','random.','os.','typing.','warnings.','print','len','range','enumerate','list','tuple','dict','zip','isinstance','str','float','int','set','itertools.'))
def main():
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row
    cats=defaultdict(lambda:defaultdict(list));allrows=[];qmem=[];bodies=[]
    for sr in db.execute("select * from sources where lang='py' and (path like 'tests/%' or path like '%/test_%') order by repo,path"):
        raw=sr['raw'];tr=ast.parse(raw);ls=raw.splitlines();module={n.targets[0].id:n.value for n in tr.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
        local=list(db.execute('select * from h where repo=? and path=? order by lo',(sr['repo'],sr['path'])))
        for f in ast.walk(tr):
            if not isinstance(f,ast.FunctionDef) or not f.name.startswith('test_'):continue
            lo=min([f.lineno]+[n.lineno for n in f.decorator_list]);hi=f.end_lineno
            # Only the actual carried assertions/axes get credit. Calls inside an unrelated branch are not closed.
            here=[r for r in local if lo<=r['lo']<=hi and r['kind']in ('测试参数或设备查询','Python assertion','Python 测试谓词','reference check')]
            if not here:continue
            decorators=[];axis_locs=set();gates=[];value_names=[];marker=[]
            for d in f.decorator_list:
                if not isinstance(d,ast.Call):marker.append(fmt(d));continue
                pname=fmt(d.func)
                if pname=='pytest.mark.parametrize' and len(d.args)>=2 and isinstance(d.args[0],ast.Constant):
                    vals=safe_axis(d.args[1],module)
                    if vals is None:break
                    label=str(d.args[0].value);decorators.append(label+'='+vals);value_names.append(label);axis_locs.update(range(d.lineno,d.end_lineno+1))
                else:marker.append(fmt(d))
            else:
                if not decorators or sum(len(x) for x in decorators)>1050 or any('triton' in x.lower() for x in [f.name,sr['path']]):continue
                compare=[n for n in ast.walk(f) if isinstance(n,ast.Call) and fmt(n.func) in ('torch.testing.assert_close','np.testing.assert_allclose','numpy.testing.assert_allclose')]
                if not compare:continue
                if len(compare)>8 or any(len(fmt(q))>240 for q in compare):continue
                comp_locs=set();checks=[];guards=[]
                for n in compare:
                    checks.append(fmt(n));comp_locs.update(range(n.lineno,n.end_lineno+1))
                skiplist=[];rtguards=[]
                for bl in ast.walk(f):
                    if not isinstance(bl,ast.If):continue
                    action=' '.join(fmt(n) for n in bl.body)
                    test=fmt(bl.test)
                    if re.search(r'pytest\.(skip|xfail)\(|^return\b|^raise\b',action):skiplist.append(test)
                    elif any(bl.lineno<=n.lineno<=bl.end_lineno for n in compare):rtguards.append(test)
                if sum(map(len,skiplist+rtguards+marker))>450:continue
                operators=[]
                for node in ast.walk(f):
                    if isinstance(node,ast.Call):
                        n=fmt(node.func)
                        if technical(n) and re.search(r'(attention|attn|decode|prefill|forward|backward|gemm|pack|quant|linear|norm|topk|matmul|reference|\bref[_\w]*|_ref\b|moe|reduce|softmax|fp[48]|flashinfer\.|quack\.|cula\.)',n,re.I) and len(n)<95:
                            if n not in operators:operators.append(n)
                if not operators or len(operators)>21:continue
                actual=[r for r in here if r['lo'] in axis_locs|comp_locs]
                if not actual:continue
                key=(sr['repo'],sr['path'],f.name,lo);q=classify(sr['path']);sig=digest(f.name+sr['blob']+str(lo))[:12];id_='test-contract-'+sig;adr=DOCS[q][0]+'#'+id_
                def esc(t):return t.replace('|','&#124;').replace('\n',' ').replace('<','&lt;').replace('>','&gt;')
                body='*'+f.name.replace('_',r'\_')+'*　'+esc('；'.join(decorators))+'。'
                if marker:body+=' 原测试标记：'+esc('；'.join(marker))+'。'
                if skiplist:body+=' 跳过/提前退出条件：'+esc('；'.join(dict.fromkeys(skiplist)))+'。'
                if rtguards:body+=' 各比较位于如下分支中：'+esc('；'.join(dict.fromkeys(rtguards)))+'，具体配对见原函数。'
                body+='\n\n这里执行的具名操作及参考包括 '+esc('、'.join(operators))+'。实际断言为 '+ '；'.join('`'+esc(s)+'`' for s in dict.fromkeys(checks))+'。 ['+sr['repo'].split('/')[-1]+' 测试]('+ref(sr['repo'],sr['revision'],sr['path'],lo,hi)+')'
                cats[q][sr['repo']].append((id_,body));witness=digest('\n'.join(ls[lo-1:hi]))
                bodies.append((q,adr,sr['repo'],sr['revision'],sr['path'],sr['blob'],lo,hi,witness,f.name,' | '.join(decorators),' | '.join(marker+skiplist),' | '.join(rtguards),' | '.join(operators),' | '.join(checks)))
                qmem +=[(r['i'],READ,adr,'该 pytest 原位置确是列出的有限参数轴或该函数实写的数值断言。源码验收合同，未宣称实际运行。',sr['repo'],sr['revision'],sr['path'],sr['blob'],r['lo'],r['hi'],witness) for r in actual]
    for what,parents in cats.items():
        pg,domain=DOCS[what];intro='从需要验证的算子名找测试。每项保留原修订中的有限参数、跳过条件、调用/参考和明确写出的期望比较。参数元组是联动输入，多个独立 parametrize 的积仍受跳过条件限制。assert_close 的容差要作用于同一组实际值和参考值，两个输出（例如 logits 和更新后的 state）分别比。这里给出的是源码验收条件，设备支持、测试通过和可达吞吐需要对应运行回执。'
        groups=[]
        for r,cases in parents.items():
            groups+=['<details>','<summary>'+r.split('/')[-1]+' 的'+domain+'原用例（'+str(len(cases))+' 个）</summary>','']
            for a,body in cases:groups+=['<a id="'+a+'"></a>','',body,'']
            groups+=['</details>','']
        wiki_section(pg,'frozen-reference-cases-'+what,'在原实现中如何复查'+domain+'的输入范围与输出误差？',intro+'\n\n'+'\n'.join(groups))
    save('r16_a2_reference_tests.tsv.gz','area primary repo revision path blob lo hi function_sha256 function axes skips compare_guards operations assertions',bodies)
    save('r16_a2_reference_members.tsv.gz','member status primary reason repo commit path blob lo hi function_sha256',qmem)
    print(len(bodies),'complete parameter/check test functions;',len(qmem),'explicit native axes/checks',Counter(z[0] for z in bodies))
if __name__=='__main__':main()
