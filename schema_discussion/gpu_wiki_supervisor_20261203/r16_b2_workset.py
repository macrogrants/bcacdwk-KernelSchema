"""Unify source-facing tasks without coalescing their H1 and R11 accounting axes."""
from r16_b2_sites import *
from r16_b2_progress import settled
from r13_b_catalog import unpack
TDB=BDB.with_name(BDB.stem+'-tail.sqlite')
def jobsdb():
    c=sqlite3.connect(TDB);c.row_factory=sqlite3.Row;return c
def run():
    cs=sql();c=jobsdb();done=settled();r11=[]
    for r in records('r16_b2_R11_unresolved.tsv.gz'):
        if r['owner']!='B' or not r['repo'] or not r['blob'] or not r['original_locations']:continue
        if r['table'] in ('r11_a_cutlass_manual.tsv','r11_a_targets.tsv.gz','r11_a_generated_facts.tsv.gz'):continue
        try:ns=list(unpack(r['original_locations']))
        except ValueError:continue
        r11.extend((r,n) for n in ns)
    c.execute('pragma journal_mode=OFF');c.executescript('drop table if exists jobs;create table jobs(axis,k,table_name,physical,repo,rev,path,blob,n INTEGER,e INTEGER,kind,subj,statement,caller,control,guard,ua INTEGER,ub INTEGER,claim_lo INTEGER,claim_hi INTEGER);');built=[];nativecoords={}
    for r in cs.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard,s.a sa,s.b sb,u.a ua,u.b ub from corpus c join sites s on s.i=c.i left join units u on u.uid=s.uid"):
        n=cols(r['lo']);e=cols(r['hi']) or n
        if n:
            key=r['repo'],r['blob'],n
            nativecoords.setdefault(key,(r['statement'],r['before'] or r['scope'],r['control'],r['lexical_guard'],r['ua'] or n,r['ub'] or e,r['sa'] or n,r['sb'] or e))
        if r['i'] not in done:
            built.append(('H1',str(r['i']),r['tab'],r['pos'],r['repo'],r['revision'],r['path'],r['blob'],n,e,r['kind'],r['phrase'],*nativecoords.get((r['repo'],r['blob'],n),('','','','',n,e,n,e))))
    c.executemany('insert into jobs values('+','.join('?'*20)+')',built);built=[]
    r11.sort(key=lambda x:(x[0]['blob'],x[0]['repo'],x[1]));prev=''
    for r,n in r11:
        rp,bl,pa=r['repo'],r['blob'],r['path'];key=rp,bl,n
        if key in nativecoords:ctx=nativecoords[key]
        else:
            if bl!=prev:
                ls=lines(rp,bl);raw='\n'.join(ls).encode();s=clean(raw);src=s.split(b'\n');mask=clean(raw,True);cc=Path(pa).suffix.lower() in ('.h','.hpp','.cuh','.cu','.inl','.cpp','.cc','.c','.ipp','.hh');pyt=pa.endswith('.py')
                if cc:
                    q=re.sub(rb'\b(?:CUTLASS_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE|GLOBAL)|CUTE_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE)|_CCCL_(?:HOST_DEVICE|DEVICE|HOST|HIDE_FROM_ABI|NODISCARD|FORCEINLINE|API)|__host__|__device__|__global__|__forceinline__|__noinline__)\b',lambda m:b' '*len(m[0]),s);tr=cpp.parse(q);guards=perline_guard(list(map(data,src)))
                elif pyt:
                    try:py=ast.parse(data(raw));fs=sorted((z.lineno,z.end_lineno,z.name) for z in ast.walk(py) if isinstance(z,(ast.FunctionDef,ast.ClassDef)))
                    except SyntaxError:fs=[]
                prev=bl
            if not 1<=n<=len(ls):ctx=('','','','',n,n,n,n)
            elif cc:
                owners,ctrl,st=spans_from_cpp(src,tr,n,n);a,b=(st[1],st[2]) if st else (n,n);statement=flat(data(b'\n'.join(src[a-1:b])))[:11000];ua,ub=(owners[-1][2],owners[-1][3]) if owners else (n,n);ctx=(statement,' / '.join(x[1] for x in owners),' / '.join(x[1] for x in ctrl),' && '.join(guards[n-1]),ua,ub,a,b)
            elif pyt:
                active=[x for x in fs if x[0]<=n<=x[1]];scope0=active[-1] if active else (n,n,'module');ctx=(ls[n-1],scope0[2],'','',scope0[0],scope0[1],n,n)
            else:ctx=(ls[n-1],'document','','',n,n,n,n)
            nativecoords[key]=ctx
        built.append(('R11',r['table']+'@'+r['physical'],r['table'],r['physical'],rp,r['revision'],pa,bl,n,n,r['kind'],r['subject'],*ctx))
        if len(built)>8000:c.executemany('insert into jobs values('+','.join('?'*20)+')',built);built=[]
    c.executemany('insert into jobs values('+','.join('?'*20)+')',built);c.executescript('create index jobs_axis on jobs(axis,kind);create index jobs_src on jobs(repo,blob,n);create index jobs_name on jobs(axis,k);');c.commit();print([tuple(x) for x in c.execute('select axis,count(*),count(distinct k) from jobs group by 1')])
if __name__=='__main__':run()
