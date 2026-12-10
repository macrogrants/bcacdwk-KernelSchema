from r16_b2_core import *
from r16_b2_generator_replay import BASE
from r16_b2_guard import htmlcode
from r16_b2_collective import outpage
from r16_b2_progress import settled
import ast
pg='programming/cuda-cpp/cutlass-library-registration.md'
def structure(text):
    tree0=ast.parse(text);parents={}
    for node in ast.walk(tree0):
        for child in ast.iter_child_nodes(node):parents[child]=node
    return tree0,parents
def guard(n,par):
    path=[];fn=None;cur=n
    while cur in par:
        pt=par[cur]
        if isinstance(pt,(ast.FunctionDef,ast.AsyncFunctionDef)):
            fn=pt;break
        if isinstance(pt,ast.If):path.append((pt.lineno,('' if cur in pt.body else 'not ')+ast.unparse(pt.test)))
        elif isinstance(pt,ast.For):path.append((pt.lineno,'for '+ast.unparse(pt.target)+' in '+ast.unparse(pt.iter)))
        cur=pt
    return fn,list(reversed(path))
def run():
    done=settled();c=sql();input_runs=list(records('r16_b2_generator_runs.tsv'));allruns={};objs=[];traces=[];proto=defaultdict(list);rowsout=[];admissible={}
    for run in input_runs:
        tr=run['source_tree'];lab=run['run'];of=BASE/tr/(lab+'.json.gz');obj=BASE/tr/(lab+'-objects.tsv.gz')
        with gzip.open(of,'rt') as f:result=json.load(f)
        assert result['worker']==hashlib.sha256((D/'r16_b2_generator_worker.py').read_bytes()).hexdigest()
        z=defaultdict(lambda:defaultdict(set));nobs=0
        with gzip.open(obj,'rt') as f:
            for rr in csv.DictReader(f,delimiter='\t'):
                nobs+=1;ctxt=rr['origin'];flag=bool(int(rr['accepted']))
                key=ctxt,flag;z[key]['ordered_tensor_signatures'].add(rr['ordered_tensors']);z[key]['cta_tile_and_cluster'].add(rr['cta_tile']+' / '+rr['cluster']);z[key]['mma_shapes'].add(rr['instruction_shape'])
                objs.append((tr,lab,*rr.values()))
        assert nobs==int(run['prefilter_candidates'])
        perfn=defaultdict(dict)
        for origin,acc,num,first,last,forms,ds in result['cases']:
            perfn[origin][acc]=(num,first,last,forms,ds,z[origin,acc])
        for fn,ns in result['trace'].items():traces.append((tr,lab,fn,packed(ns)))
        if lab=='all':
            for rp,p,bl in json.loads(run['parent_records']):allruns[rp]=(run,result,perfn)
        for fn,counts in perfn.items():
            src=run['parent'];rev=run['revision'];bl=run['generator_blob'];fpath='python/cutlass_library/generator.py';ls=lines(src,bl);loc=next(i for i,l in enumerate(ls,1) if l.startswith('def '+fn+'('))
            passed=counts.get(True,(0,None,None,[],None,{}));culled=counts.get(False,(0,None,None,[],None,{}))
            ver=tuple(sorted(set((major,minor,patch,ok) for name,v,major,minor,patch,ok in result['version'] if name==fn)))
            fact=(fn,lab,run['architectures'],run['toolkit'],ver,passed[0],culled[0],passed[4],culled[4]);proto[fact].append((run,loc,passed,culled))
    assert objs and traces
    dump('r16_b2_generator_objects.tsv.gz','source_tree run generating_function outer_driver accepted original_procedural_name operation_kind gemm_kind arch actual_tensors accumulator instruction_shape cta_tile cluster stages kernel_schedule epilogue_schedule',objs)
    dump('r16_b2_generator_visited.tsv.gz','source_tree run function executed_source_lines',traces)
    docs=defaultdict(list);by_run_fn={}
    for fact,xs in sorted(proto.items(),key=lambda k:repr(k[0])):
        fn,lab,arch,tk,ver,yes,no,hy,hn=fact;tag='registered-'+hash_text(repr(fact))[:12];d=pg+'#'+tag
        for run,loc,passed,culled in xs:by_run_fn[run['source_tree'],fn,lab]=d
        run,loc,passed,culled=xs[0];r0=(passed if passed[0] else culled);sample=r0[1];features=r0[5]
        if sample is None:continue
        relevant=[(k,e,l,a) for k,e,l,a in sample[4]];sel=', '.join(k+'='+str(e)+'/'+str(l)+'/'+str(a) for k,e,l,a in relevant[:4])
        p0=sample[0];tiles=len(features['cta_tile_and_cluster']);types=len(features['ordered_tensor_signatures'])
        prereq='、'.join('.'.join(map(str,(x,y,z)))+(' 通过' if ok else ' 拒绝') for x,y,z,ok in ver) or '由调用者/过滤配置决定'
        case=(htmlcode(sel)+'，MMA '+htmlcode(sample[6])+'，CTA/cluster '+htmlcode((sample[7],sample[8])))
        doc=f'| <a id="{tag}"></a>'+htmlcode(fn)+' | '+htmlcode(tk)+'；'+prereq+f' | {yes} / {no} | '+f'{types} 种 A/B/C/D 等有序输入，{tiles} 种 CTA/cluster；'+case+' | [定版生成器]('+url(run['parent'],run['revision'],'python/cutlass_library/generator.py',loc,min(loc+9,len(lines(run['parent'],run['generator_blob']))))+') |'
        domain=re.match(r'GenerateSM(\d+)',fn);docs[domain[1] if domain else '构建辅助'].append(doc)
    b=['[编译目标与 tag](target-selection.md) · [GPU Wiki](../../README.md#by-problem)', '## SM103 的 12.9 与 13.0 对照','用相同 SM103a 请求，直接执行原 GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled：CUDA 12.9.0 在 13.0 门限前返回，实际创建并登记 0 个对象；13.0.0 的同一调用产生 1,080 个候选，在相同 manifest 过滤下均被接收。这里的粒度是生成的操作记录，不能代替 sm_103a 的实际汇编、设备验证或吞吐。每版的 grouped、布局、对齐与 scale 在生成器的真实输出中分别保留。']
    for g,ds in sorted(docs.items()):
        b+=['## SM'+g if g.isdigit() else '## '+g,'<details>\n<summary>按原函数与发布版本查看已产生和已过滤的操作</summary>\n','| 固定函数 | toolkit/该函数实际检查 | Manifest 接纳 / 筛除 | 一个实际候选与同类域大小 | 原件 |\n|---|---|---|---|---|\n'+'\n'.join(ds),'</details>']
    outpage(pg,'CUTLASS 的生成候选为什么未必出现在实际注册表','运行各固定 Python 源树原生 GenerateSM 入口、原 Manifest.append 和它的过滤器。全架构对照统一请求 CUDA 13.1.0、空 kernels 过滤及该版可表示的目标集合；SM103 单函数对照另固定 toolkit。形状、元素/布局/对齐、调度及生成名称来自真实 operation 对象。以下将生成前置输入、已接纳和被裁减的对象分开。','\n\n'.join(b))
    patch('programming/cuda-cpp/target-selection.md',[('r16-registered-kernels','### 生成器支持的名字为何在当前筛选下没有候选\n\n核生成函数的 CUDA toolkit 门限，再核实际 append 的 operation 与 Manifest 过滤配置。 [CPU 重放的候选数和 SM103 边界](cutlass-library-registration.md)')])
    for repo,(run,res,perfn) in allruns.items():
        tr=run['source_tree'];p='python/cutlass_library/generator.py';bl=next(b for rp,pa,b in json.loads(run['parent_records']) if rp==repo);s='\n'.join(lines(repo,bl));tree0,par=structure(s);allnodes=list(ast.walk(tree0));funcs=sorted((f.lineno,f.end_lineno,f.name,f) for f in tree0.body if isinstance(f,ast.FunctionDef))
        for r in c.execute("select * from corpus where repo=? and path=?",(repo,p)):
            if r['i'] in done or not str(r['lo']).isdigit():continue
            n=int(r['lo']);i=bisect.bisect_right([v[0] for v in funcs],n)-1
            if i<0 or n>funcs[i][1]:continue
            a,b,fn,func=funcs[i];d=by_run_fn.get((tr,fn,'all'))
            if not d:continue
            hits=res['trace'].get(fn,[]);nodes=[v for v in ast.walk(func) if hasattr(v,'lineno') and v.lineno<=n<=v.end_lineno]
            assign=[v for v in nodes if isinstance(v,(ast.Assign,ast.AnnAssign,ast.AugAssign))]
            gate=[v for v in nodes if isinstance(v,ast.If)]
            if r['kind']=='参数或形状绑定' and assign:
                x=min(assign,key=lambda v:v.end_lineno-v.lineno);lhs=x.targets if isinstance(x,ast.Assign) else [x.target]
                identifiers={k.id for tar in lhs for k in ast.walk(tar) if isinstance(k,ast.Name)};sources=[]
                for v in ast.walk(func):
                    if isinstance(v,ast.Call) and v.lineno>=x.lineno and any(isinstance(k,ast.Name) and isinstance(k.ctx,ast.Load) and k.id in identifiers for k in ast.walk(v)):
                        sources.append((v.lineno,ast.unparse(v.func)))
                if not sources:continue
                boundary='普通生成入口已执行到这行' if n in hits else '源备选分支没有在这一默认工况执行，不能统计为该运行的新增 operation'
                rowsout.append((r['i'],ROLE,d,repo,r['revision'],p,bl,n,fn,ast.unparse(x),repr(guard(x,par)[1]),repr(sources),boundary,'原变量作为该版本生成配置传给构造或选择；完整候选输出、过滤后集合与未执行分支分开。'))
            elif r['kind']=='' and ('SM' in r['phrase'] or r['tab']=='r03_b_target_actions.tsv.gz'):
                rowsout.append((r['i'],ROLE,d,repo,r['revision'],p,bl,n,fn,lines(repo,bl)[n-1],repr(ver if fn in perfn else ''),'实际原函数的版本/输入门禁','生成对象域须回实际 Manifest 选择','本源位置记录生成器的目标标签。配置、候选与真机执行为不同证据。'))
    dump('r16_b2_generator_members.tsv.gz','member status primary repo revision path blob line actual_function source_expression controlling_branches use_sites observed_boundary reason',rowsout);print(len(objs),'objects',len(proto),'families',len(rowsout),'members')
if __name__=='__main__':run()
