import re,hashlib,mistune
from pathlib import Path
from urllib.parse import unquote,urlsplit
from html.parser import HTMLParser
from collections import defaultdict,Counter
from r15_b_common import W,D,allrows,dump
W=D/'r15_stage/gpu_wiki'
class P(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.href=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id'in d:self.ids.append(d['id'])
  if tag=='a' and 'href'in d:self.href.append(d['href'])
def main():
 files={p.relative_to(W).as_posix():p for p in W.rglob('*.md')};ids={};links={};issues=[];info=[];renderer=mistune.create_markdown(escape=False,plugins=['table'])
 for n,p in files.items():
  s=p.read_text()
  # Fixed literal id markers and hrefs in link tokens render through inline HTML; Markdown code, including shell fragments, is inert.
  parser=P();parser.feed(renderer(s));ids[n]=set(parser.ids);links[n]=parser.href
  if n.startswith(('programming/','profile/')) or n=='README.md':
   for key,num in Counter(parser.ids).items():
    if num>1:issues.append([n,'duplicate id',key])
   info.append([n,len(s.encode()),len(s.splitlines()),len(parser.ids),len(parser.href),hashlib.sha256(s.encode()).hexdigest()])
 for n,hr in links.items():
  if not (n.startswith(('programming/','profile/')) or n=='README.md'):continue
  for l in hr:
   u=urlsplit(l)
   if u.netloc or u.scheme:continue
   path=(W/n).parent /unquote(u.path) if u.path else W/n
   try:dest=path.resolve().relative_to(W).as_posix()
   except ValueError:issues.append([n,'out of wiki',l]);continue
   if dest not in files:issues.append([n,'missing page',l])
   elif u.fragment and unquote(u.fragment) not in ids[dest]:issues.append([n,'missing fragment',l])
 for r in allrows('r13_b_anchors.tsv'):
  if r['anchor'] not in ids.get(r['page'],[]):issues.append([r['page'],'original anchor missing',r['anchor']])
 dump('r15_b_publication.tsv','path bytes lines rendered_ids rendered_links sha256',sorted(info));dump('r15_b_link_issues.tsv','page type value',issues)
 print('B pages',len(info),'issues',len(issues),Counter(i[1] for i in issues),flush=True)
if __name__=='__main__':main()
