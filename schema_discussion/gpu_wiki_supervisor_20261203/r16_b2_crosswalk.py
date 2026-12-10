from r16_b2_core import *
from r16_b2_progress import settled
from r13_b_catalog import unpack
from r09_b_common import rows as native_rows
def compact(v):return re.sub(r'\s+','',str(v)).strip(';')
def leaf(v):
    return re.sub(r'^::','',v).split('::')[-1].split('.')[-1]
def corpus_schema(kind,phrase):
    q=phrase.strip();head=q.split(' ← ')[0].split('；')[0].removeprefix('调用 ').removeprefix('验证/计时入口 ')
    if kind=='compile assertion':return 'constraint',compact(q.removeprefix('该实例通过编译的必要断言 '))
    if kind in ('编译期类型绑定','配置常量'):return 'decl',compact(q.replace(' → ',' = '))
    if kind in ('编译期类型门类','具名类型关系','显式特化参数'):return 'type-name',q.split(' → ')[0].split(' ← ')[0].split(' = ')[0].strip()
    if kind=='PTX spelling':return 'ptx',q.split('；')[0].strip()
    if kind in ('C++ 调用的实参','CuTe partition/copy','CuTe DSL operation','CUDA operation','CUDA timing','Python 工具/测试调用','模板选取/显式参数','测试/运行检验片段','Python 测试谓词','reference check'):return 'call',head.strip()
    if kind=='CUDA launch':return 'launch',q.split('kernel=')[-1].partition('; launch')[0].strip()
    return '',head
def locations(s):
    if not s:return []
    try:return list(unpack(s))
    except ValueError:return []
