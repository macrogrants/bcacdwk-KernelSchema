"""Publish a particular reviewed source-section decision with a permanent identity and physical-line proof."""
from r16_a2_core import *
class Historical:
    def __init__(self,prefix):
        self.prefix=prefix;self.old=defaultdict(list);self.other=defaultdict(list);self.output=[];self.notes=[];self.skip=delegated_old()
        for r in rows('r16_scope_max2_old_tasks.tsv.gz'):self.old[r['path']].append(r)
        for r in rows('r16_a2_profile_material.tsv.gz'):self.other[r['path']].append(r)
    def chapter(self,p,page,tagbase,items):
        bl,ls=original('@old',OLD,p);sub=[]
        for item in items:
            lo,hi,tag,title,ex,*opts=item;hi=min(len(ls),hi)
            st=opts[0] if opts else READ
            if st==OUT and not ex:ad=''
            else:
                qtag=tagbase+'-'+tag
                ad=wiki_section(page,qtag,title,ex+'\n\n[原作者范围及固定原文]('+ref('@old',OLD,p,lo,hi)+')');sub.append((lo,hi,ad))
            for r in self.old[p]:
                i=int(r['r13_id']);a=int(r['start']);b=int(r['end'])
                if i in self.skip or not(lo<=a<=b<=hi):continue
                piece='\n'.join(ls[a-1:b]);assert digest(piece)==r['source_sha256']
                t=st
                if re.search(r'^(?:[-*]\s*)?\[[^\]]+\]\(',piece) and not re.search('\d+\s*(?:GB/s|TFLOP|ms|ns|cycles)',piece):t=ROLE
                self.output.append((i,p,bl,a,b,r['source_sha256'],t,ad,title,ref('@old',OLD,p,a,b)))
            for r in self.other[p]:
                a,b=int(r['first']),int(r['last'])
                if lo<=a<=b<=hi:self.notes.append((r['table'],r['physical'],r['old_id'],p,bl,a,b,r['sha256'],st,ad,title))
    def finish(self):
        assert len({r[0] for r in self.output})==len(self.output)
        save('r16_a2_old_'+self.prefix+'.tsv.gz','r13_line path blob lo hi sha256 status primary reason source_url',self.output)
        save('r16_a2_profile_'+self.prefix+'.tsv.gz','table physical old_id path blob lo hi sha256 status primary reason',self.notes);print(self.prefix,len(self.output),'old',len(self.notes),'profile')
