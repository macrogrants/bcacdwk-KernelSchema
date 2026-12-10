"""Audit a stand-alone wiki. Persist hashes/aggregates for formal queries, never their raw records."""
import argparse, csv, gzip, hashlib, json, os, re, subprocess, sys, tempfile
from collections import Counter, defaultdict, deque
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

D=Path(__file__).resolve().parent
H=Path.home()
parser=argparse.ArgumentParser()
parser.add_argument("wiki",type=Path)
parser.add_argument("tag")
parser.add_argument("--evidence",action="store_true")
args=parser.parse_args(); W=args.wiki.resolve()
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def read(file):
    opener=gzip.open if file.suffix==".gz" else open
    with opener(file,"rt") as source:
        return list(csv.DictReader(source,delimiter="\t"))
def rows(name):
    return read(D/(name+".tsv"))
def run(cmd,**kw):
    return subprocess.check_output(cmd,**kw)
def git(repopath,*cmd):
    return run(["git","--no-optional-locks","-C",str(repopath),*cmd])
def write(name,heads,items):
    with (D/("gap09_a_"+name+"_"+args.tag+".tsv")).open("w") as f:
        writer=csv.writer(f,delimiter="\t",lineterminator="\n");writer.writerow(heads);writer.writerows(items)
def lines_json(x):
    return dict(sorted(x.items()))
sys.path.insert(0,"/tmp/gpu-wiki-r06-cmarkgfm")
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options
class Href(HTMLParser):
    def __init__(self):
        super().__init__();self.anc=set();self.links=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if "id" in attrs:self.anc.add(attrs["id"])
        if tag=="a" and "href" in attrs:self.links.append(attrs["href"])
paths=set(W.rglob("*"));assert all(not p.is_symlink() for p in paths)
files={p for p in paths if p.is_file()};md={p for p in files if p.suffix==".md"}; index={p.parent:p for p in md if p.name=="README.md"}
assert {W}|{p for p in paths if p.is_dir()}==set(index)
table_rows=0
for p in md:
    lines=p.read_text().splitlines();width=None
    for i,s in enumerate(lines):
        if not (s.startswith("|") and s.rstrip().endswith("|")):width=None;continue
        n=len(re.split(r"(?<!\\)\|",s))-2
        if i+1<len(lines) and re.match(r"^\|\s*:?---",lines[i+1]):width=n
        if width is not None:assert n==width,(p,i+1,width,n);table_rows+=1
pages={};links=[]; graph=defaultdict(set);urlcount=Counter()
for p in md:
    doc=Href();doc.feed(github_flavored_markdown_to_html(p.read_text(),options=Options.CMARK_OPT_UNSAFE));pages[p]=doc
for p,doc in pages.items():
    for u in doc.links:
        url=urlsplit(u)
        if url.scheme in ("http","https"):urlcount[u]+=1;continue
        assert not (url.scheme or url.netloc),u
        q=(p.parent/unquote(url.path)).resolve() if url.path else p
        assert q.is_relative_to(W) and q in files,(p,u)
        frag=unquote(url.fragment)
        if frag:assert frag in pages[q].anc,(p,u)
        graph[p].add(q);links.append((p.relative_to(W),q.relative_to(W),frag))
for folder,entry in index.items():
    for child in folder.iterdir():
        if child!=entry:assert (index.get(child,child) in graph[entry]),(folder,child)
seen=set();todo=[index[W]]
while todo:
    p=todo.pop()
    if p not in seen:seen.add(p);todo.extend(graph[p]-seen)
assert seen==files
body={};
for p in md:
    if p not in set(index.values()):
        num=p.name.split("-")[0];assert re.fullmatch("E[0-9]{5}",num) and num not in body and num in p.read_text().splitlines()[0];body[num]=p
for p in files:
    if p.suffix==".tsv":
        assert p in graph[body[p.name.split("-")[0]]]; gr=list(csv.reader(p.open(),delimiter="\t")); assert len(gr)>1 and all(len(x)==len(gr[0]) for x in gr)
