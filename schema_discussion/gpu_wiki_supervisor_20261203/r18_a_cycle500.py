from pathlib import Path
from collections import Counter
import csv,re,json,hashlib
D=Path(__file__).resolve().parent;H=Path.home();W=D.parents[1]/'gpu_wiki';T=H/'gpu_wiki_collect_20261203/h3/CycleScope-project/CycleScope';p=next(T.glob('*/suites/blackwell/full_gpu/reference.tsv'))
ref=list(csv.DictReader(p.open(),delimiter='\t'));refmap={r['case']:(n,r) for n,r in enumerate(ref,2)}
seen=set();cnt=Counter();issues=[];sample=[]
wt=W/'profile/nsight-compute/nvidia-sm103/2026.1.1.0'
for p in sorted(wt.glob('*.md')):
    suite=p.stem.split('-')[1]; raw=json.load(open('/tmp/r18a_raw/'+suite+'.json'))['cases'];manifest={x['id']:x for x in raw}
    for line in p.read_text().splitlines():
        m=re.search(r'\[([A-Z0-9_-]+)\]\(https://github.com/CycleScope-project/CycleScope/blob/[0-9a-f]{40}/suites/blackwell/full_gpu/reference.tsv#L(\d+)\)',line)
        if not m:continue
        cid,lineno=m.groups()
        n,r=refmap[cid];assert n==int(lineno) and cid in manifest and cid not in seen
        seen.add(cid);s=manifest[cid];flds=[x.strip() for x in line.split('|')][1:-1]
        expected=f"{r['launch_ordinal']} · `{r['grid']}/{r['block']}/{r['cluster']}`"
        compact=line.replace(',','')
        want=f"{r['cycles_median']}（{r['cycles_min']}–{r['cycles_max']}）"
        flags=(expected in line,want in compact,r['sm_clock_khz'] in compact, r['repeats']=='3')
        if not all(flags):issues.append((cid,flags))
        cnt[suite]+=1
        anc=re.search(r'id="([^"]+)"',line).group(1)
        sample.append((cid,suite,n,p.relative_to(W).as_posix()+'#'+anc,all(flags),r['launch_ordinal'],r['grid'],r['block'],r['cluster'],r['cycles_min'],r['cycles_median'],r['cycles_max'],r['sm_clock_khz'],s.get('seqlen_k',''),hashlib.sha256(line.encode()).hexdigest()))
with (D/'r18_a_cycles500.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('case','suite','publisher_line','formal','values_match','ordinal','grid','block','cluster','min','median','max','clock_khz','flashmla_sk_if_applicable','formal_row_sha256'));w.writerows(sample)
print(len(seen),len(refmap),cnt,issues[:10],len(issues));assert seen==set(refmap) and not issues
