from r16_a2_core import *
def run():
    tree={}
    for rec in subprocess.check_output(['git','-C',LIVE,'ls-tree','-rz',OLD,'gpu-wiki/docs']).split(b'\0'):
        if not rec:continue
        meta,path=rec.split(b'\t',1);path=path.decode()
        if path.endswith('.md'):tree[path]=meta.decode().split()[-1]
    allfiles={x['path']:x for x in rows('r16_scope_arbiter_old_446.tsv')};assert len(tree)==446 and set(tree)==set(allfiles)
    proof=[];routing=[];fmt=[];head=[];covered=defaultdict(set);extra=defaultdict(set);nav=defaultdict(set)
    for x in rows('r16_b_old_dispositions.tsv.gz'):
        p=x['path'];bl,ls=original('@old',OLD,p);a=int(x['start']);b=int(x['end']);assert digest('\n'.join(ls[a-1:b])).startswith(x['digest'])
        covered[p].update(range(a,b+1))
    for x in rows('r16_scope_max2_old_routers.tsv.gz'):
        p=x['path'];n=int(x['line']);b,s=original('@old',OLD,p);l=s[n-1];assert b==x['blob'] and digest(l)==x['sha256'];nav[p].add(n)
        routing.append((p,b,n,x['sha256'],x['role'],l.strip()[:220],ROLE,'通式为厂商/架构/产品/DSL目录与既有文档入口。卡型与实机归属须另查同一采集的真实设备。'))
    for r in rows('r16_scope_max2_old_unindexed_lines.tsv.gz'):
        p=r['path'];n=int(r['original_line']);b,s=original('@old',OLD,p);assert b==r['old_blob'] and digest(s[n-1])==r['raw_line_sha256'];extra[p].add(n)
        if r['source_role'] in ('分隔符','标准围栏或语言标记'):
            fmt.append((p,b,n,r['raw_line_sha256'],r['source_role'],r['previous_r13'],r['next_r13']))
    for r in rows('r16_scope_max2_old_headings.tsv.gz'):
        p=r['path'];b,ss=original('@old',OLD,p);n=int(r['line']);assert digest(ss[n-1])==r['header_sha256']
        section=ss[n:int(r['section_end'])];head.append((p,b,n,r['header_sha256'],r['heading'],r['subordinate_r13_ids'],digest('\n'.join(section)),'保留章内设备、目标与条件，供同段逐事实归属；标题单列不折算为采集。'))
    positions={q['row_id']:q for q in rows('r15_a_positions.tsv.gz')};fixed=defaultdict(list)
    for q in rows('r10_a_historical.tsv'):
        src=q['source_coordinate'];m=re.match(r'[0-9a-f]{40}:(.*?):(\d+)',src)
        if m:fixed[m[1]].append((q['id'],positions[q['id']]['primary'],positions[q['id']]['specific']))
    recs=defaultdict(set)
    for r in rows('r03_a_hardware_records.tsv'):recs[r['record']].add(r['path'])
    formal=defaultdict(set)
    for q in positions.values():
        src=q['source_proof']
        if 'gpu-wiki/hardware_wiki/records/' in src and q['primary']:
            for pat in re.findall(r'gpu-wiki/hardware_wiki/records/[^\s:#|]+?\.json',src):formal[pat].add(q['primary'])
    hw=[]
    for p,x in allfiles.items():
        bl,ls=original('@old',OLD,p);nz={n for n,l in enumerate(ls,1) if l.strip()};assert bl==tree[p]==x['blob'] and len(nz)==int(x['nonblank'])
        kind=x['source_purpose'];a=covered[p]&nz
        if kind.startswith('324'):assert nz==a|extra[p] and not a&extra[p]
        elif kind.startswith('102'):assert nz==nav[p]
        else:
            assert x['hardware_records']
            for rec in x['hardware_records'].split(','):
                for rp in recs[rec]:
                    rr={t for _,t,_ in fixed[p] if t} | formal[rp]
                    hw.append((p,bl,rec,rp,len(fixed[p]),' | '.join(sorted(rr)), '回连实际字段与卡页；未据此给20份原件的未选段落统一授予事实身份'))
        proof.append((p,bl,kind,len(ls),len(nz),len(a),len(extra[p]),len(nav[p]),x['hardware_records']))
    assert len(fmt)==6070 and len(routing)==881
    save('r16_a2_tree_446.tsv','old_path blob class physical_lines nonblank indexed_nonblank outside_index navigation_nonblank old_hardware_records',proof)
    save('r16_a2_tree_navigation.tsv.gz','path blob line sha256 source_role original_locator status reason',routing)
    save('r16_a2_tree_format.tsv.gz','path blob line sha256 source_role previous_r13 next_r13',fmt)
    save('r16_a2_tree_headings.tsv.gz','path blob line sha256 heading subordinate_r13_ids section_sha256 interpretation',head)
    save('r16_a2_tree_hardware.tsv.gz','old_path old_blob record target_payload earlier_physical_rows current_reader_rows qualification',hw)
    print('446 files; router',len(routing),'layouts',len(fmt),'headings',len(head),'hardware records',len(hw))
if __name__=='__main__':run()
