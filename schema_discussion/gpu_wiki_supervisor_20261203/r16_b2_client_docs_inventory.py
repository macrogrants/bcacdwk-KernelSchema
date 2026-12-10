from r16_b2_core import *
from r09_b_common import rows as native_rows
from r13_b_catalog import unpack
def setup():
    h=list(records('r16_a2_docs_B_h1.tsv.gz'));q=list(records('r16_a2_docs_B_R11.tsv.gz'));rq=defaultdict(set)
    for r in h+q:rq[r['table']].add(int(r['physical']))
    old={}
    for t,ks in rq.items():
        for i,z in native_rows(t):
            if i in ks:old[t,i]=z
    result=[]
    for kind,rs in [('h',h),('q',q)]:
        for r in rs:
            tb=r['table'];ph=r['physical'];o=old[tb,int(ph)];s=lines(r['repo'],r['blob']);focus={}
            if kind=='h':lo=int(r['first']);hi=int(r['last'] or lo);focus[lo,hi]='原成员'
            else:
                for n in unpack(r['original_locations']):focus[n,n]='原选题'
                if tb=='r11_a_project_docs.tsv':
                    for col in ['source_api_with_lines','version_with_lines']:
                        for term,n in re.findall(r'(?:^| \| )(.+?)@(\d+)',o[col]):focus[int(n),int(n)]=focus.get((int(n),int(n)),'')+' '+term
            for (a,b),type0 in sorted(focus.items()):
                sec=o.get('section') or r.get('source_scope') or ''
                if not sec:sec=next((l.lstrip('# ').strip() for l in reversed(s[:a]) if re.match(r'^#{1,6}\s',l)),'')
                src='\n'.join(s[a-1:b]);assert 1<=a<=b<=len(s);result.append((kind,r.get('member') or tb+'@'+ph,tb,ph,r['repo'],r['revision'],r['path'],r['blob'],a,b,sec,type0,r.get('source_hint') or o.get('scoped_fact') or o.get('technical_reading') or o.get('technical_operands') or '',hash_text(src),src))
    dump('r16_b2_docs_fixed_inventory.tsv.gz','axis key table physical repo revision path blob first last section input_role original_hint span_sha256 text',result)
    dirs=defaultdict(list)
    for z in result:dirs[z[4],z[6]].append(z)
    text0=[]
    for (rp,p),xs in sorted(dirs.items()):
        text0.append('\n# '+rp+' '+p)
        for x in xs:text0.append(str(x[1]).split('@')[-1]+'/'+str(x[8])+' '+x[10][:34]+'    '+re.sub(r'\s+',' ',x[14])[:160])
    Path('/tmp/r16b_docs_source_review').write_text('\n'.join(text0));print(len(h),len(q),len(result),len(dirs));print('\n'.join(f'{i+1} {p} {len(xs)}' for i,((rp,p),xs) in enumerate(sorted(dirs.items()))))
if __name__=='__main__':setup()
