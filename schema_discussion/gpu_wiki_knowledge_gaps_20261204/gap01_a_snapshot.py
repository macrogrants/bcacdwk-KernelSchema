"""Refresh fixed-tree bounds and previous publication fingerprints without changing checkouts."""
import csv
import hashlib
import os
import re
import subprocess
from collections import Counter
from pathlib import Path

home = Path.home()
dest = Path(__file__).resolve().parent
wiki = home / 'KernelSchema/gpu_wiki'
aka = home / 'atrex-kernel-agent'
old = home / 'gpu_wiki_collect_20261203'
old_caps = list((old / 'h1/aka').glob('*'))
old_objects = old / 'r03_a_tools/objects'

def git(repo, *args, allow_error=False):
    p = subprocess.run(['git','--no-optional-locks','-C',str(repo),*args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
    if p.returncode:
        if allow_error: return None
        raise ValueError((repo,args,p.returncode))
    return p.stdout

def save(name, fields, rows):
    with (dest / ('gap01_a_' + name + '.tsv')).open('w') as f:
        w = csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields)
        w.writerows(rows)

def sha(b):
    return hashlib.sha256(b).hexdigest()

previous = {r['path']:r for r in csv.DictReader((dest.parent / 'gpu_wiki_portable_entries_20261204/opt09_final_sha256.tsv').open(),delimiter='\t')}
wtfiles = {p.relative_to(wiki).as_posix():p for p in wiki.rglob('*') if p.is_file()}
wrev = git(wiki,'rev-parse','HEAD').decode().strip()
wtree = {}
for row in git(wiki, 'ls-tree','-rz',wrev,'--','.').split(b'\0'):
    if row:
        meta, name = row.split(b'\t',1)
        wtree[name.decode()] = meta.split()[-1].decode()
wrows = []
for name in sorted(set(wtfiles)|set(wtree)|set(previous)):
    blob = git(wiki,'cat-file','blob',wtree[name]) if name in wtree else b''
    digest = sha(blob)
    wtdigest = sha(wtfiles[name].read_bytes()) if name in wtfiles else ''
    before = previous.get(name,{}).get('sha256','')
    wrows.append((name,wtree.get(name,''),digest,wtdigest,before,'match' if wtdigest == digest == before else 'difference'))
save('wiki',['path','git_blob','commit_sha256','worktree_sha256','old_R09_sha256','status'],wrows)
root_rev = git(aka,'rev-parse','HEAD').decode().strip()
trees = []
known = set()
rows_by_mount={}
shards = []
def descend(mount, oid, parent, parent_rev, registration):
    primary = aka if mount == '.' else aka / mount
    choices = [primary,*[p / mount for p in old_caps],*sorted(old_objects.glob('*/'+oid))]
    root = None
    head = ''
    state = 'absent'
    if (primary/'.git').exists():
        head = (git(primary,'rev-parse','--verify','HEAD',allow_error=True) or b'').decode().strip()
        state = 'same' if head == oid else 'different' if head else 'unborn'
        if (git(primary,'status','--porcelain','--ignore-submodules=all','-uall',allow_error=True) or b'').strip():
            state += '+worktree-changes'
    for repo in choices:
        if not repo.is_dir(): continue
        if not (repo/'.git').exists() and not (repo/'objects').is_dir(): continue
        if git(repo,'cat-file','-e',oid+'^{tree}',allow_error=True) is not None:
            root = repo
            break
    if root is None: raise ValueError(('missing object',mount,oid))
    got = git(root,'ls-tree','-rz',oid)
    children = {}
    paths=[]
    lic=[]
    for raw in got.split(b'\0'):
        if not raw: continue
        meta,name=raw.split(b'\t',1)
        mode,typ,child_oid=meta.split()
        name=name.decode()
        if typ == b'commit':
            children[name]=child_oid.decode()
        else:
            paths.append(name)
            if '/' not in name and re.search('^(COPYING|LICENSE|LICENCE|NOTICE)',name,re.I): lic.append(name)
    cfg = git(root,'config','--blob',oid+':.gitmodules','--get-regexp',r'^submodule\..*\.path$',allow_error=True)
    declared = {line.split(' ',1)[1] for line in (cfg or b'').decode().splitlines()}
    trees.append([mount,oid,parent,parent_rev,registration,head,state,str(root).replace(str(home),'~'),len(paths),len(children),','.join(sorted(lic)),','.join(sorted(declared-children.keys()))])
    known.add(mount)
    rows_by_mount[mount]=oid
    for top,n in sorted(Counter(p.split('/')[0] if '/' in p else '.' for p in paths).items()):
        shards.append((mount,oid,top,n))
    for sub, rev in sorted(children.items()):
        descend(sub if mount=='.' else mount+'/'+sub,rev,mount,oid,'declared' if sub in declared else 'gitlink-without-declaration')
descend('.',root_rev,'','','primary')
save('mounts',['mount','pin','parent','parent_pin','registration','original_HEAD','worktree','read_from','blobs','child_locks','root_licence_files','declaration_without_gitlink'],trees)
save('shards',['mount','pin','native_top','blobs'],shards)
physical=set()
for base,ds,fs in os.walk(aka):
    if '.git' in ds or '.git' in fs:
        physical.add(str(Path(base).relative_to(aka)))
    ds[:]=[d for d in ds if d!='.git']
extra=[]
for m in sorted(physical-known):
    r=aka/m
    extra.append((m,(git(r,'rev-parse','HEAD',allow_error=True) or b'').decode().strip(),'worktree outside parent gitlink'))
save('unregistered',['physical_mount','actual_head','status'],extra)
print('Wiki',wrev,Counter(r[-1] for r in wrows),'AKA',root_rev,'mounts',len(trees),'unique',len(set(x[1] for x in trees)),'native positions',sum(r[8] for r in trees),'states',Counter(x[6] for x in trees),'unregistered nested git',len(extra),'bad declarations',[(r[0],r[-1]) for r in trees if r[-1]])
