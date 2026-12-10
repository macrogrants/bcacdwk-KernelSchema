"""Class/function-level type & constant conclusions. Preserve the real expression, preprocessor, consumers and hypothetical vs static evidence."""
from r16_b2_collective import outpage,small,esc
from r16_b2_casegraph import *
from r16_b2_templates import tdb,angle_fields
from r16_b2_progress import settled
from r16_b2_guard import htmlcode
import html
SF=BDB.with_name(BDB.stem+'-bindings.sqlite')
def bdb():
    c=sqlite3.connect(SF);c.row_factory=sqlite3.Row;return c
declrx=re.compile(rb'(?<![\w:])using\s+(\w+)\s*=\s*([^;]{1,14000});')
namereg=re.compile(r'^[A-Za-z_]\w*$')
def cpp_expr(s):return re.sub(r'\s+','',s).replace('typename','').replace('template','')
def declaration(kind,phrase,source):
    spl=' → ' if ' → ' in phrase else ' = ';name=phrase.partition(spl)[0].strip()
    if not namereg.fullmatch(name):return None
    if kind in ('编译期类型绑定','编译期类型门类'):
        g=re.search(r'\busing\s+'+re.escape(name)+r'\s*=\s*([^;]+);',source,re.S)
        if not g:
            g=re.search(r'\btypedef\s+([^;]+?)\s+'+re.escape(name)+r'\s*;',source,re.S)
        if not g:return None
        return name,flat(g[1])
    if kind=='配置常量':
        g=re.search(r'\b'+re.escape(name)+r'\s*=\s*([^;]+);',source,re.S)
        if g and not re.search(r'[;{}].*(?:case\s|break\b|return\b)',g[1],re.S):return name,flat(g[1])
    return None
def scope_tag(raw):
    # Keep both namespace/class and an overloaded function's identity. Source locations disambiguate same-name specializations.
    return re.sub(r'\s+',' ',raw or '').strip()
def argument_names(text):
    # names of template formals, their exact locations are recorded using a bounded declaration header.
    out={}
    for m in re.finditer(r'\b(?:class|typename)\s+(\w+)\b|\b(?:int|bool|size_t|auto|(?:[\w]+::)+\w+)\s+(\w+)\s*(?=[,=>])',text):
        out[m[1] or m[2]]=m.start()
    return out
def canonical_expr(s):
    v=re.sub(r'\s+',' ',s).replace('typename ','').strip()
    return re.sub(r'\s*([<>,:()\[\]])\s*',r'\1',v)
def field_shape(name,v):
    if re.search(r'(Registers|Fragment|Fragments)$',name) or re.fullmatch(r'\w+(?:::\w+)*\[\d+\]',v):
        if re.search(r'Registers|Fragment',name):return 'fragments'
    if re.search(r'Stage|Pipeline|Barrier|Phase|Consumer|Producer|Schedule|Scheduler|WarpCount|ThreadCount|SMemSize|SmemSize|SharedStorage|NumThreads|ThreadsPer|[Cc]luster',name):return 'pipeline'
    if re.search(r'Layout|Stride|Shape|ThreadMap|Partition|Tile|Alignment|ElementsPerAccess|AccessType|Vector|Iterator|Swizzle|Coord',name):return 'layout'
    if re.search(r'Element|Accumulator|Compute|ValType|Scalar|DataType|TypeA|TypeB|Output|Input',name):return 'types'
    if re.search(r'Mma|MMA|Copy|Epilogue|Gemm|Conv|Operator|Kernel|Builder|Collective|Mainloop|Dispatch|Policy|Functor',name):return 'operation'
    return 'other'
@lru_cache(1300)
def word_index(repo,bl):
    ss=lines(repo,bl);buf='\n'.join(ss).encode();m=clean(buf,True);src=clean(buf);ls=data(src).splitlines();ms=data(m).splitlines()
    words=defaultdict(list);decls=defaultdict(list)
    for j,l in enumerate(ms,1):
        for w in set(re.findall(r'\b[A-Za-z_]\w*\b',l)):words[w].append(j)
    for q in re.finditer(rb'(?m)\busing\s+(\w+)\s*=([^;]{1,11000});',src):
        ln=src.count(b'\n',0,q.start())+1 if len(src)<12000 else None
        if ln:decls[data(q[1])].append((ln,flat(data(q[2]))))
    return ls,ms,words,decls
