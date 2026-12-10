"""Identify duplicate conditional source statements; leave their canonical obligations visible."""
from r16_b_common import *
from r16_b_release import ROLE
from r16_b_gemm_fixtures import clean
import posixpath
@lru_cache(None)
def tree(repo):
    r=roots0[repo]
    buf=subprocess.check_output(['git','-C',str(POOL/repo),'ls-tree','-rz',r]);out={}
    for x in buf.split(b'\0'):
        if not x:continue
        meta,n=x.split(b'\t',1);m,kind,oid=meta.split();name=n.decode('utf8','replace')
        if kind==b'blob':out[name]=oid.decode()
    return out
def canon(p):
    for k in ('include/cutlass/','include/cute/','test/unit/','tools/util/include/'):
        if k in p:return p[p.index(k):]
    return p
@lru_cache(15000)
def hdr(repo,path,bl):
    code=lines(repo,bl);src='\n'.join(code)
    inc=re.findall(r'^\s*#\s*include\s*([<"])([^>"]+)[>"]',src,re.M);external=[];internal=[];lookup=tree(repo);normal=canon(path);prefix=path[:-len(normal)] if normal else ''
    for sep,token in sorted(set(inc)):
        candidates=[posixpath.normpath(posixpath.join(posixpath.dirname(path),token))] if sep=='"' else []
        candidates += [prefix+'include/'+token,prefix+'tools/util/include/'+token,prefix+'test/unit/'+token,prefix+token]
        got=next((x for x in candidates if x in lookup),None)
        if got:internal.append((token,got,lookup[got]))
        else:external.append((sep,token))
    return external,internal
@lru_cache(None)
def compatible(repo,path,other,path2,bl):
    if repo==other and path==path2:return 'same-slot'
    if roots0[repo]==roots0[other] and path==path2:return 'same-commit'
    visited=set();todo=[(path,path2,bl)]
    while todo:
        p,q,b=todo.pop()
        if (p,q,b) in visited:continue
        visited.add((p,q,b))
        a,inc=hdr(repo,p,b);d,inn=hdr(other,q,b)
        if a!=d or [(k,canon(s),v) for k,s,v in inc]!=[(k,canon(s),v) for k,s,v in inn]:return ''
        for (k,s,v),(_,t,_) in zip(inc,inn):todo.append((s,t,v))
    return 'same-conditional-header-closure:'+str(len(visited))
roots0=roots()
catset={'compile assertion','编译期类型绑定','配置常量','CuTe partition/copy','测试/运行检验片段','模板选取/显式参数','编译期类型门类','显式特化参数','具名类型关系','C++ 调用的实参','函数返回式','ptx','PTX spelling'}
def direct(kind,statement):
    if kind=='编译期类型绑定':return bool(re.fullmatch(r'using\s+\w+\s*=\s*(?:(?:float|double|bool|unsigned|int|(?:u?int(?:8|16|32|64)_t))(?:\[\d+\])?);',statement.strip()))
    if kind=='配置常量':return bool(re.fullmatch(r'(?:static\s+)?(?:constexpr|static\s+const)\s+(?:int|bool|unsigned|size_t)\s+\w+\s*=\s*(?:\d+|true|false);',statement.strip()))
    return False
def run():
    c=connect();rights={(r['repo'],r['path']):r['file_license'] for r in records('r15_b_release_source_positions.tsv.gz')};already={r['member'] for r in records('r16_b_members_delta.tsv.gz') if r['concrete_source_ledger']!='r16_b_duplicate_members.tsv.gz'}
    ctx=defaultdict(list);out=[]
    for r in c.execute("select * from items where axis like '③%' and n>0 and n!='' and blob!='' order by blob,n,i"):
        i,repo,pa,bl,n,e,kind=r['i'],r['repo'],r['path'],r['blob'],r['n'],r['e'],r['kind']
        if str(i) in already or kind not in catset or not valid_license(rights.get((repo,pa),'')) or type(e)!=int:continue
        key=(canon(pa),bl,n,e,kind,r['phrase'],r['scope'],rights[repo,pa])
        if not ctx[key]:ctx[key].append((i,repo,pa));continue
        for canonical,other,p2 in ctx[key]:
            mode=compatible(repo,pa,other,p2,bl)
            if not mode:
                src='\n'.join(lines(repo,bl)[n-1:e])
                if direct(kind,src):mode='same-blob-same-builtin-literal'
            if mode:
                out.append((i,'',ROLE,repo,roots0[repo],pa,bl,n,e,kind,canonical,other,roots0[other],p2,mode,'固定原件相同的原条件；本项只是同一命题复记，代表 member '+str(canonical)+' 的语义裁决、运行身份和父工程构建各自保留。'))
                break
        else:ctx[key].append((i,repo,pa))
    dump('r16_b_duplicate_members.tsv.gz','member primary status repo revision path blob start end kind canonical_member canonical_repo canonical_revision canonical_path proof reason',out);print('duplicates',len(out),Counter(z[-2].split(':')[0] for z in out))
if __name__=='__main__':run()
