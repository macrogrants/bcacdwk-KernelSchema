from r16_b_common import *
from urllib.parse import urlsplit,unquote,quote
from urllib.request import Request,urlopen
import base64,json
from concurrent.futures import ThreadPoolExecutor
def run():
    urls=defaultdict(list)
    for r in records('r16_b_origin_checks.tsv.gz'):
        if '未保存' not in r['verification']:continue
        u=urlsplit(r['url']);org,repo,_,c,p=u.path.lstrip('/').split('/',4);raw='https://raw.githubusercontent.com/'+org+'/'+repo+'/'+c+'/'+p;urls[raw].append((r['url'],u.fragment))
    expected={r['pinned_url']:r['git_blob'] for r in records('r09_a_reference_sources.tsv')}
    expected.update({'https://github.com/NVIDIA/cutlass/blob/'+r['independent_upstream_commit']+'/'+r['path']:r['git_blob'] for r in records('r15_b_manual_independent_upstreams.tsv')})
    def fetch(pair):
        raw,uses=pair
        try:
            org,repo,rev,path=urlsplit(raw).path.lstrip('/').split('/',3)
            api='https://api.github.com/repos/'+org+'/'+repo+'/contents/'+path+'?ref='+rev
            def payload(ur):
                return json.loads(subprocess.check_output(['curl','-4','-fsSL','--retry','2','--max-time','15',ur],stderr=subprocess.DEVNULL))
            obj=payload(api);data=base64.b64decode(obj.get('content') or payload(obj['git_url'])['content'])
            n=len(data.splitlines());oid=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest();results=[]
            for u,frag in uses:
                bare=u.split('?')[0].split('#')[0];wanted=expected.get(bare,'');assert not wanted or wanted==oid
                if frag and re.fullmatch('L[0-9]+(?:-L[0-9]+)?',frag):assert max(map(int,re.findall('[0-9]+',frag)))<=n
                results.append((u,raw,oid,hashlib.sha256(data).hexdigest(),n,'固定原件 HTTP 读取、Git blob 与行界核实'))
            return results
        except Exception as e:return [(u,raw,'','','',str(e)) for u,_ in uses]
    with ThreadPoolExecutor(max_workers=3) as p:r=[row for a in p.map(fetch,urls.items()) for row in a]
    dump('r16_b_origin_remote.tsv','url fixed_raw_url git_blob sha256 source_lines check',r);print(Counter(z[-1] for z in r))
if __name__=='__main__':run()
