"""Freeze the two delivered trees and compare every physical file to the R07 original."""
import csv,difflib,gzip,hashlib,io,json,subprocess,sys,tarfile
from pathlib import Path
from opt09_b_trace_sources import D,W,P
def filemap(root):
    return {p.relative_to(root).as_posix():(p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(root.rglob('*')) if p.is_file()}
w=filemap(W);p=filemap(P);assert w==p,[(k,w.get(k),p.get(k)) for k in w.keys()|p.keys() if w.get(k)!=p.get(k)]
subprocess.run([sys.executable,'-B',str(D/'opt09_b_nav.py'),str(W),str(D)],check=True)
src=D/'opt09_b_final_sha256.tsv';frozen=D/'opt09_final_sha256.tsv'
frozen.write_bytes(src.read_bytes())
with frozen.open() as f:listed={r['path']:(int(r['bytes']),r['sha256']) for r in csv.DictReader(f,delimiter='\t')}
assert len(listed)==len(w)==sum(1 for _ in frozen.open())-1 and listed==w
old={r['path']:(int(r['bytes']),r['sha256']) for r in csv.DictReader((D/'opt07_a_final_sha256.tsv').open(),delimiter='\t')}
bset=set()
for term in ('E50003','E50005','E50007','E50009','E50025','E50031','E70010','E60001','E60002','E60003','E60004','E60005','E60006','E60007','E60008','E60009','E60010','E60011','E60012','E60013','E60014','E60015','E60017','E60018','E60020','E60021'):
    bset.update(k for k in listed if k.split('/')[-1].startswith(term))
bset.update(['programming/cuda-cpp/README.md','programming/cute-cpp/README.md'])
diff=[];bchanges=0
with tarfile.open(D/'opt09_b_before.tar.gz') as arch, (D/'opt09_b_changes.tsv').open('w') as out:
    writer=csv.writer(out,delimiter='\t',lineterminator='\n');writer.writerow(['path','scope','R07_bytes','R07_sha256','R09_bytes','R09_sha256'])
    for k in sorted(old.keys()|w.keys()):
        if old.get(k)==w.get(k):continue
        bchanges+=int(k in bset)
        writer.writerow([k,'B或A/B共享' if k in bset else 'A',*old.get(k,('', '')),*w.get(k,('', ''))])
        before=arch.extractfile('./'+k).read().decode().splitlines(True) if k in old else []
        after=(W/k).read_text().splitlines(True) if k in w else []
        diff.extend(difflib.unified_diff(before,after,fromfile='R07/'+k,tofile='R09/'+k))
(D/'opt09_b_changes.diff.gz').write_bytes(gzip.compress(''.join(diff).encode(),mtime=0))
s=json.loads((D/'opt09_b_validation.json').read_text())
print('FINAL',s['sha256_manifest'],len(w),'total changes',sum(old.get(k)!=w.get(k) for k in old.keys()|w.keys()),'B_or_shared',bchanges)
