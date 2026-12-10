"""Check the signed R16 snapshot from the frozen parents, the two independent ledgers and served Markdown."""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit, unquote
import gzip
import hashlib
import os
import re
import sys
from r16_scope_arbiter import D,WIKI,AKA,POOL,OLD,rows,git,blob,digest,span,expand,write

READ='正文已有具名结论'
SOURCE='② 已证实仅来源角色'
OUT='原范围排除'
checks=[]
def check(label,n,detail):
    checks.append((label,n,detail))
    print(label,n,detail,flush=True)

def freeze():
    files = []
    for table,col in [('r16_a2_release_sha256.tsv','frozen_file_sha256'),('r16_b2_release_digests.tsv','sha256')]:
        part=list(rows(table))
        for r in part:
            f=D/r['artifact']
            content=f.read_bytes()
            assert r[col]==digest(content),(f,r[col])
            if 'uncompressed_content_sha256' in r:
                assert int(r['bytes'])==len(content) and r['uncompressed_content_sha256']==digest(gzip.decompress(content) if f.suffix=='.gz' else content)
            files.append(f.name)
        check(table,len(part),digest((D/table).read_bytes()))
    assert digest((D/'r16_b2_release_digests.tsv').read_bytes())=='d96240f6bd459120aeb18228e12db9c2b7b1f89f735e0d578803ba39e9123a0e'
    assert digest((D/'r16_b2_publication.tsv').read_bytes())=='7a2c8f455e6c9c6ff024830c6cfc8bf3f00a7355113190de1c795882d8823fe3'


@lru_cache(maxsize=64)
def doc(p):
    return (WIKI/p).read_text()
@lru_cache(None)
def anchor(dest):
    if '|' in dest:
        return all(anchor(seg.strip()) for seg in dest.split('|') if seg.strip())
    p, sep, a=dest.partition('#')
    assert (WIKI/p).is_file(),dest
    if sep: assert a and a in anchors[p],dest
    return True

def published():
    global anchors
    byA={r['page']:r for r in rows('r16_a2_final_pages.tsv')}
    byB={r['path']:r for r in rows('r16_b2_publication.tsv')}
    paths={f.relative_to(WIKI).as_posix() for f in WIKI.rglob('*.md')}
    assert paths==byA.keys()==byB.keys() and len(paths)==342
    anchors={}
    for p in paths:
        data=(WIKI/p).read_bytes()
        q=byB[p]
        assert len(data)==int(q['bytes']) and digest(data)==q['sha256']==byA[p]['sha256']
        anchors[p]=set(re.findall(r'\bid=["\']([^"\']+)["\']',data.decode()))
    check('正式页',len(paths),'A/B 路径与 SHA 均等；按实际文件建正文主锚集')

def axes():
    shard={}
    for r in rows('r16_scope_arbiter_h1_shards.tsv.gz'):
        for n in expand(r['member_intervals']):
            assert n not in shard
            shard[n]=r['R16_owner']
    assert len(shard)==285649
    signed={(r['member'],r['fact']) for r in rows('r16_scope_arbiter_h1_source_roles.tsv')}
    role_ids={r for r,f in signed}
    initial_role=set()
    overlay=set()
    owners=Counter()
    groups=defaultdict(lambda:defaultdict(set))
    for z in rows('r16_b2_H1_overlay.tsv.gz'):
        n=int(z['member'])
        assert shard[n]==z['owner'] and n not in overlay
        assert z['status'] in (READ,SOURCE,OUT) and (D/z['proof']).is_file()
        if z['status']==READ:anchor(z['primary'])
        if z['member'] in role_ids:
            assert z['status']==SOURCE
            initial_role.add(z['member'])
        overlay.add(n);owners[z['owner']]+=1
    assert set(shard)==overlay and initial_role==role_ids
    c=Counter();known=set()
    for a,b in zip(rows('r16_b_h1.tsv.gz'),rows('r16_b2_H1_combined.tsv.gz'),strict=True):
        assert all(a[k]==b[k] for k in ['member','input_table','physical','repo','source_revision','path','blob','object_kind','line'])
        n=int(a['member']);assert n not in known;known.add(n)
        assert (n in overlay)==a['status'].startswith('③')
        if n not in overlay:assert a['status']==b['status']
        assert b['status'] in (READ,SOURCE,OUT)
        if b['status']==READ:anchor(b['reader_primary'])
        c[b['status']]+=1
    assert c=={READ:396463,SOURCE:240914,OUT:168267} and len(known)==805644
    check('H1 母账',len(known),str(c)+str(owners))
    check('先签H1来源',len(initial_role),'仍为来源')
    for nm,f,cols,expected in [('历史','r16_b2_old_combined.tsv.gz',['r13_line','path','start','end','digest'],{READ:9307,SOURCE:1693,OUT:12198}),('字段','r16_b2_field_combined.tsv.gz',['history_id','original_field','record_blob','field_sha256'],{READ:8,SOURCE:1650})]:
        old='r16_b_old_dispositions.tsv.gz' if nm=='历史' else 'r16_b_payload_dispositions.tsv.gz'
        id0='primary' if nm=='历史' else 'destination'
        c=Counter();keyset=set()
        for a,b in zip(rows(old),rows(f),strict=True):
            assert all(a[k]==b[k] for k in cols)
            key=tuple(b[k] for k in cols[:1 if nm=='历史' else 2]);assert key not in keyset;keyset.add(key)
            if b['status']==READ:anchor(b[id0])
            c[b['status']]+=1
        assert c==expected;check(nm,len(keyset),str(c))
    for nm,old,f,exp in [('Programming','r15_b_release_selected_sources.tsv.gz','r16_b2_full_programming.tsv.gz',{'read':83117,'catalog':31805,'out':52384}),('Profile','r15_b_release_profile_sources.tsv.gz','r16_b2_full_profile.tsv.gz',{'read':3053,'catalog':385,'out':673})]:
        c=Counter();seen=set()
        for a,b in zip(rows(old),rows(f),strict=True):
            assert all(a[k]==b[k] for k in ('table','physical','selector'))
            k=b['table'],b['physical'];assert k not in seen;seen.add(k)
            c[b['status']]+=1
            if b['status']=='read':anchor(b['primary'])
        assert c==exp
        check('R11 '+nm,len(seen),str(c))

