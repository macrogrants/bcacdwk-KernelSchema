"""Independent B checks against the published bytes and pinned input tables. No GPU required."""
from pathlib import Path
from collections import Counter, defaultdict
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import csv, datetime, hashlib, io, json, re, subprocess, sys, tarfile
sys.path.insert(0, '/tmp/gpu-wiki-r06-cmarkgfm')
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options
d=Path(__file__).resolve().parent; w=Path(sys.argv[1]).resolve(); h=Path.home(); src=d.parents[1]/'gpu_wiki'; stage=Path('/var/tmp/gpu-wiki-r09-b-read.d9FJUmK1/gpu_wiki'); old=Path('/var/tmp/gpu-wiki-gap08-release.ExJWR1cf/gpu_wiki')
def digest(data): return hashlib.sha256(data).hexdigest()
def readtab(p): return list(csv.DictReader(p.open(),delimiter='\t'))
def inv(p):return {x.relative_to(p).as_posix():(len(b),digest(b)) for x in sorted(p.rglob('*')) if x.is_file() for b in [x.read_bytes()]}
def text(k):return next(w.rglob(k+'-*.md')).read_text()
def git(repo,rev,path):return subprocess.check_output(['git','-C',repo,'show',rev+':'+path])
def mdrows(raw):return [[c.strip(' *') for c in ln.split('|')[1:-1]] for ln in raw.splitlines() if re.match(r'^\|\s*\d',ln)]
class Links(HTMLParser):
 def __init__(self,t):
  super().__init__();self.ids=set();self.href=[];self.feed(github_flavored_markdown_to_html(t,options=Options.CMARK_OPT_UNSAFE))
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'): self.ids.add(a['id'])
  if a.get('href'): self.href.append(a['href'])
current=inv(w);assert current==inv(src) and list(w.parent.iterdir())==[w]
prior=inv(stage); changed_from_cold=[k for k,v in current.items() if v!=prior.get(k)]
assert prior.keys()==current.keys() and len(changed_from_cold)<=1
if changed_from_cold:
 k=changed_from_cold[0];assert k.startswith('microbench/nvidia/cross-card/E21701-')
 assert (stage/k).read_text().replace('benchmark_matmul.py#L238-L251','benchmark_matmul.py#L238-L247')==(w/k).read_text()
 file=git(h/'atrex-kernel-agent/reference-projects/tilelang','46f3d1c9','benchmark/matmul_fp8/benchmark_matmul.py')
 assert len(file.splitlines())>=247 and b'1e-9' in b' '.join(file.splitlines()[237:247])

assert not any((a/'.git').exists() for a in (w,*w.parents)) and not any(p.is_symlink() for p in w.rglob('*'))
manifest=d/'gap09_final_sha256.tsv'
assert current=={r['wiki_path']:(int(r['bytes']),r['sha256']) for r in readtab(manifest)}
arc=d/'gap09_frozen_wiki.tar.gz'
with tarfile.open(arc) as tf:
 archived={m.name.removeprefix('gpu_wiki/'):(m.size,digest(tf.extractfile(m).read())) for m in tf if m.isfile()}
assert archived==current
r8=inv(old);delta=Counter('new' if n not in r8 else 'changed' if v!=r8[n] else 'same' for n,v in current.items())
assert not (set(r8)-set(current))
pages={p:Links(p.read_text()) for p in w.rglob('*.md')};dest=defaultdict(set);local=anchors=0
for p,page in pages.items():
 for href in page.href:
  u=urlsplit(href)
  if u.scheme or u.netloc:continue
  q=(p.parent/unquote(u.path)).resolve() if u.path else p
  assert q.is_file() and w in q.parents,(p,href)
  if u.fragment:assert unquote(u.fragment) in pages[q].ids,(p,href)
  dest[p].add(q);local+=1;anchors+=bool(u.fragment)
seen={w/'README.md'};todo=list(seen)
while todo:
 p=todo.pop()
 for q in dest[p]-seen:seen.add(q);todo.append(q)
assert len(seen)==len(current)
children=0
for directory in (w,*[p for p in w.rglob('*') if p.is_dir()]):
 for x in directory.iterdir():
  if x.name=='README.md': continue
  assert (x/'README.md' if x.is_dir() else x) in dest[directory/'README.md'];children+=1
eids=[p.name.split('-')[0] for p in pages if p.name.startswith('E')];assert len(eids)==len(set(eids))
for p in w.rglob('*.tsv'):
 owner=next(p.parent.glob(p.name.split('-')[0]+'-*.md'));assert p in dest[owner]
reports={}
pin='46f3d1c92471d5abe6eaaa36e075ad78d98bd42f';tile=h/'atrex-kernel-agent/reference-projects/tilelang'
g=text('E21701').split('id="h800-sxm-gemm"')[1];dst=mdrows(g)
assert len(dst)==7
for kind,offset in [('matmul',1),('matmul_fp8',4)]:
 raw=git(tile,pin,'benchmark/'+kind+'/README.md');rows=mdrows(raw.decode());assert len(rows)==7
 for x,y in zip(rows,dst,strict=True):
  k,t,tf=int(x[0]),float(x[1]),int(x[2]);v=2*8192**2*k/t/1e9
  assert (k,t,tf)==(int(y[0]),float(y[offset]),int(y[offset+1])) and round(v)==tf and abs(v-float(y[offset+2]))<.00501
 reports[kind]=['seven pinned rows',digest(raw)]
