"""Freeze direct R11 source scopes before further production; never subtract a new question merely by line intersection."""
from r16_a2_core import *
from r16_a2_r11_match import numbers
import sqlite3
from r16_a2_db import DB
RDB=DB.with_name(DB.stem+'-r11.sqlite')
def run():
    db=sqlite3.connect(RDB);db.execute('pragma journal_mode=off');db.execute('pragma synchronous=off')
    db.executescript('drop table if exists q;drop table if exists sources;create table q(t,p integer,repo,v,path,blob,locs,kind,subject,oldstate,primary key(t,p));create table sources(repo,path,v,blob,raw,primary key(repo,path));')
    # The original hearing froze 24,121 A selections and 2 cross selections. Use the immutable initial input, not a later shrinking exceptions file.
    raw=list(rows('r16_b2_R11_input.tsv.gz'));result=[]
    for r in raw:
        if r['owner']!='A':continue
        result.append((r['table'],r['physical'],r['repo'],r['revision'],r['path'],r['blob'],r['original_locations'],r['original_kind'],r['subject'] if 'subject' in r else r['exact_subject'],'frozen'))
    assert len(result)==24121
    db.executemany('insert into q values(?,?,?,?,?,?,?,?,?,?)',result);db.execute('create index qfile on q(repo,path)')
    existing=sqlite3.connect('file:'+str(DB)+'?mode=ro&immutable=1',uri=True)
    for repo,v,p,b in sorted({(r[2],r[3],r[4],r[5]) for r in result}):
        if len(b)!=40:continue
        z=existing.execute('select raw from sources where repo=? and path=? and blob=?',(repo,p,b)).fetchone()
        if z:content=z[0]
        else:
            actual,ls=original(repo,v,p);assert actual==b
            content='\n'.join(ls)
        db.execute('insert into sources values(?,?,?,?,?)',(repo,p,v,b,content))
    db.commit();print(len(result),'frozen source questions',db.execute('select count(*) from sources').fetchone()[0],'source documents')
if __name__=='__main__':run()
