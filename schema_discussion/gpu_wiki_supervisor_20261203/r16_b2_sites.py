"""Recover original statement and enclosing test/specialization/function, with controls. No editorial closure arises from parsing."""
from r16_b2_core import *
import sys,ast
from functools import lru_cache
sys.path.insert(0,'/tmp/ks-r16b-source-parser')
from tree_sitter import Language,Parser
import tree_sitter_cpp
cpp=Parser(Language(tree_sitter_cpp.language()))
pat=re.compile(rb'(?P<q>R"(?P<t>[A-Za-z_0-9]{0,16})\([\s\S]*?\)(?P=t)"|"(?:\\[\s\S]|[^"\\])*"|\'(?:\\[\s\S]|[^\'\\])*\')|(?P<c>//[^\n]*|/\*[\s\S]*?\*/)')
def blank(x):return re.sub(rb'[^\n]',b' ',x)
def clean(buf,strings=False):
    return pat.sub(lambda m:blank(m[0]) if strings or m.lastgroup=='c' else m[0],buf)
def flat(s):return ' '.join(s.split())
def short(s,n=380):return s if len(s)<=n else s[:n]
def data(x):return x.decode('utf-8','replace')
def pair(buf):
    stk=[];out={}
    for m in re.finditer(rb'[{}()]',buf):
        ch=m[0];ix=m.start()
        if ch in (b'{',b'('):stk.append((ch,ix));continue
        if stk and (stk[-1][0],ch) in ((b'{',b'}'),(b'(',b')')):
            _,left=stk.pop();out[left]=ix
    return out
test_re=re.compile(rb'(?m)^\s*(TEST(?:_F|_P)?|TYPED_TEST(?:_P)?|CUTLASS_TEST_L\d+|TEST_CASE(?:_METHOD_TEMPLATE)?|C2H_TEST(?:_MERGE)?|TEMPLATE_TEST_CASE(?:_SIG)?)\s*\(')
def test_regions(mask,br,breaks):
    regs=[]
    for m in test_re.finditer(mask):
        at=m.end()-1;end=br.get(at)
        if end is None:continue
        sub=mask[at+1:min(end,at+1400)];idref=re.match(rb'\s*([\w:]+)\s*,\s*([\w:]+)',sub);first=mask.find(b'{',at+1,end+1)
        if first<0:
            v=re.match(rb'\s*\{',mask[end+1:end+300]);first=end+v.end() if v else -1
        if first<0 or first not in br:continue
        name=data(idref[1])+'.'+data(idref[2]) if idref else data(m[1])+'@'+str(bisect.bisect_right(breaks,at))
        regs.append((bisect.bisect_right(breaks,at),bisect.bisect_right(breaks,br[first]),name,bisect.bisect_right(breaks,first),first,br[first]))
    return regs
tokens=re.compile(r'\w+|::|->|&&|\|\||==|!=|>=|<=|<<|>>|\S')
def tok(s):return ' '.join(tokens.findall(s))
def perline_guard(ss):
    curr=[];out=[];carry='';where=0
    for num,s in enumerate(ss,1):
        line=carry+s.strip();out.append(tuple(curr))
        if line.endswith('\\'):carry=line[:-1]+' ';continue
        carry='';g=re.match(r'^\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b\s*(.*)',line)
        if not g:continue
        t,term=g.groups();term=term.strip()
        if t in ('if','ifdef','ifndef'):curr.append(term if t=='if' else ('!' if t=='ifndef' else '')+'defined('+term+')')
        elif curr:
            if t=='endif':curr.pop()
            elif t=='else':curr[-1]='else of ('+curr[-1]+')'
            elif t=='elif':curr[-1]='else of ('+curr[-1]+') and ('+term+')'
    return out
stat_nodes={'alias_declaration','static_assert_declaration','declaration','return_statement','expression_statement','field_declaration','enumerator','preproc_def','preproc_function_def','type_definition','using_declaration','namespace_alias_definition','for_statement','if_statement','preproc_if','preproc_ifdef','call_expression','template_type','concept_definition','parameter_declaration','optional_parameter_declaration'}
def spans_from_cpp(src,tree,lo,hi):
    line=src[lo-1];indent=len(line)-len(line.lstrip())
    n=tree.root_node.descendant_for_point_range((lo-1,min(indent,len(line))),(lo-1,min(indent+1,len(line))))
    owners=[];ctrl=[];stat=None
    while n:
        if n.type in ('struct_specifier','class_specifier','union_specifier','namespace_definition','function_definition','enum_specifier','lambda_expression'):
            if n.type=='function_definition':
                name=n.child_by_field_name('declarator');fn=flat(data(name.text)) if name else ''
            else:
                name=n.child_by_field_name('name');fn=flat(data(name.text)) if name else ''
            if fn or n.type=='lambda_expression':owners.append((n.type,fn[:1700],n.start_point.row+1,n.end_point.row+1))
        if n.type in ('if_statement','for_statement','while_statement','switch_statement'):
            ex=n.child_by_field_name('condition') or n.child_by_field_name('initializer')
            if ex:ctrl.append((n.type,flat(data(ex.text))[:900],n.start_point.row+1))
        if stat is None and n.type in stat_nodes and n.end_point.row-n.start_point.row<220:stat=(n.type,n.start_point.row+1,n.end_point.row+1)
        n=n.parent
    return list(reversed(owners)),list(reversed(ctrl)),stat
def cols(n):
    if not n:return 0
    try:return int(n)
    except (ValueError,TypeError):
        s=re.search(r'^L?(\d+)',str(n));return int(s[1]) if s else 0
