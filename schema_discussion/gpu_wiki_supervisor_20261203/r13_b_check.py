"""Verify coverage on physical records and links separately from future publication."""
from pathlib import Path
from collections import defaultdict,Counter
from r13_b_catalog import *
from r13_b_routes import excluded
import re,csv
ROOT=D/'r13_b_pages'
def check():
 A={r['formal_anchor'] for _,r in rows('r13_a_sections.tsv.gz')}
 B={a(r['page'],r['anchor']) for _,r in rows('r13_b_anchors.tsv')}
 assert len(B)==191
 assert len({d.split('#')[0] for d in B})==24
 work=[D/'r13_b.md',*(ROOT.rglob('*.md'))]
 for f in work:
  body=f.read_text(); local=re.findall(r'<a id="([a-z0-9-]+)"></a>',body)
  assert len(local)==len(set(local)),f
  if f.parent!=D and f.name!='README.md':
   pg=f.relative_to(ROOT).as_posix()
   assert {a(pg,tag)for tag in local}=={x for x in B if x.startswith(pg+'#')},pg
   assert not re.search(r'(?i)@(?:tilelang|triton|gluon)\.|/tilelang/|/triton/',body),pg
  for u in re.findall(r'\]\(([^)]+)\)',body):
   if '://' in u:continue
   name,_,anchor=u.partition('#'); dest=(f.parent/name).resolve() if name else f
   assert dest.is_file(),(f,u)
   if anchor:assert f'<a id="{anchor}"></a>' in dest.read_text(),(f,u)
 anchors=A|B
 for n in ('profile.tsv.gz','sources.tsv','ath.tsv.gz','questions.tsv.gz','relations.tsv.gz','final_rulings.tsv','aliases.tsv','overrides.tsv.gz','history.tsv.gz'):
  for i,r in rows('r13_b_'+n):
   d=r['primary'];assert not d or d in anchors,(n,i,d)
   if not d:assert any(r.get(k) for k in ('disposition','required_condition')),(n,i)
 for _,r in rows('r13_b_cross.tsv'):
  assert r['A_section'] in A and r['B_section'] in B
 for _,r in rows('r13_b_edges.tsv'):
  x,y=r['from_section'],r['return_section']
  for p,q in [(x,y),(y,x)]:
   pn,pf=p.split('#');qn,qf=q.split('#');from os.path import relpath
   target=relpath(ROOT/qn,(ROOT/pn).parent)+'#'+qf
   assert f']({target})' in (ROOT/pn).read_text(),(x,y)
 expected={i: set(unpack(r['physical_starts'])) for i,r in rows('r11_a_page_shards.tsv.gz')}
 have=defaultdict(set)
 for _,r in rows('r13_b_questions.tsv.gz'):
  q=int(r['physical_r11_selector']);ns=set(unpack(r['physical_underlying_starts']))
  assert not(ns&have[q]) and len(ns)==int(r['records'])
  have[q].update(ns)
 assert expected==have and len(have)==277
 lens={r['group']:int(r['input_records']) for _,r in rows('r11_a_relation_groups.tsv.gz')}
 counts=Counter();marks=bytearray(805646); code={}
 for _,r in rows('r13_b_relations.tsv.gz'):
  k,d=r['group'],r['primary'];x=list(unpack(r['physical_r11_relation_members']))
  assert len(x)==int(r['members'])
  counts[k]+=len(x)
  for m in x:assert not marks[m];marks[m]=1
 assert counts==lens and sum(marks)==805644
 exp={r['native_atom'] for _,r in rows('r11_a_ath_lookup.tsv.gz')}
 named=list(rows('r13_b_ath.tsv.gz'))
 assert {r['uid'] for _,r in named}==exp and len(named)==4842
 assert sum(r['owner']=='Programming 主段' for _,r in named)==417
 source_rows=list(rows('r13_b_h1_sources.tsv.gz'))
 assert len({r['source_owner'] for _,r in source_rows})==72 and sum(int(r['original_positions']) for _,r in source_rows)==187732
 scope={r['id']:r for _,r in rows('r13_b_history.tsv.gz')}
 assert len(scope)==851
 assert sum(1 for _ in rows('r13_b_sections.tsv.gz'))==23198
 assert sum(1 for _ in rows('r13_b_merges.tsv.gz'))==174081
 assert len({r['source'] for _,r in rows('r13_b_sources.tsv')})==65
 proc=set()
 for _,r in rows('r13_b_profile.tsv.gz'):
  k=r['input_table'],r['input_physical_line'];assert k not in proc;proc.add(k)
 assert len(proc)==4111
 assert len(list(rows('r13_b_evidence_edges.tsv.gz')))==277
 assert len(list(rows('r13_b_overrides.tsv.gz')))==1594
 r12=list(rows('r12_b_exclusions.tsv'))
 assert len(r12)==347 and all(excluded(r['source_owner'],r['path']) for _,r in r12)
 assert all(excluded(r['source_owner'],r['path']) for _,r in rows('r12_b_mixed.tsv'))
 assert set(r['source_key'] for _,r in rows('r13_b_profile.tsv.gz') if r['input_table']=='r11_b_reports.tsv')=={r['sha'] for _,r in rows('r11_b_reports.tsv')}
 for _,r in rows('r13_b_profile.tsv.gz'):
  if r['input_table']=='r11_b_reports.tsv':
   assert '/2025.4.0.0/' in r['primary']
 assert sum(1 for _ in rows('r13_b_jobs.tsv'))==len(B)
 print(f'{len(B)} B anchors in 24 pages; A/B links, 277 question selectors, 10,319 groups/805,644 members, 174,081 merges, 851 records/23,198 old sections, 4,842 UIDs, 65 source registrations, 4,111 tool selections and 1,594 correction bindings checked.')
if __name__=='__main__':check()
