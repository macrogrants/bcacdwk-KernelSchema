"""Check the R06 tables and rendered links in a standalone Wiki directory."""
import csv, hashlib, json, re, sys, tempfile
from collections import Counter
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
sys.path.insert(0,'/tmp/gpu-wiki-r06-cmarkgfm')
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options
D=Path(__file__).resolve().parent
W=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D.parent.parent/'gpu_wiki'
def rows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def tab(name):return rows(next(W.rglob(name)))
class Page(HTMLParser):
 def __init__(self,p):
  super().__init__();self.ids=set();self.links=[];self.feed(github_flavored_markdown_to_html(p.read_text(),options=Options.CMARK_OPT_UNSAFE))
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:self.ids.add(d['id'])
  if 'href' in d:self.links.append(d['href'])
published=rows(D/'gap06_a_files.tsv')
docs={p:Page(p) for p in W.rglob('*.md')}
n=0
for row in published:
 p=W/row['wiki_path'];assert p.is_file()
 if p not in docs:continue
 for url in docs[p].links:
  u=urlsplit(url)
  if u.scheme or u.netloc:continue
  dest=(p.parent/unquote(u.path)).resolve() if u.path else p
  assert dest.is_relative_to(W) and dest.exists(),(p,url)
  if u.fragment:assert dest in docs and unquote(u.fragment) in docs[dest].ids,(p,url)
  n+=1
for r in rows(D/'gap06_a_delta.tsv'):
 for loc in r['formal_page_anchor'].split(' | '):
  a,b=loc.split('#');assert b in docs[W/a].ids
f=tab('E21702-figure-speedups.tsv');q=tab('E70010-rmsnorm-speedup.tsv')
assert len(f)==80 and sum(bool(k[c]) for k in f for c in ('forward_ratio_label','backward_ratio_label'))==152
assert len(set((k['figure_device'],k['figure_N'],k['D'],k['case'])for k in f))==80
assert len({(k['window'],k['B'],k['sequence'])for k in q})==41 and Counter(k['window']for k in q)=={'forward':19,'backward_by_difference':22}
assert all(int(x['hidden'])*int(x['B'])*int(x['sequence'])<=2**31 for x in q)
assert (4096*4*2**20)//2**30==16 and 2*8192**2*2==256*2**20
assert (114*256,132*256)==(29184,33792) and [round(f*2*5120/8/1000) for f in [1593,2619]]==[2039,3352]
assert round(52.93/27.9,2)==1.90 and round(1.72/.75,2)==2.29 and round(8.32/.24,1)==34.7
assert round(.001/(.001**2+.000001)**.5,4)==.7071 and round(.001/(.001+.00001),4)==.9901
assert round(12.416+6.912,3)==19.328 and round(133/78,1)==1.7 and round(83/32,1)==2.6
cv=rows(D/'gap06_a_cutlass_versions.tsv');assert len(cv)==14 and len({v['pin']for v in cv})==12
pol={v['pin']:v['normal_args']for v in cv};assert sorted(Counter(pol.values()).values())==[2,3,7]
assert all(v['reject_keyword_args_fallback']=="[{'stream': -1}, {}]" for v in cv if v['normal_args']=="[{'stream': -1}]")
bd=tab('E21006-paged-decode-backends.tsv')
assert len(bd)==45 and len(set((r['batch'],r['mtp'],r['KV_tokens'])for r in bd))==18
for r in bd:
 b,qp,kv,h,hk,dd=map(int,(r['batch'],r['Q_tokens_per_request'],r['KV_tokens'],r['Q_heads'],r['KV_heads'],r['D']))
 wanted=b*qp*h*dd*4 + b*kv*2*hk*dd*2
 assert wanted==int(r['model_IO_bytes']) and abs(wanted/float(r['run_mean_us'])/1e6-float(r['reported_logical_TB_per_s']))<.06
assert round((34.9-30.4)/34.9*100,1)==12.9 and round(.112633/.0941929,3)==1.196
scan=rows(D/'gap06_a_body_scan.tsv')
assert len(scan)==742 and sum(int(r['text_bodies_screened'])for r in scan)==156216 and sum(int(r['native_blob_positions'])for r in scan)==187661
assert len(rows(D/'gap06_a_close_decisions.tsv'))==sum(int(r['sku_near_unit_positions'])for r in scan)==174
counts={}
for name in ('gap06_a_shards','gap06_a_shard_verdicts','gap06_a_native_samples','gap06_a_history','gap06_a_r45_tickets','gap06_a_sources','gap06_a_delta'):
 counts[name]=len(rows(D/(name+'.tsv')))
assert list(counts.values())[:5]==[742,742,2715,661,58]
print(json.dumps({'docs_delivered_or_updated':len(published),'offline_rendered_links':n,'wiki_E_total':len(list(W.rglob('E*.md'))),'B200_reported_backend_rows':len(bd),'H1_screened_text_positions':156216,'tight_SKU_and_unit_reopened':174,'RMSNorm_shapes':len(q),'ffpa_ratio_labels':152,'history_file_ranges':counts['gap06_a_history'],'DLPack_pins':12,'evidence':counts},indent=2))
