from r16_a2_core import *
import sqlite3
DB=Path('/tmp')/('kernel-wiki-r16-a2-'+str(os.getuid())+'.sqlite')
def run():
    db=sqlite3.connect(DB,uri=True);db.execute('PRAGMA journal_mode=OFF');db.execute('PRAGMA synchronous=OFF')
    db.executescript('DROP TABLE IF EXISTS h;DROP TABLE IF EXISTS old; CREATE TABLE h(i INTEGER PRIMARY KEY,repo,path,blob,lo,hi,revision,tab,pos,kind,phrase,scope,concept,original,primary_page);CREATE TABLE old(i INTEGER PRIMARY KEY,path,blob,lo INTEGER,hi INTEGER,digest,shape,heading,section INTEGER,fence_start INTEGER,fence_end INTEGER,table_start INTEGER,table_end INTEGER,primary_page,source_text)')
    db.execute("ATTACH DATABASE ? AS before",('file:/tmp/kernel-wiki-r16-b-1000.sqlite?mode=ro',))
    orig={r['member']:r for r in rows('r16_b_h1.tsv.gz') if r['status']==UNK and r['repo'].split('/')[-1] not in ('cutlass','cccl')}
    assert len(orig)==79399
    db.executemany('insert into h(i,repo,path,blob,lo,revision,tab,pos,original,primary_page) values(?,?,?,?,?,?,?,?,?,?)',[(i,r['repo'],r['path'],r['blob'],int(re.search('[0-9]+',r['line'])[0]),r['source_revision'],r['input_table'],r['physical'],r['decision'],r['reader_primary']) for i,r in orig.items()])
    db.execute('UPDATE h SET (hi,kind,phrase,scope,concept)=(select e,kind,phrase,scope,concept from before.items where i=h.i)')
    db.execute('CREATE INDEX h_blob ON h(blob,lo)');db.execute('CREATE INDEX h_path ON h(repo,path)');db.execute('CREATE INDEX h_kind ON h(kind)')
    old=list(rows('r16_scope_max2_old_tasks.tsv.gz'));o=[]
    for r in old:
        b,ls=original('@old',OLD,r['path']);lo,hi=int(r['start']),int(r['end']);s='\n'.join(ls[lo-1:hi]);assert digest(s)==r['source_sha256'] and b==r['blob']
        o.append((r['r13_id'],r['path'],b,lo,hi,r['source_sha256'],r['input_shape'],r['heading_path'],int(r['heading_line'] or 0),int(r['fence_start'] or 0),int(r['fence_end'] or 0),int(r['table_head'] or 0),int(r['table_end'] or 0),r['admissible_parents'],s))
    assert len(o)==10029;db.executemany('insert into old values('+','.join('?'*15)+')',o);db.execute('CREATE INDEX old_path ON old(path,lo)');db.commit()
    print('H1',len(orig),'old',len(o),'source_types',db.execute('select kind,count(*) from h group by kind order by count(*) desc limit 10').fetchall())
if __name__=='__main__':run()
