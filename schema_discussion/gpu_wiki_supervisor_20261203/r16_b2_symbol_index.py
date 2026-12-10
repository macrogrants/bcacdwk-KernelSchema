"""Resolve remaining names even in extensionless CCCL headers, namespace macros, and macro-generated declaration families."""
from r16_b2_casegraph import *
from r16_b2_progress import settled
from r16_b_duplicates import tree
from r16_b2_callees import cindex
from r16_b2_templates import angle_fields
SYM=BDB.with_name(BDB.stem+'-symbols.sqlite')
def sydb():
    c=sqlite3.connect(SYM);c.row_factory=sqlite3.Row;return c
def nameparts(s):
    s=s.strip().removeprefix('::');s=s.partition(' ← ')[0].partition('；')[0]
    toks=re.findall(r'[A-Za-z_]\w*',s);return toks
def param_count(t):
    if not t.strip() or t.strip()=='void':return 0,0
    fields=angle_fields(t)
    if not fields:return -1,-1
    return len([v for v in fields if '=' not in v and '...' not in v]),2048 if '...' in t else len(fields)
def run():
    db=sydb();db.executescript('pragma journal_mode=OFF;pragma synchronous=OFF;drop table if exists syms;create table syms(repo,path,blob,symbol,first INTEGER,last INTEGER,signature,kind,output,namespace_evidence,req INTEGER,maximum INTEGER);')
    c=sql();closed=settled();wanted=defaultdict(set);files=defaultdict(set)
    for r in c.execute('select * from corpus'):
        if r['i'] in closed:continue
        wanted[r['repo']].update(nameparts(r['phrase'].split(' ← ')[0].split(' → ')[0]));files[r['repo']].add(r['path'])
    for r in records('r16_b2_R11_unresolved.tsv.gz'):
        if r['owner']=='B':wanted[r['repo']].update(nameparts(r['subject']));files[r['repo']].add(r['path'])
    common=set('int float double uint32_t uint64_t uint8_t size_t bool unsigned char void true false decltype typename const auto class struct operator T x y v z A B C D N M K'.split())
    pats={};jobs=[];libpaths=('include/','libcudacxx/include/','cub/cub/','thrust/thrust/','cudax/include/','nvbench_helper/','c2h/include/','tools/util/include/','tools/library/','test/unit/common/','libcudacxx/test/support/','thrust/testing/unittest/')
    for repo,terms in wanted.items():
        terms-=common;pat=rb'\b(?:'+b'|'.join(re.escape(s.encode()) for s in sorted(terms) if len(s)>1)+rb')\b';pats[repo]=re.compile(pat)
        for p,bl in tree(repo).items():
            if not (p.startswith(libpaths) or p in files[repo]):continue
            ext=Path(p).suffix.lower()
            if ext and ext not in ('.h','.hpp','.cu','.cuh','.inl','.cpp','.cc','.c','.inc','.hh','.tpp','.ipp','.def','.cxx'):continue
            jobs.append((bl,repo,p))
    jobs.sort();prev=None;result=[];total=0;memo={}
    for bl,repo,p in jobs:
        k=bl,tuple(sorted(wanted[repo]));key=bl,repo
        if prev!=bl:
            source='\n'.join(lines(repo,bl)).encode();raw=clean(source);mask=clean(source,True);pairs=pair(mask);starts=[0,*[m.end() for m in re.finditer(b'\n',mask)]];lineof=lambda a:bisect.bisect_right(starts,a);ss=data(raw).split('\n');prev=bl;memo={}
        if repo not in memo:
            items=[];used=set();aliases={}
            if pats[repo].search(mask):
                for m in re.finditer(rb'(?m)^\s*#\s*define\s+(\w+)([^\n]*)',raw):
                    sym=data(m[1])
                    if sym not in wanted[repo]:continue
                    a=lineof(m.start(1));b=a
                    while b<len(ss) and ss[b-1].rstrip().endswith('\\'):b+=1
                    actual=flat(' '.join(ss[a-1:b])).replace('\\ ',' ');items.append((sym,a,b,actual[:2200],'actual macro definition','', '',-1,-1));used.add((sym,a))
                # A name with a true type / alias declaration; template parameters themselves are not class definitions.
                for m in re.finditer(rb'\b(?:struct|class|union|enum(?:\s+class)?|using)\s+(?:(?:alignas\([^)]*\)|_[A-Z][A-Z0-9_]+(?:\([^\n{};]*?\))?)\s+){0,6}(\w+)\s*(?=(?:final\s*)?(?:[<{:=;]|$))',mask):
                    nm=data(m[1]);a=lineof(m.start(1))
                    if nm not in wanted[repo] or (nm,a) in used:continue
                    start=m.start();j=m.end();tail=mask[j:j+6000]
                    if data(mask[start:m.start(1)]).strip().startswith('using'):
                        if not re.match(rb'\s*=(?!=)',tail):continue
                        end=mask.find(b';',j,min(len(mask),j+4000))
                        if end<0:continue
                        kind='associated type alias';out=data(raw[j:end]).strip().lstrip('=').strip()
                    else:
                        end0=re.search(rb'[{;]',tail)
                        if not end0:continue
                        end=j+end0.start();kind='type definition' if tail[end0.start():end0.start()+1]==b'{' else 'type declaration'
                        out=data(raw[j:end]).strip()
                    line=flat(data(raw[start:end+1]));b=lineof(end)
                    if len(line)>1800:continue
                    used.add((nm,a));items.append((nm,a,b,line,kind,flat(out)[:600],'',-1,-1))
                for m in pats[repo].finditer(mask):
                    j=m.end();nm=data(m[0]);a=lineof(m.start())
                    if (nm,a) in used:continue
                    while j<len(mask) and chr(mask[j]).isspace():j+=1
                    if mask[j:j+1]!=b'(' or j not in pairs:continue
                    end=pairs[j];tail=mask[end+1:end+740]
                    g=re.match(rb'\s*(?:(?:const|noexcept(?:\s*\([^{};]*\))?|constexpr|override|final|_CCCL_[A-Z_]+(?:\([^{};]*\))?|&|&&)\s*)*(?:->[^{};]{1,280})?\{',tail)
                    if not g:continue
                    op=end+g.end()
                    if op not in pairs:continue
                    boundary=max(mask.rfind(b';',max(0,m.start()-330),m.start()),mask.rfind(b'}',max(0,m.start()-330),m.start()),mask.rfind(b'{',max(0,m.start()-330),m.start()),max(0,m.start()-330))
                    before=flat(data(mask[boundary:m.start()]));params=flat(data(raw[j+1:end]))
                    if re.search(r'\b(?:if|while|for|switch|return)\s*\([^()]*$|(?:[=+*/!,]|->|\.)\s*$',before) or re.search(r'^(?:\d|[\w.]+\.begin\(|[\w.]+\.end\(|\w+\s*[+*/%]\s*\w+)',params):continue
                    req,mx=param_count(params);stop=pairs[op];body=data(raw[op+1:stop]);ret=[flat(s) for s in re.findall(r'\breturn\s+([^;]{1,350});',body)]
                    if req<0:continue
                    output=' | '.join(dict.fromkeys(ret[:7]));decl=nm+'('+params+')';items.append((nm,a,lineof(stop),decl,'source body',output,'',req,mx));used.add((nm,a))
            memo[repo]=items
        for sym,a,b,sig,ty,out,ns,req,mx in memo[repo]:result.append((repo,p,bl,sym,a,b,sig,ty,out,ns,req,mx))
        if len(result)>=6000:db.executemany('insert into syms values('+','.join('?'*12)+')',result);total+=len(result);result=[];db.commit()
    db.executemany('insert into syms values('+','.join('?'*12)+')',result);total+=len(result);db.executescript('create index sym on syms(repo,symbol,kind)');db.commit();print('fixed symbols',total,'file positions',len(jobs))
if __name__=='__main__':run()
