from r16_b_common import *
import json
from bisect import bisect_right
def flatten(obj):
    if isinstance(obj,str):return [obj]
    if isinstance(obj,list):return [v for x in obj for v in flatten(x)]
    if isinstance(obj,dict):return [v for k,x in obj.items() if k not in {'heading','anchor'} for v in flatten(x)]
    return [str(obj)]
def normalize(val):return ' '.join(val.split())
def run():
    reader={(r['path'],int(r['start']),int(r['end'])):r['primary'] for r in records('r16_b_historical_facts.tsv')}
    objs=Objects(LIVE);cache={};pays={};oldidx=defaultdict(list)
    for r in records('r15_b_release_old_intervals.tsv.gz'):oldidx[r['path']].append((int(r['r13_line']),int(r['start']),int(r['end'])))
    fields=[]
    for z in records('r15_b_release_payload_fields.tsv.gz'):
        if not z['status'].startswith(('①','③')):continue
        h=z['history_id'];f=z['field'];p=z['path'];bl=z['original_blob'];ref=z['record_blob']
        if bl not in cache:
            ls=objs.read(bl).splitlines();norm='';points=[]
            for n,l in enumerate(ls,1):
                points.append(len(norm));norm+=normalize(l)+' '
            cache[bl]=(ls,norm,points)
        if ref not in pays:pays[ref]=json.loads(objs.read(ref))['payload']
        base=pays[ref];keys=f.split('/');v=base.get(keys[0])
        if len(keys)==2:v=v[int(keys[1])]
        ls,norm,start=cache[bl];leaves=flatten(v);con=[];fieldhead=v.get('heading') if isinstance(v,dict) else None
        if z['status'].startswith('①'):
            route='programming/cuda-cpp/kernel-optimization.md#fixed-work-speedup' if h=='H254' else 'programming/cuda-cpp/grouped-tile-scheduling.md#problem-visitor-boundary'
            fields.append((h,f,ref,p,bl,'authored',route,'已核原章新增主行',z['field_sha256']));continue
        # Verify exact preserved text, with only whitespace unfolded. Each leaf is separately witnessed.
        for v0 in leaves:
            x=normalize(v0)
            if len(x)<18:break
            if norm.count(x)!=1:break
            b=norm.index(x);lo=bisect_right(start,b);hi=bisect_right(start,b+len(x)-1);con.append((lo,hi,x))
        if len(con)!=len(leaves) or not con:continue
        hits=[];promote=True
        for lo,hi,t in con:
            sub=[(a,b,e) for e,a,b in oldidx[p] if b>=lo and a<=hi];rids=sorted({e for a,b,e in sub})
            if not rids:break
            hits.append(f'{lo}-{hi}='+','.join(map(str,rids)))
            p0={d for (pp,oa,ob),d in reader.items() if pp==p and oa<=lo<=hi<=ob}
            if not p0:promote=False
        if len(hits)!=len(con):continue
        # The canonical old intervals retain their own outstanding work; this transition closes only projection provenance.
        fields.append((h,f,ref,p,bl,'projection','|'.join(hits),'字段每个有效载荷字符串逐字对应原件，只归并投影。原区间对独立事实的任务仍按其实际状态。',z['field_sha256']))
    objs.close();dump('r16_b_history_field_witness.tsv.gz','history_id field record_blob old_path old_blob state destination reason field_sha256',fields);print('fields',len(fields),Counter(r[5] for r in fields))
if __name__=='__main__':run()
