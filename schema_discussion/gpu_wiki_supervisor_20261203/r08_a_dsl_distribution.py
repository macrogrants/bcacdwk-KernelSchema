"""Validate the actual installed DSL frontend and compiler against wheels and official PyPI hashes."""
import csv
import hashlib
import html.parser
import importlib.metadata
import io
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import urllib.request
import urllib.parse
import zipfile
DISC=Path(__file__).resolve().parent
op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def fetch(u):
    with op.open(u,timeout=45) as r:return r.read()
class Links(html.parser.HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,t,a):
        if t=='a':self.links.append(dict(a).get('href',''))
def match(pkg):
    dist=importlib.metadata.distribution(pkg);ver=dist.version
    official='https://pypi.org/pypi/'+pkg+'/'+ver+'/json'
    j=json.loads(fetch(official)); wheels=j['urls']
    chosen=next(x for x in wheels if x['filename'].endswith('py3-none-any.whl') or ('cp312-cp312-' in x['filename'] and 'x86_64' in x['filename']))
    index=os.environ.get('PIP_INDEX_URL','https://pypi.org/simple').rstrip('/')+'/'+pkg+'/'
    links=Links();links.feed(fetch(index).decode())
    uri=next(urllib.parse.urljoin(index,u) for u in links.links if urllib.parse.urlsplit(u).path.endswith(chosen['filename']))
    wheel=fetch(uri);digest=hashlib.sha256(wheel).hexdigest();assert digest==chosen['digests']['sha256']
    checked={}
    with zipfile.ZipFile(io.BytesIO(wheel)) as z:
        for n in z.namelist():
            if n.endswith('/') or '.dist-info/' in n or n.endswith('.pth'):continue
            local=dist.locate_file(n)
            if local.is_file():checked[n]=(hashlib.sha256(z.read(n)).hexdigest(),hashlib.sha256(local.read_bytes()).hexdigest())
        member_count=len(z.namelist())
    return [pkg,ver,official,chosen['filename'],len(wheel),digest,member_count],checked
with ThreadPoolExecutor() as pool:
    items=list(pool.map(match,('nvidia-cutlass-dsl','nvidia-cutlass-dsl-libs-base','nvidia-cutlass-dsl-libs-cu13')))
rows=[]
for desc,checked in items:
    differences={};proofs=[]
    for n,(wheelhash,installed) in checked.items():
        if wheelhash!=installed:
            owners=[d[0] for d,m in items if m.get(n,('', ''))[0]==installed]
            assert owners,n
            differences[n]='|'.join(owners)
        if n.endswith('cute/nvgpu/tcgen05/mma.py') or ('lib/' in n and '.so' in n and 'cuda' in n):proofs.append(n+'@'+installed)
    rows.append(desc+[len(checked),' | '.join(k+' matches '+v for k,v in differences.items()),' | '.join(proofs),'wheel SHA256 from official PyPI; installed overlapping files resolved against both wheels'])
with (DISC/'r08_a_dsl_distribution.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['package','version','official_metadata','wheel','bytes','verified_official_sha256','archive_member_count','checked_installed_members','overlaid_files','selected_installed_members','retention']);w.writerows(rows)
