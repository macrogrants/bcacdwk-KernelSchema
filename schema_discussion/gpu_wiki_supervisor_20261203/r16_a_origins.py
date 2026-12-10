"""Re-resolve repository links against commits, including parent locks where available."""
from r16_a_measurements import *
from urllib.parse import urlsplit,unquote
from functools import lru_cache
from collections import Counter
work=Path.home()/'atrex-kernel-agent'
commits={}
for r in rows('r03_a_locks.tsv'):
    p=POOL/r['path'];commits[r['sha']]=p
commits['ebce3d754c46287d8008352c0a012b12f4f0651c']=work
pat=re.compile(r'\]\((https://github\.com/[^)\s]+)\)')
urls=defaultdict(set)
for f in list((W/'hardware').rglob('*.md'))+list((W/'microbench').rglob('*.md')):
    for u in set(pat.findall(f.read_text())) | set(re.findall(r'^\[[^\]]+\]:\s*(https://github\.com/[^\s]+)',f.read_text(),re.M)):urls[u].add(f.relative_to(W).as_posix())
@lru_cache(None)
def tree(r,c):
    content=g(r,'ls-tree','-r','-t','-z',c);return {p.decode():(v.split()[1].decode(),v.split()[2].decode()) for v,p in (x.split(b'\t',1) for x in content.split(b'\0') if x)}
files={};matches=[];bad=[]
@lru_cache(None)
def lines(r,oid):return len(g(r,'cat-file','blob',oid).splitlines())
for u,ss in sorted(urls.items()):
    a=urlsplit(u);parts=unquote(a.path).lstrip('/').split('/')
    if len(parts)<5 or parts[2] not in ('blob','tree'):
        matches.append((u,'项目或发布入口','','',len(ss)));continue
    org,repo,kind,c=parts[:4];p='/'.join(parts[4:]);root=commits.get(c)
    if root:
        tr=tree(root,c)
        if p not in tr:
            bad.append((u,p,str(root),next(iter(ss))));continue
        typ,oid=tr[p];loc=re.fullmatch(r'L(\d+)(?:-L(\d+))?',a.fragment)
        if loc and int(loc[2] or loc[1])>lines(root,oid):bad.append((u,'line offset',str(root),next(iter(ss))));continue
        matches.append((u,'固定 Git 对象及具名行',typ,oid,len(ss)));continue
    root=Path.home()/'gpu_wiki_collect_20261203/h3'/org/repo/c
    if (not (root/p).is_file() and (Path.home()/'gpu_wiki_collect_20261203/h3'/org.lower()/repo.lower()/c/p).is_file()): root=Path.home()/'gpu_wiki_collect_20261203/h3'/org.lower()/repo.lower()/c
    if (root/p).is_file():
        fp=root/p;matches.append((u,'固定作者归档内的原件','sha256',hashlib.sha256(fp.read_bytes()).hexdigest(),len(ss)))
    elif (root/p).is_dir():matches.append((u,'固定作者发布目录','','',len(ss)))
    else:matches.append((u,'作者固定链接，本地精简留存未含同路径','','',len(ss)))
out('r16_a_origin_checks.tsv.gz','url check kind hash pages',matches)
out('r16_a_origin_repairs.tsv','url failure git_repository example_page',bad)
print(Counter(x[1] for x in matches),'missing',len(bad))
for r in bad[:20]:print(r)
