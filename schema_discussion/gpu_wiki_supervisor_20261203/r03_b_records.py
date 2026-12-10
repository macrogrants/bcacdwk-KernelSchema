"""Resolve every migrated AKA record to a pinned blob and split its source sections.
Derived locators only. Never copy narrative, embedded code, unpublished measurements or tables."""
import collections
import csv
import hashlib
import json
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
REPO = pathlib.Path.home() / "atrex-kernel-agent"
REV = "e09aea9a1c888171d188559398e9d9ebe5b9eadf"
OLD = "ebce3d754c46287d8008352c0a012b12f4f0651c"
def git(*args):
    return subprocess.check_output(["git", "-C", str(REPO), *args])
def files(rev, path):
    entries = git("ls-tree", "-r", "-z", rev, path).split(b"\0")
    return {p.decode(): m.split()[-1].decode() for e in entries if e for m,p in [e.split(b"\t",1)]}
def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def tsv(name, fields):
    out=(HERE / name).open("w")
    writer=csv.writer(out,delimiter="\t",lineterminator="\n")
    writer.writerow(fields.split("|"))
    return out,writer.writerow
def flatten(obj, prefix=""):
    if isinstance(obj, dict):
        for k,v in obj.items():
            yield from flatten(v,prefix + "/" + k)
    elif isinstance(obj,list):
        for i,v in enumerate(obj):
            yield from flatten(v,prefix + "/" + str(i))
    elif obj is not None and str(obj).strip():
        yield prefix,str(obj)
def read_object(rev, path):
    return git("show",rev+":"+path).decode(errors="replace")
def destination(s, dsl, vendor):
    if re.search(r'\b(ncu|nsight compute|profil(?:e|er|ing)|speed of light|roofline|dram__|sm__|rocprof|omniperf)\b',s,re.I):
        return "工具/诊断线索；采集器、卡与版本需由原件落定"
    if re.search(r'\b(?:SASS|cubin|R2P|UTCOMMA|LDS\.128|HMMA\.|WGMMA\.)',s,re.I):
        return "programming/sass（NVIDIA 作者静态观察待核）" if vendor=="nvidia" else "架构或测量线索；待核原卡"
    if re.search(r'\b(?:PTX|tcgen05\.|cp\.async|mbarrier\.)',s,re.I):
        return "programming/ptx（虚拟 ISA 语义须回规范）"
    if re.search(r'microbench|clock64|pointer.chas|latency of (an|the) instruction|throughput per sm',s,re.I):
        return "microbench（待核隔离方法/单位/卡）"
    if re.search(r'data.?sheet|hardware.spec|architecture feature|peak throughput|memory hierarchy',s,re.I):
        return "hardware（待核精确 SKU/口径）"
    if dsl=="cutedsl": return "programming/cute-dsl"
    if dsl=="cuda" and vendor not in ("iluvatar","t-head"): return "programming/cuda-cpp（核生产工具链）"
    if re.search(r'\bCuTe DSL\b|\bcutedsl\b',s,re.I): return "programming/cute-dsl"
    if re.search(r'\bCuTe C\+\+|\bcute::',s): return "programming/cute-cpp"
    if re.search(r'\bCUDA C\+\+|\bCUDA kernel|cuda[A-Z]\w+|\bnvcc\b',s): return "programming/cuda-cpp"
    if re.search(r'\b(?:runtime|latency|cycles|bandwidth|GB/s|TFLOPS|occupancy|speedup)\b',s,re.I):
        return "独立算子性能线索；保留原卡/方法与测量来源，整核回原案例"
    if dsl not in ("any",None): return "非目标编程；另核独立卡、测量与工具事实"
    return "跨主题旧知识；回原段核适用栈/来源"
