"""Compare the physical ledger against native git trees, including every gitlink."""
from collections import defaultdict,Counter
import csv,gzip,subprocess,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
H=Path.home()
collect=H/'gpu_wiki_collect_20261203'
primary=H/'atrex-kernel-agent'
rows=lambda n:list(csv.DictReader((D/n).open(),delimiter='\t'))
locks=rows('r03_a_locks.tsv')
files=defaultdict(dict)
with gzip.open(D/'r03_a_files.tsv.gz','rt') as f:
    for x in csv.DictReader(f,delimiter='\t'):
        files[x['repository']][x['path']]=(x['kind'],x['oid'])
directories=defaultdict(set)
for x in rows('r03_a_directories.tsv'):
    directories[x['repository']].add(x['directory'])
def cmd(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.DEVNULL)
rootrev=locks[0]['sha']
caps=next((collect/'h1/aka').glob('*'))
odb=collect/'r03_a_tools/objects'
cache={}
summary=[]
issues=[]
physical_oids=set()
unique_file_objects=set()
lockmap={r['path']:r for r in locks}
all_native_kinds=Counter()
for r in locks:
    rp=r['path'];rev=r['sha']
    if rev not in cache:
        root=next((b for b in [primary/rp,caps/rp,*odb.glob('*/'+rev)] if b.exists()
                   and subprocess.run(['git','-C',str(b),'cat-file','-e',rev+'^{tree}'],stderr=subprocess.DEVNULL).returncode==0),None)
        if root is None: raise RuntimeError((rp,rev))
        tree=cmd(root,'ls-tree','-r','-t','-z',rev)
        f2={};d2={'.'}
        for ent in tree.split(b'\x00'):
            if not ent:continue
            mode,t,rem=ent.split(b' ',2);oid,name=rem.split(b'\t',1);p=name.decode('utf-8');k=t.decode();o=oid.decode()
            if k=='tree':d2.add(p)
            else:f2[p]=(k,o)
        cache[rev]=(f2,d2)
    f2,d2=cache[rev];f1=files[rp];d1=directories[rp]
    err=[('missing-file',i) for i in f2.keys()-f1.keys()]+[('extra-file',i) for i in f1.keys()-f2.keys()]
    for k,v in f2.items():
        if k in f1 and (v[1]!=f1[k][1] or v[0]!=({'gitlink':'commit'}.get(f1[k][0],f1[k][0]))):
            err.append(('kind/object',k))
        if v[0]=='commit':
            child=k if rp=='.' else rp+'/'+k
            if lockmap.get(child,{}).get('sha')!=v[1]: err.append(('child pin',k))
        else: unique_file_objects.add(v[1])
        physical_oids.add((rp,rev,k,v[1]))
    for missing in sorted(d2-d1):err.append(('missing-directory',missing))
    for extra in sorted(d1-d2):err.append(('extra-directory',extra))
    issues.extend((rp,*e) for e in err)
    c=Counter(v[0] for v in f2.values());all_native_kinds.update(c)
    summary.append([rp,rev,len(d2),c['blob'],c['commit'],len(err)])
with (D/'r18_a_h1_trees.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['locked_mount','revision','native_directories','native_blobs','native_gitlinks','differences']);w.writerows(summary)
print(len(summary),'mounts',len(cache),'unique commits',sum(x[2] for x in summary),'dirs',len(physical_oids),'positions',all_native_kinds,len(unique_file_objects),'distinct blob oids')
print('diffs',len(issues),issues[:12])
