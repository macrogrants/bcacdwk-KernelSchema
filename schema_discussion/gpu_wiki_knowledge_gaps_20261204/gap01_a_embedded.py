"""Find native vendored-tree roots afresh. Confirm historical locators and distinguish declarations."""
import csv,re,subprocess
from pathlib import Path
from collections import defaultdict,Counter
d=Path(__file__).resolve().parent
mounts=list(csv.DictReader((d/'gap01_a_mounts.tsv').open(),delimiter='\t'))
oldrows=list(csv.DictReader((d.parent/'gpu_wiki_supervisor_20261203/r03_a_embedded.tsv').open(),delimiter='\t'))
old={(r['repository'],r['embedded_path']):r for r in oldrows}
pattern=re.compile(r'(?:^|/)(?:3rd|3rdparty|thirdparty|third_party|third-party|vendor|vendored|nv_internal)/[^/]+$',re.I)
seen=set(); output=[]
for m in mounts:
    rev=m['pin'];root=Path(m['read_from']).expanduser()
    raw=subprocess.check_output(['git','-C',str(root),'ls-tree','-r','-t','-z',rev])
    tree={};files=[]
    for row in raw.split(b'\0'):
        if not row:continue
        meta,name=row.split(b'\t',1);mode,kind,oid=meta.split();name=name.decode()
        if kind==b'tree':tree[name]=oid.decode()
        elif kind==b'blob':files.append(name)
    for path,oid in sorted(tree.items()):
        if not (pattern.search(path) or (m['mount'],path) in old):continue
        prev=old.get((m['mount'],path))
        keys=[f for f in files if f.startswith(path+'/')]
        license_names=sorted(f for f in keys if re.fullmatch(r'(?:licen[sc]e|copying|notice)(?:\..*)?',f.rsplit('/',1)[-1],re.I))
        evidence_files=Counter(Path(f).suffix.lower() for f in keys)
        output.append([m['mount'],rev,path,oid,len(keys),('same old subtree' if oid==prev['pinned_tree'] else 'changed old subtree') if prev else 'new physical candidate',','.join(k+'='+str(v) for k,v in evidence_files.most_common(5)),','.join(license_names[:3])])
        seen.add((m['mount'],path))
with (d/'gap01_a_embedded.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['parent_mount','pin','native_subtree','tree_oid','blobs','comparison','extension_counts','licence_locators_only']);w.writerows(output)
print('native embedded candidates',len(output),Counter(x[5] for x in output),'missing old',set(old)-seen)
