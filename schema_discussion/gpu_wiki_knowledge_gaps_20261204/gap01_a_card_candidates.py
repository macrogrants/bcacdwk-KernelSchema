"""Read bounded display/measurement formats for missing SKU leads, preserving fixed commit."""
import csv, concurrent.futures, subprocess
from pathlib import Path
d=Path(__file__).resolve().parent
mounts=list(csv.DictReader((d/'gap01_a_mounts.tsv').open(),delimiter='\t'))
unique = {x['pin']:x for x in reversed(mounts)}
pattern=r'(Tesla[ -]+(V100|P100|T4)|NVIDIA[ -]+(L4|L40S|A40|A30|A10G|A6000|V100|A800|A100[- ](PCI[eE]|SXM4[- ]40GB))([^a-zA-Z0-9_]|$)|GeForce[ -]+RTX[ -]+(3090|2080|3060|4080|4070)|Instinct[ -]+(MI250X|MI325X|MI350X|MI210)|H100[ -]+NVL|Quadro[ -]+RTX[ -]+[56]000)'
ext=['*.md','*.csv','*.tsv','*.rst','*.txt','*.ipynb','*.yaml','*.yml','*.json','*.log']
def scan(m):
    repo=Path(m['read_from']).expanduser()
    command=['git','-C',str(repo),'grep','--threads=2','-IniE',pattern,m['pin'],'--',*ext]
    proc=subprocess.Popen(command,stdout=subprocess.PIPE)
    lines=[]
    for raw in proc.stdout:
        text=raw.decode(errors='replace')
        try:
            path,n,msg=text.split(':',1)[1].split(':',2)
        except ValueError: continue
        lines.append((m['mount'],m['pin'],path,n,msg.strip()[:330]))
    proc.wait()
    return lines
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    with (d/'gap01_a_card_leads.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['mount','pin','path','line','bounded_hit'])
        for rows in pool.map(scan,unique.values()):
            w.writerows(rows)
