"""Validate a content-addressed rendered snapshot and the frozen source paths it actually cites."""
from r16_b2_core import *
from r15_b_links import render
from r03_b_source import Objects
from urllib.parse import urlsplit,unquote
from concurrent.futures import ProcessPoolExecutor
from posixpath import normpath,join,dirname
import pickle,sys
cache=Path('/tmp/kernel-wiki-r16-b2-render');cache.mkdir(exist_ok=True)
def rendered(it):
    n,p=it;content=p.read_bytes();sha=hashlib.sha256(content).hexdigest();dest=cache/(sha+'.pkl')
    if dest.is_file():
        info=pickle.loads(dest.read_bytes())
        if info[0]==n:return info
    data=render((n,p))
    assert data[-1][-1]==sha,(p,'changed during rendering')
    with tempfile.NamedTemporaryFile(dir=cache,delete=False) as f:pickle.dump(data,f);tmp=f.name
    os.replace(tmp,dest);return data
def verify():
    files=sorted((str(p.relative_to(W)),p) for p in W.rglob('*.md'));owned=lambda k:k=='README.md' or k.startswith(('programming/','profile/'))
    ids={};route={};manifest=[];issues=[];ext=defaultdict(set);ledger_issues=[];candidates=[]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for n,ip,dup,href,info in pool.map(rendered,files):
            ids[n]=ip;route[n]=href;manifest.append(info)
            issues.extend((n,'duplicate',v) for v in dup)
    graph=defaultdict(set)
    for n,href in route.items():
        for t in set(href):
            u=urlsplit(t)
            if u.netloc or u.scheme:
                if owned(n):ext[t].add(n)
                continue
            k=normpath(join(dirname(n),unquote(u.path))) if u.path else n
            if k not in ids or u.fragment and unquote(u.fragment) not in ids[k]:issues.append((n,'internal link',t))
            else:graph[n].add(k)
    seen={'README.md'};stack=list(seen)
    while stack:
        for k in graph[stack.pop()]-seen:seen.add(k);stack.append(k)
    for k in set(ids)-seen:issues.append((k,'unreachable',''))
    for r in records('r13_b_anchors.tsv'):
        if r['anchor'] not in ids.get(r['page'],set()):issues.append((r['page'],'R13 anchor absent',r['anchor']))
    fields=[('r16_b2_H1_combined.tsv.gz','member','reader_primary'),('r16_b2_R11_status.tsv.gz','physical','primary'),('r16_b2_old_combined.tsv.gz','r13_line','primary'),('r16_a2_profile_signed.tsv.gz','physical','primary'),('r16_b2_scope_facts.tsv','fact','primary'),('r16_a2_scope_facts.tsv','fact','primary')]
    fields.extend([('r16_b2_full_programming.tsv.gz','physical','primary'),('r16_b2_full_profile.tsv.gz','physical','primary'),('r16_b2_old_A_handoff.tsv.gz','r13_line','primary'),('r16_b2_old_A_handoff2.tsv.gz','r13_line','primary'),('r16_b2_old_A_handoff3.tsv.gz','r13_line','primary'),('r16_b2_client_A_native.tsv.gz','member','primary'),('r16_b2_client_A_R11.tsv.gz','physical','primary'),('r16_b2_docs_A_native.tsv.gz','member','primary'),('r16_b2_docs_A_R11.tsv.gz','physical','primary'),('r16_b2_author_counterexamples.tsv','case','formal_primary')])
    cache_refs={};checked=Counter()
    def check(k):
        if k not in cache_refs:
            p,_,a=k.partition('#');cache_refs[k]=p in ids and (not a or a in ids[p])
        return cache_refs[k]
    for f,identifier,col in fields:
        if not (D/f).exists():continue
        for r in records(f):
            for k in {k.strip() for k in r[col].split('|')}:
                if not k:continue
                if '.md' not in k:continue
                checked[f]+=1
                if not check(k):ledger_issues.append((f,r[identifier],k))
    signed={r['fact']:r for f in ('r16_b2_scope_facts.tsv','r16_a2_scope_facts.tsv') for r in records(f)}
    scope=list(records('r16_scope_arbiter_candidates.tsv'))
    for r in scope:
        f=r['candidate'];v=signed.get(f,{});p=v.get('primary','');candidates.append((r['review'],f,r['decision'],p,v.get('published_answer') or v.get('disposition',''),int(check(p)) if p else '',r['R17_check_and_R18_counterexample']))
    dump('r16_b2_publication.tsv','path bytes lines rendered_ids rendered_links sha256',manifest)
    dump('r16_b2_link_issues.tsv','page issue target',sorted(set(issues)))
    dump('r16_b2_ledger_anchor_issues.tsv.gz','ledger id target',ledger_issues)
    dump('r16_b2_candidate_publication.tsv','review candidate arbitration primary answer_or_scope valid_anchor counterexample',candidates)
    dump('r16_b2_ledger_checks.tsv','ledger nonempty_primary_references',sorted(checked.items()))
    dump('r16_b2_rendered_external.tsv.gz','url pages',((k,' | '.join(sorted(v))) for k,v in sorted(ext.items())))
    print('pages',len(ids),'reachable',len(seen),'links',len(issues),'ledger',len(ledger_issues),'candidates',len(candidates),len(signed),'external',len(ext),flush=True)
