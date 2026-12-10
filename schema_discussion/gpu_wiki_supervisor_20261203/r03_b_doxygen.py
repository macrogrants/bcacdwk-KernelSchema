"""Resolve Doxygen static sites to real locked headers and distinguish stale embedded source from current code."""
import collections,csv,gzip,hashlib,html,posixpath,re
from pathlib import Path
import r03_b_source as S
strip=lambda x:html.unescape(re.sub(r'<[^>]+>','',x)).replace('\xa0',' ')
def sig(text):
 clean=re.sub(r'/\*.*?\*/|//[^\n]*','',text,flags=re.S)
 return hashlib.sha256(' '.join(re.findall(r'\w+|[^\w\s]',clean)).encode()).hexdigest()
def headings(txt):
 m=re.search(r'<div class="title">(.*?)</div>',txt,re.S);nav=re.search(r'<div id="nav-path".*?</div>',txt,re.S)
 if not m:return ''
 bread=re.findall(r'<li class="navelem">\s*<a[^>]*>(.*?)</a></li>',nav[0],re.S) if nav else []
 return '/'.join(strip(x).strip() for x in [*bread,m[1]])
def oldlines(txt):
 v=[];anchors=[]
 for inner in re.findall(r'<div class="line">(.*?)</div>',txt,re.S):
  z=re.sub(r'<span class="lineno">.*?</span>','',inner,flags=re.S)
  v.append(strip(z));m=re.search(r'<a name="(l[0-9]+)">',inner);anchors.append(m[1] if m else '')
 return '\n'.join(v),anchors
def links(txt):
 return set(re.findall(r'href="([^"#]*_source\.html)(?:#[^"]*)?"',txt))
locks=list(csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t'))
cache={};compare={};historical=set()
with gzip.open(S.BASE/'r03_b_doxygen.tsv.gz','wt',compresslevel=3) as f,gzip.open(S.BASE/'r03_b_doxygen_facts.tsv.gz','wt',compresslevel=3) as k:
 wr=S.tsv(f,'repo|rev|generated_path|blob|current_source_path|current_blob|source_relation')
 fact=S.tsv(k,'canonical_repo|doc_blob|generated_source_path|source_line_anchor|end|kind|conditions|value|target')
 for row in locks:
  rel,rev=row['path'],row['sha'];key='aka' if rel=='.' else S.safe_key(rel)
  with gzip.open(S.OUT/(key+'.'+rev[:12]+'.files.tsv.gz'),'rt') as fs:
   entries=list(csv.DictReader(fs,delimiter='\t'))
  docs={r['path']:r for r in entries if r['disposition']=='derived-doc'}
  if not docs:continue
  blobs={r['path']:r['blob'] for r in entries};o=S.Objects(S.POOL/rel);resolved={}
  for p,r in docs.items():
   if not p.endswith('_source.html'):continue
   oid=r['blob']
   if oid not in cache:
    ct=o.read(oid);raw,anchors=oldlines(ct);hp=headings(ct);cache[oid]=(hp,sig(raw),'',S.license_id(raw[:4500]))
    if S.valid_license(cache[oid][-1]) and hp:
     rs=S.text_facts(hp,raw,True,True,True,False,False,True,None)
     for n,e,kind,ctx,data,target in rs:fact([rel,oid,p,anchors[n-1],anchors[e-1],kind,ctx,data,target])
   hp,oldhash,_,lic=cache[oid]
   candidates=[q for q in (hp,p.split('/docs/')[0]+'/'+hp if '/docs/' in p else hp) if q in blobs]
   if not candidates:
    matches=[q for q in blobs if hp and q.endswith('/'+hp)];candidates=matches if len(matches)==1 else []
   if not candidates:resolved[p]=[('', '', 'Doxygen 嵌入源码；固定树中未唯一匹配该路径')];continue
   q=candidates[0];new=blobs[q]
   if new not in compare:compare[new]=sig(o.read(new))
   verdict='去注释/空白后 token 顺序相同，正文合并到当前源码' if compare[new]==oldhash else '同路径不同文本，历史生成页与当前实现分开'
   resolved[p]=[(q,new,verdict)]
  for p,r in docs.items():
   oid=r['blob'];targets=list(resolved.get(p,[]));q=p.lower()
   if not targets and q.endswith('.html'):
    if oid not in cache:cache[oid]=('','',links(o.read(oid)),None)
    maybe=cache[oid][2]
    for ls in sorted(maybe):
     linked=posixpath.normpath(posixpath.join(posixpath.dirname(p),ls))
     for a,b,c in resolved.get(linked,[]):targets.append((a,b,'生成页的 source link；'+c))
    if not targets:
     targets=[('','','Doxygen 导航、类索引或说明；未见可解析的 source link，独立说明待核')]
   elif not targets and q.endswith(('.md5','.png','.js','.map')):
    base=re.split(r'__(?:incl|coll|inherit|dep)',p)[0]
    link=base+'_source.html'
    targets=[(a,b,'生成图/校验资产回到对应源码；'+why) for a,b,why in resolved.get(link,[])]
    if not targets:targets=[('','','Doxygen 图、哈希、检索 JS 或交互资产；原图文若有独立信息待核')]
   for a,b,c in dict.fromkeys(targets):wr([rel,rev,p,oid,a,b,c])
  o.close()
