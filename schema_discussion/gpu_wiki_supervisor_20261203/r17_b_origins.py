"""Revalidate the fixed sources behind all original B citations and reconstruct each cited line span once per blob."""
from r17_b_compact import *
from r16_b2_publication_check import paths,objs,roots,origin,POOL,LIVE
from urllib.parse import urlsplit,unquote
import io,tarfile
def raw_blob(root,oid):
    pipe=objs(root).p
    pipe.stdin.write(oid.encode()+b'\n');pipe.stdin.flush()
    header=pipe.stdout.readline().split()
    assert header[:2]==[oid.encode(),b'blob']
    result=pipe.stdout.read(int(header[2]));assert pipe.stdout.read(1)==b'\n'
    return result
def run():
    srcs={r['url']:r for r in tab(D/'r16_b2_origin_checks.tsv.gz')}
    cur={r['url'] for r in tab(D/'r17_b_published_origins.tsv.gz')}
    all_urls=set(srcs)|cur
    loc=defaultdict(list)
    for repo,rev in roots().items():loc[origin(repo).rstrip('/').replace('git@github.com:','https://github.com/').lower()].append((rev,POOL/repo))
    loc['https://github.com/alibaba/atrex-kernel-agent'].append(('ebce3d754c46287d8008352c0a012b12f4f0651c',LIVE))
    manifests=defaultdict(list);plain=[]
    for url in all_urls:
        u=urlsplit(url);m=re.fullmatch(r'/([^/]+)/([^/]+)/+(blob|tree)/+([a-f0-9]{40})(?:/(.*))?',unquote(u.path)) if u.netloc=='github.com' else None
        if m:
            org,repo,kind,commit,path=m.groups();manifests[(org,repo,commit,path or '')].append(url)
        else:plain.append((url, '手册、发行或项目的具名入口','','','','',int(url in cur)))
    package={};public={r['url']:r for r in tab(D/'r16_b2_fixed_public_replies.tsv') if r['outcome']=='固定公开原文已读取'}
    with tarfile.open(D/'r16_b2_public_source_objects.tar.gz') as ff:
        for mm in ff:
            if mm.isfile():package[mm.name]=ff.extractfile(mm).read()
    issues=[];states=Counter()
    def targets():
        for row in plain:states[row[1]]+=1;yield row
        for (org,repo,rev,path0),urls in sorted(manifests.items()):
            found='';oid='';data=None;lines=None
            roots_=sorted(loc.get('https://github.com/'+org.lower()+'/'+repo.lower(),[]),key=lambda v:v[0]!=rev)
            for _,root in roots_:
                tree=paths(root,rev);ent=tree.get(path0) if path0 else ('tree',rev) if tree else None
                if not ent:continue
                typ,oid=ent;found='固定 Git 对象'
                if typ=='blob' and any(re.fullmatch(r'L\d+(?:-L\d+)?',urlsplit(u).fragment) for u in urls):data=raw_blob(root,oid)
                break
            if not found:
                for rt in [Path.home()/'gpu_wiki_collect_20261203/h3'/org/repo/rev,Path.home()/'gpu_wiki_collect_20261203/h3'/org.lower()/repo.lower()/rev]:
                    p=rt/path0
                    if p.is_file():data=p.read_bytes();oid=hashlib.sha256(data).hexdigest();found='固定作者采集件';break
                    if p.is_dir():found='固定作者采集目录';break
            if not found:
                pp=next((public[u] for u in urls if u in public),None)
                if pp:
                    data=package[pp['sha256']];oid=pp['git_blob'];assert hashlib.sha256(data).hexdigest()==pp['sha256'];found='固定公开版本已复取'
            if data is not None:lines=data.splitlines()
            for u in urls:
                span_hash='';lo=hi='';fragment=urlsplit(u).fragment;m=re.fullmatch(r'L(\d+)(?:-L(\d+))?',fragment)
                if m:
                    lo=int(m[1]);hi=int(m[2] or lo)
                    if lines is None or not 1<=lo<=hi<=len(lines):issues.append((u,'行界',oid))
                    else:span_hash=hashlib.sha256(b'\n'.join(lines[lo-1:hi])).hexdigest()
                if not found:issues.append((u,'固定对象缺失',oid))
                if u in srcs and srcs[u]['object_id'] and oid!=srcs[u]['object_id']:issues.append((u,'对象变化',oid))
                states[found]+=1;yield(u,found,oid,lo,hi,span_hash,int(u in cur))
    write('source_recheck.tsv.gz','url proof object_id first last original_interval_sha256 visible_in_final',targets())
    write('source_recheck_issues.tsv','url issue object',issues)
    write('source_classes.tsv','evidence_kind unique_urls',sorted(states.items()))
    print('rechecked',len(all_urls),'visible',len(cur),'issues',len(issues),states,flush=True)
if __name__=='__main__':run()
