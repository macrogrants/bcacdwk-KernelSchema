"""Normalize operand contracts, launch/test specialization and documented technical quantities.
Works on licensed technical candidates and collapses byte-identical blobs only after checking path permissions."""
import ast
import collections
import csv
import gzip
import hashlib
import os
import re
import warnings
from pathlib import Path
import r03_b_source as S
warnings.filterwarnings('ignore')
TECH='architecture|arch|gpu|cuda|tile|warp|cluster|element|matrix|tensor|stride|alignment|thread|mma|kernel|dtype|shape|stage|layout|memory|register|atomic|epilogue|mainloop|accumul|scalar|broadcast|scale|block|instruction|stream|barrier|reduction|extent|operand|driver|device|benchmark|profile|timer|latency|clock|sample|sync|iteration|numerical|tolerance|precision|quant'
technical=re.compile(TECH,re.I)
name_pat=re.compile(r'\b(?:using|typedef)\s+([A-Za-z_$]\w*)\s*=\s*(.*)')
quantity=re.compile(r'(?<!\w)[~≈<>≥≤+-]?\d[\d,.]*(?:\s*[×x]\s*\d[\d,.]*)*\s*(?:KiB|MiB|GiB|KB|MB|GB/s|GB|B/thread|bytes?(?:/\w+)?|bits?|registers?(?:/thread)?|warps?(?:/SM)?|threads?(?:/block)?|CTAs?(?:/SM)?|cycles?|ns|[uµ]s|ms|(?:T|G|M)FLOP(?:S|/s)?|[TM]B/s|(?:MHz|GHz)|%|[×x])(?=\W|$)',re.I)
hardware=re.compile(r'\b(?:H100|H200|B200|B300|GB200|GB300|L20D|A100|A10|SM[_ ]?\d{2,3}[af]?|gfx\d+|MI\d{3}[Xx]|RTX[ -]?[\d ]{3,})\b',re.I)
gputypes=re.compile(r'\b(?:nv_bfloat16|bfloat16|bf16|half|float(?:16|32|64)?|fp(?:4|6|8|16|32|64)|e[12458]m[01345]|(?:u)?int(?:4|8|16|32|64)(?:_t)?)\b',re.I)
def fragments(s):return re.findall(r'[A-Za-z_]\w*(?:::\w+)*|\d+(?:\.\d+)?|[*%<>=!+/%&|-]{1,3}',s)
def bind_expr(s):
    s=re.sub(r'//.*','',s)
    return S.shortexpr(s,250)
def scope_text(src,n):
    return '; '.join(dict.fromkeys(hardware.findall(src)))+' '+', '.join(dict.fromkeys(gputypes.findall(src)))
