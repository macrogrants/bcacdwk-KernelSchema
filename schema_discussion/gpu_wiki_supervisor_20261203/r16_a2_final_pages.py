"""Render frozen Wiki bytes, verify anchors/navigation and validate new fixed-revision links against their actual trees."""
from r16_a2_core import *
from r16_b2_publication_check import rendered
from r03_b_source import Objects
from urllib.parse import urlsplit,unquote
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from posixpath import dirname,join,normpath
def main():
    jobs=sorted((p.relative_to(W).as_posix(),p) for p in W.rglob('*.md'));links={};graph=defaultdict(set);ids={};manifest=[];issues=[];orig=defaultdict(set);ledgers=[];checks=[]
    with ProcessPoolExecutor(max_workers=4) as e:
        for p,ip,du,href,rec in e.map(rendered,jobs):
            ids[p]=ip;links[p]=href;manifest.append(rec)
            for a in du:issues.append((p,'重复 ID',a))
    for p,refs in links.items():
        for t in set(refs):
            try:u=urlsplit(t)
            except ValueError:issues.append((p,'URL 语法',t));continue
            if u.netloc or u.scheme:orig[t].add(p);continue
            dest=normpath(join(dirname(p),unquote(u.path))) if u.path else p
            if dest not in ids or u.fragment and unquote(u.fragment) not in ids[dest]:issues.append((p,'站内链接或锚',t))
            else:graph[p].add(dest)
    reach={'README.md'};stack=list(reach)
    while stack:
        for k in graph[stack.pop()]-reach:reach.add(k);stack.append(k)
    for p in set(ids)-reach:issues.append((p,'入口不可达',''))
    for f,c in [('r16_a2_h1_signed.tsv.gz','primary'),('r16_a2_old_signed.tsv.gz','primary'),('r16_a2_profile_signed.tsv.gz','primary'),('r16_a2_R11_direct.tsv.gz','primary'),('r16_a2_R11_final.tsv.gz','primary'),('r16_a2_entity_final.tsv.gz','primary'),('r16_a2_scope_facts.tsv','primary'),('r16_a2_mixed_101.tsv','primary'),('r16_a2_heading_dispositions.tsv.gz','primary'),('r16_a2_navigation_final.tsv.gz','primary'),('r16_a2_hardware_final_positions.tsv.gz','primary')]:
        count=0
        for r in rows(f):
            for ad in (j.strip() for j in r[c].split('|') if j.strip()):
                p,_,a=ad.partition('#');count+=1
                if p not in ids or a and a not in ids[p]:issues.append((f,'签表主锚未渲染',ad))
        ledgers.append((f,count))
    aorig={r['url']:r for r in rows('r16_a_origin_checks.tsv.gz')};borig={r['url']:r for r in rows('r16_b2_origin_checks.tsv.gz')};roots0=defaultdict(list)
    for rp,base in urls.items():
        sr=LIVE if rp in ('.','@old') else POOL/rp
        if (base.lower(),sr) not in [(base.lower(),x) for x in roots0[base.lower()]]:roots0[base.lower()].append(sr)
    older_http={r['url']:r for r in rows('r16_a_origin_witnesses.tsv')}
    patches=defaultdict(dict)
    for rp,v in locks.items():
        base=urls.get(rp)
        if base:patches[base.lower()][v['rev']]=LIVE if rp=='.' else POOL/rp
    @lru_cache(None)
    def tree(sr,rv):
        r=subprocess.run(['git','-C',sr,'ls-tree','-rz',rv],capture_output=True)
        return {q.decode():m.decode().split()[-1] for rec in r.stdout.split(b'\0') if rec for m,q in [rec.split(b'\t',1)]} if r.returncode==0 else {}
    @lru_cache(None)
    def reader(sr):return Objects(sr)
    @lru_cache(None)
    def linecount(sr,bl):return len(reader(sr).read(bl).splitlines())
    for t,pgs in sorted(orig.items()):
        old=aorig.get(t);prior=borig.get(t);u=urlsplit(t);match=re.match(r'^(.*?)/(?:blob|tree)/([0-9a-f]{7,40})/(.+)$',unquote(u.path))
        status='外部手册/项目链接，保留来源级别';bl='';ln='';a=b=0
        if match:
            q,rv,p=match.groups();base='https://'+u.netloc.lower()+q.lower().rstrip('/');a0=re.fullmatch(r'L(\d+)(?:-L?(\d+))?',u.fragment)
            if a0:a=int(a0[1]);b=int(a0[2] or a)
            if prior and prior['verification'] not in ('缺本地固定对象','原链接行界越界','外部手册、发行或项目链接') and prior['object_id']:
                status='同一 URL 已验固定 Git/采集对象';bl=prior['object_id'];ln=prior['source_lines']
            elif old and old['hash']:bl=old['hash'];status=old['check']
            if not bl or (a and not str(ln).isdigit() and base in roots0):
                candidates=roots0[base]
                if rv in patches[base]:candidates=[patches[base][rv]]+candidates
                for sr in dict.fromkeys(candidates):
                    rr=tree(sr,rv);bb=rr.get(p)
                    if bb:
                        ll=linecount(sr,bb);status='原提交路径和可选行范围重验';bl=bb;ln=ll;break
            if not bl and t in older_http:
                witness=older_http[t];assert re.fullmatch('[0-9a-f]{64}',witness['file_sha_or_error']) and witness['lines']==u.fragment and re.fullmatch('[0-9a-f]{64}',witness['text_sha256'])
                bl=witness['file_sha_or_error'];status='固定 HTTP 原文和具名行的既有双哈希'
            if not bl and not (prior and prior['verification']=='固定作者采集目录'):
                if old and old['check']:status=old['check']
                else:issues.append((' | '.join(sorted(pgs)),'固定源未验',t))
            if a and str(ln).isdigit() and not 1<=a<=b<=int(ln):issues.append((' | '.join(sorted(pgs)),'源范围越界',t))
            if '//blob/' in u.path:issues.append((' | '.join(sorted(pgs)),'固定链接双斜线',t))
        checks.append((t,len(pgs),status,bl,ln,a or '',b or ''))
    # Changes to any page after it was rendered produce a new publication, requiring the check to be repeated.
    for n,p in jobs:
        if digest(p.read_bytes())!=next(r[-1] for r in manifest if r[0]==n):issues.append((n,'验证期间修订已变动',''))
    save('r16_a2_final_pages.tsv','page bytes lines rendered_ids rendered_links sha256',manifest)
    save('r16_a2_final_link_issues.tsv','page_or_table issue target',sorted(set(issues)))
    save('r16_a2_final_ledger_anchors.tsv','ledger checked_references',ledgers)
    save('r16_a2_final_origins.tsv.gz','url citing_pages verification object_or_hash source_lines first last',checks)
    print('pages',len(ids),'reachable',len(reach),'rendered links',sum(len(a) for a in links.values()),'external URLs',len(checks),'ledger refs',sum(n for _,n in ledgers),'issues',len(set(issues)),flush=True)
if __name__=='__main__':main()
