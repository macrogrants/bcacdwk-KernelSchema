"""Build each test's local data dependencies and join namespaced fixtures to their real driver."""
from r16_b2_core import *
from r16_b2_sites import clean,pair,test_regions,flat,tok,data,perline_guard
from functools import lru_cache
CASEDB=BDB.with_name(BDB.stem+'-cases.sqlite')
corpusdb=BDB.with_name(BDB.stem+'-corpus.sqlite')
def appdb():
    c=sqlite3.connect(corpusdb);c.row_factory=sqlite3.Row;return c
def db():
    c=sqlite3.connect(CASEDB);c.row_factory=sqlite3.Row;return c
def field_tokens(s):return re.findall(r'\b[A-Za-z_]\w*\b',s)
def aliases(body,lo=0):
    result={}
    for m in re.finditer(r'(?:^|(?<=[;{}]))\s*using\s+(\w+)\s*=\s*([^;]+);',body,re.S):
        result[m[1]]=(flat(m[2]).strip(),lo+body[:m.start(1)].count('\n'),lo+body[:m.end()].count('\n'))
    return result
def statements(buf,start,stop):
    # Semicolon is the terminator of every statement we accept. Match braces in initializer lists without slicing their contents.
    depth=0;lo=start
    for m in re.finditer(rb'[{};]',buf[start:stop]):
        n=start+m.start();s=m[0]
        if s==b'{':depth+=1
        if s==b'}':depth-=1
        if s==b';' and not depth:
            yield lo,n+1;lo=n+1
    if buf[lo:stop].strip():yield lo,stop
def statement(s):
    s=flat(s).strip().removesuffix(';').strip()
    if not s:return None
    if a:=re.fullmatch(r'using\s+(\w+)\s*=\s*(.+)',s):return ('alias',a[1],a[2])
    if a:=re.fullmatch(r'typedef\s+(.+?)\s+(\w+)',s):return ('alias',a[2],a[1])
    if a:=re.fullmatch(r'namespace\s+(\w+)\s*=\s*([a-zA-Z_]\w*(?:::\w+)*)',s):return ('namespace',a[1],a[2])
    if a:=re.match(r'(?:static\s+)?(?:(?:static|constexpr|const)\s+)*(int(?:32_t|64_t)?|bool|float|double|auto|size_t|unsigned(?:\s+int)?)\s+(?:const\s+)?(\w+)\s*=\s*(.+)$',s):return ('value',a[2],a[3])
    if a:=re.fullmatch(r'((?:(?:[A-Za-z_]\w*::)*[A-Za-z_]\w*)(?:\s*<.+?>)?(?:\s+const)?)\s+(\w+)\s*(\([^;]*\)|\{[^;]*\})?',s):return ('object',a[2],a[1]+(a[3] or ''))
    if re.search(r'\b(?:EXPECT_|ASSERT_|REQUIRE|CHECK|[Tt]est[A-Za-z0-9_:<>]*|testbed\.|thrust::|cub::|cuda::|nvbench::|cutlass::)|\.run\s*\(|<<<',s):return ('act','',s)
    return ('other','',s)
def texttree(stmts):
    defs={};stops=[];others=[]
    for kind,key,v,n,m,scope in stmts:
        if kind in ('alias','value','object','namespace'):
            if key in defs and tok(defs[key][1])!=tok(v):others.append(('redefined:'+key,n,m))
            defs[key]=(kind,v,n,m,scope)
        elif kind=='act':stops.append((v,n,m))
        elif kind=='other':others.append((v,n,m))
    # Expressions that assign the final result remain real roots through EXPECT_TRUE(result).
    reachable=set();todo=[k for v,_,_ in stops for k in field_tokens(v) if k in defs]
    while todo:
        key=todo.pop()
        if key in reachable:continue
        reachable.add(key);todo.extend(v for v in field_tokens(defs[key][1]) if v in defs and v not in reachable)
    return defs,stops,others,reachable