def original_extras():
    old={r['path']:r for r in rows('r16_scope_arbiter_old_446.tsv')}
    native={r['old_path']:r for r in rows('r16_a2_tree_446.tsv')}
    assert old.keys()==native.keys() and all(old[p]['blob']==native[p]['blob'] for p in old)
    lines={p:blob(AKA,r['blob']).decode().splitlines() for p,r in old.items()}
    extra={(r['path'],int(r['original_line'])) for r in rows('r16_scope_max2_old_unindexed_lines.tsv.gz')}
    reported=set()
    for f,num in [('r16_a2_tree_format.tsv.gz',6070),('r16_a2_heading_dispositions.tsv.gz',5429),('r16_a2_seven_source_comments.tsv',7),('r16_a2_mixed_101.tsv',101),('r16_a2_navigation_final.tsv.gz',881),('r16_a2_hardware_final_positions.tsv.gz',2290)]:
        kset=set();st=Counter()
        for q in rows(f):
            p,n=q['path'],int(q['line'])
            k=p,n;assert k not in kset;kset.add(k)
            assert q['blob']==old[p]['blob'] and digest(lines[p][n-1])==q.get('source_sha256',q.get('sha256'))
            if q.get('status')==READ:anchor(q['primary'])
            st[q.get('status',SOURCE)]+=1
        if num in (6070,5429,7,101):
            assert kset<=extra and not kset & reported;reported|=kset
        else:
            purpose='102 篇入口' if num==881 else '20 篇既有硬件证据'
            assert kset=={(p,n) for p,r in old.items() if r['source_purpose']==purpose for n,s in enumerate(lines[p],1) if s.strip()}
        assert len(kset)==num
        check(f,num,str(st))
    assert extra==reported
    origs=list(rows('r16_scope_max2_source_entities.tsv.gz'))
    ents=list(rows('r16_a2_entity_final.tsv.gz'))
    key=lambda r:(r['repo'],r['path'],r['blob'],r['named_entity'],r['first'],r['last'])
    ormap={key(q):q for q in origs};newmap={key(q):q for q in ents}
    assert len(ormap)==229 and ormap.keys()==newmap.keys();states=Counter()
    for k,r in newmap.items():
        p=POOL/r['repo']
        ls=blob(p,r['blob']).decode().splitlines()
        lo,hi=int(r['first']),int(r['last'])
        raw='\n'.join(ls[lo-1:hi])
        assert digest(raw)==r['source_sha256']==ormap[k]['source_sha256']
        if r['status']==READ:anchor(r['primary'])
        states[r['status']]+=1
    assert sum(r['H1_overlapping']=='0' for r in ents)==161 and states=={READ:204,SOURCE:25}
    check('原实体',len(ents),str(states)+'；161 个与既有 H1 零交')