def derive(p,s,allowcpp):
    q=p.lower();suf=Path(q).suffix;lines=s.splitlines();ans=[]
    def add(n,e,kind,sub,con,result):
        if result and result!='[complex expression; see original]':ans.append((n,e,kind,sub,con,result))
    if allowcpp and (suf in S.CXX or suf in ('.ptx','.cmake') or p.endswith('CMakeLists.txt')):
        ctx='';conds=[]
        for i,l in enumerate(lines):
            n=i+1;x=l.strip()
            if x.startswith('#if'):conds.append(S.shortexpr(x[1:]))
            elif x.startswith(('#else','#elif')) and conds:conds[-1]='alternate('+conds[-1]+') '+S.shortexpr(x[1:])
            elif x.startswith('#endif') and conds:conds.pop()
            if x.startswith(('//','/*','*')):continue
            m=re.match(r'(?:struct|class|namespace)\s+([A-Za-z_]\w*)',x)
            if m:ctx=m[1]
            cond=' & '.join(conds)
            # Do not reconstruct source blocks. Keep a short type RHS or a signature of its operations/types.
            m=name_pat.search(x)
            if m and technical.search(m[1]) and not re.search(r'Invalid|unused',m[1],re.I):
                parts=[m[2]];j=i
                while ';' not in parts[-1] and j+1<len(lines) and j-i<45:
                    j+=1;parts.append(lines[j].split('//')[0])
                rhs=bind_expr(' '.join(parts).split(';')[0])
                if rhs and rhs!='[complex expression; see original]':add(n,j+1,'编译期类型绑定',ctx,cond,m[1]+' → '+rhs)
                elif rhs:add(n,j+1,'编译期类型门类',ctx,cond,m[1]+' → '+', '.join(dict.fromkeys(re.findall(r'\b\w+(?:::[:\w]+)+',' '.join(parts))))[:230])
            m=re.search(r'\b(?:static\s+)?(?:constexpr|const\s+int)\s+(?:(?:int|auto|size_t|bool|u?int\d+_t|unsigned(?: int)?)\s+)?(\w+)\s*=\s*([^;]+);',x)
            if m and technical.search(m[1]):add(n,n,'配置常量',ctx,cond,m[1]+' = '+bind_expr(m[2]))
            for m in re.finditer(r'\b(?:RUN_TEST|CUTLASS_TEST_L\d+|TEST_P|TYPED_TEST|TEST_F|EXPECT_TRUE|EXPECT_EQ|EXPECT_NEAR|ASSERT_TRUE|CUTE_STATIC_ASSERT|C10_CUDA_CHECK|TORCH_CHECK)\s*\((.*)',x):
                operands=m[1].split('//')[0].split(');')[0].split(', "')[0];key=x[m.start():x.index('(',m.start())]
                if technical.search(x) or 'test' in q or 'ASSERT' in key:add(n,n,'测试/运行检验片段',ctx,cond,key+'；'+bind_expr(operands))
            # Generated launch specializations may contain only an explicit instantiation.
            if ('template' in x or '<' in x) and re.search(r'\b(?:run_mha|run_flash|run_gemm|run_mla|run_fwd|run_bwd|run_moe|cudaFuncSetAttribute)[\w:]*<',x):
                for m in re.finditer(r'(\b(?:run_mha|run_flash|run_gemm|run_mla|run_fwd|run_bwd|run_moe|cudaFuncSetAttribute)[\w:]*)<([^;{}()]*)>',x):
                    add(n,n,'显式特化参数',ctx,cond,m[1]+'；'+bind_expr(m[2]))
            if ('CUDA_ARCH' in x or 'gencode' in x or 'CUDA_VERSION' in x) and re.search(r'\d',x) and (x.startswith(('#if','#elif','if','set(','list(')) or '-gencode' in x):
                ids=re.findall(r'(?:sm|compute)_\d+[af]?|(?<!\w)\d{2,5}(?:\.\d+)?[af]?(?!\w)',x)
                add(n,n,'目标或版本门禁',ctx,cond,', '.join(ids))
    if allowcpp and suf=='.py':
        try:tree=ast.parse(s)
        except (SyntaxError,ValueError,RecursionError):tree=None
        def visit(node,scope='',conds=()):
            if isinstance(node,(ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)):scope=(scope+'.'+node.name).strip('.')
            if isinstance(node,ast.If):
                test=S.shortexpr(ast.unparse(node.test),185)
                for child in node.body:visit(child,scope,conds+(test,))
                for child in node.orelse:visit(child,scope,conds+('else('+test+')',))
                return
            if isinstance(node,ast.Assign) and len(node.targets)==1:
                lhs=ast.unparse(node.targets[0]);val=node.value
                if technical.search(lhs) and isinstance(val,(ast.Constant,ast.List,ast.Tuple,ast.Dict,ast.IfExp,ast.BinOp)) and not (isinstance(val,ast.Constant) and isinstance(val.value,str)):
                    if not any(isinstance(x,ast.Constant) and isinstance(x.value,str) and len(x.value)>55 for x in ast.walk(val)):
                        rv=S.shortexpr(ast.unparse(val),200)
                        if rv!='[complex expression; see original]':add(node.lineno,node.end_lineno,'参数或形状绑定',scope,' & '.join(conds),lhs+' = '+rv)
            if isinstance(node,ast.Call):
                f=ast.unparse(node.func)
                if f.endswith(('parametrize','get_device_capability','get_device_properties','skipif','manual_seed','set_default_dtype')) and ('test' in q or technical.search(q+' '+scope)):
                    if len(f)<95:
                        values=[ast.unparse(a) for a in node.args]
                        # For test parameterization retain dtype names, numeric tuples and explicit keys, not descriptive strings.
                        if f.endswith('parametrize') and node.args and isinstance(node.args[0],ast.Constant):
                            label=str(node.args[0].value)
                        else:label=''
                        rv=S.shortexpr(', '.join(values),210)
                        if rv!='[complex expression; see original]':add(node.lineno,node.end_lineno,'测试参数或设备查询',scope,' & '.join(conds),f+' '+label+'；'+rv)
            for child in ast.iter_child_nodes(node):visit(child,scope,conds)
        if tree:
            try:visit(tree)
            except RecursionError:pass
    if suf in ('.md','.rst'):
        # No prose, raw reports or payloads are copied. These units are hints until a person reads the full sentence.
        heading='';code=False
        for i,l in enumerate(lines):
            x=l.strip()
            if x.startswith(('```','~~~')):code=not code;continue
            if x.startswith('#'):heading=S.safe_key(x)[:85];continue
            if code or x.startswith('|'):continue
            vals=quantity.findall(x)
            if vals and technical.search(x+' '+heading):
                add(i+1,i+1,'文档量纲线索（需语义核）',heading,scope_text(x,i+1),', '.join(vals))
    return ans