def local_usage(name,n,e,ul,uh,ls,ms,idx):
    allx=idx.get(name,[]);at=bisect.bisect_right(allx,e);end=bisect.bisect_right(allx,uh);hits=[]
    same=re.compile(r'\b(?:using\s+'+name+r'\s*=|typedef[^;]+\s+'+name+r'\s*;)');lex=re.compile(r'(?<![.:\w])'+re.escape(name)+r'\b')
    for loc in allx[at:end]:
        line=ms[loc-1]
        if same.search(line):break
        if not lex.search(line):continue
        hits.append((loc,flat(ls[loc-1])))
    return hits
def run():
    cs=sql();c=bdb();c.execute('pragma journal_mode=OFF');c.execute('pragma synchronous=OFF')
    c.execute('drop table if exists fields');c.execute('create table fields(i INTEGER PRIMARY KEY,repo,path,blob,rev,n INTEGER,e INTEGER,uid,unitkind,owner,ua INTEGER,ub INTEGER,guard,branch,name,value,kind,form,category,consumer,consumer_count INTEGER,formal,unit_hash,test)')
    done=settled();buffer=[];cnt=Counter();srcq="select c.*,s.uid,s.a as sa,s.b as sb,s.statement as st,s.before,s.control,s.lexical_guard,s.test as testcase,u.kind uk,u.name un,u.a ua,u.b ub,u.bodyhash from corpus c join sites s on s.i=c.i left join units u on u.uid=s.uid where c.kind in ('编译期类型绑定','编译期类型门类','配置常量') order by c.blob,c.i"
    oldbl='';forms={}
    for r in cs.execute(srcq):
        if r['i'] in done:continue
        try:n=int(r['lo']);e=int(r['hi'] or n)
        except (ValueError,TypeError):cnt['other_position']+=1;continue
        if r['path'].endswith('.py'):cnt['python assignment']+=1;continue
        ls,ms,idx,rawdefs=word_index(r['repo'],r['blob'])
        a,b=r['sa'],r['sb'];src=r['st'];d=declaration(r['kind'],r['phrase'],src)
        if not d:
            a=n;b=min(len(ls),max(n+3,e));src='\n'.join(ls[a-1:b]);d=declaration(r['kind'],r['phrase'],src)
        if not d:
            cnt['not exact declaration']+=1;continue
        name,v=d;ua=r['ua'] or n;ub=r['ub'] or e;uk=r['uk'];owner=r['before'] or r['un'] or r['scope'] or Path(r['path']).stem
        if uk=='statement' and not r['testcase']:ua=n;ub=e
        if oldbl!=r['blob']:forms={};oldbl=r['blob']
        if ua not in forms:forms[ua]=argument_names('\n'.join(ms[max(0,ua-44):ua+2]))
        parm=v in forms[ua] and namereg.fullmatch(v) is not None;hits=local_usage(name,n,e,ua,ub,ls,ms,idx)
        result=canonical_expr(v);class0=field_shape(name,result)
        if r['kind']=='配置常量':
            form='integer/enum literal' if re.fullmatch(r'-?(?:0x[\da-fA-F]+|\d+)[uUlL]*|true|false',v) else 'dependent constant'
        elif re.fullmatch(r'(?:\w+::)*\w+\[\d+\]',result):form='register/array ABI'
        elif parm:form='template identity'
        elif re.fullmatch(r'(?:(?:\w+)::)+\w+',result):form='named type'
        elif namereg.fullmatch(result):form='scalar or local type'
        elif re.search(r'conditional(?:_t)?<|conditional_t<|if_then_else',result):form='conditional selection'
        elif re.search(r'^(?:decltype|CUTE_DECLTYPE)',result):form='derived view or expression type'
        else:form='template application'
        evidence=json.dumps(hits,ensure_ascii=False,separators=(',',':'));buffer.append((r['i'],r['repo'],r['path'],r['blob'],r['revision'],n,e,r['uid'],uk,owner,ua,ub,r['lexical_guard'],r['control'],name,result,r['kind'],form,class0,evidence,len(hits),int(parm),r['bodyhash'],r['testcase']));cnt[form]+=1
        if len(buffer)>=4000:c.executemany('insert into fields values('+','.join('?'*24)+')',buffer);buffer=[]
    c.executemany('insert into fields values('+','.join('?'*24)+')',buffer);c.executescript('create index field_scope on fields(uid,name);create index field_site on fields(repo,blob,n,e);');c.commit();print(cnt)
if __name__=='__main__':run()
