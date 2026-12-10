"""Build temporary source search database. The release ledgers retain the stable IDs and complete source addresses."""
from pathlib import Path
import csv,gzip,sqlite3,tempfile,os
D=Path(__file__).resolve().parent
DB=Path(tempfile.gettempdir())/('kernel-wiki-r16-b-'+str(os.getuid())+'.sqlite')
def records(f):
    f=D/f
    with (gzip.open(f,'rt') if f.suffix=='.gz' else f.open()) as inp:yield from csv.DictReader(inp,delimiter='\t')
def run():
    c=sqlite3.connect(DB);c.execute('PRAGMA journal_mode=OFF');c.execute('PRAGMA synchronous=OFF');c.execute('DROP TABLE IF EXISTS items')
    c.execute('CREATE TABLE items(i INTEGER PRIMARY KEY,repo,path,blob,n INTEGER,e INTEGER,kind,phrase,axis,scope,op,base,concept,tab,pos INTEGER,prev)')
    rows=[]
    for r,z in zip(records('r15_b_members.tsv.gz'),records('r15_b_release_members.tsv.gz'),strict=True):
        assert r['member']==z['member'];rows.append((int(r['member']),r['repo'],r['path'],r['blob'],r['line'],r['end'],r['kind'],r['normalized'],z['editorial_state'],r['scope'],r['op'],z['real_primary'],z['source_feature'],r['input'],r['physical'],z['reason']))
        if len(rows)==10000:c.executemany('INSERT INTO items VALUES('+','.join('?'*16)+')',rows);rows=[]
    c.executemany('INSERT INTO items VALUES('+','.join('?'*16)+')',rows);c.execute('CREATE INDEX coords ON items(blob,n,kind,phrase,scope)');c.execute('CREATE INDEX subjects ON items(axis,kind)');c.commit();c.close()
if __name__=='__main__':run()
