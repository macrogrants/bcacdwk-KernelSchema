"""Render the installed Wiki or an isolated export, and audit physical nodes, links and assets."""
import argparse, csv, hashlib, json, re, stat
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options
import mistune

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('wiki',type=Path)
parser.add_argument('output',type=Path,help='existing directory outside the Wiki')
args=parser.parse_args()
wiki=args.wiki.resolve(); out=args.output.resolve()
assert wiki!=out and not out.is_relative_to(wiki)
def rel(p): return str(p.relative_to(wiki))
def table(name,header,rows):
    with (out/f'opt09_b_{name}.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
class HTML(HTMLParser):
    def __init__(self,s):
        super().__init__(convert_charrefs=True)
        self.anchors=[];self.edges=[];self.names=[];self.last_id='';self.href=None;self.heading=None
        self.feed(s);self.close()
    def handle_starttag(self,t,pairs):
        a=dict(pairs)
        if 'id' in a:
            self.last_id=a['id'];self.anchors.append(self.last_id)
        if t=='a' and 'href' in a:
            self.href=a['href'];self.label=[]
        if t=='img':
            self.edges.append((self.last_id,a.get('alt',''),a['src']))
        if t=='h1':self.heading=[]
    def handle_endtag(self,t):
        if t=='a' and self.href is not None:
            self.edges.append((self.last_id,''.join(self.label),self.href));self.href=None
        if t=='h1' and self.heading is not None:
            self.names.append(''.join(self.heading));self.heading=None
    def handle_data(self,t):
        if self.href is not None:self.label.append(t)
        if self.heading is not None:self.heading.append(t)
paths=sorted([wiki,*wiki.rglob('*')]);dirs=[];files=[]
for p in paths:
    mode=p.lstat().st_mode
    assert not p.is_symlink() and all(not s.startswith('.') for s in p.relative_to(wiki).parts),p
    if stat.S_ISDIR(mode): dirs.append(p);wanted=0o755
    else:
        assert stat.S_ISREG(mode),p
        files.append(p);wanted=0o644
    assert stat.S_IMODE(mode)==wanted,p
table('final_sha256',('path','bytes','sha256'),((rel(p),p.stat().st_size,sha(p)) for p in files))
md=[p for p in files if p.suffix=='.md'];all_files=set(files);docs={}; ids={}; overview=[]; by_folder=Counter();technologies=defaultdict(set)
alt=mistune.create_markdown(escape=False,plugins=['table'])
for p in md:
    s=p.read_text();doc=HTML(github_flavored_markdown_to_html(s,options=Options.CMARK_OPT_UNSAFE))
    assert len(doc.anchors)==len(set(doc.anchors)),p
    assert set(doc.anchors)==set(re.findall(r'<a\s+id="([^"]+)"',s)),p
    assert len(doc.names)==1,(p,doc.names)
    if p.name=='README.md':
        other=HTML(alt(s))
        assert other.edges==doc.edges and other.names==doc.names and other.anchors==doc.anchors,p
    else:
        name=re.fullmatch(r'(E\d{5})-([a-z0-9]+(?:-[a-z0-9]+)+)\.md',p.name)
        assert name and name[1] not in ids and re.match(r'^'+name[1]+r'\s+\S',doc.names[0]),(p,doc.names)
        ids[name[1]]=p;overview.append((name[1],rel(p),doc.names[0]));by_folder[p.relative_to(wiki).parts[0]]+=1
        bucket=rel(p).split('/');domain=(bucket[1] if bucket[0]=='programming' else bucket[0])
        technologies[domain].add(int(name[1][1]))
    docs[p]=doc
assert len(set(v[2].split(maxsplit=1)[1] for v in overview))==len(overview),'repeated reader title'
assert technologies=={'hardware':{1},'microbench':{2},'profile':{4},'cuda-cpp':{5},'cute-cpp':{6},'cute-dsl':{7},'ptx':{8},'sass':{9}},technologies
table('ids',('entry','path','rendered_h1'),sorted(overview))
edges=defaultdict(list); incoming=defaultdict(set); rows=[];ext=[];cross=[];all_local=0
A={'hardware','microbench'};B={'programming','profile'}
for p,doc in docs.items():
    for sec,label,href in doc.edges:
        u=urlsplit(href)
        assert label.strip(),(p,href)
        if u.scheme:
            assert u.scheme=='https' and u.netloc,(p,href)
            ext.append((rel(p),label,href));continue
        assert not u.netloc and not u.path.startswith('/') and not u.query,(p,href)
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target in all_files,(rel(p),label,href)
        frag=unquote(u.fragment)
        assert not frag or target in docs and frag in docs[target].anchors,(rel(p),href)
        all_local+=1;edges[p].append((target,frag,label,sec));incoming[target].add(p)
        level0=rel(p).split('/')[0];level1=rel(target).split('/')[0]
        is_cross=(level0 in A and level1 in B or level0 in B and level1 in A)
        if is_cross:cross.append((rel(p),rel(target),frag,label))
        rows.append((rel(p),sec,label,rel(target),frag,int(is_cross)))
table('links',('source','preceding_explicit_anchor','rendered_text','target','fragment','between_A_B'),rows)
table('external',('source','label','https_url'),ext)
directory_rows=[]; expected_children={}; incoming_map={p:set(t for t,_,_,_ in edges[p]) for p in docs}
for folder in dirs:
    index=folder/'README.md';assert index in docs,folder
    expected_children[index]={p/'README.md' if p.is_dir() else p for p in folder.iterdir() if p!=index}
    for p in sorted(expected_children[index]):
        m=[label for t,_,label,_ in edges[index] if t==p]
        assert m,(folder,p)
        directory_rows.append((rel(index),rel(p),'directory' if p.name=='README.md' else 'file',m[0]))
reached=set();pending=[wiki/'README.md']
while pending:
    p=pending.pop()
    if p not in reached:
        reached.add(p);pending.extend(expected_children.get(p,()))
assert reached==all_files
table('children',('in_directory_index','direct_target','kind','rendered_text'),directory_rows)
branches={'by-card':('E10001','execution-limits'),'by-instruction':('E20001','credux-max-f32'),'by-tool':('E40001','gemm-hot'),'by-problem':('E60001','scale-layout')}
root=wiki/'README.md';rb=[]
assert set(docs[root].anchors)==set(branches)
for section,(eid,frag) in branches.items():
    m=[label for target,f,label,s in edges[root] if s==section and target==ids[eid] and f==frag]
    assert len(m)==1,(section,m)
    rb.append((section,eid,rel(ids[eid]),frag,m[0]))
table('root',('root_anchor','entry','target','target_fragment','rendered_text'),rb)
assets=[];datas=0;counts=Counter()
for p in files:
    if p.suffix=='.md':continue
    prefix=rel(p).split('/')[0]
    direct=[r.name[:6] for r in incoming[p] if r in ids.values()]
    owner=next((e for e,f in ids.items() if e==p.name[:6]),'')
    if p.suffix=='.tsv':
        assert owner and ids[owner] in incoming[p],p
        with p.open(newline='') as f: lines=list(csv.reader(f,delimiter='\t'))
        assert len(lines)>1 and all(len(r)==len(lines[0]) for r in lines),p
        num=len(lines)-1;datas+=num;kind='article data'
        idx=(p.parent/'README.md').read_text()
        for l in idx.splitlines():
            if '('+p.name+')' in l and (m:=re.search(r'\|\s*(\d+) 行',l)):assert int(m[1])==num,(p.name,m[1],num)
    elif prefix=='examples':
        kind='example source or input';num=''
        group=p.parent/'README.md'
        assert any(q in ids.values() for q in (incoming[group]|incoming[p]|{t for t,_,_,_ in edges[group]})),p
    else:
        kind='license';num='';assert p.name=='CycleScope-LICENSE.txt'
    assert p.parent/'README.md' in incoming[p],p
    counts[kind]+=1;assets.append((rel(p),kind,num,owner,','.join(sorted(direct)),rel(p.parent/'README.md')))
table('assets',('file','kind','data_rows','article_id_if_same_number','incoming_article_ids','direct_directory_index'),assets)
assert len(files)==len(reached) and len(ids)==205 and len(md)==len(dirs)+len(ids) and sum(counts.values())+len(md)==len(files)
summary={'files':len(files),'directories_with_readme':len(dirs),'markdown':len(md),'articles':len(ids),'article_categories':by_folder,'rendered_links_local':all_local,'rendered_links_optional_https':len(ext),'unique_https':len({v[-1] for v in ext}),'explicit_anchors':sum(len(d.anchors) for d in docs.values()),'direct_targets':len(directory_rows),'reachable_by_direct_directory_indexes':len(reached),'cross_hardware_or_microbench_to_profile_or_programming_bidirectional':len(cross),'example_groups':len(list((wiki/'examples').glob('*/README.md'))),'assets':counts,'article_data_rows':datas,'sha256_manifest':sha(out/'opt09_b_final_sha256.tsv')}
(out/'opt09_b_validation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
