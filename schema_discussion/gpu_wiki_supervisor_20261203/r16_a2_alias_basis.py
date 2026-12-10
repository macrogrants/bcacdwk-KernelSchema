import sqlite3, collections, re,os,posixpath
from r16_a2_core import *
from r16_a2_db import DB
def main():
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row
    candidates=defaultdict(list);tot=Counter()
    a=list(db.execute("select * from h where path like '3rd/cutlass/%'"))
    pairs={ (x['blob'],str(x['lo']),x['path'].removeprefix('3rd/cutlass/')) for x in a}
    for x in rows('r16_b_h1.tsv.gz'):
        p=x['path'];k=(x['blob'],x['line'],p)
        if x['repo'].rsplit('/',1)[-1]=='cutlass' and k in pairs:
            candidates[k].append((x['member'],x['repo'],x['source_revision'],x['status'],x['reader_primary'],x['decision']))
    save('r16_a2_embedded_cutlass_candidates.tsv.gz','member parent commit path blob line candidate_members candidate_owners candidate_statuses candidate_primaries',[(z['i'],z['repo'],z['revision'],z['path'],z['blob'],z['lo'],','.join(x[0] for x in candidates[(z['blob'],str(z['lo']),z['path'][12:])]),' | '.join(dict.fromkeys(x[1]+'@'+x[2] for x in candidates[(z['blob'],str(z['lo']),z['path'][12:])])),' | '.join(dict.fromkeys(x[3] for x in candidates[(z['blob'],str(z['lo']),z['path'][12:])])),' | '.join(dict.fromkeys(x[4] for x in candidates[(z['blob'],str(z['lo']),z['path'][12:])]if x[4]))) for z in a])
    print('A rows',len(a),'potential file-line copies',sum(bool(candidates[(z['blob'],str(z['lo']),z['path'].removeprefix('3rd/cutlass/'))])for z in a))
if __name__=='__main__':main()
