from r16_b2_core import *
from r16_a2_core import OLD,original,ref
from r16_b2_progress import settled
from collections import defaultdict
from posixpath import relpath
def spans(s):
    for v in s.split(','):
        a,_,b=v.partition('-');yield from range(int(a),int(b or a)+1)
def rules():
    g={};rs={int(x['r13_line']):x for x in records('r16_a2_old_B_handoff.tsv.gz')}
    for l in (D/'r16_b2_old_decisions.txt').read_text().splitlines():
        if l.startswith('@'):p=l[1:];continue
        ns,title,body=l.split('|');ids=[i for i in spans(ns) if i in rs]
        assert ids and not any(i in g for i in ids)
        for i in ids:g[i]=(ids[0],p,title,body)
    assert set(g)==set(rs);return rs,g
def audit():
    rs,g=rules()
    unusual=[]
    for i,r in rs.items():
        _,ls=original('@old',OLD,r['path']);a,b=int(r['first']),int(r['last']);src=' '.join(ls[a-1:b]);msg=g[i][3];nums=set(re.findall(r'(?<![a-zA-Z_0-9])\d{2,}(?:\.\d+)?',src));extra=[v for v in nums if v not in msg and v not in ['90','100','120','32','128','64','16','80','70']]
        if extra:unusual.append((i,','.join(extra),src[:210]))
    dump('r16_b2_old_numerical_recheck.tsv','id figures context',unusual);print(len(rs),len(set(g.values())),len(unusual))
if __name__=='__main__':audit()
def native_controls():
    repo='reference-projects/cutlass';rv=roots()[repo];srcdir=POOL/repo
    raw=subprocess.check_output(['git','-C',srcdir,'ls-tree','-rz',rv])
    t={}
    for item in raw.split(b'\0'):
        if item:
            meta,p=item.split(b'\t',1);t[p.decode('utf8')]=meta.decode().split()[-1]
    hits={};miss=[];proof=[]
    for v in (D/'r16_b2_old_native_controls.txt').read_text().splitlines():
        key,p,words=v.split('|');k=int(key)
        if p not in t:miss.append((k,p,words,'path'));continue
        bl=t[p];ls=lines(repo,bl);m=None
        for w in words.split(','):
            m=next((j for j,l in enumerate(ls) if w.lower() in l.lower() and j>5),None)
            if m is not None:break
        if m is None:miss.append((k,p,words,'symbol'));continue
        a=max(1,m-1);b=min(len(ls),m+6);u=url(repo,rv,p,a,b).replace('//blob/','/blob/').replace('.md#','.md?plain=1#')
        hits[k]=(w,u);proof.append((k,repo,rv,p,bl,a,b,w,hash_text('\n'.join(ls[a-1:b])),u))
    dump('r16_b2_old_native_witnesses.tsv','fact repo revision path blob first last selected_token region_sha256 url',proof)
    dump('r16_b2_old_native_omissions.tsv','fact path attempted why',miss);return hits,miss
def publish():
    rs,g=rules();hits,miss=native_controls();extra={int(r['first_id']):r['specific'] for r in records('r16_b2_old_specifics.tsv')};vs=defaultdict(list)
    for i,rule in g.items():vs[rule].append(i)
    out=[];origins=[];dests=defaultdict(list);role=set(spans('11767-11772,11929,11980-11990,12008-12011,14484-14487,15806,15873-15875,15943-15953,16043,16134-16145,16184,16239-16247,16279-16281,16296-16303,16307,16408-16426,16641,16657,16781-16792,16964,17065,17123,17147'))
    for (k,page,title,body),ix in sorted(vs.items()):
        anchor='old-condition-'+hash_text(str(k)+'|'+title)[:12];dest=page+'#'+anchor
        additions=[extra[k]] if k in extra else []
        locs=defaultdict(list)
        for i in ix:
            r=rs[i];a,b=int(r['first']),int(r['last']);bl,ss=original('@old',OLD,r['path']);assert bl==r['blob'] and hash_text('\n'.join(ss[a-1:b]))==r['sha256']
            item='\n'.join(ss[a-1:b]);# A stripped source caption only names the following example or table.
            caption=bool(re.fullmatch(r'[\s*#>]*(?:[A-Za-z0-9 ,()/_–—.-]+)[:：][\s*]*',item) and len(item.split())<16)
            provenance_only=i in role or caption
            status=ROLE if provenance_only else READ
            reason=('原作者索引、题序、原比较标签或没有独立技术结论的来源位置；本组技术主行保留适用条件。' if provenance_only else '原段在固定原章再次逐字核指纹。正式条件：'+title+' 方框仅反映示例或作者记录；实际设备成绩依原始采样。')
            out.append((i,status,dest,reason,r['sha256']));origins.append((i,r['path'],bl,a,b,r['sha256'],k,ref('@old',OLD,r['path'],a,b),dest,status));locs[r['path']].append((a,b))
        refs=[]
        for p,arr in locs.items():
            a=min(z[0] for z in arr);b=max(z[1] for z in arr);refs.append('[教程原段 '+str(a)+'–'+str(b)+']('+ref('@old',OLD,p,a,b)+')')
        if k in hits:refs.append('[固定实现中的 '+hits[k][0]+']('+hits[k][1]+')')
        # Native references establish the example or definition, not the old article's throughput measurements.
        dests[page].append((anchor,'### '+title+'\n\n'+body+(' '+ ' '.join(additions) if additions else '')+'\n\n'+' · '.join(refs)))
    assert len(out)==len(rs)==1269
    for page,sections in dests.items():patch(page,sections)
    dump('r16_b2_old_A_handoff.tsv.gz','r13_line status primary reason source_sha256',sorted(out));dump('r16_b2_old_physical_witnesses.tsv.gz','r13_line old_path blob first last source_sha256 fact original primary status',sorted(origins));print('old',len(out),len(vs),Counter(z[1] for z in out),'native',len(hits),'omissions',len(miss))
