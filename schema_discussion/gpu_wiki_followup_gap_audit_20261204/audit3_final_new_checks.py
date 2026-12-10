"""Re-read exact-collector dictionary/reports, execute public host argument flow and check leaf routes."""
import ast,csv,hashlib,io,os,re,subprocess,sys
from pathlib import Path
from types import SimpleNamespace as NS
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
D=Path(__file__).resolve().parent
wiki=Path(sys.argv[1]).resolve()
sdk=Path(sys.argv[2]).resolve()
refs=Path(sys.argv[3]).resolve()
study=Path(sys.argv[4]).resolve()
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def text(p):return p.read_text()
def out(cmd):return subprocess.check_output(cmd,text=True)
exe=sdk/"ncu"
version=out([exe,"--version"]).strip().splitlines()[-1]
assert "2025.4.0.0 (build 36690805)" in version
print(version)
deb=sdk.parents[4]/"package.deb"
assert digest(deb)=="79b6372db63fd5f4224d3e6eabed150fdee0ea7d22afe6a8323f6fa7f94afda0"
section=text(sdk/"sections/SchedulerStatistics.section")
m={"smsp__warps_eligible.avg.per_cycle_active":"warp","smsp__issue_active.avg.pct_of_peak_sustained_active":"%"}
query=out([exe,"--query-metrics-mode","suffix","--chips","gb110","--metrics","smsp__warps_eligible,smsp__issue_active","--csv"])
rows=list(csv.reader(io.StringIO(query)))
matches=[v for v in rows if v[0] in m]
assert len(matches)==2
for name,typ,units,description,*_ in matches:
    assert typ=="Counter" and m[name]==units and 'Name: "'+name+'"' in section
with (D/"audit3_final_ncu_dictionary.tsv").open("w") as f:
    wr=csv.writer(f,delimiter="\t",lineterminator="\n");wr.writerow(rows[0]);wr.writerows(matches)
print("GB110 suffix rows",[(r[0],r[2]) for r in matches])
sys.path.insert(0,str(sdk/"extras/python"))
import ncu_report
files=sorted([*study.glob("campaign-*/ncu/*.ncu-rep"),*(study/"gemm-profile-hot").rglob("*.ncu-rep")])
assert len(files)==34
for file in files:
    report=ncu_report.load_report(str(file));assert report.num_ranges()==1
    rng=report.range_by_idx(0);assert rng.num_actions()==1
    assert not (set(m)&set(rng.action_by_idx(0).metric_names()))
actual=out([exe,"--import",files[0],"--page","raw","--csv","--print-units","base"])
assert "gpu__time_duration.sum" in actual and "dram__bytes_read.sum" in actual
print("34 original actions: both scheduler keys absent; actual first-file raw/base import succeeded")
src=refs/"flash-attention/flash_attn/cute/interface.py"
mod=ast.parse(text(src))
def top(name):return next(n for n in mod.body if getattr(n,"name","")==name)
public=top("flash_attn_func");cls=top("FlashAttnFunc")
fwd,bwd=(next(n for n in cls.body if getattr(n,"name","")==name) for name in ("forward","backward"))
def strip(node):
    node.decorator_list=[];node.returns=None
    for p in node.args.args+node.args.kwonlyargs:p.annotation=None
    return node
def body(ns,*nodes):exec(compile(ast.fix_missing_locations(ast.Module(list(nodes),[])),str(src),"exec"),ns)
capture=[]
def backward(*args,**kw):
    capture.append(("ordinary-bwd",kw["block_sparse_tensors"]))
    return (None,)*3
def forward(*args,**kw):
    capture.append(("forward",kw["block_sparse_tensors"]))
    return (None,)*4
class Ctx:
    def set_materialize_grads(self,flag):assert flag is False
    def save_for_backward(self,*values):self.saved_tensors=values
scope=dict(_flash_attn_fwd=forward,_flash_attn_bwd=backward,FlashAttnFunc=NS(),torch=NS(),math=__import__("math"))
body(scope,strip(public),strip(fwd),strip(bwd))
class Q:
    shape=(1,64,8,128)
