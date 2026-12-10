"""Install completed A pages after checking each live file against known A content."""
from r17_a_edit import D,W,Path,baseline,digest,rows
import os,sys
src=Path(sys.argv[1]);stage={str(p.relative_to(src)):p for p in src.rglob('*.md')}
old=baseline();prior={r['page']:r['sha256'] for r in rows('r17_a_section_pages.tsv')} if (D/'r17_a_section_pages.tsv').exists() else {}
assert set(old)<=set(stage) and all(p.split('/')[0] in ('hardware','microbench') for p in stage)
for n,f in stage.items():
    live=W/n
    if live.exists():
        valid={digest(f.read_bytes()),prior.get(n),digest(old[n].encode()) if n in old else None}
        assert digest(live.read_bytes()) in valid,n
for n,f in stage.items():
    live=W/n
    if live.exists() and live.read_bytes()==f.read_bytes():continue
    temp=live.parent/('.'+live.name+'.r17-a');temp.write_bytes(f.read_bytes());os.replace(temp,live)
print(len(stage),'pages ready')
