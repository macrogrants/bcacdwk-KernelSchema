"""离线核所有落点、R10B 同源记录、分母与明确缺口；输出可分节消费的索引。"""
from collections import Counter
from r10_a_common import *
T=('b300','historical','records','arch_sections','historical_notes','secondary','ath','paper_hardware','private_attributes','archive')
def main():
    idx={};byanchor=defaultdict(list);counts=[];join=[]
    for t in T:
        f='r10_a_'+t+'.tsv'
        for i,r in read(f):
            assert r['id'] not in idx and r['source_row'] and r['source_coordinate'] and r['rights'] and r['action'] and r['reader_use']
            idx[r['id']]=(t,i,r);byanchor[(t,r['main_anchor'],r['action'])].append((i,r['id']))
    for id,(t,i,r) in idx.items():
        assert r['main_id'] in idx,(id,r['main_id']);seen={id};target=r['main_id']
        while idx[target][2]['main_id']!=target:
            assert target not in seen,(id,target);seen.add(target);target=idx[target][2]['main_id']
    for _,r in read('r10_a_conflicts.tsv'):
        assert all(k in idx for k in r['evidence_ids'].split()),r
    groups={'historical':735,'records':470,'private_attributes':166,'archive':228,'historical_notes':154,'arch_sections':73,'paper_hardware':30}
    for n,count in groups.items():assert len(read('r10_a_'+n+'.tsv'))==count
    assert len({r['source_row'] for _,r in read('r10_a_historical.tsv')})==735
    assert len({r['source_row'] for _,r in read('r10_a_records.tsv')})==470
    for n in ('b300','historical','records','secondary','ath','historical_notes','arch_sections','private_attributes','archive','paper_hardware'):
        for act,nn in Counter(r['action'] for _,r in read('r10_a_'+n+'.tsv')).items():counts.append([n,act,nn,'本分片的记录数；非独立知识／实验量'])
    budget={r['atom']:r for _,r in read('r10_b_h2_coverage.tsv.gz')}
    h2={r['native_atom'] for _,r in read('r10_a_ath_routes.tsv')};assert len(h2)==813
    fixed={k for k,r in budget.items() if r['R9_owner']=='R10A'};assert len(fixed)==436 and fixed<=h2
    bs=defaultdict(list);b1=defaultdict(list)
    for t in {r['shard'] for _,r in read('r10_b_inventory.tsv')}:
        for i,r in read(t):
            if r.get('key') in h2:bs[r['key']].append((t,i,r['id'],r['view'],r['primary']))
            if t=='r10_b_h1.tsv.gz':b1[r['input_record']].append((t,i,r['id'],r['view'],r['primary']))
    for i,r in read('r10_a_ath_routes.tsv'):
        k=r['native_atom'];found=bs[k];assert k in budget
        # H2 route, observation and field are different units. Keep a fetchable key for every overlap.
        join.append([r['first_evidence_id'],k,r['kind'],budget[k]['R9_owner'],','.join(x[2] for x in found),' | '.join(f'{x[0]}:{x[1]}' for x in found),r['original_anchor'],'原卡主段' if k in fixed else '沿原计量／编程段，卡页仅按适用条件链接'])
    for _,r in read('r10_a_secondary.tsv'):
        for t,i,bid,view,bprim in b1.get(r['source_row'],[]):
            join.append([r['id'],r['source_row'],view,'H1 原行',bid,gid(t,i),r['main_anchor'],'计量主行在 R10B' if 'R10B' in r['action'] else '相同来源；软件假设或具名设备字段按卡页，吞吐按 R10B'])
    for i,r in read('r10_a_paper_routes.tsv'):
        for t,j,bid,view,bprim in b1.get('r03_a_paper_cells.tsv:'+r['row'],[]):
            join.append([r['main_id'],'r03_a_paper_cells.tsv:'+r['row'],view,'H1 论文',bid,gid(t,j),'',r['action']])
    dump('cross_r10b','A_id native_or_source kind original_owner B_ids B_evidence proposed_anchor main_treatment'.split(),join)
    def spans(nums):
        out=[];lo=hi=nums[0]
        for k in nums[1:]:
            if k==hi+1:hi=k
            else:out.append(str(lo) if lo==hi else f'{lo}-{hi}');lo=hi=k
        out.append(str(lo) if lo==hi else f'{lo}-{hi}');return ','.join(out)
    shards=[]
    for (t,a,s),rr in sorted(byanchor.items()):shards.append(['r10_a_'+t+'.tsv',a or '无卡页：另岗／具体排除／限定位',s,len(rr),spans([n for n,id in rr]),rr[0][1],rr[-1][1]])
    dump('page_shards','source proposed_anchor action records physical_rows first_id last_id'.split(),shards);dump('counts','shard action records boundary'.split(),counts)
    print(len(idx),'evidence rows;',len(join),'crosswalks;',len(shards),'page batches; 436/436 R9 hardware atoms')
if __name__=='__main__':main()
