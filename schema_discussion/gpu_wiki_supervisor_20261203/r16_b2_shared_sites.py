"""Deduplicate exact native facts across extraction tables only when both projected actions are the same proposition."""
from r16_b2_core import *
from r16_b2_progress import settled
def normraw(k,p):
    if k=='compile assertion':return ('assert',p.removeprefix('该实例通过编译的必要断言 '))
    if k=='测试/运行检验片段':
        m=re.match(r'(CUTE_STATIC_ASSERT(?:_V)?|static_assert)\s*；(.+)',p)
        if m:return ('assert',m[2])
    if k in ('CuTe partition/copy','CuTe DSL operation','C++ 调用的实参','CUDA operation','CUDA timing','Python 工具/测试调用'):
        if ' ← (' in p and p.endswith(')'):
            name,_,args=p.partition(' ← (');return ('call',name+'('+args)
        if '；对象/形状参数 ' in p:
            name,_,args=p.partition('；对象/形状参数 ');return ('call',name+'('+args+')')
        if k=='CuTe DSL operation' and '；' in p:
            name,_,args=p.partition('；');return ('call',name+'('+args+')')
    if k=='编译期类型绑定' and ' → ' in p:return ('using',p)
    if k=='配置常量' and ' = ' in p:return ('const',p)
    if k=='PTX spelling':return ('exact-ptx',p.split('；')[0])
    return None
def run():
    ck=settled();c=sql();src=sqlite3.connect(DB);src.row_factory=sqlite3.Row
    wanted={int(r['i']):r for r in c.execute('select * from corpus') if int(r['i']) not in ck};pool=defaultdict(list)
    native={r['i']:r for r in src.execute("select i,repo,path,blob,n,e,kind,phrase,scope from items where blob!='' and n!=''")}
    def sign(z):
        nk=normraw(z['kind'],z['phrase'])
        if not nk or not nk[1] or any(x in nk[1] for x in ('<literal>','[complex','跨行','原行表达式','…')):return None
        return (z['repo'],z['blob'],str(z['n']),str(z['e']),nk[0],re.sub(r'\s+','',nk[1]))
    for r in records('r16_b_h1.tsv.gz'):
        i=int(r['member']);status,p=(ck[i][:2] if i in ck else (r['status'],r['reader_primary']))
        if status!=READ or not p or i not in native or i in wanted:continue
        k=sign(native[i])
        if k:pool[k].append((i,p))
    out=[]
    for i,r in wanted.items():
        if i not in native:continue
        k=sign(native[i])
        if not k:continue
        ev=pool.get(k);ds={v[1] for v in ev} if ev else set()
        if len(ds)==1:out.append((i,ROLE,next(iter(ds)),str(ev[0][0]),r['repo'],r['revision'],r['path'],r['blob'],r['lo'],k[-2],k[-1],'同一父锁、blob 和完整行域，两个提取表给出相同实际操作和全实参/完整赋型；主项已写，独立运行仍按原报告。'))
    dump('r16_b2_shared_members.tsv.gz','member status primary parent_member repo rev path blob first role exact_subject reason',out);print('matched',len(out))
if __name__=='__main__':run()
