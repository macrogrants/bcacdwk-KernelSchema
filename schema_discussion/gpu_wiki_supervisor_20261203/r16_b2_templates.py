"""CUTLASS formal template argument indexes. A match always retains the defining revision and location."""
from r16_b2_core import *
from r16_b2_sites import clean,data,flat
from functools import lru_cache
SDB=BDB.with_name(BDB.stem+'-templates.sqlite')
def tdb():
    c=sqlite3.connect(SDB);c.row_factory=sqlite3.Row;return c
def angle_fields(x):
    fields=[];lo=0;stack=[];match={')':'(',']':'[','}':'{','>':'<'};quote=None;esc=False
    for j,ch in enumerate(x):
        if quote:
            if esc:esc=False
            elif ch=='\\':esc=True
            elif ch==quote:quote=None
            continue
        if ch in '"\'':quote=ch;continue
        if ch in '<([{':stack.append(ch)
        if ch in '>)]}':
            if stack and stack[-1]==match[ch]:stack.pop()
            elif ch!='>':return []
        if ch==',' and not stack:fields.append(x[lo:j].strip());lo=j+1
    if stack:return []
    return fields+[x[lo:].strip()]
def arglist(s):
    s=re.sub(r'^\s*(?:typename\s+|class\s+|::)*','',s)
    m=re.match(r'((?:[A-Za-z_]\w*::)*(?:template\s+)?[A-Za-z_]\w*)\s*<',s)
    if not m:return None
    a=m.end()-1;depth=1
    for j,ch in enumerate(s[a+1:],a+1):
        if ch=='<':depth+=1
        elif ch=='>':depth-=1
        if not depth:
            vals=angle_fields(s[a+1:j]);return (m[1],vals,s[j+1:].strip()) if vals else None
    return None
classes=re.compile(rb'(?m)^\s*(?:class|struct)\s+(\w+)\s*(?=(?:final\s*)?(?:[;{:]))')
def definitions(raw):
    cleaned=clean(raw);masked=clean(raw,True);out=[];starts=[0,*[m.end() for m in re.finditer(b'\n',raw)]]
    # Require an actual template parameter list immediately preceding a primary declaration; record definition and declaration separately.
    for m in classes.finditer(masked):
        name=data(m[1]);n=m.start(1);beg=masked.rfind(b'template',max(0,n-18000),m.start())
        if beg<0:continue
        prev=masked[beg:m.start()].strip()
        if not re.match(rb'template\s*<',prev) or not prev.endswith(b'>') or re.search(rb';[ \t]*\n\s*(?:template|using|namespace|class|struct)\b',prev):continue
        body=data(cleaned[beg:m.start()].strip());i=body.find('<');j=body.rfind('>');fields=angle_fields(body[i+1:j])
        if not fields or not fields[0]:continue
        params=[]
        for fld in fields:
            before,sep,default=fld.partition('=');v=re.search(r'([A-Za-z_]\w*)\s*(?:\.\.\.)?\s*$',before)
            if not v or v[1] in ('class','typename','int','bool','unsigned'):break
            params.append((v[1],flat(default),flat(before)))
        if len(params)!=len(fields):continue
        lo=bisect.bisect_right(starts,beg);hi=bisect.bisect_right(starts,n);out.append((name,lo,hi,params))
    return out
def build():
    c=tdb();c.execute('pragma journal_mode=OFF');c.execute('pragma synchronous=OFF');c.execute('drop table if exists defn');c.execute('create table defn(repo,path,blob,symbol,first,last,params)')
    revs=roots();todo=[]
    for repo,rv in revs.items():
        if repo.split('/')[-1]!='cutlass':continue
        out=subprocess.check_output(['git','-C',str(POOL/repo),'ls-tree','-rz',rv,'include','tools/util/include','test/unit'])
        for e in out.split(b'\x00'):
            if not e:continue
            meta,p=e.split(b'\t',1);p=data(p)
            if not p.endswith(('.h','.hpp','.inl','.cuh','.hh')):continue
            todo.append((meta.split()[2].decode(),repo,p))
    todo.sort();prev='';entries=[];count=0
    for bl,repo,p in todo:
        if bl!=prev:forms=definitions('\n'.join(lines(repo,bl)).encode());prev=bl
        entries.extend((repo,p,bl,sy,a,b,json.dumps(args)) for sy,a,b,args in forms)
        if len(entries)>5000:c.executemany('insert into defn values(?,?,?,?,?,?,?)',entries);count+=len(entries);entries=[]
    c.executemany('insert into defn values(?,?,?,?,?,?,?)',entries);count+=len(entries);c.execute('create index by_sym on defn(repo,symbol)');c.commit();print('template schemas',count)
if __name__=='__main__':build()
