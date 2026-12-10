"""Independent R16 residual pass. The original R16 ledgers are immutable input."""
from r16_b_common import D,W,POOL,LIVE,hash_text,records,dump,roots,url,lines,origin
from r16_b_release import READ,ROLE,UNK,OUT,OPEN
from r16_b_workdb import DB
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
import ast,html,bisect,csv,fcntl,gzip,hashlib,json,os,re,sqlite3,subprocess,tempfile
BDB=Path(tempfile.gettempdir())/('kernel-wiki-r16-b2-'+str(os.getuid())+'.sqlite')
def sql():
    c=sqlite3.connect(BDB);c.row_factory=sqlite3.Row;return c
def patch(page,sections):
    """Replace only our bounded regions, under the same flock as the other author."""
    with (D/'r16_b2_publish.lock').open('a+') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        target=W/page;raw=target.read_text()
        for anchor,body in sections:
            delim=f'<!-- end {anchor} -->';head='<a id="'+anchor+'"></a>'
            block=(head+'\n\n'+body.strip()+'\n\n'+delim) if body is not None else ''
            if head in raw:
                if delim not in raw:raise ValueError((page,anchor,'unexpected pre-existing anchor'))
                lo=raw.index(head);hi=raw.index(delim,lo)+len(delim)
                raw=raw[:lo]+block+raw[hi:]
            elif body is not None:raw=raw.rstrip()+'\n\n'+block+'\n'
        fd,name=tempfile.mkstemp(dir=target.parent,prefix='.'+target.name+'.')
        try:
            with os.fdopen(fd,'w') as o:o.write(raw)
            os.chmod(name,0o644);os.replace(name,target)
        finally:
            if os.path.exists(name):os.unlink(name)
def packed(vals):
    a=[]
    for n in sorted(set(map(int,vals))):
        if a and a[-1][-1]+1==n:a[-1][1]=n
        else:a.append([n,n])
    return ','.join(str(x) if x==y else f'{x}-{y}' for x,y in a)
def setup():
    c=sql();c.execute('PRAGMA journal_mode=OFF');c.execute('PRAGMA synchronous=OFF')
    c.execute('ATTACH DATABASE ? AS before',(str(DB),))
    c.execute('DROP TABLE IF EXISTS corpus')
    c.execute('CREATE TABLE corpus(i INTEGER PRIMARY KEY,repo,path,blob,lo,hi,revision,pos,tab,kind,phrase,scope,topic,task,status,primary_page,proof)')
    ct=0;buf=[]
    for r in records('r16_b_h1.tsv.gz'):
        if r['status']!=UNK or r['repo'].split('/')[-1] not in ('cutlass','cccl'):continue
        buf.append((r['member'],r['repo'],r['path'],r['blob'],r['line'],r['source_revision'],r['physical'],r['input_table']))
        if len(buf)>=8000:c.executemany('INSERT INTO corpus(i,repo,path,blob,lo,revision,pos,tab) VALUES(?,?,?,?,?,?,?,?)',buf);ct+=len(buf);buf=[]
    c.executemany('INSERT INTO corpus(i,repo,path,blob,lo,revision,pos,tab) VALUES(?,?,?,?,?,?,?,?)',buf);ct+=len(buf)
    c.execute("UPDATE corpus SET (hi,kind,phrase,scope,topic)=(SELECT e,kind,phrase,scope,concept FROM before.items WHERE before.items.i=corpus.i)")
    c.execute('CREATE INDEX corpus_file ON corpus(repo,path,blob)');c.execute('CREATE INDEX corpus_match ON corpus(blob,lo)')
    c.commit();assert ct==206250,ct
    baseline=['r16_b_h1.tsv.gz','r16_b_old_dispositions.tsv.gz','r16_b_payload_dispositions.tsv.gz','r16_b_source_tasks.tsv.gz','r16_b_balance.tsv','r16_b_programming_projection.tsv.gz','r16_b_selector_balances.tsv','r16_b_publication.tsv','r16_b.md']
    dump('r16_b2_frozen_baseline.tsv','file sha256',[(k,hashlib.sha256((D/k).read_bytes()).hexdigest()) for k in baseline])
    print(ct,'sources',c.execute('select count(*) from (select distinct repo,path,blob from corpus)').fetchone()[0]);c.close()
if __name__=='__main__':setup()
