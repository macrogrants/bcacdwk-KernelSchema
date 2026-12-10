"""Search exact remaining native names across locked dependencies, including token-pasting headers and aliases."""
from r16_b2_symbol_index import *
from r16_b2_progress import settled
from r16_b2_calls import fdata
from concurrent.futures import ThreadPoolExecutor
DEEP=BDB.with_name(BDB.stem+'-deep.sqlite')
def ddb():
    c=sqlite3.connect(DEEP);c.row_factory=sqlite3.Row;return c
def names(s):
    s=re.split(r'\s*←|；| = |\s*→',s)[0].strip().lstrip(':')
    before=s.split('<')[0].split('(')[0];a=re.findall(r'[A-Za-z_]\w*',before)
    if not a:return ()
    return tuple(dict.fromkeys([a[-1],*(re.findall(r'::\s*([A-Za-z_]\w*)',s)[-2:] if '::' in s else [])]))
def run():
    c=sql();d=settled();req=defaultdict(set)
    for r in c.execute('select * from corpus'):
        if r['i'] not in d:req[r['repo']].update(names(r['phrase']))
    for r in records('r16_b2_R11_unresolved.tsv.gz'):
        if r['owner']=='B':req[r['repo']].update(names(r['subject']))
    avoid={'T','A','B','C','D','E','K','M','N','size_t','int','float','double','const','uint8_t','uint32_t','uint64_t','value','type','void','return','operator','get','size'}
    db=ddb();db.executescript('pragma journal_mode=OFF;pragma synchronous=OFF;drop table if exists paths;create table paths(repo,path,blob,leaf,line INTEGER,cat,source,preview,ns);')
    parents=roots();jobs=[];regexp={}
    for repo,nn in req.items():
        nn-=avoid;regexp[repo]=re.compile(rb'(?<!\w)(?:'+b'|'.join(re.escape(n.encode()) for n in sorted(nn) if n)+rb')(?!\w)')
        for p,bl in tree(repo).items():
            if not p.startswith(('include/','test/unit/','cub/cub/','thrust/thrust/','libcudacxx/include/','cudax/include/','tools/library/','tools/util/include/','nvbench_helper/','c2h/','libcudacxx/test/support/','thrust/testing/unittest/','c/parallel/')):continue
            ext=Path(p).suffix.lower()
            if ext and ext not in ('.cu','.cuh','.c','.cc','.cpp','.hpp','.h','.inl','.ipp','.tpp','.inc','.hh','.def'):continue
            jobs.append((bl,repo,p))
    jobs.sort();prev=None;buff=[];count=0
    for bl,repo,p in jobs:
        if bl!=prev:
            raw='\n'.join(lines(repo,bl)).encode();s0=clean(raw);mk=clean(raw,True);breaks=[0,*[m.end() for m in re.finditer(rb'\n',raw)]];mks=mk.split(b'\n');rs=s0.split(b'\n');prev=bl;cache={}
        if repo not in cache:
            hits=[];ns_stack=[];ns=''
            for j,line in enumerate(mks):
                t=line.strip()
                if re.search(rb'^(?:[\w]*_BEGIN_NAMESPACE|THRUST_NAMESPACE_BEGIN|CUB_NAMESPACE_BEGIN|namespace\s+[a-zA-Z_]\w*)',t):ns=data(t)[:160]
                possible=regexp[repo].findall(line)
                if not possible:continue
                for w in set(possible):
                    k=data(w);ww=re.escape(w);cat='';span=1
                    if re.search(rb'^\s*#\s*define\s+'+ww+rb'\b',line):cat='macro'
                    elif re.search(rb'\b(?:struct|class|union|enum\s+class|enum|concept)\s+(?:[A-Z_][A-Z0-9_]*(?:\([^;{}\n]*?\))?\s+){0,4}'+ww+rb'\b(?!\s*[,)])',line):cat='type'
                    elif re.search(rb'\b(?:using\s+'+ww+rb'\s*=|typedef\s+[^;]+\s+'+ww+rb'\s*;)',line):cat='alias'
                    elif re.search(rb'\bnamespace\s+'+ww+rb'\s*=',line):cat='namespace alias'
                    else:
                        match=re.search(rb'\b'+ww+rb'\s*\(',line)
                        if not match:continue
                        before=line[:match.start()].strip()
                        # Definition-like lexical cases; no call-expression credit is issued on this heuristic alone.
                        if re.search(rb'\b(?:return|if|while|for|switch|case|else|assert|EXPECT_TRUE|ASSERT|throw|using)\b|(?:[=.,+/?&|!]|->)\s*$',before):continue
                        if len(before)>230:continue
                        if not before:
                            av=mks[j-1].strip() if j else b''
                            if not (re.search(rb'\b(?:auto|inline|void|constexpr|static|bool|int|CUresult|cudaError_t|[A-Za-z_][\w:<>]*[&*]|[A-Z_]{3,}[\w_]*|[A-Za-z_]\w*_t|[A-Za-z_]\w*<.*>)\s*$',av) or p.split('/')[-1].lower().startswith(k.lower())):continue
                        elif before.startswith((b'#',b'//',b'{',b'}',b'(')) or not re.search(rb'\b(?:auto|bool|void|int|inline|static|constexpr|CUresult|cudaError_t|class|struct|friend|[A-Za-z_]\w*_t|[A-Z_][\w_]*|[A-Za-z_]\w*)\b',before):continue
                        cat='declaration candidate'
                    j2=j
                    if cat=='macro':
                        while j2+1<len(rs) and rs[j2].rstrip().endswith(b'\\'):j2+=1
                    else:
                        while j2+1<len(rs) and j2<j+16 and not re.search(rb'[{;]',mks[j2]):j2+=1
                    src=flat(data(b' '.join(rs[j:j2+1])));preview=flat(data(b' '.join(rs[j2+1:min(len(rs),j2+14)])))
                    hits.append((k,j+1,cat,src[:2300],preview[:1400],ns))
            cache[repo]=hits
        buff.extend((repo,p,bl,*z) for z in cache[repo])
        if len(buff)>9000:db.executemany('insert into paths values('+','.join('?'*9)+')',buff);db.commit();count+=len(buff);buff=[]
    db.executemany('insert into paths values('+','.join('?'*9)+')',buff);db.execute('create index key on paths(repo,leaf,cat)');db.commit();print('exact-name native locators',count+len(buff))
if __name__=='__main__':run()
