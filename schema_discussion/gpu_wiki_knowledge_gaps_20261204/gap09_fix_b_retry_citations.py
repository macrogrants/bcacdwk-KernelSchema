"""Use the fixed-commit API when GitHub's HTML view timed out. Keep the reason for the alternate route."""
import csv, hashlib, json
from pathlib import Path
from urllib.request import Request, urlopen
D=Path(__file__).resolve().parent
p=D/'gap09_final_citations.tsv'
with p.open() as f:
    rd=csv.DictReader(f,delimiter='\t');rows=list(rd);keys=rd.fieldnames
for r in rows:
    if r['status']=='200':continue
    u=r['public_url']
    if not u.startswith('https://github.com/') or '/commit/' not in u:continue
    repo,rev=u.removeprefix('https://github.com/').split('/commit/')
    api='https://api.github.com/repos/'+repo+'/commits/'+rev
    req=Request(api,headers={'User-Agent':'GPU Wiki source check'})
    for attempt in range(3):
        try:
            with urlopen(req,timeout=15) as response:
                raw=response.read();assert response.status==200
                assert json.loads(raw)['sha']==rev
                r.update(status='200',resolved=response.geturl(),observation='fixed commit verified via API after HTML timeout',response_sha256=hashlib.sha256(raw).hexdigest())
                break
        except OSError:
            if attempt==2:raise
with p.open('w') as f:
    w=csv.DictWriter(f,fieldnames=keys,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
assert len(rows)==50 and all(r['status']=='200' and r['observation']!='fragment unseen' for r in rows)
print('50/50 public reference URLs and fragments; 35 documents')
