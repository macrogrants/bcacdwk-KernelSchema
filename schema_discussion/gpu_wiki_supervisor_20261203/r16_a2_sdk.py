from r16_a2_core import *
import ast
from r03_b_source import Objects
from functools import lru_cache
R='reference-projects/cutlass'
SDK=locks[R]['rev']
def inventory():
    root=POOL/R;prefix='python/CuTeDSL/';buf=subprocess.check_output(['git','-C',root,'ls-tree','-rz',SDK,'python/CuTeDSL/cutlass'])
    ob=Objects(root);symbols=defaultdict(dict);sources={};wild=defaultdict(list);imports=defaultdict(dict)
    for cell in buf.split(b'\0'):
        if not cell:continue
        m,p=cell.split(b'\t',1);p=p.decode()
        if not p.endswith('.py'):continue
        oid=m.decode().split()[-1];body=ob.read(oid);mod=p.removeprefix(prefix).removesuffix('.py').replace('/','.');pkg=mod.endswith('.__init__');mod=mod.removesuffix('.__init__');base=mod if pkg else mod.rpartition('.')[0]
        try:t=ast.parse(body)
        except SyntaxError:continue
        sources[mod]=(p,oid,body)
        for n in t.body:
            if isinstance(n,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)):
                symbols[mod][n.name]=n
            elif isinstance(n,(ast.Assign,ast.AnnAssign)):
                targets=n.targets if isinstance(n,ast.Assign) else [n.target]
                if len(targets)==1 and isinstance(targets[0],ast.Name) and n.value is not None:symbols[mod][targets[0].id]=n
            elif isinstance(n,ast.ImportFrom):
                parts=base.split('.')[:len(base.split('.'))-n.level+1] if n.level else [];to='.'.join([*parts,*([n.module] if n.module else [])])
                for e in n.names:
                    if e.name=='*':wild[mod].append(to)
                    else:imports[mod][e.asname or e.name]=(to,e.name)
    ob.close()
    def resolve(mod,sy,seen=()):
        if (mod,sy) in seen:return []
        seen=seen+((mod,sy),)
        if sy in symbols.get(mod,{}):return [(mod,symbols[mod][sy])]
        if sy in imports.get(mod,{}):
            m,s=imports[mod][sy];return resolve(m,s,seen)
        found={}
        for cl in wild.get(mod,[]):
            for m,n in resolve(cl,sy,seen):found[(m,n.lineno)]=(m,n)
        return list(found.values())
    return sources,symbols,resolve
def run():
    ss,sym,look=inventory();out=[]
    for mod,syms in sym.items():
        for name,n in syms.items():
            p,b,txt=ss[mod];ls=txt.splitlines();h=digest('\n'.join(ls[n.lineno-1:n.end_lineno]));bind=ast.unparse(n.args) if isinstance(n,ast.FunctionDef) else 'class'
            out.append((mod+'.'+name,p,b,n.lineno,n.end_lineno,h,bind,((ast.get_docstring(n) or '').split('\n')[0] if isinstance(n,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)) else ast.unparse(n.value))))
    save('r16_a2_sdk_symbols.tsv.gz','symbol path blob first last sha256 signature purpose',out)
if __name__=='__main__':run()