q=Q()
ctx=Ctx()
scope["FlashAttnFunc"].apply=lambda *args:scope["forward"](ctx,*args)
for a,b in [("fwd-only",None),("fwd","bwd")]:
    capture.clear()
    scope["flash_attn_func"](q,q,q,softmax_scale=1.,block_sparse_tensors=a,block_sparse_tensors_bwd=b)
    scope["backward"](ctx,object(),None)
    assert capture==[("forward",a),("ordinary-bwd",b)]
    print("public call traces",capture)
for module,routine in (("prefill","trtllm_batch_context_with_kv_cache"),("decode","trtllm_batch_decode_with_kv_cache")):
    module_source=refs/"flashinfer/flashinfer"/(module+".py")
    tree=ast.parse(text(module_source))
    fn=next(n for n in tree.body if getattr(n,"name","")==routine)
    call,=[x for x in ast.walk(fn) if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=="run_func" and any(ast.unparse(arg)=="o_sf_scale or -1.0" for arg in x.args)]
    scale,=[arg for arg in call.args if ast.unparse(arg)=="o_sf_scale or -1.0"]
    values=[eval(compile(ast.Expression(scale),str(module_source),"eval"),{"o_sf_scale":v}) for v in (2.0,0.0)]
    assert values==[2.0,-1.0]
    print(module,"actual launch expression outputs for 2.0/0.0",values)
# Pinned DSL source, per-component comparison, masks and values actually passed to copy.
cutfile=refs/"cutlass/examples/python/CuTeDSL/cute/ampere/kernel/elementwise/elementwise_add.py"
for token in ("idC = cute.make_identity_tensor(mC.shape)","thrCrd = thr_copy_C.partition_S(blkCrd)","val = cute.elem_less(thrCrd[i], shape)","frgPred[i] = val","thrA, frgA, pred=frgPred","thrB, frgB, pred=frgPred","frgC, thrC, pred=frgPred"):
    assert token in text(cutfile)
had=refs/"quack/quack/transform/hadamard.py"
for token in ("self.copy_vecsize = math.gcd(self.vecsize, self.N)","tXrX.fill(tXrX.element_type.zero)","offset < row_stride","if row_is_valid:","cute.copy(tail_store_copy, tOrO, tOgO, pred=tOpO)","cute.arch.cp_async_commit_group()","cute.arch.cp_async_wait_group(0)"):
    assert token in text(had)
doc=next(wiki.rglob("E70003-*.md")).read_text()
sample=re.search(r'<a id="predicated-tail">.*?```python\n(.*?)\n```',doc,re.S).group(1)
exec(sample,{})
print("scalar tail example and fixed-source predicate, zero-fill, commit and store checks passed")
sys.path.insert(0,"/tmp/gpu-wiki-r06-cmarkgfm")
from cmarkgfm import github_flavored_markdown_to_html as gfm
from cmarkgfm.cmark import Options
class Page(HTMLParser):
    def __init__(self):super().__init__();self.active=False;self.links=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get("id"):self.ids.add(a["id"])
        if tag=="a" and a.get("href"):self.links.append([a["href"],""]);self.active=True
    def handle_endtag(self,tag):
        if tag=="a":self.active=False
    def handle_data(self,s):
        if self.active:self.links[-1][1]+=s
def parsed(path):
    p=Page();p.feed(gfm(text(path),options=Options.CMARK_OPT_UNSAFE));return p
items=[("microbench/nvidia/b300","SHFL.BFLY / shuffle","dependency-variants"),
       ("microbench/nvidia/b300/arithmetic","SHFL.BFLY / shuffle","dependency-variants"),
       ("programming/cute-dsl","动态 M 尾块","predicated-tail"),
       ("programming/cute-dsl","独立 block_sparse_tensors_bwd","sm103-backward-sparse"),
       ("profile/nsight-compute/nvidia-sm103/2025.4.0.0","eligible warps 很低","scheduler")]
with (D/"audit3_final_new_routes.tsv").open("w") as f:
    wr=csv.writer(f,delimiter="\t",lineterminator="\n");wr.writerow(("given_dir","visible_label","target","first_body","others"))
    for leaf,term,anchor in items:
        u,label=next((u,l) for u,l in parsed(wiki/leaf/"README.md").links if term in l)
        url=urlsplit(u);file=(wiki/leaf/unquote(url.path)).resolve()
        assert url.fragment==anchor and anchor in parsed(file).ids
        wr.writerow((leaf,label,u,1,0))
print("all five direct leaf targets and explicit GFM anchors verified")
