"""Independently replay identities, per-file and per-span evidence, and the complete A selection."""
from r16_a2_core import *
from r16_a2_r11_match import numbers
from r03_b_source import Objects
def loadkey(f,keys):
    d={}
    for r in rows(f):
        k=tuple(r[x] for x in keys)
        assert k not in d,(f,k);d[k]=r
    return d
def run():
    axes=[];h=loadkey('r16_a2_h1_signed.tsv.gz',['member']);cnt=Counter()
    original_h={r['member']:r for r in rows('r16_b_h1.tsv.gz') if r['status']==UNK and r['repo'].split('/')[-1] not in ('cutlass','cccl')};assert len(h)==len(original_h)==79399 and {x[0] for x in h}==original_h.keys()
    files=defaultdict(list)
    for (uid,),r in h.items():
        z=original_h[uid];assert (r['table'],r['physical'],r['repo'],r['revision'],r['path'],r['blob'])==(z['input_table'],z['physical'],z['repo'],z['source_revision'],z['path'],z['blob'])
        files[r['repo'],r['revision'],r['path'],r['blob']].append(r);cnt[r['status']]+=1
    src={(r['repo'],r['commit'],r['path'],r['blob']):r for r in rows('r16_a2_source_files.tsv.gz')};assert len(files)==4192 and src.keys()==files.keys()
    readers={};trees={};outside=[];fproof=[]
    for (repo,rv,p,bl),rs in sorted(files.items()):
        root=LIVE if repo=='.' else POOL/repo;zz=src[repo,rv,p,bl]
        if root not in readers:readers[root]=Objects(root)
        if (root,rv) not in trees:
            trees[root,rv]={q.decode():m.decode().split()[-1] for rec in subprocess.check_output(['git','-C',root,'ls-tree','-rz',rv]).split(b'\0') if rec for m,q in [rec.split(b'\t',1)]}
        assert trees[root,rv][p]==bl;raw=readers[root].read(bl);ls=raw.splitlines();assert len(ls)==int(zz['source_lines']) and digest(raw)==zz['decoded_sha256'] and len(rs)==int(zz['assigned_members'])
        for r in rs:
            lo=int(r['first']);hi=int(r['last'] or lo);assert lo>=1 and lo<=hi,(r['member'],lo,hi)
            if hi>len(ls):
                assert raw.endswith('\n') and hi==len(ls)+1 and lo<=len(ls),(r['member'],p,lo,hi,len(ls))
                outside.append((r['member'],repo,p,bl,lo,hi,len(ls),'AST 右开区间止于文件末换行后的第 0 列；正文最后一行为 source_lines。'))
        fproof.append((repo,rv,p,bl,digest(raw),len(ls),len(rs)))
    for o in readers.values():o.close()
    save('r16_a2_final_source_files.tsv.gz','repo revision path blob decoded_sha256 source_lines native_members',fproof);save('r16_a2_final_end_coordinates.tsv.gz','member repo path blob first parser_end source_lines interpretation',outside)
    def axis(name,base,distribution,why):
        assert sum(distribution.values())==base and UNK not in distribution and 'pending' not in distribution
        axes.append((name,base,json.dumps(distribution,ensure_ascii=False,sort_keys=True),0,why))
    axis('A H1',79399,cnt,'4192 原文件逐父锁树、blob 与已登记完整内容复验')
    old0=loadkey('r16_b_old_dispositions.tsv.gz',['r13_line']);extra=loadkey('r16_a2_old_signed.tsv.gz',['r13_line']);assert len(old0)==23198 and len(extra)==10029 and {k for k,v in old0.items() if v['status']==UNK}==extra.keys()
    for k,r in old0.items():
        p=r['path'];bl,ls=original('@old',OLD,p);a,b=int(r['start']),int(r['end']);hash0=digest('\n'.join(ls[a-1:b]));assert hash0.startswith(r['digest'])
        if k in extra:assert extra[k]['blob']==bl and extra[k]['sha256']==hash0
    axis('旧章补写',len(extra),Counter(r['status'] for r in extra.values()),'10,029 原 r13_line 全数复读 SHA')
    axis('全部原区间',len(old0),Counter(extra.get(k,v)['status'] for k,v in old0.items()),'独立原分母 23,198，保留既签的历史条目')
    pp=loadkey('r16_a2_profile_signed.tsv.gz',['table','physical']);pb=loadkey('r16_scope_max2_profile_661.tsv.gz',['table','physical']);assert pp.keys()==pb.keys() and len(pp)==661
    for k,z in pp.items():
        earlier=pb[k];assert (z['path'],z['blob'],z['intervals'],z['selector'])==(earlier['path'],earlier['blob'],earlier['intervals'],earlier['selector'])
    axis('R11 Profile A',len(pp),Counter(r['status'] for r in pp.values()),'47 记录、569 旧段、45 工具源单独按工具命题核')
    fields=loadkey('r16_a2_field_dispositions.tsv',['history_id','field']);g=loadkey('r16_scope_arbiter_fields.tsv',['history_id','field']);assert fields.keys()==g.keys() and len(fields)==364
    for k,v in fields.items():assert (v['field_sha256'],v['record_blob'])==(g[k]['value_sha256'],g[k]['record_blob'])
    axis('迁移附属字段',364,Counter(x['status'] for x in fields.values()),'字段值、JSON 记录及 1,175 源跨度沿原生成器复放')
    a0={(r['table'],r['physical']):r for r in rows('r16_b2_R11_input.tsv.gz') if r['owner']=='A'}
    local=loadkey('r16_a2_R11_direct.tsv.gz',['table','physical'])
    shared={(r['table'],r['physical']):r for r in rows('r16_b2_R11_status.tsv.gz') if r['owner']=='A' and r['status']!='pending'};assert local.keys()<=a0.keys() and a0.keys()==local.keys()|shared.keys() and len(a0)==24121
    combined=[];count=Counter()
    for k,r in a0.items():
        l=local.get(k);s=shared.get(k);v=l if l else s;assert v['status'] in ('read','out','catalog');count[v['status']]+=1
        combined.append((*k,r['repo'],r['revision'],r['path'],r['blob'],r['original_locations'],r['exact_subject'],v['status'],v['primary'],'A 定版直接见证' if l else 'B 已判的全依赖或独立定版原文',s['status'] if s else '',s['primary'] if s else ''))
    save('r16_a2_R11_final.tsv.gz','table physical repo revision path blob original_locations question status primary decisive_proof independent_B_status independent_B_primary',combined)
    axis('R11 Programming A',24121,count,f'直接/协作见证 {len(local)}，由 B 完成的不同原键 {len(a0)-len(local)}；多源保留两份回执')
    t={r['old_path']:r for r in rows('r16_a2_tree_446.tsv')};assert len(t)==446
    assert sum(int(r['outside_index']) for r in t.values() if '324' in r['class'])==11607
    for name,num,what in [('r16_a2_tree_format.tsv.gz',6070,'结构原行'),('r16_a2_heading_dispositions.tsv.gz',5429,'真实标题'),('r16_a2_seven_source_comments.tsv',7,'错位代码注释'),('r16_a2_mixed_101.tsv',101,'围栏尾文'),('r16_a2_navigation_final.tsv.gz',881,'导航非空行'),('r16_a2_hardware_final_positions.tsv.gz',2290,'独立硬件非空行'),('r16_a2_entity_final.tsv.gz',229,'指定源实体')]:
        xs=list(rows(name));assert len(xs)==num
        if 'status' in xs[0]:axis(what,num,Counter(r['status'] for r in xs),name)
        else:axis(what,num,Counter({ROLE:num}),name)
    save('r16_a2_conservation.tsv','axis denominator signed_dispositions pending proof',axes);print(len(axes),'complete axes; right-open source endpoints',len(outside))
if __name__=='__main__':run()
