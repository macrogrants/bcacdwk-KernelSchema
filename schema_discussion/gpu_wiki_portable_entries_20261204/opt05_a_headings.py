from opt05_a_scan import *
import re
maps={(r["old_path"],r["old_fragment"]):r for r in tsv_file(D/"opt03_a_mapping.tsv.gz")};proposed=defaultdict(Counter)
for p,ls in src.items():
    for n,line in enumerate(ls):
        m=re.fullmatch(r'<a id="([^"]+)"></a>',line.strip())
        if not m:continue
        oldslug=m[1]; dest=maps.get((p,oldslug),{})
        if not dest:continue
        for newhead in ls[n+1:n+7]:
            if newhead.startswith(('## ','### ','#### ')):
                h=visible(newhead).strip('# ').split(' · ')[0]
                if not h:break
                if dest['new_path']: proposed[dest['new_path'],dest['new_fragment']][h]+=1
                if re.fullmatch(r'[-a-z0-9]+',oldslug):
                    if oldslug==dest['new_fragment']:proposed[dest['new_path'],oldslug][h]+=2
                break
            if newhead.strip() and not newhead.startswith(('<a id=','[查看此题')):break
out=[]
for q in paths:
    if q.suffix!='.md':continue
    for f,body in sections(q.read_text()).items():
        h=re.search('^## (.+)$',body,re.M)
        if h:out.append((q.relative_to(P),f,h[1],list(proposed[str(q.relative_to(P)),f].most_common(3)),next((s for s in body.splitlines() if s and not s.startswith(('##','**','| ---','<a'))),'')[:160]))
write_tsv('opt05_a_heading_scan.tsv',['page','id','actual','candidate','content'],out)
