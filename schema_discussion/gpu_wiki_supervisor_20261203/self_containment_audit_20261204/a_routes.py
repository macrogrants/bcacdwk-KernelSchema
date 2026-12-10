"""Offline render + source cross-check. Uses the provided directory as the only document root."""
from pathlib import Path
from collections import Counter, defaultdict, deque
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import urlsplit, unquote, quote
from html.parser import HTMLParser
from html import unescape
import csv, hashlib, re, unicodedata, os, gzip
import mistune
W=Path('/home/shaohanyong.shy/KernelSchema/gpu_wiki')
D=Path(__file__).parent
EXPLICIT=re.compile(r'https?://[A-Za-z0-9_~:/?#\[\]@!$&\x27*+,;=.%-]+',re.I)
NAMES=re.compile(r'(?<![A-Za-z0-9_])(aka|atrex-kernel-agent|ath|athanor|b300kb)(?![A-Za-z0-9_])',re.I)
DEFS=re.compile(r'^ {0,3}\[([^\]]+)\]:\s*(\S+)')
INLINE=re.compile(r'\]\(([^\s)]+)\)')
REFS=re.compile(r'\]\[([\w-]+)\]')
ATTR=re.compile(r'\b(?:id|name)=[\x22\x27]([^\x22\x27]+)[\x22\x27]',re.I)

def write(name,rows):
 op=gzip.open if name.endswith('.gz') else open
 with op(D/name,'wt',newline='') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)

class DOM(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True); self.ids=set(); self.dup=Counter(); self.hrefs=[]; self.h=None; self.heads=Counter()
 def handle_starttag(self,t,attrs):
  kw=dict(attrs)
  for k in ['id','name']:
   if k=='name' and t!='a': continue
   if v:=kw.get(k):
    if v in self.ids:self.dup[v]+=1
    self.ids.add(v)
  for k in ['href','src','poster','data','srcset']:
   if k=='data' and t!='object':continue
   if k in kw:self.hrefs.extend([x.strip().split(' ')[0] for x in kw[k].split(',')] if k=='srcset' else [kw[k]])
  if re.fullmatch('h[1-6]',t): self.h=[]
 def handle_endtag(self,t):
  if re.fullmatch('h[1-6]',t) and self.h is not None:
   s=''.join(self.h).lower().replace(' ','-'); s=''.join(c for c in s if c in '_-' or unicodedata.category(c)[0] not in 'PCSZ'); n=self.heads[s]; self.heads[s]+=1; self.ids.add(s+(f'-{n}' if n else '')); self.h=None
 def handle_data(self,data):
  if self.h is not None:self.h.append(data)

def render(p):
 p=Path(p); page=str(p.relative_to(W)); s=p.read_text(); lines=s.splitlines(); sha=hashlib.sha256(p.read_bytes()).hexdigest(); dom=DOM(); rendered=mistune.create_markdown(escape=False,plugins=['table','url','strikethrough'])(s); dom.feed(rendered); dom.close();
 defs={}; ref=defaultdict(list); dests=defaultdict(list); names=defaultdict(set); net=Counter(); fenced=False
 for i,line in enumerate(lines,1):
  masked=EXPLICIT.sub('',line)
  for match in NAMES.finditer(masked):names[match[1].lower()].add(i)
  for u in EXPLICIT.findall(line):net[u]+=1
  if re.match(r'^ {0,3}(```|~~~)',line):fenced=not fenced; continue
  if fenced:continue
  if m:=DEFS.match(line):defs[m[1].lower()]=(m[2].strip('<>'),i);continue
  for u in INLINE.findall(line):dests[unescape(u)].append(i)
  for k in REFS.findall(line):ref[k.lower()].append(i)
 for k,rr in ref.items():
  if k in defs:dests[unescape(defs[k][0])].extend(rr)
 return (page,len(lines),sha,dom.ids,dom.dup,Counter(dom.hrefs),dict(dests),dict(names),net,{k:v for k,v in ref.items() if k not in defs},defs)

