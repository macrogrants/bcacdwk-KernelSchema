from pathlib import Path
import ast,json,csv,collections,re
H=Path.home()
F=H/'atrex-kernel-agent/reference-projects/flashinfer'
D=Path(__file__).parent
W=H/'KernelSchema/gpu_wiki'
P=H/'gpu_wiki_portable_work_20261204/gpu_wiki'
trace=list(csv.DictReader((D/'opt08_b_trace_anchor_audit.tsv').open(),delimiter='\t'))
def original(r):
    s=json.loads((F/'tests/trace'/r['src_json']).read_text())
    api=next(t.removeprefix('fi_api:') for t in s['tags'] if t.startswith('fi_api:'))
    parts=api.split('.')
    for end in reversed(range(len(parts))):
        f=F.joinpath(*parts[:end])
        f=f.with_suffix('.py') if f.with_suffix('.py').exists() else f/'__init__.py'
        if f.exists():
            n=ast.parse(f.read_text())
            for v in parts[end:]:n=next(x for x in reversed(n.body) if getattr(x,'name',None)==v)
            return s,api,n,f
    raise ValueError(api)
if __name__=='__main__':
 for r in trace:
    s,a,n,f=original(r)
    args=n.args
    print(r['anchor'],a,n.lineno,ast.unparse(args),ast.unparse(n.returns) if n.returns else [ast.unparse(x.value)[:90] for x in ast.walk(n) if isinstance(x,ast.Return) and x.value][:4])