def main():
    locks=list(csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t'))
    seen={};fn=S.BASE/'r03_b_contracts.tsv.gz';stats=S.BASE/'r03_b_contract_coverage.tsv.gz'
    scope_masks={}
    if (S.BASE/'r03_b_mixed_frontends.tsv').exists():
        for row in csv.DictReader(open(S.BASE/'r03_b_mixed_frontends.tsv'),delimiter='\t'):
            scope_masks[row['blob']]=[tuple(map(int,rng.split('-'))) for rng in row['function_lines'].split(',')]
    with gzip.open(str(fn)+'.tmp','wt',compresslevel=3) as f,gzip.open(str(stats)+'.tmp','wt',compresslevel=3) as st:
        w=S.tsv(f,'blob|license|canonical_repo|canonical_path|line|end|kind|scope|conditions|derived_value')
        cov=S.tsv(st,'repo|path|blob|license|derived_rows|merged_blob_or_status')
        for row in locks:
            rel=row['path'];rev=row['sha'];key='aka' if rel=='.' else S.safe_key(rel)
            source=S.OUT/(key+'.'+rev[:12]+'.files.tsv.gz')
            if not source.exists():continue
            rep=next(r for r in (S.POOL/rel,S.LIVE/rel) if (r/'.git').exists())
            obj=S.Objects(rep)
            with gzip.open(source,'rt') as fp:
                for r in csv.DictReader(fp,delimiter='\t'):
                    d=r['disposition'];p=r['path'];oid=r['blob'];L=r['license']
                    if d not in ('partial-derived','pending-technical'):continue
                    if Path(p).suffix.lower() not in S.CXX|{'.py','.md','.rst','.cmake','.ptx'} and not p.endswith('CMakeLists.txt'):continue
                    allowcpp=d!='non-target-check' and not S.OTHER.search('/'+rel.rsplit('/',1)[-1]+'/'+p)
                    address=(oid,L,bool(allowcpp),Path(p).suffix.lower())
                    if address in seen:
                        n,cr,cp=seen[address];cov([rel,p,oid,L,n,'same blob: '+cr+' / '+cp]);continue
                    try:src=obj.read(oid)
                    except OSError:cov([rel,p,oid,L,0,'object unavailable']);continue
                    result=derive(p,src,allowcpp)
                    if oid in scope_masks:result=[r for r in result if not any(a<=r[0]<=b for a,b in scope_masks[oid])]
                    seen[address]=(len(result),rel,p)
                    for item in result:w([oid,L,rel,p,*item])
                    cov([rel,p,oid,L,len(result),'本源还有文意/原创/性能归因须核' if result else '此批未得额外关系'])
            obj.close()
    os.replace(str(fn)+'.tmp',fn);os.replace(str(stats)+'.tmp',stats)
if __name__=='__main__':main()