def main():
 docs=sorted(W.rglob('*.md')); assets=[x for x in W.rglob('*') if x.is_file() and x.suffix!='.md']; syms=[x for x in W.rglob('*') if x.is_symlink()]; rows=list(ProcessPoolExecutor(6).map(render,docs)); ids={x[0]:x[3] for x in rows}; lists=Counter(); totals=Counter(); extern=[]; local=[]; anomalies=[]; index=[]; adj=defaultdict(set); defsrows=[]; urlall=set(); netraw=set()
 for page,n,sha,anchors,dupes,hrefs,dests,names,net,undef,defs in rows:
  pp=W/page; seen=Counter(); flat=Counter(); netraw.update(net)
  for u,count in hrefs.items():
   f=urlsplit(u); scheme=f.scheme.lower(); slines=dests.get(u,[]) or dests.get(unquote(u),[]); ln=','.join(map(str,sorted(slines)))
   if scheme in ['https','http']:
    kind='http(s)'; urlall.add(u); extern.append((page,ln,count,u));
   elif scheme or f.netloc:kind='other-scheme-or-host'; anomalies.append((page,ln,kind,u))
   else:
    dest=(pp.parent/unquote(f.path)).resolve() if f.path else pp; frag=unquote(f.fragment); target=os.path.relpath(dest,W)
    if not dest.is_relative_to(W):kind='escape'
    elif not dest.exists():kind='missing-file'
    elif dest.is_dir():kind='directory'
    elif frag and frag not in ids.get(target,set()):kind='missing-fragment'
    elif frag:kind='local-fragment'
    else:kind='local-file'
    local.append((page,ln,count,kind,u,target,frag))
    if kind in ['local-fragment','local-file']:adj[page].add(target)
   totals[kind]+=count; seen[kind]+=count
  for u,lns in dests.items():
   encoded=quote(unquote(u),safe=':/#?/[]@!$&\x27()*+,;=~%-')
   available=hrefs[u] or hrefs[encoded]
   if available!=len(lns):
    detail='source-local-render-count' if not re.match(r'^https?://',u,re.I) else 'source-http-render-count'; anomalies.append((page,','.join(map(str,lns)),detail,f'{len(lns)} source / {available} rendered   {u}'))
  for u,ct in dupes.items(): anomalies.append((page,'','duplicate-rendered-id',f'{u} {ct}'))
  for k,lns in undef.items(): anomalies.append((page,','.join(map(str,lns)),'undefined-reference-candidate',k))
  for k,(u,ln) in defs.items():defsrows.append((page,ln,k,u,hrefs[unescape(u)]))
  for key in seen:lists[key]+=1
  index.append([page,n,sha,len(anchors),sum(seen.values()),seen['local-fragment']+seen['local-file'],seen['http(s)'],len(net),*[','.join(map(str,sorted(names.get(k,[])))) for k in ('aka','atrex-kernel-agent','ath','athanor','b300kb')]])
 reach={'README.md'};todo=deque(reach)
 while todo:
  p=todo.popleft()
  for v in adj[p]-reach:reach.add(v);todo.append(v)
 write('a_all_pages.tsv',[['relative_page','lines','sha256','rendered_named_plus_heading_ids','all_rendered_refs','valid_wiki_ref_occurrences','http_href_occurrences','distinct_http_url_tokens_in_source','AKA_lines','atrex-kernel-agent_lines','ATH_lines','athanor_lines','b300kb_lines','reachable_from_readme']]+[r+[str(r[0] in reach)] for r in index]);write('a_all_local_routes.tsv',[('source_page','source_lines','rendered_count','status','target','resolved_wiki_relative','fragment')]+local);write('a_all_external_routes.tsv.gz',[('source_page','source_lines_if_literal','rendered_count','external_href')]+extern);write('a_all_render_differences.tsv',[('source_page','source_lines','status','evidence')]+anomalies);write('a_all_reference_defs.tsv',[('source_page','line','label','dest','total_rendered_dest_occurrences')]+defsrows)
 print('all docs',len(docs),'other assets',len(assets),'symlinks',len(syms),'dirs',len([p for p in W.rglob('*') if p.is_dir()]),'reach',len(reach),'unreachable',set(ids)-reach); print('rendered pages',lists,'occurrences',totals,'distinct http hrefs',len(urlall),'source http tokens',len(netraw)); print('cross-check',Counter(r[2] for r in anomalies),'ref definitions',len(defsrows));
 for sel in [index,[r for r in index if r[0]=='README.md' or r[0].split('/')[0] in ['hardware','microbench']]]:
  aka={r[0] for r in sel if r[8] or r[9]};ath={r[0] for r in sel if r[10] or r[11] or r[12]}; print('scope',len(sel),'aka',len(aka),'ath',len(ath),'either',len(aka|ath),'both',len(aka&ath),'HTTP',sum(bool(r[6]) for r in sel))
if __name__=='__main__':main()
