from r16_b2_core import *
import urllib.request,concurrent.futures,base64
def run():
    z=list(records('r16_b2_fixed_public_replies.tsv'));grp=defaultdict(list);dir0=Path('/tmp/kernel-wiki-r16-b2-public')
    for r in z:grp[r['raw']].append(r)
    def get(k):
        fp=dir0/hash_text(k)
        if fp.exists():return None
        org,repo,rv,*rest=k.removeprefix('https://raw.githubusercontent.com/').split('/');p='/'.join(rest)
        for route,u in [('github-api','https://api.github.com/repos/'+org+'/'+repo+'/contents/'+p+'?ref='+rv),('raw',k),('pinned-cdn','https://cdn.jsdelivr.net/gh/'+org+'/'+repo+'@'+rv+'/'+p)]:
            try:
                rd=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'source-review','Accept':'application/vnd.github+json'}),timeout=7);buf=rd.read()
                if route=='github-api':
                    item=json.loads(buf);buf=base64.b64decode(item['content']);assert hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest()==item['sha']
                if p.endswith('.json'):json.loads(buf)
                else:ast.parse(buf.decode())
                fp.write_bytes(buf);return route
            except (OSError,ValueError,KeyError,AssertionError) as e:err=str(e)
        return '未取到：'+err
    with concurrent.futures.ThreadPoolExecutor(4) as pool:tries=dict(zip(grp,pool.map(get,grp)))
    for k,rr in grp.items():
        fp=dir0/hash_text(k)
        if fp.is_file():
            buf=fp.read_bytes()
            for r in rr:r.update(outcome='固定公开原文已读取',source_lines=str(len(buf.splitlines())),git_blob=hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest(),sha256=hashlib.sha256(buf).hexdigest())
        else:
            for r in rr:r['outcome']=tries[k] or r['outcome']
    dump('r16_b2_fixed_public_replies.tsv',' '.join(z[0]),[r.values() for r in z]);print(Counter(r['outcome'] for r in z))
if __name__=='__main__':run()
