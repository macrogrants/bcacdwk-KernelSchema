from r16_b2_core import *
from r13_b_catalog import unpack
def run():
    assigned={};by=Counter();table=[]
    for row in records('r16_scope_arbiter_h1_shards.tsv.gz'):
        xs=list(unpack(row['member_intervals']));assert len(xs)==int(row['members'])
        for x in xs:assert x not in assigned;assigned[x]=row['R16_owner']
        by[row['R16_owner']]+=1;table.append((row['R16_owner'],row['r16_source_tasks_record'],len(xs)))
    assert by=={'A':5297,'B':9494},by
    occ=defaultdict(list);owner=Counter();reads=0;pending=Counter();noc=defaultdict(list);directed=Counter();seen=set()
    for r in records('r16_b2_H1_combined.tsv.gz'):
        i=int(r['member']);st=r['status'];assert i not in seen;seen.add(i)
        if i in assigned:
            o='B' if r['repo'].split('/')[-1] in ('cutlass','cccl') else 'A';assert o==assigned[i];owner[o]+=1
            if st in (UNK,OPEN):pending[o]+=1
        if st==READ:assert r['reader_primary']
        for dest in dict.fromkeys(x.strip() for x in r['reader_primary'].split('|') if x.strip()):
            occ[dest,r['input_table'],r['witness']].append((int(r['physical']),i));directed[st]+=1
        if not r['reader_primary']:noc[st].append(i)
    assert set(assigned)<=seen and len(seen)==805644 and owner=={'A':79399,'B':206250} and pending['B']==0
    dump('r16_b2_H1_reverse.tsv.gz','primary original_table supporting_ledger physical_ranges original_member_ranges',((p,t,wt,packed(x for x,i in v),packed(i for x,i in v)) for (p,t,wt),v in sorted(occ.items())))
    dump('r16_b2_reverse_balance.tsv','category members_without_primary',[(k,len(v))for k,v in sorted(noc.items())]);dump('r16_b2_owner_intersections.tsv','owner original_shards original_members still_open',[(z,by[z],owner[z],pending[z]) for z in sorted(by)])
    print(by,owner,pending,'reverse groups',len(occ))
if __name__=='__main__':run()
