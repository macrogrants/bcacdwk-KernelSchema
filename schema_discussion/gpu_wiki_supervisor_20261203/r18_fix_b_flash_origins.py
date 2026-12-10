from r18_fix_b_data import *
import urllib.request
def main():
 rr=list(entries(D/'r08_b_flash_missing.tsv'));revs=rr[0]['three_tree_revisions'].split('|')
 root=next((HOME/'gpu_wiki_collect_20261203/h3/junyimei/FlashKDA').iterdir())
 b=(root/'docs/cfbi-decode-decision-record.json').read_bytes();o=json.loads(b);lic=(root/'LICENSE').read_bytes()
 def tree(rv):
  cache=Path('/tmp')/('r18-fix-b-flashkda-'+rv+'.json')
  if not cache.exists():
   u='https://api.github.com/repos/junyimei/FlashKDA/git/trees/'+rv+'?recursive=1'
   cache.write_bytes(urllib.request.urlopen(u,timeout=22).read())
  t=json.loads(cache.read_bytes());assert not t['truncated']
  return rv,{i['path']:i['sha'] for i in t['tree'] if i['type']=='blob'}
 with ThreadPoolExecutor(max_workers=3) as pool:trees=dict(pool.map(tree,revs))
 def gitsha(v):return hashlib.sha1(b'blob '+str(len(v)).encode()+b'\0'+v).hexdigest()
 assert trees[revs[0]]['docs/cfbi-decode-decision-record.json']==gitsha(b) and trees[revs[0]]['LICENSE']==gitsha(lic) and b'MIT License' in lic
 out=[]
 for rv,paths in trees.items():
  for r in rr:
   q=o['inputs']['ncu'][int(r['pointer'].rsplit('/',1)[-1])]
   found=[p for p in paths if p.rsplit('/',1)[-1]==q['name']]
   assert not found and q['sha256']==r['publisher_sha256']
   out.append((rv,len(paths),r['pointer'],q['name'],q['sha256'],len(found)))
 write('flashkda_trees.tsv','revision enumerated_blobs input_pointer declared_filename declared_sha256 basename_matches',out);print('3 trees; 6 B300 names; MIT',gitsha(lic))
if __name__=='__main__':main()
