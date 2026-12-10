"""Publish only the verified A manifest. Refuse to overwrite an unrelated file."""
from pathlib import Path
import csv,hashlib,os
D=Path(__file__).resolve().parent
S=D/'r15_stage/gpu_wiki'
W=D.parents[1]/'gpu_wiki'
manifest=list(csv.DictReader((D/'r15_a_pages.tsv').open(),delimiter='\t'))
assert len(manifest)==len({r['page'] for r in manifest})==186
for row in manifest:
    rel=Path(row['page']);assert rel.parts[0] in ('hardware','microbench') and '..' not in rel.parts and rel.suffix=='.md'
    content=(S/rel).read_bytes();assert hashlib.sha256(content).hexdigest()==row['sha256'],rel
    if (W/rel).exists():assert (W/rel).read_bytes()==content,rel
for row in manifest:
    rel=Path(row['page']);dest=W/rel
    if dest.exists():continue
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as stream:stream.write((S/rel).read_bytes())
print('published',len(manifest),'base pages')
