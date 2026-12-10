from r15_b_publish_core import *
from collections import Counter,defaultdict
def run():
 editor_by_file=defaultdict(Counter);rows_by_file=defaultdict(Counter);waiters=defaultdict(list);states=Counter();claimkeys=defaultdict(dict);orig_status={}
 # Pending cohorts only combine an identical frozen source object, input kind, line, extent, claim, scope and rights; this never closes the independent fact.
 for _,r in rows('r15_b_release_members.tsv.gz'):
  if r['repo'] and r['path'] and r['blob']:rows_by_file[r['repo'],r['path'],r['blob']][r['state']]+=1
  if r['repo'] and r['path'] and r['blob']:editor_by_file[r['repo'],r['path'],r['blob']][r['editorial_state']]+=1
  states[r['state']]+=1
  if r['state']=='待独立义项判读':waiters[r['member']]=r['reason']
 gate={}
 for _,r in rows('r13_b_h1_sources.tsv.gz'):
  for n in unpack(r['physical_r11_source_files']):gate[n]=(r['source_eligibility'],r['disposition'])
 positions=[];rc=defaultdict(Counter);license_by={}
 for i,r in rows('r11_a_source_files.tsv.gz'):
  repo,path,bl=r['repo'],r['path'],r['blob'];qual,scope=gate[i];ks=rows_by_file[repo,path,bl];kind='gitlink' if r['R3_stage']=='recursive-lock' else 'blob';license_by[repo,path]=r['license'];rc[repo][kind]+=1
  positions.append((i,repo,r['rev'],path,bl,kind,r['license'],qual,scope,r['R11_disposition'],ks['有正文或有据并入'],ks['来源角色已判、无独立运行结论'],ks['排除/限定位'],ks['待独立义项判读'],editor_by_file[repo,path,bl]['① 已确认可写未写'],editor_by_file[repo,path,bl]['③ 证据未定']))
 dump('r15_b_release_source_positions.tsv.gz','R11_line repo rev path oid type file_license eligibility provenance_rule R11_role recorded_readable recorded_source_roles recorded_scoped recorded_pending known_writeable undecided',positions)
 repos=allrows('r09_b_h1_locks.tsv');dump('r15_b_release_locked_repos.tsv','repo rev parent tree blob_positions gitlinks root_license rights_pointer',[(r['repo'],r['rev'],r['parent'],r['git_tree'],rc[r['repo']]['blob'],rc[r['repo']]['gitlink'],r['root_license'],r['root_license_locator'])for r in repos]);assert len(positions)==187661+71 and len(repos)==72 and len({r['rev']for r in repos})==65 and sum(q['gitlink'] for q in rc.values())==71
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member']
  if i not in waiters:continue
  # Normalize only literal vendored prefixes of identical frozen blobs. Keep source operation, scope, evidence bounds and all actual operands.
  p=r['path'];bl=r['blob'];n=r['line'];v=r['normalized'];role=r['kind'] or r['op']
  ext=r['input'] if '/' not in r['input'] else 'R3 original source'
  locator=p
  for suffix in ('/include/cutlass/','/include/cute/','/test/unit/'):
   if suffix in '/'+p:locator=suffix.strip('/')+'/'+('/'+p).split(suffix,1)[1];break
  if bl and n and v:
   key=(r['group'],ext,bl,n,r['end'],locator,role,r['scope'],v,license_by.get((r['repo'],p),''))
  else:key=(r['group'],r['input'],r['physical'])
  cid=sh('\n'.join(key));item=claimkeys[r['group']].setdefault(cid,[0,i,r['input'],r['physical'],r['repo'],p,bl,n,role,locator])
  item[0]+=1
 groups=[]
 for gn,cd in claimkeys.items():
  for cid,values in cd.items():groups.append([gn,cid,*values])
 dump('r15_b_release_unresolved_clusters.tsv.gz','R11_group identity_sha256 identical_source_members first_member table physical repo path blob code_line source_kind canonical_suffix',groups)
 # A record can be written while subordinate historic paragraphs still contain independent unresolved observations.
 extra={r['r13_line']:r for r in allrows('r15_b_release_old_review.tsv')};records={r['history_id']:r for r in allrows('r15_b_release_history.tsv')};base={r['r13_line']:r for r in allrows('r15_b_history_intervals.tsv.gz')};out=[]
 for n,r in rows('r13_b_sections.tsv.gz'):
  t=base[str(n)];role=t['state'];ids=[v for v in r['history_ids'].split(',') if v in records];parent='|'.join(dict.fromkeys(records[v]['primary'] for v in ids if records[v]['primary']))
  if not r['admissible_parents']:state='原范围/其他类';why=r['disposition']
  elif role=='有据排除/语法归并':state='仅结构或范围排除';why=t['basis']
  else:state='需逐命题核旧源';why='原记录的摘要不证明这个独立区间的全部条件已经并入；仅保留亲本导航'
  review=extra.get(str(n));direct=''
  if review and state=='需逐命题核旧源':
   state=review['status'];why=review['decision']+' '+review['next_check'];direct=review['primary']
  out.append([n,r['source_path'],r['start'],r['end'],r['fingerprint'],state,parent,why,direct])
 dump('r15_b_release_old_intervals.tsv.gz','r13_line path start end digest state associated_record_primary explicit_limit verified_direct_primary',out);assert len(out)==23198
 print('repos',len(repos),'positions',len(positions),'pending_physical',len(waiters),'strict_frozen_cohorts',len(groups),'old',Counter(r[5] for r in out))
if __name__=='__main__':run()
