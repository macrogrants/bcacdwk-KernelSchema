"""Verify a standalone tree from GFM, each README, article data and reader-facing labels."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from collections import defaultdict,Counter
import csv,re,sys,json
sys.path.insert(0,"/tmp/gpu-wiki-r06-cmarkgfm")
from cmarkgfm import github_flavored_markdown_to_html as gfm
from cmarkgfm.cmark import Options
W=Path(sys.argv[1]).resolve()
D=Path(__file__).resolve().parent
class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.links=[];self.ids=[];self.in_a=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get("id"):self.ids.append(a["id"])
        if tag=="a" and "href" in a:self.links.append([a["href"],""]);self.in_a=True
    def handle_endtag(self,tag):
        if tag=="a":self.in_a=False
    def handle_data(self,s):
        if self.in_a:self.links[-1][1]+=s
files={p for p in W.rglob("*") if p.is_file()}
assert not any(p.is_symlink() or p.name==".git" for p in W.rglob("*"))
pages={};readmes={};stats=Counter()
for p in sorted(x for x in files if x.suffix==".md"):
    s=p.read_text();page=Page();page.feed(gfm(s,options=Options.CMARK_OPT_UNSAFE));pages[p]=page
    assert len(page.ids)==len(set(page.ids)),p
    if p.name=="README.md":readmes[p.parent]=p
    cells=None
    for n,line in enumerate(s.splitlines()):
        if re.match(r'^\|\s*:?-{3}',line):
            hdr=s.splitlines()[n-1]
            assert hdr.startswith("|"),(p,n)
            cells=len(re.split(r'(?<!\\)\|',hdr))
        if cells is not None:
            if not line.startswith("|"):cells=None
            else:
                assert len(re.split(r'(?<!\\)\|',line))==cells,(p,n,line)
                stats["gfm_delimiter_or_data_rows"]+=1
edges=defaultdict(set)
def target(p,u):
    s=urlsplit(u);q=(p.parent/unquote(s.path)).resolve() if s.path else p
    return q,unquote(s.fragment)
for p,page in pages.items():
    for u,label in page.links:
        if urlsplit(u).scheme in ("http","https"):
            stats["external_links"]+=1;continue
        q,frag=target(p,u);assert q in files and q.is_relative_to(W),(p,u)
        if frag:
            assert q in pages and frag in pages[q].ids,(p,u)
            stats["explicit_anchors_reached"]+=1
        edges[p].add(q);stats["local_links"]+=1
assert set(readmes)=={W}|{p for p in W.rglob("*") if p.is_dir()}
for folder,rm in readmes.items():
    for child in folder.iterdir():
        if child==rm:continue
        expected=readmes.get(child,child)
        assert expected in edges[rm],(rm,expected)
        stats["direct_readme_children"]+=1
seen=set();queue=[W/"README.md"]
while queue:
    p=queue.pop()
    if p not in seen:seen.add(p);queue.extend(edges[p]-seen)
assert files==seen
for p in files:
    if p.suffix==".tsv":
        rows=list(csv.reader(p.open(),delimiter="\t"))
        assert len(rows)>1 and all(len(r)==len(rows[0]) for r in rows),p
        owner,=p.parent.glob(p.name.split("-")[0]+"-*.md")
        assert p in edges[owner];stats["tsv_files"]+=1
stats.update(files=len(files),markdown=len(pages),readmes=len(readmes),articles=len(pages)-len(readmes))
# Match visible link text only, then read one target/topic at a time; the negative is a real competing link on that index.
profile="profile/nsight-compute/nvidia-sm103/"
items=[
("programming/cuda-cpp","自动分配","scale 起始行","普通 dtype","入口谓词"),
("programming/cuda-cpp","预置但不返回","return_lse","(out, 同一 lse 对象)","原位 LSE 没变"),
("programming/cuda-cpp","原位 LSE 没变","3.328125","mask[pos]","预置但不返回"),
("programming/cute-cpp","scale padding","640 / 1,280","1,536","TMA"),
("programming/cute-dsl","稀疏 Q=160/256","(160,128)","393,216","GDN 状态"),
("programming/ptx","取回 FP32 和","CCTL.IVALL","multimem.red","multimem_red 的 scope"),
(profile+"2025.4.0.0","完整 stem","C2-copy01","17,288,384","correlation ID"),
(profile+"2025.4.1.0","完整文件名与 action","C2-copy01","17,288,384","多次 launch"),
(profile+"2026.1","合成正控","哨值","2,922,176","周期参考"),
(profile+"2026.1","4096³ BF16 Session","PASS","84,864","合成正控"),
(profile+"2026.1","GB110 字典","37166530","37634170","合成正控"),
(profile+"2026.1","before/after 判胜","0/0","1.25×","stride 1/32"),
(profile+"2026.1.1.0","正控及缺失","哨值","93.78%","分组 GEMM"),
]
route_log=[]
for leaf,phrase,needle,other,skip in items:
    rm=W/leaf/"README.md"
    matches=[(u,label) for u,label in pages[rm].links if phrase in label]
    assert len(matches)==1,(leaf,phrase,matches)
    skipped=[(u,label) for u,label in pages[rm].links if skip in label]
    assert skipped,(leaf,skip)
    u,label=matches[0];q,frag=target(rm,u)
    assert frag and q in files
    section=q.read_text().split(f'<a id="{frag}"></a>',1)[1]
    # Some old pages divide a single topic into detail anchors; end at the next actual H2, skipping the first heading.
    section=re.split(r'\n## (?!#)',section,maxsplit=2)
    selected_section=''.join(section[:2])
    assert needle in selected_section and other in selected_section,(leaf,frag,needle,other)
    route_log.append([leaf,label,str(q.relative_to(W))+"#"+frag,skipped[0][1],1,0])
with (D/"audit3_final_directory_routes.tsv").open("w") as f:
    wr=csv.writer(f,delimiter="\t",lineterminator="\n");wr.writerow(["given_dir","selected_visible_label","selected_body_anchor","competing_visible_label_not_opened","hops","unrelated_bodies_opened"]);wr.writerows(route_log)
print(json.dumps(dict(stats,directory_routes=len(items)),ensure_ascii=False,indent=2))
