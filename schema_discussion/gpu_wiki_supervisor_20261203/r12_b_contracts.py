"""Read selected original reference call sites, verify acceptance categories and fixed predicates; no private raw values."""
import ast
import collections
import json
import subprocess
from r12_b_reports import D,read,emit
def raw(rev,path):
    return subprocess.check_output(['git','-C',D.parents[1],'show',rev+':'+path]).decode()
out=[];acc=collections.Counter()
for row in read('r11_a_operators.tsv'):
    batch=row['batch']; rev='448ab852500e244b07dff024418c27e6d097f320' if batch=='20261030' else '2133621f'
    root=row['root'];status=row['acceptance'];name=row['operator']
    if batch=='20261030':
        if status=='certified':
            a=json.loads(raw(rev,root+'/performance/CERTIFIED_BEST.json'));assert a['fixed']['full_pass'] and a['domain']['full_pass']
        else:
            a=json.loads(raw(rev,root+'/performance/ACCEPTANCE.json'));assert status in json.dumps(a)
        ref=root+'/problem/reference.py'
    else:ref=root+'/reference.py'
    src=raw(rev,ref);mod=ast.parse(src);acc[status]+=1
    helpers={}
    for n in ast.walk(mod):
        if isinstance(n,ast.FunctionDef):
            arglist=n.args.posonlyargs+n.args.args
            for i,a in enumerate(arglist):
                if 'swizzl' in a.arg:helpers[n.name]=(a.arg,i,n.lineno)
    for n in ast.walk(mod):
        if not isinstance(n,ast.Call) or not isinstance(n.func,ast.Name) or n.func.id not in helpers:continue
        arg,pos,defline=helpers[n.func.id];val=n.args[pos] if pos<len(n.args) else next((kw.value for kw in n.keywords if kw.arg==arg),None)
        if isinstance(val,ast.Constant) and isinstance(val.value,bool):out.append([name,rev,ref,defline,n.lineno,arg,val.value,'仅证明实际 reference 调用。候选转换、真机输入与 kernel 的路径独立。'])
        else:out.append([name,rev,ref,defline,n.lineno,arg,'默认或动态参数','按该调用现场回查'])
assert acc=={'certified':20,'passed_sampled':22,'accepted_by_user_with_performance_waiver':2,'原包 validation':4}
emit('r12_b_contracts.tsv','operator rev reference helper_line call_line switch bound scope',out)
print(acc,'all swizzl helper calls',len(out))