order=rows("gap08_final_orders"); candidates=rows("gap08_final_candidates");linkset={(r['R03_input'],key) for r in candidates for key in r['orders'].split(',') if key}
assert linkset=={(i,o['R03_order']) for o in order if not o['R03_inputs'].startswith('supplement') for i in o['R03_inputs'].split()}
for o in order:
    p,_,anchor=o["R06_checked_anchor"].partition("#");assert anchor in pages[W/p].anc
extra=[x for x in rows("gap05_a_orders") if any("extra" in str(v) for v in x.values())]
base={Path(r['path']).name.split('-')[0] for r in rows("gap01_a_wiki") if re.match(r"E\d+-.*\.md$",Path(r["path"]).name)}
add=sorted(set(body)-base)
new={r["E"]:r for r in rows("gap08_a_new_entries")};assert set(add)==set(new)
ans={"wiki":str(W),"regular_files":len(files),"readmes":len(index),"direct_children":sum(len(list(d.iterdir()))-1 for d in index),"local_links":len(links),"anchor_links":sum(bool(v[2]) for v in links),"external_unique_urls":len(urlcount),"reachable":len(seen),"bodies":Counter(p.relative_to(W).parts[0] for p in body.values()),"gfm_table_lined_rows":table_rows,"tsv":sum(p.suffix==".tsv" for p in files),"example_inputs_code":sum(p.is_relative_to(W/"examples") and p.name!="README.md" and "LICENSE" not in p.name for p in files),"license_files":sum("LICENSE" in p.name for p in files),"added_E":add,"new_primary":Counter(r['首建主要来源'] for r in new.values()),"orders_by_round":Counter(x["owner"] for x in order if not x["R03_inputs"].startswith("supplement")),"supplements":[x["R03_order"] for x in order if x["R03_inputs"].startswith("supplement")],"r03_inputs":len(candidates),"mapped_inputs":len({i for i,o in linkset}),"edges":len(linkset),"g_topics":len(rows("gap08_b_boundaries"))}
write("routes",["E","path","叶索引链接","初建主源"],[[e,body[e].relative_to(W),str(body[e] in graph[index[body[e].parent]]),new[e]['首建主要来源']] for e in add])
def issue_fw():
    rec=[];ptx=(W/"examples/disassembly/tmem_x8.ptx").read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for target in ("sm_103a","sm_103f","sm_103"):
            for n in (8,7):
                variant=ptx.replace(".target sm_103a",".target "+target)
                if n==7:variant=variant.replace(",r7}", "}")
                p=Path(tmp)/"probe.ptx";p.write_text(variant);obj=p.with_suffix(".cubin")
                g=subprocess.run(["ptxas","-arch="+target,str(p),"-o",str(obj)],capture_output=True)
                errors=g.stderr.decode();v=sha(g.stderr)
                if target=="sm_103" or n==7:assert g.returncode>0
                else:
                    assert not g.returncode
                    sass=run(["cuobjdump","--dump-sass",str(obj)]).decode();v=", ".join(re.findall(r"\b(?:LD|ST)TM\.x8(?:\.\w+)?",sass))
                    assert "PACK16BIT" in v and "EXPAND16BIT" in v
                rec.append([target,n,g.returncode,errors.count("Argument vector size mismatch"),v])
    return rec