def run():
    r11=list(records('r16_b2_R11_input.tsv.gz'));initial={z['member']:z for z in records('r16_scope_arbiter_h1_source_roles.tsv')};extra=settled()
    if (D/'r16_a2_h1_signed.tsv.gz').exists():
        for z in records('r16_a2_h1_signed.tsv.gz'):extra[int(z['member'])]=(z['status'],z['primary'],z['reason'],z['witness'])
    out={};more=[f.name for f in D.glob('r16_b2_R11_*.tsv.gz') if f.name not in ('r16_b2_R11_input.tsv.gz','r16_b2_R11_status.tsv.gz','r16_b2_R11_unresolved.tsv.gz','r16_b2_R11_matches.tsv.gz','r16_b2_R11_direct.tsv.gz','r16_b2_R11_terms.tsv.gz','r16_b2_R11_bank.tsv.gz')]
    for client in ('r16_b2_client_A_R11.tsv.gz','r16_b2_docs_A_R11.tsv.gz'):
        if (D/client).exists():more.append(client)
    for f in more:
        for z in records(f):
            if 'status' in z and 'table' in z:out[z['table'],z['physical']]=(z['status'],z['primary'],z['reason'],f)
    if (D/'r16_a2_R11_direct.tsv.gz').exists():
        for z in records('r16_a2_R11_direct.tsv.gz'):out[z['table'],z['physical']]=(z['status'],z['primary'],z['reason'],'r16_a2_R11_direct.tsv.gz')
    rq=defaultdict(set)
    for z in r11:
        if (z['table'],z['physical']) in out or z['matched_R3_members']:continue
        for n in locations(z['original_locations']):rq[z['repo'],z['blob']].add(n)
    positions={k:sorted(v) for k,v in rq.items()};bank=defaultdict(list);allids={};coverage={}
    old=sqlite3.connect(DB);old.row_factory=sqlite3.Row;cursor=iter(old.execute('select i,n,e,kind,phrase from items order by i'))
    for z,r in zip(records('r16_b_h1.tsv.gz'),cursor,strict=True):
        i=r['i'];assert i==int(z['member'])
        st,pri=(extra[i][:2] if i in extra else (ROLE,'') if str(i) in initial and z['status']==UNK else (z['status'],z['reader_primary']));allids[i]=(st,pri)
        k=z['repo'],z['blob']
        if k not in positions or st in (OPEN,UNK):continue
        try:a=int(re.match(r'\d+',z['line'])[0]);b=int(r['e'] or a)
        except (ValueError,TypeError):continue
        if '-' in z['line'] and not r['e']:
            m=re.fullmatch(r'(\d+)-(\d+)',z['line'])
            if m:b=int(m[2])
        kk,sub=corpus_schema(r['kind'],r['phrase'])
        if not kk or not sub or re.search(r'<literal>|\[complex|原行表达式',sub):continue
        ns=positions[k];j=bisect.bisect_left(ns,a);stop=bisect.bisect_right(ns,b)
        for n in ns[j:stop]:bank[k[0],k[1],n].append((i,st,pri,kk,sub,z['path']))
    matches=[];rem=[]
    for z in r11:
        t=z['table'];i=z['physical'];key=t,i
        if key in out:continue
        if z['matched_R3_members']:
            vals=[(k,*allids[k]) for k in unpack(z['matched_R3_members'])]
            if vals and all(v[1] not in (UNK,OPEN) for v in vals):
                classes={v[1] for v in vals};status='read' if classes=={READ} else 'out' if classes=={OUT} else 'catalog';ps=' | '.join(dict.fromkeys(v[2] for v in vals if v[2]))
                out[key]=(status,ps,'全部 R15 独立等义关系的成员均已按实际源判定。','R15 exact');continue
        nums=locations(z['original_locations']);kind=z['original_kind'];s=z['exact_subject'];cmp=compact(s);taken=[];miss=[]
        for n in nums:
            candidates=bank.get((z['repo'],z['blob'],n),[]);same=[]
            for mid,st,p,kh,vs,pa in candidates:
                if pa!=z['path']:continue
                if kind in ('绑定','编译门禁'):
                    yes=(kh==('decl' if kind=='绑定' else 'constraint') and compact(vs).strip('()')==cmp.strip('()'))
                elif kind in ('类型关联','API','实参合同','具名 API'):
                    name=vs.split('=')[0] if kh=='decl' else vs
                    yes=kh in (('decl','type-name') if kind=='类型关联' else ('call','launch')) and (compact(name)==cmp or ('::' not in s and '.' not in s and leaf(name)==s))
                elif kind=='PTX':yes=kh=='ptx' and (vs==s or vs.startswith(s+'.'))
                else:yes=False
                if yes:same.append((mid,st,p,vs))
            if same:
                # Multiple independent in-scope statements are retained; choosing an arbitrary broad route is forbidden.
                taken.extend((n,*v) for v in same)
            else:miss.append(n)
        if nums and not miss and taken:
            grades={x[2] for x in taken};grade='read' if grades=={READ} else 'out' if grades=={OUT} else 'catalog';dest=' | '.join(dict.fromkeys(v[3] for v in taken if v[3]))
            if grade=='read' and not dest:raise ValueError((t,i))
            out[key]=(grade,dest,'所有原源行逐项同路径/提交/blob，具名选择与相同类型的绑定、检查或实际调用逐一匹配。','native field match')
            matches.extend((t,i,z['repo'],z['blob'],*v) for v in taken)
        else:rem.append((t,i,z['owner'],z['repo'],z['revision'],z['path'],z['blob'],z['original_locations'],kind,s,','.join(map(str,miss)),z['matched_R3_members']))
    dump('r16_b2_R11_direct.tsv.gz','table physical status primary reason evidence',[(*k,*v) for k,v in sorted(out.items())]);dump('r16_b2_R11_matches.tsv.gz','table physical repo blob line member status primary matched_subject',matches)
    dump('r16_b2_R11_unresolved.tsv.gz','table physical owner repo revision path blob original_locations kind subject missing_match_lines matched_R3_members',rem)
    print('R11',len(out),len(rem),Counter(z[2] for z in rem),Counter((z[2],z[8]) for z in rem).most_common(15))
if __name__=='__main__':run()
