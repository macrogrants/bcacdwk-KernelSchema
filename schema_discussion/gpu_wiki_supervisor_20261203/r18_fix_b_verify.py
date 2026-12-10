from r18_fix_b_base import *
from r18_fix_b_cycles import spans
from r17_b_verify import render,visit
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
from urllib.parse import urlsplit,unquote
from collections import defaultdict,Counter
import posixpath
AID=re.compile(r'<a id="([^"]+)"></a>')
def sections(lines):
 pos={}
 for i,l in enumerate(lines):
  for a in AID.findall(l):pos[a]=i
 result={};ix=sorted(set(pos.values()));ends=dict(zip(ix,ix[1:]+[len(lines)]))
 for a,i in pos.items():result[a]=(i+1,ends[i],sha('\n'.join(lines[i:ends[i]]).encode()))
 return result
def references():
 base=archive();ref=read(FRONT+'reference.tsv').decode().splitlines();rr=list(csv.DictReader(ref,delimiter='\t'));by={r['case']:(i,r) for i,r in enumerate(rr,2)};aud=[]
 for su in SUITES:
  p=PROF+'2026.1.1.0/b300-'+su+'-active-cycles.md';new=(W/p).read_text().splitlines();previous={a:l for l in base[p].splitlines() for a in AID.findall(l)};mf=FRONT+'cases_'+su+'.json';data=read(mf);bounds=spans(data);manifest={c['id']:c for c in json.loads(data)['cases']}
  observed=0
  for j,l in enumerate(new,1):
   if not l.startswith('| <a id='):continue
   cid=re.search(r'\[([^\]]+)\]\(',l)[1];a=AID.search(l)[1]
   assert a==cid.lower() and cid in manifest and cid in by
   i,r=by[cid];c=manifest[cid];lo,hi,cs=bounds[cid];assert l.split(' | ')[2:]==previous[a].split(' | ')[2:]
   assert BASE+FRONT+'reference.tsv#L'+str(i)+')' in l and BASE+mf+f'#L{lo}-L{hi})' in l
   printed=l.split(' | ');geo='/'.join(r[k].replace('×','x') for k in ('grid','block','cluster'));assert printed[2]==r['launch_ordinal']+' · `'+geo+'`',(cid,printed[2],geo)
   assert printed[3]==f"{int(r['cycles_median']):,}（{int(r['cycles_min']):,}–{int(r['cycles_max']):,}）" and printed[4].strip(' |')==f"{int(r['sm_clock_khz']):,}"
   fields=printed[1];obs='固定 manifest 区间和原参考 ordinal、geometry、周期与时钟'
   if su=='flashmla' and c['kind'] in ('dense_fwd','dense_bwd'):
    B,S,Q,H,D=c['shape'];SK=int(c.get('seqlen_k') or S)
    assert all(n in fields for n in [f'B={B}, SQ={S}, SK={SK}, Hq={Q}, Hkv={H}, D={D}',f"causal={str(c.get('params',{}).get('causal',True)).lower()}"])
    obs=f'Q/dout token={B*S}, KV token={B*SK}'
   if c.get('pmqa'):
    n,kv,b=c['pmqa'];assert f'seq_len={n}, seq_len_kv={kv}, block_kv={b}' in fields and c['pmqa_api'] in fields
   if su=='triton' and c.get('autotune_config'):
    for kernel,config in c['autotune_config'].items():
     assert kernel in fields and all(f'{k}={v}' in fields for k,v in config['kwargs'].items()) and all(f'{k}={v}' in fields for k,v in config.items() if k not in ('kwargs','pre_hook') and v is not None)
   if su=='flashinfer':
    for k,v in c.get('params',{}).items():
     if isinstance(v,(str,int,float,bool,list)):
      sval='×'.join(str(t) for t in v) if isinstance(v,list) else str(v).lower() if isinstance(v,bool) else str(v)
      assert k+'='+sval in fields,(cid,k,sval)
   aud.append((su,cid,p+'#'+a,j,mf,lo,hi,i,cs,sha(ref[i-1].encode()),sha(l.encode()),obs));observed+=1
  assert observed==len(set(manifest)&set(by)),su
 write('reference_recheck.tsv.gz','suite case final_primary final_line manifest first last reference_line manifest_case_sha256 reference_row_sha256 final_line_sha256 verified',aud)
 assert len(aud)==500
 counts=Counter(r[0] for r in aud);print('reference',counts,flush=True)
def tree():
 paths=sorted(p.relative_to(W).as_posix() for p in W.rglob('*.md'));ids={};out={};edges=defaultdict(set);manifest={};size=0
 with ProcessPoolExecutor(max_workers=4) as pool:
  for p,d,b,n,aa,urls in pool.map(render,paths):
   assert len(aa)==len(set(aa)),p;ids[p]=set(aa);out[p]=urls;manifest[p]=d;size+=b
 ext=set();internal=0
 for p,urls in out.items():
  for url in urls:
   u=urlsplit(url)
   if u.scheme or u.netloc:ext.add(url);continue
   dst=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(u.path))) if u.path else p
   assert dst in ids and (not u.fragment or unquote(u.fragment) in ids[dst]),(p,url)
   edges[p].add(dst);internal+=1
 reach=visit(edges);assert reach==set(paths)
 write('tree_sha256.tsv','path sha256',sorted(manifest.items()))
 report=[(len(paths),len(reach),size,sum(len(v) for v in ids.values()),sum(len(v) for v in out.values()),internal,len(ext),sha((D/'r18_fix_b_tree_sha256.tsv').read_bytes()))]
 write('render.tsv','pages reachable bytes IDs links internal unique_external author_path_sha256',report)
 print(report,flush=True)
def overlay():
 old=archive();section_data=[];focus={}
 for p in PAGES:
  original=sections(old[p].splitlines());new=sections((W/p).read_text().splitlines());assert original.keys()==new.keys(),p
  for a,vals in new.items():
   first,last,digest=original[a];n,m,h=vals;target=p+'#'+a
   section_data.append((target,first,last,digest,n,m,h,'same' if (first,last,digest)==vals else 'rebound'))
   focus[target]=n,m,h
 write('anchor_overlay.tsv.gz','primary R17_first R17_last R17_section_sha256 R18_first R18_last R18_section_sha256 state',section_data)
 rows0=[]
 for r in entries(D/'r17_b_answer_to_source.tsv.gz'):
  if r['R17_primary'] in focus:rows0.append((r['R17_primary'],*focus[r['R17_primary']],r['axis'],r['R16_physical_ranges'],r['distinct_members']))
 write('member_overlay.tsv.gz','primary R18_first R18_last R18_section_sha256 source_axis original_physical_ranges original_members',rows0)
 print('anchor',len(section_data),'axis groups',len(rows0),flush=True)
if __name__=='__main__':references();overlay();tree()
