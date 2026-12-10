from r16_a2_core import *
from r16_a2_r11_match import numbers
def run():
    a={r['member']:r for r in rows('r16_a2_native_B_help.tsv.gz')};b={(r['table'],r['physical']):r for r in rows('r16_a2_R11_B_help.tsv.gz')};c={r['member']:r for r in rows('r16_b2_client_A_native.tsv.gz')};d={(r['table'],r['physical']):r for r in rows('r16_b2_client_A_R11.tsv.gz')};assert set(a)==set(c) and set(b)==set(d)
    old={(r['table'],r['physical']):r for r in rows('r16_b2_transport_existing_r11.tsv.gz')};hits=defaultdict(set);out=[];pages={}
    def check(ads):
        for ad in ads.split(' | ') if ads else ():
            pg,_,an=ad.partition('#')
            if pg not in pages:pages[pg]=set(re.findall('<a id="([^"]+)"',(W/pg).read_text()))
            assert an in pages[pg],ad
    for z in rows('r16_b2_transport_evidence.tsv.gz'):
        h=z['axis']=='H1';key=z['key'] if h else (z['table'],z['physical']);pool=a if h else b;row=c[key] if h else d[key];org=pool[key]
        sr=[z[k] for k in ('repo','revision','path','blob')];assert sr==[org[k] for k in ('repo','revision','path','blob')]
        rp,rv,p,bl=sr;bb,ls=original(rp,rv,p);assert bl==bb;lo,hi,n=(int(z[k]) for k in ('first','last','selected_line'));assert 1<=lo<=hi<=len(ls) and 1<=n<=len(ls)
        check(z['primary']);check(row['primary']);assert z['actual'] and z['verified_semantics'];hits[z['axis'],key].add(n);out.append((z['axis'],key,n,*sr,lo,hi,digest('\n'.join(ls[lo-1:hi])),digest(ls[n-1]),z['interpretation'],z['primary']))
    for k,r in a.items():
        q=c[k];assert all(q[x]==r[x] for x in ('repo','revision','path','blob','first')) and int(q['last'])==int(r['last'] or r['first']);assert hits['H1',k]=={int(r['first'])}
    for k,r in b.items():
        ns=set(numbers(r['original_locations']))
        if k in old:
            q=old[k];assert q['status']==d[k]['status'] and q['primary']==d[k]['primary'];check(q['primary'])
            rp,rv,p,bl=(r[z] for z in ('repo','revision','path','blob'));bb,ls=original(rp,rv,p);assert bb==bl
            for n in ns:assert 1<=n<=len(ls);out.append(('R11',k,n,rp,rv,p,bl,n,n,digest(ls[n-1]),digest(ls[n-1]),'已有独立全坐标签项',q['primary']))
        else:assert hits['R11',k]==ns,(k,hits['R11',k],ns)
    save('r16_a2_verified_B_transport.tsv.gz','axis key original_line repo revision path blob first last span_sha256 line_sha256 interpretation primary',out)
    print(len(a),len(b),len(out),'inherited',len(old))
if __name__=='__main__':run()