write("builds",["target","寄存器个数","rc","向量诊断数","反汇编/诊断SHA"],issue_fw())
if args.evidence:
    mounts={r["mount"]:r for r in rows("gap01_a_mounts")}
    def repo(r):return Path(r["read_from"]).expanduser()
    table=rows("gap06_a_shard_verdicts")
    counts=Counter();shards=set()
    for k,r in mounts.items():
        data=git(repo(r),"ls-tree","-r","-z",r["pin"])
        for entry in data.split(b"\0"):
            if not entry:continue
            meta,_,name=entry.partition(b"\t")
            if meta.split()[1]!=b"blob":continue
            name=name.decode();top=name.split('/')[0] if '/' in name else '.'
            counts[k,r['pin'],top]+=1
        if r["parent"]:
            parent=mounts[r["parent"]];rel=k if r["parent"]=="." else k.removeprefix(r["parent"]+"/")
            line=git(repo(parent),"ls-tree",r["parent_pin"],"--",rel).decode();assert r["pin"] in line and line.startswith("160000 "),k
    assert counts=={(x["mount"],x["pin"],x["top"]):int(x["native_positions"]) for x in table}
    ans["H1"]={"mounts":len(mounts),"distinct_pins":len({v['pin'] for v in mounts.values()}),"shards_from_locked_trees":len(counts),"positions":sum(counts.values()),"R06_verdicts":Counter(x["R06_reader_scope"] for x in table)}
    prior={r['uid'] for r in read(D.parent/'gpu_wiki_supervisor_20261203/r18_fix_a_ath_union.tsv.gz')};union=[len(prior)]
    for name in ['gap01_b_new_ids','gap03_b_new_ids','gap04_b_new_ids','gap06_b_new_ids']:
        prior.update(next(iter(r.values())) for r in rows(name));union.append(len(prior))
    def ids(o):
        if isinstance(o,list):return {u for a in o for u in ids(a)}
        if not isinstance(o,dict):return set()
        return {v for k,v in o.items() if k in ("id","uid") and isinstance(v,str) and ":" in v}|{u for k,v in o.items() if k!="query" for u in ids(v)}
    a=H/'athanor'
    h2=[('verify',['verify']),('TMEM-ILP-MMA',['search','TMEM neutral warp coactive MMA four read warps ILP 8 Little law bandwidth','--limit','8']),('layout-F',['search','M64 row tag lower upper half Layout F m-tag read tensor memory warp','--limit','8']),('FP4-model',['derive','peak_tflops','--precision','fp4','--operand-form','ts']),('BF16-model',['derive','peak_tflops','--precision','bf16','--operand-form','ss'])]
    observed=set();receipts=[]
    for topic,av in h2:
        g=subprocess.run(["bash","b300kb/tools/query.sh",*av],cwd=a,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True);raw=g.stdout;j=json.loads(raw);found=ids(j);observed|=found
        receipts.append([topic,av[0],sha(raw),len(found),len(found-prior)])
        if topic=='verify':
            ans['overall']=j['atoms'],j['atoms_probe_harness'],j['atoms_pending_review'];ans['live_verify']={k:j.get(k) for k in ('ok','n_pass','n_checks')};ans['verify_exit']=g.returncode;print('verify summary',ans['live_verify'],file=sys.stderr,flush=True)
        if topic.endswith('model'):
            assert ('8196.7' if topic.startswith('FP4') else '2290.0') in raw.decode()
    ans["H2"]={"named_after_R18_R01_R03_R04_R06":union,"formal_queries":len(h2),"observed_before_get":len(observed),"newly_observed_before_get":len(observed-prior),"fixed_commit":git(a,'rev-parse','HEAD').decode().strip()}
    # Only IDs the API actually returned qualify for a followup get.
    for uid in sorted(observed-prior):
        raw=run(["bash","b300kb/tools/query.sh","get",uid],cwd=a,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
        j=json.loads(raw);assert j.get('found') and j.get('id')==uid;receipts.append(["confirmed-"+sha(uid.encode())[:12],"get",sha(raw),1,1])
    write("formal",["题名","verb","输出SHA256","实名数","相对R06累计首次"],receipts)
    ans["H2"]["named_after_R09A_own"]=len(prior|observed)
out=D/("gap09_a_checks_"+args.tag+".json")
out.write_text(json.dumps(ans,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(ans,ensure_ascii=False))
