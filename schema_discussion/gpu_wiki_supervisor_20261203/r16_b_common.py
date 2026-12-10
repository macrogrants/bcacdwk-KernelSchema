from r16_b_workdb import DB,D,records
from r16_b_publish import W,stable,rev,old
from r03_b_source import Objects,POOL,LIVE,valid_license
import csv,gzip,hashlib,os,re,sqlite3,subprocess,tempfile
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
pools={}
@lru_cache(256)
def lines(repo,bl):
    if repo not in pools:pools[repo]=Objects(POOL/repo)
    return pools[repo].read(bl).splitlines()
def hash_text(t):return hashlib.sha256(t.encode()).hexdigest()
def dump(name,fields,rows):
    fd,tmp=tempfile.mkstemp(prefix='.'+name+'.',dir=D);os.close(fd)
    try:
        with (gzip.open(tmp,'wt') if name.endswith('.gz') else open(tmp,'w')) as out:
            w=csv.writer(out,delimiter='\t',lineterminator='\n')
            w.writerow(fields.split());w.writerows(rows)
        os.chmod(tmp,0o644);os.replace(tmp,D/name)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def append(page,tag,title,body):
    f=W/page;s=f.read_text();marker='<a id="'+tag+'"></a>'
    if marker in s:
        start=s.index(marker)
        end=s.find('\n<a id="',start+len(marker));end=len(s) if end<0 else end
        s=s[:start]+s[end:]
    f.write_text(s.rstrip()+'\n\n'+marker+'\n\n### '+title+'\n\n'+body.strip()+'\n')
def connect():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;return c
def roots():return {r['repo']:r['rev'] for r in records('r15_b_release_locked_repos.tsv')}
@lru_cache(None)
def origin(repo):return subprocess.check_output(['git','-C',str(POOL/repo),'remote','get-url','origin'],text=True).strip().removesuffix('.git')
def url(repo,commit,path,a,b):return f'{origin(repo)}/blob/{commit}/{path}#L{a}-L{b}'