def candidates_delta():
    first={r['candidate']:r for r in rows('r16_scope_arbiter_candidates.tsv')}
    published={r['candidate']:r for r in rows('r16_b2_candidate_publication.tsv')}
    max1={r['fact']:r['fixed_source_answer'] for r in rows('r16_scope_max1_facts.tsv')}
    max2={r['fact']:r['candidate_reader_text'] for r in rows('r16_scope_max2_fact_candidates.tsv')}
    adapted={'Q-softmax-schedule':['8192','8193','16385','256/4','宿主'],'P-inspector':['244','242','Send','slurm_job_id','42'],'C-conv-roles':['X/W/Y','Y/W/X','Y/X/W','(11,36)'],'H-merged-fence-measure':['约 70','15→110','缺','二手','source-c-sector'],'H-pipeline':['D-1','D-2','三次','untested','4.4.2']}
    results=[];nodoc=set()
    for k in sorted(first):
        a=first[k];p=published[k];assert a['review']==p['review'] and a['decision']==p['arbitration']
        loc=p['primary']
        if not loc:
            nodoc.add(k);results.append((k,a['review'],p['arbitration'],'',p['answer_or_scope'],''));continue
        anchor(loc)
        path,aid=loc.split('#')
        section=doc(path).split('id="'+aid+'"',1)[1].split('<a id=',1)[0]
        want=max1.get(k,max2.get(k))
        if want in section:proof='原仲裁技术答案在该段'
        else:
            assert k in adapted,k
            require=adapted[k]
            if k=='H-merged-fence-measure':require=[v for v in require if v!='缺']+['没有本行对应卡']
            assert all(v in section for v in require),k
            proof='逐项比对 '+', '.join(require)
        results.append((k,a['review'],p['arbitration'],loc,proof,digest(section)))
    assert first.keys()==published.keys() and len(first)==50 and nodoc=={'ctad','fp-class','H-identity','H-ROC-eligibility'}
    assert published['conv-shape']['primary']==published['C-conv-roles']['primary']
    write('accepted_candidates.tsv','candidate review decision primary content_check markdown_section_sha256',results)
    oldproof={(r['review'],r['fact'],r['parent'],r['source_revision'],r['path'],r['blob'],r['first'],r['last'],r['independent_sha256']) for r in rows('r16_scope_arbiter_origins.tsv')}
    newproof={(r['review'],r['candidate'],r['parent'],r['commit'],r['path'],r['blob'],r['first'],r['last'],r['source_sha256']) for r in rows('r16_b2_candidate_source_recheck.tsv')}
    assert oldproof==newproof and len(oldproof)==154
    check('评审候选',len(results),'46 行有正文/限界锚，4 行仅来源或范围；154 个固定原文指纹相等')
    old={(r['r13_line']):r for r in rows('r16_b2_old_combined.tsv.gz')}
    profile={(r['table'],r['physical']):r for r in rows('r16_b2_full_profile.tsv.gz')}
    delta=list(rows('r16_b2_final_review_delta.tsv'));c=Counter()
    for q in delta:
        p=q['path'];a,b=map(int,q['source_range'].split('-'))
        oid=git(AKA,'rev-parse',OLD+':'+p).decode().strip()
        raw=span(blob(AKA,oid).decode().splitlines(),a,b)
        assert oid==q['blob'] and digest(raw)==q['original_sha256']
        if q['axis']=='旧区间':
            final=old[q['original_key']]
            assert final['primary']==q['final_primary'] and final['status']==q['final_status']
            if q['original_key']=='11387':
                p,aid=final['primary'].split('#')
                section=doc(p).split('id="'+aid+'"',1)[1].split('<a id=',1)[0]
                assert all(v in section for v in ('1824.88','1734.85','1.052','1.07'))
                assert round(1824.88/1734.85,3)==1.052
        else:
            # Profile 309 is the selection table's physical line, original file starts on line 249.
            table,physical=q['original_key'].split('@')
            targets=[v for v in rows('r16_a2_profile_signed.tsv.gz') if (v['table'],v['physical'])==(table,physical)]
            assert physical=='309' and a==b==249
            assert len(targets)==1 and targets[0]['status']==SOURCE
            assert profile[table,physical]['status']=='catalog'
        c[q['axis'],q['final_status']]+=1
    assert len(delta)==47
    check('最后47项改判',47,str(c))

if __name__=='__main__':
    freeze();published();axes();original_extras();candidates_delta()
    write('final_checks.tsv','check count independent_result',checks)
