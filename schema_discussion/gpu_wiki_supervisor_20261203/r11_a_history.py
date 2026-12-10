"""将 851 份迁移记录重联原 section；同一旧稿片段可属多个迁移字段。"""
from collections import defaultdict,Counter
from pathlib import Path
import hashlib,json,re
from r09_b_common import D,rows,dump
from r03_b_source import Objects,LIVE
from r11_a_source import spans
def rules():
 result={}
 for ln in (D/'r11_a_旧稿判读.txt').read_text().splitlines():
  ids,note=ln.split('\t',1)
  for seg in ids.split(','):
   v=list(map(int,seg.split('-')))
   for i in range(v[0],v[-1]+1):result[i]=note
 return result
def main():
 notes=rules();o=Objects(LIVE);orig={};fields=defaultdict(list);origins=defaultdict(list);docrecords=defaultdict(list);intervals=defaultdict(list);written=[];state=Counter();versions=defaultdict(set)
 for i,r in rows('r03_b_record_fields.tsv'):fields[r['record_id']].append(i)
 for i,r in rows('r03_b_migration_origins.tsv.gz'):origins[r['record']].append((i,r))
 for i,r in rows('r03_b_records.tsv'):
  data=json.loads(o.read(r['record_blob']));payload=data['payload'];key=r['record_id'];old=r['old_blob']
  assert data['id']==key
  gitlink=r['old_tree'].startswith('e09');orig.setdefault(old,[])
  if not gitlink and not orig[old]:orig[old]=o.read(old).splitlines()
  lines=orig[old];kind=r['migrated_type'];note=notes.get(i,'')
  if kind!='symptom-card' and (r['vendor'] in ('amd','ppu') or r['dsl'] in ('triton','gluon','flydsl')):
   decision='非指定编程平台或语言'
   note=f"原对象 {r['vendor']}/{r['arch']}/{r['dsl']}，此项的实现或原测依其对应工具链。独立实测/工具回原平台的 R10/R11B；跨目标语言不可照用。"
  elif kind=='symptom-card':
   decision='合成症状导航'
   tags=[j['technique'] for j in payload['candidate_techniques']];note='（原目标 '+r['vendor']+'/'+r['dsl']+'）迁移器按多成员与 rank 生成候选索引。可反查标记 '+', '.join(tags[:5])+'；源路径只继承首成员，不能作为所有候选的运行依据。'
  elif i in {251,284,296,337,347,351,375,*range(500,512),523,588,615,618,*range(643,650),815}:decision='其他前端段；独立观察回原栈'
  elif i in {252,259,262,273,279,281,312,313,314,315,320,322,324,339,341,342,343,346,349,350,352,622,626,637,642,547,557,563,571,587,596,608,616}:decision='原来源导航/框架或者整负载边界'
  elif i in {276,282,283,285,325,326,327,328,329,338,793,794,795,796,797,798,799,800,801,802,803}:decision='跨卡片/Profiling 解释'
  else:decision='历史知识按原目标自述'
  if not note:raise ValueError((i,key))
  head=(payload.get('technique') or payload.get('title') or payload.get('problem',{}).get('statement') or key).split(' -- ')[-1]
  hints=[n for n,line in enumerate(lines,1) if re.sub(r'^#+\s*','',line).strip()==head.strip() and line.startswith('#')]
  if not hints and kind=='anti-strategy':
   num=re.match(r'^(\d+)\.',head)
   if num:hints=[n for n,line in enumerate(lines,1) if re.match(r'^##+\s+'+num[1]+r'\.\s',line)]
  xs=[];ranges=[]
  for j,x in origins[key]:
   if x['canonical_source']==r['old_path']:
    for t in re.findall(r'\d+(?:[-–]\d+)?',x['line_or_original_interval']):
     ns=list(map(int,re.split('[-–]',t)));xs.extend([ns[0],ns[-1]])
  if hints:
   s=hints[0];e=next((n-1 for n,l in enumerate(lines,1) if n>s and l.startswith('## ')),len(lines));ranges=[(s,e)]
  elif kind=='doc' and lines:ranges=[(1,len(lines))]
  elif xs:ranges=[(min(xs),max(xs))]
  if not ranges and lines:ranges=[(1,len(lines))]
  for s,e in ranges:assert 1<=s<=e<=len(lines);intervals[old].append((s,e,i,kind))
  for k in ARCH.findall(' '.join(lines[s-1:e][:12]) if ranges else ''):versions[key].add(k)
  state[decision]+=1;rid='H'+str(i-1).zfill(3);docrecords[old].append(rid)
  written.append([rid,key,kind,r['vendor']+'/'+r['arch']+'/'+r['product']+'/'+r['dsl'],head,decision,note,r['old_tree'],r['old_path'],','.join(f'{s}-{e}'for s,e in ranges) or '固定 gitlink',r['record_blob'],spans(fields[key]),spans(j for j,_ in origins[key]),','.join(sorted(versions[key])),'旧稿归属文献/作者观察；实机、规范和软件版本各自需独立证据。只自写，未知第三方来源仅内部定位。'])
 o.close();dump('r11_a_history.tsv','history_id record kind original_target problem_or_heading disposition selfwritten_reading old_revision original_path original_lines record_blob R3_field_table_rows R3_origin_rows target_strings_near_original_section boundary',written)
 segments=[]
 for j,s in rows('r03_b_old_sections.tsv'):
  blob=s['blob'];lo,hi=int(s['start']),int(s['end']);ls=orig[blob][lo-1:hi];assert ls and hi<=len(orig[blob])
  hit=[(i,k) for a,b,i,k in intervals[blob] if a<=lo<=b]
  if not hit:hit=[(i,k) for a,b,i,k in intervals[blob] if a<=hi and b>=lo]
  keys=[i for i,k in hit if k!='doc'] or [i for i,k in hit] or [int(r[1:])+1 for r in docrecords[blob]]
  words=' '.join(ls);foreign=bool(re.search(r'@(?:triton|gluon)\.jit|from triton|\btl\.(?:load|store|dot)\(',words))
  segments.append([j,s['path'],lo,hi,s['kind'],s['section_anchor'],spans(keys),('非目标 kernel 实现段，保留原测独立判断' if foreign else '同旧稿段；条件从同区间记录读取'),hashlib.sha256('\n'.join(ls).encode()).hexdigest()[:16]])
 dump('r11_a_history_sections.tsv.gz','r3_section_row path start end kind section R3_record_table_rows disposition interval_text_digest16',segments)
 print(len(written),len(segments),state)
ARCH=re.compile(r'(?i)(?<![a-z0-9])(?:sm[_ -]?\d{2,3}[af]?|CUDA\s+\d+\.\d+(?:\.\d+)?|CuTeDSL\s+\d+\.\d+(?:\.\d+)?|B[23]00|L20D|H[128]00|RTX\s+PRO\s+\d{4})(?![a-z0-9])')
if __name__=='__main__':main()
