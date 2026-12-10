from r16_b_common import *
from urllib.parse import unquote,urlsplit
from concurrent.futures import ThreadPoolExecutor
import os
def pages():
    return [W/'README.md',*sorted((W/'programming').rglob('*.md')),*sorted((W/'profile').rglob('*.md'))]
def prep():
    aps=defaultdict(lambda:defaultdict(list))
    for r in records('r15_b_release_ath.tsv'):
        p,anchor=r['primary'].split('#');aps[p][anchor].append((r['uid'],r['grade'],r['stable_UID_alias'].split('#')[-1]))
    for pg,gs in aps.items():
        p=W/pg;s=p.read_text()
        if 'id="ath-source-keys"' in s:s=re.sub(r'\n<a id="ath-source-keys"></a>\s*<details>.*?</details>\s*', '\n\n',s,count=1,flags=re.S)
        s=re.sub(r'\[原键\]\(#keys-([a-f0-9]+)\)','',s)
        keys=[]
        for an,atoms in gs.items():
            m=re.search(r'<a id="'+re.escape(an)+r'"></a>',s);assert m,(pg,an)
            start=s.rfind('\n',0,m.start())+1;end=s.find('\n',m.end());end=len(s) if end<0 else end
            uidtag='keys-'+hash_text(an)[:12];mark='[原键](#'+uidtag+')'
            this=s[start:end]
            if this.strip().endswith('|'):s=s[:end-1]+' '+mark+' |'+s[end:]
            else:s=s[:end]+' '+mark+s[end:]
            keys.append('| <a id="'+uidtag+'"></a>[返回条件行](#'+an+') | '+ '、'.join('`'+uid+'`' for uid,_,_ in atoms)+' | '+ '、'.join(dict.fromkeys(grade for _,grade,_ in atoms))+' |')
        s=s.rstrip()+'\n\n<a id="ath-source-keys"></a>\n\n<details>\n<summary>ATH 原授权读者的逐项回查键</summary>\n\n在 athanor 提交 `4b36474c3b9525e96d13427d5a241792c306bb60` 下运行 `bash b300kb/tools/query.sh get <UID>`，逐个传入下列键，按原回执确认状态、条件与许可。\n\n| 正文 | UID | 证据类型 |\n|---|---|---|\n'+'\n'.join(keys)+'\n\n</details>\n';p.write_text(s)
    for p in pages():
        s=p.read_text();t=s.replace('github.com/NVIDIA/cutlass//blob/','github.com/NVIDIA/cutlass/blob/')
        t=re.sub(r'(https://github\.com/[^\s)\]]+?\.md)#L(\d+)',r'\1?plain=1#L\2',t)
        if s!=t:p.write_text(t)
def check():
    from r15_b_links import render
    ids={};graph=defaultdict(set);ext=defaultdict(set);issues=[];manifest=[]
    combined=list(W.rglob('*.md'));owned=set(pages());output={}
    for p in combined:
        k=p.relative_to(W).as_posix();n,ip,dup,href,info=render((k,p));ids[k]=ip;output[k]=href
        if p in owned:
            manifest.append(info);issues.extend((n,'duplicate',a) for a in dup)
    for n,href in output.items():
        for target in href:
            u=urlsplit(target)
            if u.scheme or u.netloc:
                if (W/n) in owned:ext[target].add(n)
                continue
            k=os.path.normpath(str(Path(n).parent/unquote(u.path))) if u.path else n
            if k not in ids or u.fragment and unquote(u.fragment) not in ids[k]:
                if W/n in owned:issues.append((n,'unresolved internal',target))
                continue
            graph[n].add(k)
    seen={'README.md'};stack=list(seen)
    while stack:
        for target in graph[stack.pop()]-seen:seen.add(target);stack.append(target)
    for p in owned:
        if p.relative_to(W).as_posix() not in seen:issues.append((str(p),'not reachable from root',''))
    for r in records('r13_b_anchors.tsv'):
        if r['anchor'] not in ids.get(r['page'],set()):issues.append((r['page'],'historical anchor missing',r['anchor']))
    dump('r16_b_publication.tsv','path bytes lines rendered_ids rendered_links sha256',sorted(manifest));dump('r16_b_link_issues.tsv','page reason target',issues)
    repo_roots=defaultdict(list);rmap=roots()
    for repo,c in rmap.items():repo_roots[origin(repo).casefold()].append(POOL/repo)
    repo_roots['https://github.com/alibaba/atrex-kernel-agent'].insert(0,LIVE)
    fsbase=Path.home()/'gpu_wiki_collect_20261203/h3';others={};locs=[]
    for target,src in sorted(ext.items()):
        u=urlsplit(target)
        if u.netloc!='github.com':locs.append((target,len(src),'版本化厂商手册、发行或下载出处；未逐 URL 联网复访','','',''));continue
        mm=re.fullmatch('/([^/]+)/([^/]+)/(blob|tree|releases)/(?:tag/)?([^/]+)(?:/(.*))?',unquote(u.path))
        if not mm:locs.append((target,len(src),'项目或发行链接；不作逐源行证明','','',''));continue
        org,repo,k,c,p=mm.groups();p=p or '';valid_oid=bool(re.fullmatch('[0-9a-f]{40}',c))
        if not valid_oid:locs.append((target,len(src),'公开发布标识','','',''));continue
        line=re.fullmatch(r'L(\d+)(?:-L(\d+))?',u.fragment);hi=int(line[2] or line[1]) if line else 0;paths=repo_roots.get(f'https://github.com/{org}/{repo}'.casefold(),[])
        found=None;raw=None
        for path in paths:
            key=str(path),c,p
            if key not in others:
                result=subprocess.run(['git','-C',str(path),'rev-parse','--verify',c+':'+p],capture_output=True,text=True)
                if result.returncode:others[key]=None
                else:
                    ident=result.stdout.strip();proc=subprocess.run(['git','-C',str(path),'cat-file','-t',ident],capture_output=True,text=True)
                    nlines=None
                    if hi and proc.stdout.strip()=='blob':nlines=len(subprocess.check_output(['git','-C',str(path),'cat-file','blob',ident]).splitlines())
                    others[key]=(proc.stdout.strip(),ident,nlines)
            if others[key]:
                fmt,oid,nlines=others[key]
                if hi and nlines is None and fmt=='blob':
                    nlines=len(subprocess.check_output(['git','-C',str(path),'cat-file','blob',oid]).splitlines());others[key]=(fmt,oid,nlines)
                found=('固定 Git 对象，范围已核' if hi else '固定 Git 对象',fmt,oid,nlines)
                if hi and nlines is not None and hi>nlines:found=('行尾越过原件','blob',oid,nlines)
                break
        if not found:
            dirs=(fsbase/org/repo/c,fsbase/org.lower()/repo.lower()/c)
            for root in dirs:
                fp=root/p
                if fp.is_file():
                    buf=fp.read_bytes();n=len(buf.splitlines());found=('固定作者采集件，行界已核' if hi else '固定作者采集件','sha256',hashlib.sha256(buf).hexdigest(),n)
                    if hi>n:found=('行尾越过原件','sha256',found[2],n)
                    break
                if fp.is_dir():found=('固定作者采集目录','tree','','');break
        if not found:found=('本地未保存该路径；按公开固定原链接回访','','','')
        locs.append((target,len(src),*found))
    dump('r16_b_origin_checks.tsv.gz','url cited_by_pages verification object_type hash source_lines',locs)
    print('B manifest',len(manifest),'issues',len(issues),'origins',Counter(z[2] for z in locs))
if __name__=='__main__':prep();check()