@lru_cache(None)
def paths(root,rev):
    if subprocess.run(['git','-C',root,'cat-file','-e',rev+'^{tree}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:return {}
    data=subprocess.check_output(['git','-C',root,'ls-tree','-rz','-t',rev]);res={}
    for z in data.split(b'\0'):
        if not z:continue
        lhs,rhs=z.split(b'\t',1);m,t,oid=lhs.decode().split();res[rhs.decode('utf-8','surrogateescape')]=(t,oid)
    return res
@lru_cache(None)
def objs(root):return Objects(root)
@lru_cache(None)
def length(root,oid):return len(objs(root).read(oid).splitlines())
def origins():
    loc=defaultdict(list)
    for repo,rev in roots().items():loc[origin(repo).rstrip('/').replace('git@github.com:','https://github.com/').lower()].append((rev,POOL/repo))
    loc['https://github.com/alibaba/atrex-kernel-agent'].append(('ebce3d754c46287d8008352c0a012b12f4f0651c',LIVE))
    public={r['url']:r for r in records('r16_b2_fixed_public_replies.tsv') if r['outcome']=='固定公开原文已读取'} if (D/'r16_b2_fixed_public_replies.tsv').exists() else {}
    report=[];errors=[];fsbase=Path.home()/'gpu_wiki_collect_20261203/h3'
    for r in records('r16_b2_rendered_external.tsv.gz'):
        t=r['url'];u=urlsplit(t);state='外部手册、发行或项目链接';oid=lines0=valid=''
        if u.netloc=='github.com':
            m=re.fullmatch(r'/([^/]+)/([^/]+)/+(blob|tree)/+([a-f0-9]{40})(?:/(.*))?',unquote(u.path))
            if m:
                org,repo,kind,commit,p=m.groups();p=p or '';lookup=sorted(loc.get('https://github.com/'+org.lower()+'/'+repo.lower(),[]),key=lambda v:v[0]!=commit);lm=re.fullmatch(r'L(\d+)(?:-L(\d+))?',u.fragment);lo=int(lm[1]) if lm else 0;hi=int(lm[2] or lo) if lm else 0;state='缺本地固定对象'
                for _,root in lookup:
                    tree=paths(root,commit);entry=tree.get(p) if p else ('tree',commit) if tree else None
                    if not entry:continue
                    typ,oid=entry;lines0=length(root,oid) if typ=='blob' and lm else '';state='固定 Git 对象';break
                else:
                    for rt in (fsbase/org/repo/commit,fsbase/org.lower()/repo.lower()/commit):
                        fp=rt/p
                        if fp.is_file():
                            buf=fp.read_bytes();oid=hashlib.sha256(buf).hexdigest();lines0=len(buf.splitlines());state='固定作者采集件';break
                        if fp.is_dir():state='固定作者采集目录';break
                if state=='缺本地固定对象' and t in public:
                    saved=public[t];fp=Path('/tmp/kernel-wiki-r16-b2-public')/hash_text(saved['raw'])
                    if fp.exists():buf=fp.read_bytes()
                    else:
                        import tarfile
                        with tarfile.open(D/'r16_b2_public_source_objects.tar.gz') as obj:buf=obj.extractfile(saved['sha256']).read()
                    assert hashlib.sha256(buf).hexdigest()==saved['sha256'];oid=saved['git_blob'];lines0=len(buf.splitlines());state='固定公开版本已复取'
                if lm and isinstance(lines0,int) and not (1<=lo<=hi<=lines0):errors.append((t,r['pages'],'interval',lo,hi,lines0));state='原链接行界越界'
                elif lm and isinstance(lines0,int):valid=f'{lo}-{hi}'
                if '//blob/' in u.path:errors.append((t,r['pages'],'double slash','','',''))
        report.append((t,state,oid,lines0,valid,r['pages']))
    dump('r16_b2_origin_checks.tsv.gz','url verification object_id source_lines validated_range pages',report)
    dump('r16_b2_origin_issues.tsv','url pages error first last source_lines',errors)
    print('source',Counter(r[1] for r in report),'fix',len(errors),flush=True)
if __name__=='__main__':
    if len(sys.argv)==1 or 'render' in sys.argv:verify()
    if len(sys.argv)==1 or 'origins' in sys.argv:origins()
