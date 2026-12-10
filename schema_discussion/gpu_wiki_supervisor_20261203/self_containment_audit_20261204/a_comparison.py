"""Independent CommonMark rendering with table, strikethrough, raw HTML, and no guessed URLs."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import urlsplit,unquote
from pathlib import Path
from markdown_it import MarkdownIt
from a_routes import W, D, DOM, write
import csv,gzip

def render(p):
 s=p.read_text(); md=MarkdownIt('commonmark',{'html':True,'maxNesting':100}).enable(['table','strikethrough']); dom=DOM();dom.feed(md.render(s));dom.close();return (str(p.relative_to(W)),Counter(dom.hrefs),dom.ids)

def main():
 rows=list(ProcessPoolExecutor(6).map(render,sorted(W.rglob('*.md')))); ids={p:a for p,h,a in rows}; totals=Counter(); pages=Counter(); ur=set(); cats=Counter(); refs=[]; ext=[]; gfm=Counter(); mdit=Counter(); extorig={}; dang=[]
 for page,h,a in rows:
  c=Counter()
  for dest,count in h.items():
   u=urlsplit(dest)
   if u.scheme in ['http','https']:
    cat='network';ur.add(dest); mdit[page,dest]+=count; ext.append([page,count,dest]);
   elif u.scheme or u.netloc:cat='other'
   else:
    t=(W/page).parent/unquote(u.path) if u.path else W/page;abs_t=t.resolve()
    if not abs_t.is_relative_to(W):cat='escape'
    elif not abs_t.is_file():cat='missing-file'
    elif u.fragment and unquote(u.fragment) not in ids[str(abs_t.relative_to(W))]:cat='missing-id'
    else:cat='local';refs.append([page,count,dest])
    if cat!='local':dang.append((page,count,dest,cat))
   c[cat]+=count
  totals.update(c);pages.update(c.keys())
 primary=list(csv.DictReader(open(D/'a_all_local_routes.tsv'),delimiter='\t'));other=Counter({(r['source_page'],r['target']):int(r['rendered_count']) for r in primary}); mine=Counter({(page,u):n for page,n,u in refs}); print('render no-bare-link extension',totals,pages,'external distinct',len(ur),'missing-failed',dang[:10],'local diff',sum((other-mine).values()),sum((mine-other).values()));
 for r in csv.DictReader(gzip.open(D/'a_all_external_routes.tsv.gz','rt'),delimiter='\t'):
  pair=(r['source_page'],r['external_href']);gfm[pair]+=int(r['rendered_count']);extorig[pair]=r['source_lines_if_literal']
 diffs=[]
 for (p,u),ct in sorted((gfm-mdit).items()):diffs.append([p,ct,u,'Mistune+url only',extorig[p,u]])
 for (p,u),ct in sorted((mdit-gfm).items()):diffs.append([p,ct,u,'markdown-it only',extorig.get((p,u), '')])
 write('a_all_autolink_differences.tsv',[('source_page','extra_count','target','renderer','source_lines_when_authored')]+diffs)
 write('a_all_markdownit_http.tsv.gz',[('source_page','count','href')]+ext)
 print('external renderer delta',sum((gfm-mdit).values()),sum((mdit-gfm).values()),'pages',len({p for p,u in gfm-mdit}),len({p for p,u in mdit-gfm}))
if __name__=='__main__':main()
