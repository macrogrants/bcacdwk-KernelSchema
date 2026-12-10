"""Reopen all fixed source positions in the narrow SKU/quantity intersection."""
from pathlib import Path
import csv, subprocess, re, collections as C
D=Path(__file__).resolve().parent;W=D.parent.parent/'gpu_wiki'
def rows(f):return list(csv.DictReader((D/(f+'.tsv')).open(),delimiter='\t'))
mounts={r['mount']:r for r in rows('gap01_a_mounts')}
glb={'__file__':str(D/'gap06_a_body_scan.py')};exec((D/'gap06_a_body_scan.py').read_text().split('cache={};')[0],glb)
types=glb['types'];sku,unit=glb['patterns'][:2]
num=re.compile(rb'\d+(?:\.\d+)?\s*(?:[GT]FLOPS?|GB/s|TB/s|TOPS|microseconds?|nanoseconds?|MHz|\bus\b|\bms\b|cycles?/|KiB|GiB)',re.I)
wanted=C.defaultdict(set)
counts=rows('gap06_a_body_scan')
for q in counts:
 if int(q['sku_near_unit_positions']):wanted[q['pin']].add(q['native_top'])
outlines={}
for pin,tops in wanted.items():
 m=next(v for v in mounts.values() if v['pin']==pin);repo=Path(m['read_from']).expanduser()
 args=['git','--no-optional-locks','-C',str(repo),'grep','-l','-i','-I','-E',r'\b(H100|H200|H800|A100|A6000|M40|K40|V100|P100|B300|B200|L20|H20Z?|T4|RTX.?[A0-9]+|MI[0-9]+X?)\b',pin]
 res=subprocess.run(args,capture_output=True);assert res.returncode in (0,1),(pin,res.stderr)
 matches=[]
 for line in res.stdout.decode().splitlines():
  _,p=line.split(':',1);t=p.split('/')[0] if '/' in p else '.'
  if t not in tops:continue
  name=p.rsplit('/',1)[-1];ext=name.rsplit('.',1)[-1].lower()
  if ext not in types and name.lower() not in ('makefile','readme','changelog','contributing','license','notice','dockerfile','cmakelists.txt'):continue
  data=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p])
  if len(data)>3*1024**2 or b'\0' in data[:4096]:continue
  for sm in sku.finditer(data):
   a=max(0,sm.start()-220);b=sm.end()+220;val=unit.search(data,a,b)
   if not val:continue
   i=data.count(b'\n',0,sm.start())+1;j=data.count(b'\n',0,val.start())+1
   lines=data.decode('utf8','replace').splitlines()
   context=' '.join(' '.join(lines[max(0,min(i,j)-2):max(i,j)+1]).split())
   # Use the whole numeric token in the source interval, even if its first digit lies outside the initial co-occurrence window.
   actual=next((z[0].decode() for z in num.finditer(data,max(0,val.start()-30),val.end()+8) if z.start()<=val.start()<z.end()),val[0].decode())
   matches.append((t,p,i,j,' '.join(sm[0].decode().split()),' '.join(actual.split()),context[:250]));break
 outlines[pin]=matches
joined=[]
for q in counts:
 expected=int(q['sku_near_unit_positions'])
 if not expected:continue
 evidence=[x for x in outlines[q['pin']] if x[0]==q['native_top']];assert len(evidence)==expected,(q['mount'],q['native_top'],expected,len(evidence))
 for t,p,i,j,s,v,excerpt in evidence:
  joined.append([q['mount'],q['pin'],t,p,i,j,s,v,excerpt])
with (D/'gap06_a_close_units.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['mount','pin','native_top','path','sku_line','quantity_line','near_sku','complete_value_token','original_context_short']);w.writerows(joined)
print(len(joined),len(set((r[1],r[3])for r in joined)),len(outlines))
