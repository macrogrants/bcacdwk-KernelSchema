from r16_b2_core import *
from urllib.parse import urlsplit,unquote
import urllib.request,concurrent.futures
def run():
    wanted=[r['url'] for r in records('r16_b2_origin_checks.tsv.gz') if r['verification']=='缺本地固定对象'];dir0=Path('/tmp/kernel-wiki-r16-b2-public');dir0.mkdir(exist_ok=True)
    def fetch(t):
        u=urlsplit(t);p=unquote(u.path);org,repo,_,rev,*name=p.strip('/').split('/');raw='https://raw.githubusercontent.com/'+org+'/'+repo+'/'+rev+'/'+'/'.join(name);fp=dir0/hash_text(raw)
        try:
            if not fp.is_file():
                data=urllib.request.urlopen(urllib.request.Request(raw,headers={'User-Agent':'GPU-wiki-fixed-source-review'}),timeout=10).read();fp.write_bytes(data)
            data=fp.read_bytes();n=len(data.splitlines());oid=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();return(t,raw,'固定公开原文已读取',n,oid,hashlib.sha256(data).hexdigest())
        except OSError as e:return(t,raw,str(e),'','','')
    with concurrent.futures.ThreadPoolExecutor(4) as pool:out=list(pool.map(fetch,wanted))
    if wanted:dump('r16_b2_fixed_public_replies.tsv','url raw outcome source_lines git_blob sha256',out)
    print(Counter(x[2] for x in out))
if __name__=='__main__':run()
