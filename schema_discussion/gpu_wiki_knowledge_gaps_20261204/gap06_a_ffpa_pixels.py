from pathlib import Path
import csv,subprocess,io,itertools
from PIL import Image
import numpy as np
d=Path.home()/'KernelSchema/schema_discussion/gpu_wiki_knowledge_gaps_20261204';wiki=d.parent.parent/'gpu_wiki'
v=next(x for x in csv.DictReader((d/'gap01_a_mounts.tsv').open(),delimiter='\t') if x['mount']=='reference-projects/LeetCUDA/ffpa-attn')
repo=Path(v['read_from']).expanduser()
src=list(csv.DictReader((d/'gap06_a_sources.tsv').open(),delimiter='\t'));rows=list(csv.DictReader(next(wiki.rglob('E21702-figure-speedups.tsv')).open(),delimiter='\t'))
for z in [s for s in src if s['fact']=='FRAT' and s['native_path'].endswith('.png')]:
 p=z['native_path'];im=Image.open(io.BytesIO(subprocess.check_output(['git','-C',str(repo),'cat-file','blob',z['verified_blob']])));im.thumbnail((3300,1300))
 im=np.asarray(im.convert('RGB')).astype('int16');r,g,b=im.transpose(2,0,1)
 blue=(b>r+60)&(g>r+35)&(b>130)&(r<100)
 red=(r>g+130)&(r>b+130)&(r>195)
 grey=(abs(r-176)<3)&(abs(g-176)<3)&(abs(b-176)<3)
 def runs(ind):return [list(g) for k,g in itertools.groupby(ind,key=lambda x,c=itertools.count():x-next(c))]
 def heights(mask):
  # Determine baseline from largest occupied row for this colour, then restrict to actual columns with fill just above it.
  y=np.where(mask.sum(axis=1)>40)[0][-1]
  xs=runs(np.flatnonzero(mask[y-1]));xs=[x for x in xs if len(x)>4]
  if not xs:return [],0
  heights=[]
  for run in xs:
   cx=run[len(run)//2];seg=runs(np.flatnonzero(mask[:,cx]));parts=[]
   for a in seg:
    if parts and a[0]-parts[-1][-1]<14:parts[-1].extend(a)
    else:parts.append(a)
   part=max((a for a in parts if a[-1]>y-3),key=len)
   heights.append(y-part[0]+1)
  return heights,y
 gh,y=heights(grey);rr,_=heights(red)
 if '_N1024_' in p:br=[]
 else:br,_=heights(blue)
 n=next(int(x[1:])for x in p.rsplit('/',1)[-1][:-4].split('_')if x[0]=='N' and x[1:].isdigit());dim=next(int(x[1:]) for x in p[:-4].split('_')if x[0]=='D' and x[1:].isdigit());card='RTX 5090' if '5090' in p else 'H800 PCIe' if 'h800' in p else 'L20'
 local=[r for r in rows if r['figure_device']==card and int(r['D'])==dim and int(r['figure_N'])==n]
 assert len(gh)==len(rr)==len(local)==8 and len(br) in [0,8],(p,gh,rr,br)
 maxdiff=0
 dark=((np.ptp(im,axis=2)<5)&(r<150)).sum(axis=1)
 guess=int(y-np.median(gh)+1); candidates=range(guess-12,guess+7);one=max(candidates,key=lambda i:dark[i]);base=heights(red)[1]+1;unit=base-one
 for i,v in enumerate(local):
  for heights2,col in [(br,'forward_ratio_label'),(rr,'backward_ratio_label')]:
   if not heights2:assert not v[col];continue
   ratio=heights2[i]/unit;diff=abs(ratio-float(v[col]));maxdiff=max(diff,maxdiff)
   if diff>=.082:print('bad',p,i,col,ratio,v[col],gh[i],heights2[i],y,heights(red),heights(blue),gh);raise AssertionError()
 print(card,n,dim,len(rr)+len(br),'max pixel-label delta',round(maxdiff,3),flush=True)
