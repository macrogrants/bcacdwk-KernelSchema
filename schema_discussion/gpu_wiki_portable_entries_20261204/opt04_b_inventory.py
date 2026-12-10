"""Build R04 B manifests and verify portable reader links; compare CycleScope's public reference."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import re

p=argparse.ArgumentParser()
p.add_argument("wiki",type=Path)
p.add_argument("cyclescope",type=Path)
a=p.parse_args()
wiki=a.wiki.resolve()
d=Path(__file__).resolve().parent
def digest(path): return sha256(path.read_bytes()).hexdigest()
prior={r['path']:r['sha256'] for r in csv.DictReader((d/'opt03_b_output.tsv').open(),delimiter='\t')}
changed=sorted((wiki/rel for rel,v in prior.items() if digest(wiki/rel)!=v))
groups=('operators','layout','disassembly','profiling')
root=wiki/'examples'
assets=[root/'README.md']+sorted(path for g in groups for path in (root/g).iterdir())
planned={r['path']:r for r in csv.DictReader((d/'opt02_b_assets.tsv').open(),delimiter='\t') if r['path'].startswith('examples/')}
assert len(planned)==8 and set(planned)<=set(p.relative_to(wiki).as_posix() for p in assets)
local_links=0
for page in changed+assets:
    assert page.is_file()
    if page.suffix!='.md':continue
    for href in re.findall(r'\[[^\]]*\]\(([^)]+)\)',page.read_text()):
        if href.startswith(('http://','https://')):continue
        path,_,anchor=href.partition('#')
        target=(page.parent/path).resolve() if path else page
        assert target.is_relative_to(wiki) and target.exists(),(page,href)
        if anchor: assert f'id="{anchor}"' in target.read_text(),(page,href)
        local_links+=1
for path in [root]+[root/g for g in groups]:
    readme=(path/'README.md').read_text()
    for child in path.iterdir():
        if child.name=='README.md':continue
        target=child.name+('/README.md' if child.is_dir() else '')
        assert f']({target})' in readme, (path,target)

with (d/'opt04_b_output.tsv').open('w') as out:
    w=csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow(('change','path','size_bytes','r03_sha256','r04_sha256'))
    for path in [*assets,*changed]:
        rel=path.relative_to(wiki).as_posix()
        role='planned example' if rel in planned else 'reader asset/index' if path in assets else 'article edit'
        w.writerow([role,rel,path.stat().st_size,prior.get(rel,''),digest(path)])
license=next(wiki.rglob('CycleScope-LICENSE.txt'))
assert license.read_bytes()==(a.cyclescope/'LICENSE').read_bytes()
cases=list(csv.DictReader((a.cyclescope/'suites/blackwell/full_gpu/reference.tsv').open(),delimiter='\t'))
case_by_id={r['case']:r for r in cases}
assert len(case_by_id)==len(cases)==500
found=set()
for page in sorted(license.parent.glob('E4001[0-6]-*.md')):
    count=0
    for line in page.read_text().splitlines():
        m=re.match(r'\| <a id="[^"]+"></a>([^| ]+) \|',line)
        if not m:continue
        key=m[1]
        r=case_by_id[key];assert key not in found
        found.add(key);count+=1
        for token in (f'{r["launch_ordinal"]} ·', '/'.join(r[x] for x in ('grid','block','cluster')),
                      f'{int(r["cycles_median"]):,}（{int(r["cycles_min"]):,}–{int(r["cycles_max"]):,}）',
                      f'{int(r["sm_clock_khz"]):,}'):
            assert token in line,(key,token)
    print(page.name[:6],count)
assert found==set(case_by_id)
print('CycleScope 500 case IDs, ordinals, geometry, active.max min/median/max, per-case clocks; unchanged license',digest(license))
print('planned artifacts',len(planned),'new assets/indexes',len(assets),'changed R03 articles',len(changed),'local link resolutions',local_links)
