from r16_a2_core import *
from r16_a2_r11_match import numbers
def run():
    h={r['member']:r for r in rows('r16_a2_docs_B_h1.tsv.gz')};q={(r['table'],r['physical']):r for r in rows('r16_a2_docs_B_R11.tsv.gz')};hh={r['member']:r for r in rows('r16_b2_docs_A_native.tsv.gz')};qq={(r['table'],r['physical']):r for r in rows('r16_b2_docs_A_R11.tsv.gz')};assert h.keys()==hh.keys() and q.keys()==qq.keys()
    good=defaultdict(set);out=[];anchors={}
    for r in rows('r16_b2_docs_coordinate_proofs.tsv.gz'):
        key=r['key'] if r['axis']=='h' else (r['table'],r['physical'])
        orig=h[key] if r['axis']=='h' else q[key];dest=hh[key] if r['axis']=='h' else qq[key]
        cfg=[orig[n] for n in ('repo','revision','path','blob')];assert cfg==[r[n] for n in ('repo','revision','path','blob')]==[dest[n] for n in ('repo','revision','path','blob')]
        rp,rv,p,bl=cfg;bb,ls=original(rp,rv,p);a,b=int(r['first']),int(r['last']);assert bl==bb and 1<=a<=b<=len(ls) and digest('\n'.join(ls[a-1:b]))==r['span_sha256']
        if r['axis']=='h':assert (a,b)==(int(orig['first']),int(orig['last'] or orig['first'])) and r['span_sha256']==dest['source_sha256']
        for ad in dest['primary'].split(' | ') if dest['primary'] else ():
            pg,_,tag=ad.partition('#')
            if pg not in anchors:anchors[pg]=set(re.findall('<a id="([^"]+)"',(W/pg).read_text()))
            assert tag in anchors[pg],ad
        good[r['axis'],key].update(range(a,b+1));out.append((r['axis'],key,rp,rv,p,bl,a,b,r['span_sha256'],dest['primary']))
    td=list(rows('r11_a_project_docs.tsv'));refq=0
    for k,r in q.items():
        need=set(numbers(r['original_locations']))
        if k[0]=='r11_a_project_docs.tsv':
            real=td[int(k[1])-2];assert real['path']==r['path'] and real['blob']==r['blob']
            for fld in ('source_api_with_lines','version_with_lines'):
                for n in re.findall(r'@(\d+)',real[fld]):need.add(int(n));refq+=1
        assert need<=good['q',k],(k,need-good['q',k])
    assert len(good)==408 and len(out)==593
    save('r16_a2_verified_B_docs.tsv.gz','axis key repo revision path blob first last source_sha256 primary',out);print(len(h),len(q),len(out),'original @ references',refq)
if __name__=='__main__':run()
