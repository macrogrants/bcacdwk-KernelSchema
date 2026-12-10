"""Restore model/condition captions from the exact parent table. Never infer a model from its page."""
from opt05_a_scan import *
from collections import Counter, defaultdict
def compact(t):t=t.replace('原列 —','—');return re.sub(r'\s+','',html.unescape(t).replace('；','，').replace('; ','，').replace('->','→').replace(' &#124; ',' / ')).lower()
def recover(pages,write=True):
 lm=records(); ent=defaultdict(lambda:defaultdict(list)); skipped=[];rec=[]
 for p,ls in src.items():
    sc='';head=();pos=0
    for i,l in enumerate(ls):
     n=i+1;m=re.match(r'^\*\*(.+?)\*\*\s*·\s*(.+)$',l)
     if m:sc=m[1].strip();head=();pos=n;continue
     if l.startswith(('#','<a','</details','<summary>','**')):sc='';head=()
     if l.startswith('|') and i+1<len(ls) and re.match(r'^\|\s*:?-{2}',ls[i+1]):head=tuple(z.strip() for z in l.strip(' |').split(' | '));continue
     if not(sc and head and l.startswith('|') and '<a id=' in l):continue
     cols=[z.strip() for z in re.sub('<a id="[^"]+"></a>','',l).strip(' |').split(' | ')]
     row=lm[p,n]
     if not row['new_path']:continue
     if head[:2]!=('参数','值与原单位'):skipped.append((p,n,sc,head,cols[:2]));continue
     if len(head)!=3:continue
     target=(row['new_path'],row['new_fragment']);key=tuple(map(compact,cols[:2]));ent[target][key].append((sc,p,n,cols[0],cols[1]))
 for (p,f),kv in ent.items():
    txt=pages[p]; pattern=r'(<a id="'+re.escape(f)+r'"></a>)(.*?)(?=<a id="|\Z)';m=re.search(pattern,txt,re.S);assert m,(p,f)
    body=m[2];obs=set()
    ls=body.splitlines()
    for i,l in enumerate(ls):
        if not l.startswith('|'):continue
        cols=[z.strip() for z in l.strip(' |').split(' | ')]
        key=tuple(map(compact,cols[:2]))
        if key not in kv:continue
        obs.add(key);rows=kv[key]; board='、'.join(dict.fromkeys(r[0] for r in rows))
        # A named, per-row condition is needed if the shared caption was split or deduplicated.
        if board not in l:
            ls[i]=l.replace(' |','（'+board+'） |',1)
        rec.extend([[p,f,*r,'row context'] for r in rows])
    orphan=[r for key,items in kv.items() if key not in obs for r in items]
    if orphan:
      rel=['','**比较表的板型与参数**','','| 板型或比较列 | 参数 | 数值与条件 |','| --- | --- | --- |']
      for sc,op,n,k,v in orphan:
        rel.append('| '+sc+' | '+k+' | '+html.unescape(v)+' |');rec.append([p,f,sc,op,n,k,v,'explicit context row'])
      ls+=rel+['','']
    # Where all body rows share the identical source caption, print it once above that table.
    k=0
    while k+2<len(ls):
        if not (ls[k].startswith('|') and re.fullmatch(r'\|[ :|-]+\|',ls[k+1])): k+=1; continue
        end=k+2
        while end<len(ls) and ls[end].startswith('|'):end+=1
        regs=[re.match(r'^\| [^|]+?（([^|]+?)） \|',u) for u in ls[k+2:end]]
        if regs and all(regs) and len({z[1] for z in regs})==1:
            scope=regs[0][1]
            ls[k+2:end]=[v.replace('（'+scope+'） |',' |',1) for v in ls[k+2:end]]
            ls[k:k]=['本表的比较列为 **'+scope+'**。','']
            end+=2
        k=end
    new='\n'.join(ls);pages[p]=txt[:m.start(2)]+new+'\n\n'+txt[m.end(2):]
 if write:write_tsv('opt05_a_table_scopes.tsv',['path','fragment','scope','frozen_page','source_line','property','value','presentation'],rec)
 return rec,skipped
if __name__=='__main__':
 docs={str(p.relative_to(P)):p.read_text() for p in paths if p.suffix=='.md'};r,sk=recover(docs);print(Counter(x[-1] for x in r));print(Counter(str(x[3]) for x in sk));print('scopes:',dict(Counter(x[2] for x in r)));print('unmatched',[(x[2],x[5],x[6][:32]) for x in r if x[-1].startswith('explicit')][:14])
