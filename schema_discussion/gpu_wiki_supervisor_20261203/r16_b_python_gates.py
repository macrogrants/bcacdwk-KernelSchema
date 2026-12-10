from r16_b_common import *
from r16_b_release import READ
import ast,html
pg='programming/cuda-cpp/flashinfer-input-errors.md'
repo='reference-projects/flashinfer'
by_path={'flashinfer/decode.py':'decode 与 paged KV','flashinfer/prefill.py':'prefill 与 paged/ragged KV','flashinfer/mla/_core.py':'MLA 描述符、缓存与分片','flashinfer/gemm/gemm_base.py':'GEMM 的布局、类型与后端','flashinfer/deep_gemm.py':'DeepGEMM 输入与形状','flashinfer/cute_dsl/attention/wrappers/batch_decode.py':'CuTe DSL 的 batch decode wrapper','flashinfer/cute_dsl/attention/wrappers/batch_mla.py':'CuTe DSL 的 batch MLA wrapper','flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py':'SM12x MoE 路由与量化'}
def esc(t):return '<code>'+html.escape(t).replace('|','&#124;')+'</code>'
def run():
    c=connect();rv=roots()[repo];rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz') if r['repo']==repo};docs=defaultdict(lambda:defaultdict(list));out=[]
    for path,head in by_path.items():
        if not valid_license(rights.get((repo,path),'')):continue
        bl=subprocess.check_output(['git','-C',str(POOL/repo),'rev-parse',rv+':'+path],text=True).strip();ls=lines(repo,bl);tree=ast.parse('\n'.join(ls));parents={}
        for node in ast.walk(tree):
            for child in ast.iter_child_nodes(node):parents[child]=node
        coords=defaultdict(list)
        for r in c.execute("select * from items where axis like '③%' and repo=? and path=? and kind in ('Python assertion','Python rejection')",(repo,path)):
            if isinstance(r['n'],int):coords[r['n']].append(r)
        for node in ast.walk(tree):
            if not isinstance(node,(ast.Assert,ast.Raise)) or node.lineno not in coords:continue
            isassert=isinstance(node,ast.Assert)
            if not isassert and not (isinstance(node.exc,ast.Call) and isinstance(node.exc.func,ast.Name) and node.exc.func.id in ('ValueError','TypeError','NotImplementedError','RuntimeError')):continue
            conditions=[];func=None;owner='';cur=node
            while cur in parents:
                par=parents[cur]
                if isinstance(par,ast.If) and func is None:
                    p=ast.unparse(par.test);conditions.append(p if cur in par.body else 'not ('+p+')')
                if isinstance(par,(ast.For,ast.While,ast.ExceptHandler)) and func is None:conditions=[];break
                if isinstance(par,ast.FunctionDef) and func is None:func=par
                if isinstance(par,ast.ClassDef):owner=par.name
                cur=par
            if not func:continue
            conds=list(reversed(conditions));diag='assert' if isassert else node.exc.func.id
            if isassert:statement=ast.unparse(node.test);scope=' 且 '.join(esc(v) for v in conds) if conds else '抵达断言';effect='须满足 '+esc(statement)
            else:
                if not conds:continue
                statement=conds[-1];scope=' 且 '.join(esc(v) for v in conds[:-1]) if len(conds)>1 else '抵达检查';effect='若 '+esc(statement)+' 则抛 '+esc(diag)
            # Boolean guard values carry the data/operand condition. Pure framework and logging exceptions are outside this table.
            if not re.search(r'dtype|shape|ndim|dim\(|size\(|stride|contiguous|bf16|float|uint|page|backend|scale|head|tensor|block|arch|sm_?\d|layout|num_|workspace|mask|causal|split|kv_|return_lse',statement,re.I):continue
            if len(statement)>320 or any(len(v)>320 for v in conds):continue
            fn=(owner+'.' if owner else '')+func.name;tag='guard-'+hash_text(path+fn+str(node.lineno))[:12];n=node.lineno
            refs=[r['i'] for r in coords[n] if r['kind']==('Python assertion' if isassert else 'Python rejection')]
            if not refs:continue
            start=min(n,parents[node].lineno) if isinstance(parents[node],ast.If) else n
            docs[head][fn].append((tag,scope,effect,url(repo,rv,path,start,node.end_lineno),start,node.end_lineno))
            for i in refs:out.append((i,pg+'#'+tag,READ,repo,rv,path,bl,n,node.end_lineno,fn,' / '.join(conds),diag,statement))
    intro=['# FlashInfer 报错时核哪一个输入','这些分支取自同一版 FlashInfer 的 Python→CUDA/CuTe 调用入口。在调用表列函数且执行到该检查时，条件为真会抛出指定异常；assert 行给出必须成立的谓词。表内保留嵌套后端、数据类型与功能开关。更早的返回和 plan 选择仍可能让调用避开该分支。通过一条本地门禁不能证明整个 kernel 已编译或已在目标设备通过。','例如 decode 时只要 K 或 V 的 cache 是 uint8 且未给 kv_cache_sf，调用会拒绝。用独立指针提供 scale 后，还要核所选 backend、NVFP4 格式和 return_lse 等条件。该版将 HND 的 cache 视图转置为 kernel 使用的 NHD，形状元数据也必须与真实布局配对。[固定正常调用](https://github.com/flashinfer-ai/flashinfer/blob/'+rv+'/flashinfer/decode.py#L1456-L1496) · [后端专用限制](https://github.com/flashinfer-ai/flashinfer/blob/'+rv+'/flashinfer/decode.py#L1554-L1577) · [注意力与 GEMM 入口](attention-and-gemm-dispatch.md) · [Wiki 入口](../../README.md#by-problem)']
    for heading,functions in docs.items():
        intro+=['## '+heading]
        for fn,checks in sorted(functions.items()):
            tbl=['| 外层路径 | 本步判断 | 固定原件 |','|---|---|---|']
            for tag,scope,eff,u,a,b in sorted(checks,key=lambda v:v[-2]):tbl.append(f'| <a id="{tag}"></a>{scope} | {eff} | [L{a}–{b}]({u}) |')
            intro+=['<details>\n<summary>'+html.escape(fn)+'</summary>\n','\n'.join(tbl),'</details>']
    (W/pg).write_text('\n\n'.join(intro)+'\n');dump('r16_b_flashinfer_conditions.tsv.gz','member primary status repo revision path blob start end caller enclosing_branches diagnostic predicate',out)
    append('programming/cuda-cpp/attention-and-gemm-dispatch.md','wrapper-errors','计划成功，为什么真实输入仍被拒绝','输入端执行的 dtype、stride、头数、scale 和后端条件，要结合调用时的配置分开检查。[按实际 FlashInfer 入口与拒绝条件回查](flashinfer-input-errors.md)')
    print(len(out),sum(len(rows) for g in docs.values() for rows in g.values()))
if __name__=='__main__':run()
