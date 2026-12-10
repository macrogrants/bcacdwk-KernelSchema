from pathlib import Path
from bs4 import BeautifulSoup
import re,csv,hashlib
D=Path(__file__).resolve().parent
W=D.parents[1]/'gpu_wiki'
p=Path.home()/'gpu_wiki_collect_20261203/h1/arxiv/2512.02189v3/2512.02189v3.html'
s=BeautifulSoup(p.read_bytes(),'html.parser')
out=[]
for f in ['B200','H200']:
 p=W/'microbench/nvidia'/f/'instructions.md'
 body=p.read_text()
 for i,num in enumerate(range(2,11)):
    coord='S6.T7.2.'+str(num); tr=s.find(id=coord); cells=tr.find_all(['td','th']);expected=[c.get_text(' ',strip=True).split(' ')[0] for c in cells]
    lines=[l for l in body.splitlines() if l.startswith('|') and '#'+coord+')' in l]
    assert len(lines)==1,(f,num)
    vals=lines[0].split('|')[1:-1];prec,b,pct,h,speed=expected
    got=vals[0].split('</a>')[-1].strip()
    assert got==prec
    if f=='B200':
        assert vals[1].strip().startswith(b+' ') and vals[2].strip()==pct and vals[3].strip().startswith(h) and vals[4].strip()==(speed if speed=='New' else speed+'×')
    else:
        assert vals[1].strip().startswith(h) and vals[2].strip()==(speed if speed=='New' else speed+'×')
    assert 'N/A TFLOPS' not in lines[0] and '% %' not in lines[0] and '\\times' not in lines[0]
    if prec=='INT8':
        assert '3928.5 TOPS' in body and '3088.4' in body and '表 VII' in body
    out.append((f,coord,prec,'通过',hashlib.sha256(lines[0].encode()).hexdigest()))
with (D/'r18_a_paper_recheck.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('card','original_row','precision','verdict','formal_row_digest'));w.writerows(out)
print(len(out),'card rows')
