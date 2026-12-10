"""Read all published B shards, compare exact denominators with A, and distinguish observation kinds from coverage."""
import collections,csv,gzip,hashlib,json,pathlib,re
import r03_b_source as S
def read(p):
 with (gzip.open(p,'rt') if str(p).endswith('.gz') else open(p)) as f:yield from csv.DictReader(f,delimiter='\t')
def count(p):return sum(1 for _ in read(S.BASE/p))
def hist(p,key):return dict(collections.Counter(x[key] for x in read(S.BASE/p)))
def main():
 lock=list(read(S.BASE/'r03_a_locks.tsv'));assert all(r['actual_head']==r['sha'] for r in lock)
 a={r['repository']:r for r in read(S.BASE/'r03_a_verified_sources.tsv')}
 b={r['repo']:r for r in read(S.BASE/'r03_b_coverage.tsv')};assert a.keys()==b.keys()
 d=collections.Counter();classes=collections.Counter();bad=[];ptxs=set()
 for l in lock:
  rel=l['path'];key='aka' if rel=='.' else S.safe_key(rel);rev=l['sha'];pref=key+'.'+rev[:12]
  fs={x['path']:x for x in read(S.OUT/(pref+'.files.tsv.gz'))}
  assert int(a[rel]['total_entries'])==len(fs)==int(b[rel]['entries'])
  assert sum(x['disposition']=='recursive-lock' for x in fs.values())==int(b[rel]['gitlinks'])
  gs=collections.Counter()
  for x in read(S.OUT/(pref+'.facts.tsv.gz')):
   p=x['path'];assert p in fs and x['blob']==fs[p]['blob'] and int(x['line'])>0 and int(x['end'])>=int(x['line'])
   assert S.valid_license(fs[p]['license']);gs[p]+=1;classes[x['kind']]+=1
  for x in fs.values():
   assert gs[x['path']]==int(x['fact_count'])
   if x['disposition'] in ('eula-location','rights-location','locator-only'):assert gs[x['path']]==0
   if x['path'].endswith('.ptx'):ptxs.add(x['blob'])
  d.update(x['disposition'] for x in fs.values())
 st={'locked_repo_paths':len(lock),'distinct_repo_commits':len({x['sha'] for x in lock}),'entries':sum(d.values()),'blob_paths':sum(int(x['blobs']) for x in a.values()),'gitlinks':d['recursive-lock'],'source_dispositions':dict(d),'first_pass_observations':sum(classes.values()),'first_pass_kinds':classes,'ptx_unique_tracked_blobs':len(ptxs)}
 for name in ('records','record_fields','old_sections','sm103_tests','flashinfer_dispatch','cula_author_rows','ncu_rules','flashinfer_b200_join','flashinfer_b200_runs','manual_versions','leetcuda','correctness_cache_versions'):
  st[name]=count('r03_b_'+name+'.tsv')
 for name in ('contracts','contract_coverage','routes','residual_facts','residual_review','behaviour','behaviour_review','cccl_ptx','cccl_ptx_tests','manual_cells','old_alignment','migration_origins','target_mentions','target_actions','reports','doxygen','doxygen_facts','remaining','final_units','final_units_review','open','supplement_routes','correctness_cache','tail_review','tail_evidence'):
  st[name]=count('r03_b_'+name+'.tsv.gz')
 assert st['remaining']==st['entries']
 rt=collections.Counter()
 for x in read(S.BASE/'r03_b_routes.tsv.gz'):rt['merged' if x['stage'].startswith('相同 blob') else 'canonical']+=1
 st['route_dispositions']=dict(rt)
 st['residual_states']=hist('r03_b_residual_review.tsv.gz','state')
 st['behaviour_states']=hist('r03_b_behaviour_review.tsv.gz','use_state')
 st['migration_sources']=hist('r03_b_migration_origins.tsv.gz','kind')
 st['target_semantics']=hist('r03_b_target_actions.tsv.gz','knowledge_status')
 st['report_classes']=hist('r03_b_reports.tsv.gz','kind')
 st['open_states']=hist('r03_b_open.tsv.gz','final_source_treatment')
 st['tail_states']=hist('r03_b_tail_review.tsv.gz','status')
 with open(S.BASE/'r03_b_totals.json','w') as f:json.dump(st,f,ensure_ascii=False,indent=2);f.write('\n')
 print('verified',st['entries'],st['routes'],st['residual_facts'],st['behaviour'])
if __name__=='__main__':main()
