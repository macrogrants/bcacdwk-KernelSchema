"""Join JSON fields to matching text in the legacy pinned Markdown, excluding synthesized non-evidence fields.
Store line references and technical tokens, never private measurements or source passages."""
import collections,csv,gzip,json,re,subprocess
from pathlib import Path
import r03_b_source as S
R=S.LIVE
def get(sha,path):return subprocess.check_output(['git','-C',str(R),'show',sha+':'+path],text=True)
def leaves(x,key=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from leaves(v,key+'/'+k)
 elif isinstance(x,list):
  for j,v in enumerate(x):yield from leaves(v,key+'/'+str(j))
 elif isinstance(x,str):yield key,x
def toks(s):return re.findall(r'[a-z][a-z_0-9.:]*|\d+(?:\.\d+)?',s.lower())
def chunks(ns):
 ids=sorted(set(ns))
 if not ids:return ''
 runs=[];a=b=ids[0]
 for c in ids[1:]:
  if c<=b+1:b=c
  else:runs.append((a,b));a=b=c
 runs.append((a,b))
 return ','.join(str(a) if a==b else f'{a}-{b}' for a,b in runs)
cells=collections.defaultdict(list)
for r in csv.DictReader(open(S.BASE/'r03_b_records.tsv'),delimiter='\t'):
 cells[(r['old_tree'],r['old_path'])].append(r)
tech=re.compile(r'\b(?:[A-Za-z][\w]*__\w+(?:\.\w+)*|(?:tcgen05|wgmma|cp|mbarrier|mma|ldmatrix|stmatrix|shfl|redux)\.[A-Za-z][\w.:]*|(?:cute\.|cutlass::|cute::|torch\.cuda\.|cuda[A-Z])[A-Za-z.\w:]+|(?:SM|sm_?)\d{2,3}[af]?|B300|GB300|L20D|H100|B200|gfx\d+|MI\d{3}[Xx]|(?:F|BF|TF|INT|FP)(?:4|8|16|32|64))\b')
with gzip.open(S.BASE/'r03_b_old_alignment.tsv.gz','wt',compresslevel=3) as f:
 w=S.tsv(f,'record_id|json_pointer|historic_source|exact_source_line_runs|distinct_5_token_matches|flags|technical_tokens_for_lookup|disposition')
 for (rev,path),group in cells.items():
  text=get(rev,path) if rev!=S.ROOT else '';idx=collections.defaultdict(set); words=[]
  for n,l in enumerate(text.splitlines(),1):
   for t in toks(l):words.append((t,n))
  for i in range(len(words)-4):
   key=tuple(x[0] for x in words[i:i+5]);idx[key].update(x[1] for x in words[i:i+5])
  for r in group:
   a=json.loads(get(S.ROOT,r['record_path'])); seen={}
   for k,val in leaves(a['payload']):
    if k.startswith(('/implementation','/goal','/title','/problem/','/technique','/sections/')) and not k.endswith('/gist'):continue
    if val in seen:continue
    seen[val]=k
    tok=toks(val);matched=[tuple(tok[i:i+5]) for i in range(len(tok)-4) if tuple(tok[i:i+5]) in idx]
    # Only unique sequence anchors can point at an evidence passage; repeated boilerplate doesn't count.
    anchored={key for key in matched if idx[key] and max(idx[key])-min(idx[key])<=3}
    hit=set().union(*(idx[key] for key in anchored)) if anchored else set()
    flags=[]
    if re.search(r'\b(?:measured|observed|benchmarked|clock64|ms|GFLOPS|TFLOPS|GB/s)\b',val,re.I):flags.append('measurement wording')
    if re.search(r'\b(?:require|requires|must|only|reject|unsupported|align|divisible|multiple of)\b',val,re.I):flags.append('precondition wording')
    if re.search(r'\b(?:simulated|simulation|theoretical|estimated|expect|assume|might)\b',val,re.I):flags.append('model/estimate wording')
    if re.search(r'ncu|nsight|rocprof|roofline|profiler',val,re.I):flags.append('tool wording')
    w([a['id'],'/payload'+k,path,chunks(hit),len(anchored),' | '.join(flags),', '.join(dict.fromkeys(tech.findall(val))),'同一迁移稿可定位；独立原测/原规范另核' if hit else '无无歧义的连续五词锚；回该字段与父来源人工核'])
