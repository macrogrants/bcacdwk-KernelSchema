from r15_b_publish_core import *
from urllib.parse import quote
import base64,subprocess
from concurrent.futures import ThreadPoolExecutor
from r13_b_routes import excluded
def fetch(args):
 rev,path,expected=args
 api='https://api.github.com/repos/NVIDIA/cutlass/contents/'+quote(path,safe='/')+'?ref='+rev
 resp=json.loads(subprocess.check_output(['curl','-fsSL','--max-time','35','--retry','2',api]));raw=base64.b64decode(resp['content'])
 got=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest();assert got==resp['sha'] and (not expected or got==expected),(path,got,expected)
 return rev,path,got,hashlib.sha256(raw).hexdigest(),len(raw),('BSD3许可已读'if 'LICENSE' in path and b'neither the name'in raw.lower() else '固定上游技术原件已取')
def main():
 vs=defaultdict(list)
 for r in allrows('r03_b_manual_versions.tsv'):vs[r['blob']].append(r)
 need={r['blob']for r in allrows('r03_b_manual_cells.tsv.gz')};targets=[]
 for b in need:
  if not any(not excluded(x['repo'],x['path'])for x in vs[b]):
   a=vs[b][0];targets.append((a['rev'],a['path'],b))
 targets.extend((rev,'LICENSE.txt','')for rev in {r[0]for r in targets})
 with ThreadPoolExecutor(max_workers=3)as x:out=list(x.map(fetch,targets))
 assert all(r[-1]=='BSD3许可已读'for r in out if r[1]=='LICENSE.txt')
 dump('r15_b_manual_independent_upstreams.tsv','independent_upstream_commit path git_blob sha256 bytes verification',out);print(len(out))
if __name__=='__main__':main()
