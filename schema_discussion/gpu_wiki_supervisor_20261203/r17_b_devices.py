from r17_b_compact import *
from r17_b_origins import raw_blob,paths,origin,roots,POOL,LIVE
from urllib.parse import urlsplit,unquote
def run():
    mm=defaultdict(list)
    from r17_b_device_decisions import rows as outcomes
    valid={'current-device'}|{d[0] for d in outcomes}
    for r in tab(D/'r17_b_source_rows.tsv.gz'):
        if r['R17_primary'].split('#')[-1] in valid:
            for u in r['exact_source_urls'].split(' | '):
                if u:mm[u].append(r['old_primary'])
    loc=defaultdict(list)
    for repo,rv in roots().items():loc[origin(repo).rstrip('/').replace('git@github.com:','https://github.com/').lower()].append((rv,POOL/repo))
    rows=[]
    for u,old in sorted(mm.items()):
        x=urlsplit(u);a,b=x.path.split('/blob/',1);rv,p=unquote(b).split('/',1)
        lo=int(x.fragment.split('-')[0][1:]);hi=int(x.fragment.split('-')[-1][1:])
        for _,root in sorted(loc['https://github.com'+a.lower()],key=lambda v:v[0]!=rv):
            entry=paths(root,rv).get(p)
            if entry:break
        assert entry
        buf=raw_blob(root,entry[1]).decode('utf-8',errors='replace').splitlines()
        snippet=' '.join(v.strip() for v in buf[max(0,lo-2):min(len(buf),hi+5)])
        rows.append((u,entry[1],lo,hi,' | '.join(old),h('\n'.join(buf[lo-1:hi])),snippet))
    write('device_sites.tsv','url blob first last old_primaries original_span_sha256 context_for_scope_review',rows)
if __name__=='__main__':run()
