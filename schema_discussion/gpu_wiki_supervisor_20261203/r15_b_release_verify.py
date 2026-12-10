from r15_b_publish_core import *
from r15_b_validate import P
from collections import defaultdict,Counter
import mistune
def run():
 """Check every published route in every denominator. Report distinct missing roots precisely."""
 files={str(p.relative_to(W)):p for p in W.rglob('*.md')};ids={}
 for name,path in files.items():
  pp=P();pp.feed(mistune.create_markdown(escape=False,plugins=['table'])(path.read_text()));ids[name]=set(pp.ids)
 issues=[];pending=Counter();checks=[];revs=defaultdict(lambda:defaultdict(list))
 def verify_axis(tab,dest,field='',separate=True):
  c=Counter();bad=0
  for i,r in rows(tab):
   d=r[dest]
   if not d:continue
   for path in d.split('|')if separate else [d]:
    path=path.strip()
    if not path:continue
    pg,hash_,frag=path.partition('#')
    if pg not in files or (frag and frag not in ids[pg]):bad+=1;issues.append([tab,i,path])
    c[pg]+=1
  checks.append((tab,sum(c.values()),bad))
 for tab,key in [('r15_b_release_members.tsv.gz','real_primary'),('r15_b_release_851.tsv.gz','reader_primary'),('r15_b_release_manual_coverage.tsv.gz','reader_primary'),('r15_b_release_benchmark_review.tsv.gz','reader_primary'),('r15_b_release_reader_history.tsv','primary'),('r15_b_release_old_intervals.tsv.gz','verified_direct_primary'),('r15_b_release_375_review.tsv.gz','additional_specific_primary'),('r15_b_release_payload_fields.tsv.gz','specific_reader_primary'),('r15_b_release_questions.tsv',''),('r15_b_release_selected_sources.tsv.gz','reader_primary'),('r15_b_release_profile_sources.tsv.gz','reader_primary'),('r15_b_release_history.tsv','primary'),('r15_b_release_ath.tsv','primary'),('r15_b_release_ath.tsv','stable_UID_alias'),('r15_b_release_h3.tsv','primary'),('r15_b_release_h3_sources.tsv','actual_anchors'),('r15_b_release_report_fields.tsv.gz','primary'),('r15_b_release_reports.tsv','primary'),('r15_b_release_cyclescope.tsv','primary'),('r15_b_release_builds.tsv','primary'),('r15_b_release_operators.tsv','primary'),('r15_b_release_cccl.tsv.gz','primary'),('r15_b_release_copy_case_witness.tsv','primary'),('r15_b_release_h3_delta.tsv','primary'),('r15_b_release_cula_tail.tsv','primary'),('r15_a_cross_published.tsv','primary'),('r15_b_release_fixture_members.tsv.gz','reader_method')]:
  if key and(D/tab).exists():verify_axis(tab,key)
 # The previous agreed R13 anchors are all preserved. Verify A's actual references to the B corpus, not just A/B's planning table.
 checks.append(('R13 technical question ids',len(allrows('r13_b_anchors.tsv')),sum(r['anchor'] not in ids.get(r['page'],set())for r in allrows('r13_b_anchors.tsv'))))
 for file,key in [('r15_a_ath_union.tsv.gz','A_route'),('r15_a_upstream.tsv.gz','primary')]:
  num=0;bad=0
  for i,r in rows(file):
   for target in r[key].split('|'):
    target=target.strip()
    if not target.startswith(('programming/','profile/')):continue
    num+=1;pg,_,frag=target.partition('#')
    if pg not in files or frag and frag not in ids[pg]:issues.append([file,i,target]);bad+=1
  checks.append((file+' to B',num,bad))
 # Reverse lookup for every H1 reader row, keeping specific selection + exact source table and physical range.
 totals=Counter()
 for _,r in rows('r15_b_release_members.tsv.gz'):
  totals[r['state']]+=1
  if r['real_primary']:revs[r['real_primary']][r['state'],r['underlying_table']].append(int(r['physical']))
 from r11_a_source import spans
 mapped=[]
 for d,sources in revs.items():
  for (role,src),li in sources.items():mapped.append((d,role,src,len(li),spans(li)))
 dump('r15_b_release_claim_sources.tsv.gz','reader_primary role input_table positions physical_source_lines',sorted(mapped));dump('r15_b_release_route_checks.tsv','axis checked_links errors',checks);dump('r15_b_release_route_issues.tsv','origin physical missing',issues)
 print('all axes',sum(n for _,n,e in checks), 'errors',len(issues),dict(totals))
if __name__=='__main__':run()
