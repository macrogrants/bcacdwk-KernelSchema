from r13_b_catalog import rows,D,unpack
from collections import defaultdict,Counter
import csv,gzip,sys
part={}
for _,r in rows('r13_b_relations.tsv.gz'):
 rec=(r['primary'],r['disposition'],r['family'],r['original_operation'])
 for i in unpack(r['physical_r11_relation_members']):part[i]=rec
srcs=defaultdict(dict)
for i,r in rows('r11_a_relation_members.tsv.gz'):
 s,n=r['physical_source_table_and_start'].rsplit(':',1);srcs[s][int(n)]=(i,r['group'],*part[i])
del part
locks={r['relation_shard']:r['repo'] for _,r in rows('r09_b_h1_locks.tsv')}
g8=[];bands=Counter()
with gzip.open(D/'r15_b_members.tsv.gz','wt',compresslevel=4) as out:
 w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow('member group input physical primary prior_disposition family op repo path blob line end kind scope normalized'.split())
 for table,data in srcs.items():
  for n,r in rows(table):
   i,grp,prim,why,fam,op=data[n];repo=r.get('repo') or r.get('canonical_repo') or locks.get(table,'');p=r.get('path') or r.get('canonical_path') or r.get('source_doc') or r.get('source_test') or r.get('source_path') or '';bl=r.get('blob') or r.get('doc_blob') or ''
   line=r.get('line') or r.get('start') or r.get('source_line') or r.get('declaration_line') or ''
   end=r.get('end') or line;k=r.get('kind') or r.get('evidence') or '';scope=r.get('scope') or r.get('context') or r.get('symbol') or '';val=r.get('derived_fact') or r.get('derived_value') or r.get('value') or r.get('technical_operands') or ''
   w.writerow([i,grp,table,n,prim,why,fam,op,repo,p,bl,line,end,k,scope,val])
   if grp=='8' and prim.endswith('#libraries'):g8.append((repo,p,bl,line,scope,val))
   if prim:bands[k,table if '/' not in table else 'shards']+=1
with open(D/'r15_b_member_types.tsv','w') as o:
 for (a,b),n in bands.most_common():o.write(f'{n}\t{a}\t{b}\n')
print('g8',len(g8),'unique blobs+line',len({(c,d) for a,b,c,d,e,f in g8}));print(Counter(a for a,b,c,d,e,f in g8));print(Counter(b.split('/')[0]+'/'+b.split('/')[1] if '/' in b else b for a,b,c,d,e,f in g8).most_common(60))