include_rx=re.compile(r'(?m)^\s*#\s*include\s*["<]([^>"]+)[>"]')
def run():
    src=appdb();c=db();c.execute('PRAGMA journal_mode=OFF');c.execute('PRAGMA synchronous=OFF')
    c.executescript('DROP TABLE IF EXISTS cases;DROP TABLE IF EXISTS assign;CREATE TABLE cases(k TEXT PRIMARY KEY,repo,path,blob,lo,hi,nslo,nshi,name,guard,decl,acts,other,reachable,body_sha,protocol,family,driver_fingerprint);CREATE TABLE assign(i INTEGER PRIMARY KEY,k,kind,slot,precise INTEGER);')
    file_rows=src.execute("select distinct repo,path,blob from corpus where path like 'test/unit/%' and path not like '%.py' order by blob,repo,path").fetchall()
    lastbl='';ncase=Counter()
    for repo,path,bl in file_rows:
        if bl!=lastbl:
            ss=lines(repo,bl);buf='\n'.join(ss).encode();cl=clean(buf);msk=clean(buf,True);br=pair(msk);breaks=[0,*[z.end() for z in re.finditer(b'\n',buf)]];ln=lambda at:bisect.bisect_right(breaks,at)
            tc=test_regions(msk,br,breaks);ns={}
            for m in re.finditer(rb'(?m)^\s*(?:inline\s+)?namespace\s+([A-Za-z_][A-Za-z0-9_:]*)\s*\{',msk):
                op=m.end()-1
                if op in br:
                    nm=data(m[1]);ns.setdefault(nm,[]).append((op,br[op]))
            cases=[];guard=perline_guard(list(map(data,cl.split(b'\n'))));includes=tuple(sorted(set(include_rx.findall(data(cl)))))
            for a,b,name,_,lo,hi in tc:
                batch=[];qa=qb=0
                def consume(x,y,where):
                    for v0,v1 in statements(msk,x+1,y):
                        raw=data(cl[v0:v1]);z=statement(raw)
                        if z:
                            trimmed=len(msk[v0:v1])-len(msk[v0:v1].lstrip());batch.append((*z,ln(v0+trimmed),ln(v1-1),where))
                body=data(cl[lo+1:hi]);matches=re.findall(r'\bnamespace\s+\w+\s*=\s*(\w+)\s*;',body)
                if len(matches)==1 and matches[0] in ns and len(ns[matches[0]])==1:
                    x,y=ns[matches[0]][0];qa,qb=ln(x),ln(y);consume(x,y,'config')
                consume(lo,hi,'case');defs,acts,other,used=texttree(batch)
                # Qualified ns::Gemm points to the same actual alias, not all aliases in the translation unit.
                s2=' '.join([v for v,_,_ in acts]+[defs[k][1] for k in used])
                calls=tuple(dict.fromkeys(re.findall(r'\b(TestAll\w*|TestSmall\w*|Test(?:Gemm|Conv)\w*|run_all|run_and_verify|run_and_validate|run|verification|verify)\s*(?:<|\()',s2)))
                opname=tuple(dict.fromkeys(re.findall(r'(?:::|\b)((?:Default\w+|GemmUniversal(?:Adapter)?|ImplicitGemmConvolution|ConvUniversal|Testbed\w*|\w*Testbed|Mma(?:TensorOp|Simt|Core)\w*|Epilogue\w*|Gemm(?:Batched|SplitKParallel|Complex|PlanarComplex|Array|Universal|Grouped)?|Conv2d\w*|Trmm\w*|Symm\w*|RankK\w*|Rank2K\w*|CollectiveBuilder|SparseGemm|EllGemm|Dgrad\w*|Wgrad\w*|Fprop\w*))\s*<',s2)))
                body_sha=hash_text(tok(body)+(hash_text(tok(data(cl[x:y]))) if qa else ''))
                cases.append((a,b,qa,qb,name,' && '.join(guard[a-1]),defs,acts,other,used,body_sha,calls,opname))
            lastbl=bl
        if not cases:continue
        items=list(src.execute('select * from corpus where repo=? and path=? and blob=?',(repo,path,bl)));entries=[];bound=[]
        for a,b,qa,qb,name,g,defs,acts,other,used,h,call,opname in cases:
            uid=hash_text(repr((repo,path,bl,a,b)))[:22];inregion=[]
            for r in items:
                try:n=int(r['lo']);e=int(r['hi'] or n)
                except(ValueError,TypeError):continue
                if a<=n<=e<=b or qa>0 and qa<=n<=e<=qb:inregion.append((r,n,e))
            if not inregion:continue
            dfingerprint=hash_text(repr((includes,repo,path,h)));entries.append((uid,repo,path,bl,a,b,qa,qb,name,g,json.dumps(defs),json.dumps(acts),json.dumps(other),json.dumps(sorted(used)),h,','.join(call),','.join(opname),dfingerprint))
            for r,n,e in inregion:
                field=next((k for k,v in defs.items() if v[2]<=n<=e<=v[3]),'');action=next((v for v,lo,hi in acts if lo<=n<=e<=hi),'')
                ck='definition' if field else 'terminal' if action else 'registration' if n==a else 'context'
                bound.append((r['i'],uid,ck,field or action, int(bool(field and field in used or action))))
            ncase[bool(acts),bool(other),bool(call)]+=1
        c.executemany('insert into cases values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',entries);c.executemany('insert or ignore into assign values(?,?,?,?,?)',bound)
    c.execute('create index assignment on assign(k)');c.commit();print(ncase,'cases',c.execute('select count(*) from cases').fetchone()[0],'members',c.execute('select count(*) from assign').fetchone()[0])
if __name__=='__main__':run()