current=files(REV,"gpu-wiki/kernel_wiki/records/")
historic=files(OLD,"gpu-wiki/docs/")
historic.update(files(OLD,"reference-projects/"))
rows,record=tsv("r03_b_records.tsv","record_id|record_path|record_blob|vendor|arch|product|dsl|operator_family|migrated_type|old_tree|old_path|old_blob|primary_topic|evidence_status")
flds,field=tsv("r03_b_record_fields.tsv","record_id|json_pointer|source_line|destination|disposition|equal_to_in_record")
oldrows,section=tsv("r03_b_old_sections.tsv","old_tree|path|blob|start|end|kind|section_anchor|primary_topic|disposition")
by_old=collections.defaultdict(list)
for path,blob in sorted(current.items()):
    raw=read_object(REV,path)
    a=json.loads(raw)
    if not a.get('type'): continue
    sc=a["retrieval"]["scope"]; P=a["payload"]; old=a["evidence"]["raw"]["page_path"]
    sources=[p for p in ("gpu-wiki/docs/"+old,old) if p in historic]
    lockref=not sources and old.startswith("reference-projects/") and old in files(REV,old)
    srcrev=REV if lockref else OLD
    source=sources[0] if sources else old
    topic=destination(' '.join(str(P.get(x,'')) for x in ("title","goal","technique","problem")),sc["dsl"],sc["vendor"])
    evidence="旧稿可复读；迁移声明属于 documented；原测、复制权限、嵌入第三方逐项回源" if sources else "历史锁树未直接命中；定位保留，原始来源待核"
    record([a["id"],path,blob,sc["vendor"],sc["arch"],sc["product"],sc["dsl"],sc["operator_family"],a["type"],srcrev,source,(files(REV,old)[old] if lockref else historic.get(source,'')),topic,('固定主仓 gitlink 入口指向依赖；记录仍属二手。' if lockref else evidence)])
    if sources: by_old[source].append((sc["dsl"],sc["vendor"]))
    # JSON is pretty-printed. Decode JSON tokens to match scalar values, including escapes, independently of formatting.
    tokens=collections.defaultdict(list)
    for n,line in enumerate(raw.splitlines(),1):
        for m in re.finditer(r'"(?:[^"\\]|\\.)*"(?!\s*:)',line):
            tokens[json.loads(m[0])].append(n)
    start=next(i for i,l in enumerate(raw.splitlines(),1) if '"payload":' in l)
    end=next(i for i,l in enumerate(raw.splitlines(),1) if i>start and re.match(r'^ "evidence":',l))
    prevs={}; cursor=start
    for key,value in flatten(P):
        matches=[n for n in tokens[value] if cursor<=n<end]
        loc=matches[0] if matches else ''
        if loc: cursor=loc
        dest=destination(value,sc["dsl"],sc["vendor"])
        alias=prevs.get(value,'')
        disp="同记录同字值合并" if alias else "旧稿知识单元定位；来源层级 documented；实测和引用边界回原段"
        if key.startswith(("/implementation",)):disp="嵌入实现仅定位，回对应上游许可"
        if "/heading" in key or "/anchor" in key or key in ("/goal","/title","/technique","/problem/target"):disp="导航或条件；与该记录主行关联"
        field([a["id"],"/payload"+key,loc or f'{start}-{end-1} (JSON pointer)',dest,disp,alias])
        prevs.setdefault(value,"/payload"+key)
for path,scopes in sorted(by_old.items()):
    raw=read_object(OLD,path); lns=raw.splitlines(); dsl,v=collections.Counter(scopes).most_common(1)[0][0]
    buf=[];beg=None;cur="";code=False
    def flush():
        global buf,beg
        if not buf:return
        s=' '.join(buf)
        kind="代码块定位" if code else ("表行定位" if len(buf)==1 and s.lstrip().startswith('|') else "段落定位")
        if not set(s.strip()) <= set('-|: '):
            section([OLD,path,historic[path],beg,beg+len(buf)-1,kind,cur,destination(s,dsl,v),"历史二手证据/原文回查；逐段技术含义与权属需核"])
        buf=[];beg=None
    for n,l in enumerate(lns,1):
        if l.lstrip().startswith(('~~~','```')):flush();code=not code;continue
        if not code and re.match(r'^#{1,6}\s',l):flush();cur=slug(l.lstrip('# '));continue
        if not l.strip():flush();continue
        if not code and (l.lstrip().startswith('|') or re.match(r'^\s*(?:[-*]|\d+\.)\s',l)):flush()
        if beg is None:beg=n
        buf.append(l)
        if not code and l.lstrip().startswith('|'):flush()
    flush()
for f in (rows,flds,oldrows):f.close()