def source_index():
    c=sql();c.execute('PRAGMA journal_mode=OFF');c.execute('PRAGMA synchronous=OFF')
    c.executescript('DROP TABLE IF EXISTS sites;DROP TABLE IF EXISTS units;CREATE TABLE sites(i INTEGER PRIMARY KEY, uid TEXT, a INTEGER,b INTEGER, statement_type TEXT, statement TEXT, before TEXT, control TEXT, lexical_guard TEXT,test TEXT);CREATE TABLE units(uid TEXT PRIMARY KEY,repo TEXT,path TEXT,blob TEXT,a INTEGER,b INTEGER,kind TEXT,name TEXT,bodyhash TEXT,guard TEXT, test TEXT);')
    files=c.execute('select distinct repo,path,blob from corpus order by blob,repo,path').fetchall();count=Counter();prevbl=None;sites=[];units={};buff=0
    for repo,path,bl in files:
        ss=lines(repo,bl);ext=Path(path).suffix.lower();cc=ext in ('.cu','.cuh','.inl','.cpp','.c','.hpp','.h','.cc','.cxx','.inc','.tpp','.ipp','.hh')
        if bl!=prevbl:
            buf='\n'.join(ss).encode();stripped=clean(buf);src=stripped.split(b'\n');msk=clean(buf,True);br=pair(msk) if cc else {};breaks=[0,*[m.end() for m in re.finditer(b'\n',buf)]];tc=test_regions(msk,br,breaks) if cc else [];ts=[z[0] for z in tc];guards=perline_guard(list(map(data,src))) if cc else [()]*len(ss);sitecache={}
            if cc:
                # Attribute-like project tokens are removed only from the parse view. Hashes and reported spellings refer to the original source.
                normalized=re.sub(rb'\b(?:CUTLASS_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE|GLOBAL)|CUTE_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE)|_CCCL_(?:HOST_DEVICE|DEVICE|HOST|HIDE_FROM_ABI|NODISCARD|FORCEINLINE|API)|__host__|__device__|__global__|__forceinline__|__noinline__)\b',lambda m:b' '*len(m[0]),stripped);parsed=cpp.parse(normalized)
            elif ext=='.py':
                try:
                    pytree=ast.parse(data(buf));fns=sorted((n.lineno,n.end_lineno,n.name) for n in ast.walk(pytree) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)))
                except SyntaxError:fns=[]
            prevbl=bl
        for r in c.execute('select i,lo,hi,kind,phrase,scope from corpus where repo=? and path=? and blob=?',(repo,path,bl)):
            n=cols(r['lo']);last=cols(r['hi']) or n
            if not 1<=n<=len(ss):sites.append((r['i'],'',n,last,'special-coordinate','','','','',''));count['special']+=1;continue
            if (n,last) not in sitecache:
                if cc:
                    owners,ctrl,stat=spans_from_cpp(src,parsed,n,last);j=bisect.bisect_right(ts,n)-1;t=tc[j] if j>=0 and n<=tc[j][1] else None
                    if t and (not owners or owners[-1][2]<=t[0] and owners[-1][3]>=t[1]):
                        a,b,name=t[:3];uk='test'
                    elif owners:uk,name,a,b=owners[-1]
                    elif t:a,b,name=t[:3];uk='test'
                    else:uk,name,a,b='statement','',n,last
                    if stat and stat[1]<=n<=stat[2] and stat[2]>=last and stat[2]-stat[1]<95:stype,l,h=stat
                    else:stype,l,h='source-extent',n,last
                    st=flat(data(b'\n'.join(src[l-1:h])));g=' && '.join(guards[n-1]);cond=' / '.join(z[1] for z in ctrl);who=' / '.join(z[1] for z in owners);test=t[2] if t else ''
                elif ext=='.py':
                    fs=[x for x in fns if x[0]<=n<=x[1]];a,b,name=fs[-1] if fs else (n,last,'');uk='python_function' if fs else 'module';l,h=n,last;stype='python';st=flat('\n'.join(ss[l-1:h]));g=cond=test='';who=' / '.join(x[2] for x in fs)
                else:
                    a,b=n,last;l,h=n,last;uk=stype='document';st=flat('\n'.join(ss[l-1:h]));name='';g=cond=test=who=''
                sitecache[n,last]=(a,b,name,uk,l,h,stype,st,g,cond,who,test)
            a,b,name,uk,l,h,stype,st,g,cond,who,test=sitecache[n,last];uid=hash_text(repr((repo,path,bl,a,b,uk,name)))[:22]
            if uid not in units:units[uid]=(uid,repo,path,bl,a,b,uk,name,hash_text(data(buf[breaks[max(0,a-1)]:breaks[b] if b<len(breaks) else len(buf)])),g,test)
            sites.append((r['i'],uid,l,h,stype,st[:10000],who[:3000],cond,g,test));count[uk]+=1
        if len(sites)>=12000:
            c.executemany('insert into sites values (?,?,?,?,?,?,?,?,?,?)',sites);c.executemany('insert or ignore into units values(?,?,?,?,?,?,?,?,?,?,?)',units.values());sites=[];units={}
        buff+=1
        if buff%1400==0:print(buff,len(files),flush=True)
    c.executemany('insert into sites values (?,?,?,?,?,?,?,?,?,?)',sites);c.executemany('insert or ignore into units values(?,?,?,?,?,?,?,?,?,?,?)',units.values());c.executescript('CREATE INDEX siteunit ON sites(uid);CREATE INDEX unitfile ON units(blob,a,b);');c.commit();print(count,c.execute('select count(*) from sites').fetchone()[0],flush=True)
if __name__=='__main__':source_index()
