"""R16 reviewer-directed publication. Serialize page changes with the other publisher."""
import csv,gzip,hashlib,os,re,subprocess,tempfile,fcntl,json
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
D=Path(__file__).resolve().parent
W=D.parents[1]/'gpu_wiki'
LIVE=Path.home()/'atrex-kernel-agent'
OLD='ebce3d754c46287d8008352c0a012b12f4f0651c'
BASE='e09aea9a1c888171d188559398e9d9ebe5b9eadf'
POOL=Path.home()/'gpu_wiki_collect_20261203/h1/aka'/BASE
READ='正文已有具名结论';ROLE='② 已证实仅来源角色';OUT='原范围排除';UNK='③ 证据未定'
def rows(f):
    with (gzip.open if f.endswith('.gz') else open)(D/f,'rt',newline='') as s:yield from csv.DictReader(s,delimiter='\t')
def save(file,columns,records):
    dest=D/file
    fd,tmp=tempfile.mkstemp(dir=D,prefix='.'+dest.name+'.');os.close(fd)
    try:
        with (gzip.open if file.endswith('.gz') else open)(tmp,'wt',newline='') as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(columns.split());w.writerows(records)
        os.chmod(tmp,0o644);os.replace(tmp,dest)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def digest(s):return hashlib.sha256(s if isinstance(s,bytes) else s.encode()).hexdigest()
@lru_cache(None)
def original(repo,ver,path):
    root=LIVE if repo in ('.','@old') else POOL/repo
    bl=subprocess.check_output(['git','-C',root,'rev-parse',ver+':'+path],text=True).strip()
    data=subprocess.check_output(['git','-C',root,'cat-file','blob',bl]);assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==bl
    return bl,data.decode(errors='replace').splitlines()
def wiki_section(page,anch,title,text):
    dest=W/page
    assert dest.exists() and dest.is_file(),dest
    block='<a id="'+anch+'"></a>\n\n## '+title+'\n\n'+text.strip()+'\n'
    tail='<!-- end '+anch+' -->'
    if any(s in text for s in ('r16_scope','r16_a2','/tmp/')):raise RuntimeError(page)
    with (D/'r16_b2_publish.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX);old=dest.read_text()
        marker='<a id="'+anch+'"></a>';segments=old.partition(marker)
        if segments[1]:
            prefix,left=segments[0],segments[2];assert tail in left,(page,anch)
            new=prefix+block+'\n'+tail+left.split(tail,1)[1]
        else:new=old.rstrip()+'\n\n'+block+'\n'+tail+'\n'
        if new==old:return page+'#'+anch
        fd,tmp=tempfile.mkstemp(dir=dest.parent,prefix='.'+dest.name+'.')
        try:
            with os.fdopen(fd,'w') as f:f.write(new)
            os.chmod(tmp,dest.stat().st_mode & 0o777);os.replace(tmp,dest)
        finally:
            if os.path.exists(tmp):os.unlink(tmp)
    return page+'#'+anch
locks={r['repo']:r for r in rows('r15_b_release_locked_repos.tsv')}
urls={r['path']:r['url'].removesuffix('.git').rstrip('/') for r in rows('r03_a_locks.tsv')};urls['@old']=urls['.']='https://github.com/alibaba/atrex-kernel-agent'
def ref(repo,commit,path,a,b=None):
    u=urls[repo]+'/blob/'+commit+'/'+path
    if path.lower().endswith('.md'):u+='?plain=1'
    return u+('#L'+str(a)+('-L'+str(b) if b and b!=a else '') if a else '')
def tag(s):return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')

def withdraw_own_section(page,anch):
    dst=W/page;marker='<a id="'+anch+'"></a>';end='<!-- end '+anch+' -->'
    with (D/'r16_b2_publish.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX);s=dst.read_text()
        if marker not in s:return
        assert end in s.partition(marker)[2]
        l,_,r=s.partition(marker);dst.write_text(l.rstrip()+'\n'+r.split(end,1)[1])
def delegated_old():
    names=['r16_a2_old_B_handoff.tsv.gz','r16_a2_old_B_handoff2.tsv.gz','r16_a2_old_B_handoff3.tsv.gz']
    return {int(r['r13_line']) for name in names if (D/name).exists() for r in rows(name)}
