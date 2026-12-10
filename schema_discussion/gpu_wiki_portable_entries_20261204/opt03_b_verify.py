"""R03 independent checks of the published B preview and collateral."""
import csv,gzip,hashlib,re,os,json
from pathlib import Path
from collections import Counter,defaultdict
D=Path(__file__).resolve().parent
R=Path.home()/'KernelSchema/gpu_wiki'
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
def tab(f):
 with (gzip.open(f,'rt') if str(f).endswith('.gz') else f.open()) as h:return list(csv.DictReader(h,delimiter='\t'))
entries=tab(D/'opt02_b_entries.tsv');actual=tab(D/'opt03_b_output.tsv');E={int(r['id'][1:]):r['path'] for r in entries}
old=tab(D/'opt02_b_mapping.tsv.gz');cur=tab(D/'opt03_b_mapping.tsv.gz');pairs=lambda rows:{(r['old_path'],r['old_fragment']) for r in rows}
assert pairs(old)==pairs(cur) and len(cur)==len(pairs(cur))==59751
manifest={r['path'] for r in actual}
owned={str(f.relative_to(P)) for area in ('programming','profile') for f in (P/area).rglob('*') if f.is_file() and f.name!='README.md'}
assert owned==manifest,owned^manifest
assert sum(x.endswith('.md') for x in manifest)==94
scanned={}
for r in actual:
 p=P/r['path']; assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
 if p.suffix=='.md':
  t=p.read_text();scanned[r['path']]=set(re.findall('<a id="([^"]+)"></a>',t))
  exp=re.findall('<a id="([^"]+)"></a>',t);assert len(exp)==len(set(exp)),p
  assert t.startswith('# '+r['entry']) and not re.search(r'git show|kernel_wiki/|/home/|/tmp/|\baka_|\bath-source|\bq:arch/',t,re.I)
for r in cur:
 if r['new_fragment']:assert r['new_fragment'] in scanned[r['new_path']],r
ext=tab(D/'opt02_b_crosslinks.tsv')
for r in ext:
 if r['new_path'] in scanned and not r['source'].startswith(('profile/','programming/')) and r['new_fragment']:assert r['new_fragment'] in scanned[r['new_path']],r
assets={r['path'] for r in tab(D/'opt02_b_assets.tsv')}
missing=set();crossn=0
for path,anchors in scanned.items():
 for dest in re.findall(r'\[[^\]\n]+\]\(([^)]*)\)',(P/path).read_text()):
  if dest.startswith(('http:','https:')):continue
  name,_,frag=dest.partition('#');where=Path(os.path.normpath(str(Path(path).parent/name))) if name else Path(path)
  if not (P/where).is_file():
   assert str(where) in assets and str(where).startswith('examples/'),(path,str(where));missing.add(str(where));continue
  if frag:assert '<a id="'+frag+'"></a>' in (P/where).read_text(),(path,where,frag)
  if where.parts[0] in ('hardware','microbench'):crossn+=1
pat=re.compile(r'<a id="((?:blf|cuf|dgf|faf|fif|mlf|trf)-[a-z0-9-]+)"></a>')
suites=[]
for n in range(40010,40017):
 src=next(p for p in (R/'profile').rglob('*.md') if ('b300-'+Path(E[n]).name.split('-',1)[1])==p.name)
 old_t=src.read_text().splitlines(); new_t=(P/E[n]).read_text().splitlines()
 ori={pat.search(l)[1]:l for l in old_t if pat.search(l)}
 pub={pat.search(l)[1]:l for l in new_t if pat.search(l)}
 assert ori.keys()==pub.keys(),(src,ori.keys()^pub.keys())
 for k,l in ori.items():
  x=l.split('|');y=pub[k].split('|')
  assert x[-4:]==y[-4:],(k,x[-4:],y[-4:])
  # Permit public harness names to use basename. Some tables compact common fields at the group level.
  raw=re.sub('(?<=实现=)(?:[a-zA-Z0-9_.-]+/)+','',x[2]).strip()
  assert raw==y[2].strip(),(k,raw,y[2])
 for l in old_t:
  if not l.startswith('这一组共同'):continue
  vals=re.sub('(?<=实现=)(?:[a-zA-Z0-9_.-]+/)+','',l).strip('。')
  assert vals in '\n'.join(new_t),(n,vals)
 suites.append(len(ori))
assert suites==[50,100,100,100,50,50,50]
orig=tab(D/'opt02_b_leet_cells.tsv.gz');combined=[]
for n in (50026,50027,50028):
 vals=tab(P/Path(E[n]).with_suffix('.tsv'));wanted=[{k:v for k,v in x.items() if k not in ('entry','old_cell')} for x in orig if x['entry']==f'E{n}'];assert vals==wanted
 combined+=vals
assert [len(combined),sum(bool(r['mean_ms']) for r in combined),sum(r['original_check']=='失败' for r in combined),sum(r['original_check']=='✓' for r in combined),sum(bool(r['keep']) for r in combined)]==[1573,1541,16,404,8]
counts=[0,0,0];ops=0
for l in (P/E[40002]).read_text().splitlines():
 if not '→' in l or '单窗' not in l or not l.startswith('|'):continue
 cell=l.split('|')[2];cids=set();ops+=1
 for ids,one,multi,launch in re.findall(r'([0-9,]+) → (\d+) 单窗、(\d+) 多窗、共 (\d+) launch',cell):
  chosen=list(map(int,ids.split(',')));assert not cids.intersection(chosen);cids.update(chosen)
  counts=[v+len(chosen)*int(c) for v,c in zip(counts,(one,multi,launch))]
 assert cids==set(range(10)),(l,cids)
assert ops==20 and counts==[505,495,1900],(ops,counts)
example=re.search(r'```python\n(.*?)# selected.csv', (P/E[40002]).read_text(),re.S)[1]
ns={};exec(example,ns)
from decimal import Decimal
rows=[dict(capture=c,launch=str(i),ns=str(nsval)) for c,times in enumerate([[1000,2500],[4000],[1000],[2000,1000],[5000]]) for i,nsval in enumerate(times)]
assert ns['median_capture'](rows)==Decimal('3.5')
try:ns['median_capture'](rows+[rows[0]])
except ValueError:pass
else:raise AssertionError('duplicate launch')
assert round((43549696+67417088)/84864,3)==1307.584 and round((17226318080+5102848)/5534048,3)==3113.710
assert len(tab(P/Path(E[50032]).with_name('E50032-flashinfer-guards.tsv')))==500
result={'pages':94,'owned_files':len(manifest),'source_pages':len({r['old_path'] for r in cur}),'source_fragments':sum(bool(r['old_fragment']) for r in cur),'actual_suites':suites,'timing_cells':len(combined),'timed':1541,'missing_durations':32,'failed_timed':16,'checkmarked':404,'nms_keep':8,'capture_operators':ops,'single_multi_launch':counts,'resolved_crossdomain_links':crossn,'planned_examples_not_yet_installed':sorted(missing),'editorial_dispositions':dict(Counter(r['decision'] for r in cur))}
(D/'opt03_b_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))