raw=git(tile,pin,'benchmark/mamba2/README.md');rows=mdrows(raw.decode());s=mdrows(text('E10009').split('id="h800-sxm-chunk-scan"')[1]);assert len(rows)==len(s)==6
for x,y in zip(rows,s,strict=True):
 n=int(x[0]);tm,author=map(float,x[1:3]);calc=8*80*64*(256+2*128)*n/tm/1e9
 assert [n,n//256,tm,author,round(calc,3)]==[int(y[0]),int(y[1]),*map(float,y[2:5])]
reports['mamba2']=['six pinned rows; literal chart caption H100; measured table H800 SXM',digest(raw)]
tab=readtab(next(w.rglob('E50010-kda-decode-layout-times.tsv')));assert len(tab)==48
for dev,file in [('H20-3e','H203E'),('GB200','GB200')]:
 revision='6cacc37fd420e72c859c1dec6c870a13dc2a0e9a';raw=git(h/'atrex-kernel-agent/reference-projects/cuLA',revision,'BENCHMARK_KDA_DECODE_'+file+'.md')
 heads=None;matched=0
 for ln in raw.decode().splitlines():
  m=re.match(r'## KDA Decode \(H=(\d+)',ln)
  if m:heads=m[1]
  if heads and re.match(r'^\|\s*\d+\s*\|',ln):
   cells=[s.strip().strip('*').rstrip('x') for s in ln.split('|')[1:-1]]
   if len(cells)!=6:continue
   r=next(t for t in tab if (t['device'],t['H'],t['N'])==(dev,heads,cells[0]))
   assert [float(r[k]) for k in ['cula_v_last_ms','cula_k_last_ms','fla_v_last_ms','reported_fla_over_cula_v','reported_fla_over_cula_k']]==list(map(float,cells[1:]));matched+=1
 assert matched==24;reports[dev]=['H/N join checked all 24 rows x 5 values',digest(raw)]
raw=git(h/'atrex-kernel-agent','ebce3d754c46287d8008352c0a012b12f4f0651c','gpu-wiki/docs/amd/cdna4/ref-docs/cdna4-fp8-gemm-optimization.md');amd=text('E21504');outrows=mdrows(amd.split('id="fp8-gemm-stages"')[1].split('id="gqa-dispatch"')[0]);assert len(outrows)==13
origrows=re.findall(r'^\|[^\n]*?\|\s*\**([\d.]+)\**\s*\|\s*\**([\d.]+)\**\s*\|\s*\**(4096|8192)\**\s*\|',raw.decode(),re.M)
assert [(int(x[0]),float(x[2]),float(x[3].replace(',',''))) for x in outrows]==[(int(sz),float(ms),float(tf)) for ms,tf,sz in origrows]
groups=[[int(z) for a,b in re.findall('(\\d+)–(\\d+)',r[1]) for z in range(int(a),int(b)+1)] for r in mdrows(amd.split('id="ds-read-b128-phases"')[1].split('id="fp8-gemm-stages"')[0])]
assert len(groups)==4 and len(set(sum(groups,[])))==64 and 0 in groups[0] and 12 in groups[0] and 4 in groups[2]
bank=lambda byte:[(byte//4+i)%64 for i in range(4)]
assert bank(0)==bank(256)==[0,1,2,3] and {b for i in range(16) for b in bank(16*i)}==set(range(64))
reports['MI355X']=['all 13 raw ms and displayed rates; original grouping and new 0/256 B control',digest(raw)]
for t in ['smsp__sass_inst_executed_op_shared_ld.sum','smsp__sass_inst_executed_op_shared_st.sum','smsp__inst_executed_op_ldsm.sum']:assert t in text('E40017').split('bank=l1tex')[1].split('ncu --version')[0]
for k,groups in [('E10001',['9,164×64.4/72','4,582','1.902']),('E20006',['该行未给输入 dtype']),('E40008',['35.9298','197,760','18.75','1 | 1 | 6 | 5 | 32']),('E50028',['2045, 2046, 2047','2044, 2045, 2047','4092, 4093, 4095','4093, 4094, 4095','order[i]']),('E40019',['32 个周期','256/2=128','没有发射指令的周期'])]:
 assert all(x in text(k) for x in groups),(k,groups)
roles=Counter(v['role'] for v in readtab(manifest))
check={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'snapshot':str(w),'sha256_manifest':digest(manifest.read_bytes()),'sha256_tar':digest(arc.read_bytes()),'reader_tree_sha256':digest(''.join(v[1]+'  '+k+'\n' for k,v in current.items()).encode()),'roles':dict(roles),'files_identical_W_archive_manifest':len(current),'only_final_change_from_my_first_reanswer':changed_from_cold,'delta_R08':dict(delta),'reachable':len(seen),'directory_direct_children':children,'links':local,'fragment_links':anchors,'anchors':sum(len(x.ids) for x in pages.values()),'new_origins':reports,'dataset_equality':True,'independent_derived_points':{'FP4_64p4_to_72':9164*64.4/72,'stall_32x8_2_issue':32*8/2,'h100_waves':4096/114,'h100_theory_pct':100*12/64,'4096_swizzle_delta_pct':(.276/.271-1)*100}}
(d/'gap09_b_final_checks.json').write_text(json.dumps(check,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(check,ensure_ascii=False))
