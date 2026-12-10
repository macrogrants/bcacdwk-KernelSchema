from r16_b2_core import *
from r13_b_catalog import unpack
def run():
    files={'Programming':'r15_b_release_selected_sources.tsv.gz','Profile':'r15_b_release_profile_sources.tsv.gz'}
    p0={(r['source_table'],r['physical']):(r['new_state'],r['primary'],r['basis']) for r in records('r16_b_programming_projection.tsv.gz')};p1={(r['table'],r['physical']):(r['status'],r['primary'],r['reason']) for r in records('r16_b2_R11_status.tsv.gz')}
    q0={(r['table'],r['physical']):(r['state'],r['primary'],r['decision']) for r in records('r16_b_profile_review.tsv')};q1={(r['table'],r['physical']):(r['status'],r['primary'],r['reason']) for r in records('r16_a2_profile_signed.tsv.gz')};norm={READ:'read',ROLE:'catalog',OUT:'out','A':'read'};stats=[]
    for kind,f in files.items():
        by=[p1,p0] if kind=='Programming' else [q1,q0];seen=set();rr=[];c=Counter()
        for r in records(f):
            k=r['table'],r['physical'];assert k not in seen;seen.add(k);st,pri,why=next((d[k] for d in by if k in d),(r['state'],r['reader_primary'],r['decision']));vs=norm.get(st,st);assert vs in ('read','catalog','out','pending') and (vs!='read' or pri),(k,st);c[vs]+=1;rr.append((*k,r['selector'],r['state'],vs,pri,why))
        assert set(by[0])<=seen and set(by[1])<=seen and len(rr)==(167306 if kind=='Programming' else 4111)
        dump('r16_b2_full_'+kind.lower()+'.tsv.gz','table physical selector initial_state status primary reason',rr);stats.append((kind,len(rr),c['read'],c['catalog'],c['out'],c['pending']))
    dump('r16_b2_full_projection_balance.tsv','axis original distinct_readable source_role scoped unresolved',stats);print(stats)
if __name__=='__main__':run()
