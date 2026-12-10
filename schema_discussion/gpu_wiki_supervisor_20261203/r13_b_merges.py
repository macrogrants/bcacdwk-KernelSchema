"""Keep a permitted representative when the original R3 duplicate had a different source boundary."""
from collections import Counter,defaultdict
from r13_b_catalog import *
def main():
 dests=['']*805646
 for _,r in rows('r13_b_relations.tsv.gz'):
  for n in unpack(r['physical_r11_relation_members']):dests[n]=r['primary']
 for_id={}; out=[]; total=0
 for (i,r),(j,m) in zip(rows('r03_b_routes.tsv.gz'),rows('r11_a_relation_members.tsv.gz')):
  assert m['upstream']==f'R3:{i}'
  d=dests[j]; key=(r['stable_source_fact_id'],d)
  physical=m['physical_source_table_and_start']; literal=r['source_table']+':'+r['row_1based_including_header']
  if d and key not in for_id:for_id[key]=physical
  if r['first_occurrence']==literal:continue
  total+=1
  if not d:canon='';why='此来源处置禁止或无独立编程事实，重复关系不改变资格'
  else:
   canon=for_id[key]
   why='同 R3 源指纹和本轮准入主题仅取当前合格原位' if canon==physical else '同 R3 源指纹、同一去向合并；仍保留原版本、适用域与受众'
  out.append([j,r['stable_source_fact_id'],r['first_occurrence'],d,canon,why])
 assert total==174081
 dump('r13_b_merges.tsv.gz','r11_member_line R3_identity original_representative section eligible_physical_source outcome',out)
if __name__=='__main__':main()
