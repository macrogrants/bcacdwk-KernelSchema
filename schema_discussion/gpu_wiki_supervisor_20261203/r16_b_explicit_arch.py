"""Keep the preprocessor conditions of actual fixture instantiations visible in the reader tables."""
from r16_b_common import *
from functools import lru_cache
import html
@lru_cache(maxsize=2048)
def controls(repo,bl):
    ls=lines(repo,bl);stack=[];out={};cont=''
    for n,l in enumerate(ls,1):
        l=cont+l.strip()
        if l.endswith('\\'):cont=l[:-1]+' ';continue
        cont='';m=re.match(r'\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b\s*(.*)',l)
        if m:
            kind,exp=m.groups();exp=exp.split('//')[0].split('/*')[0].strip()
            if kind in ('if','ifdef','ifndef'):
                v=(('defined('+exp+')') if kind=='ifdef' else ('!defined('+exp+')') if kind=='ifndef' else exp);stack.append([v,[]])
            elif kind in ('elif','else') and stack:
                prev=stack.pop();taken=prev[1]+[prev[0]];new=exp if kind=='elif' else 'else';stack.append([new,taken])
            elif kind=='endif' and stack:stack.pop()
        else:out[n]=tuple((' && '.join('!('+v+')' for v in prev)+(' && ' if now!='else' else '') if prev else '')+(now if now!='else' else '') for now,prev in stack)
    return out
def main():
    for f,tab,key in [('programming/cute-cpp/warp-gemm-test-cases.md','r16_b_fixture_facts.tsv.gz','start'),('programming/cute-cpp/blackwell-gemm-test-inputs.md','r16_b_blackwell_cases.tsv.gz','definition_start')]:
        by=defaultdict(set)
        for r in records(tab):
            gs=controls(r['repo'],r['blob']).get(int(r[key]),());by[r['primary'].split('#')[-1]].add(' 且 '.join(gs) if gs else '该处没有额外 #if')
        p=W/f;s=p.read_text()
        if '外层编译门限见每行' in s:continue
        inp=[]
        for l in s.splitlines():
            m=re.search(r'<a id="([^"]+)"></a>',l)
            if m and m[1] in by:
                text0='；或 '.join(sorted(by[m[1]]));code='<code>'+html.escape(text0).replace('|','&#124;')+'</code>';l=l.rstrip().removesuffix('|').rstrip()+' · '+code+' |'
            inp.append(l)
        inp[2]+=' 外层编译门限见每行的固定原件一列。';p.write_text('\n'.join(inp)+'\n')
if __name__=='__main__':main()
