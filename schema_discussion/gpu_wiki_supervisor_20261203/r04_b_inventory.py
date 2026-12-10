"""Recheck the documented b300kb read verbs. Persist only query coordinates and coverage metadata."""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

BASE = Path(__file__).resolve().parent
ATH = Path.home() / "athanor"
QUERY = ATH / "b300kb/tools/query.sh"
SPILL = ATH / ".b300kb"
ENV = dict(os.environ, PATH="/opt/venv/python3.13.12/bin:" + os.environ["PATH"], PYTHONDONTWRITEBYTECODE="1")
SEEN = defaultdict(set)
COUNTS = []
LOG = {}
META = {}
ROWS = []
REFS = []
TABLES = []
PAGE_LINES = []
HARD = ("truncated","omitted_for_cap","reduced_to_fit_cap","_truncated")
ID_RE = re.compile(r"^(?:c|s|f|i|q|p|t|pr|m|l2|d|x):")

def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",",":"), sort_keys=True)

def write(name, columns, rows):
    with (BASE / ("r04_b_" + name + ".tsv")).open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)

def query(argv):
    argv = tuple(argv)
    if any(a in {"--root","--full"} for a in argv) or argv[0] not in {"cells","derive","page","recipe","get","search","topic","technique","verify"}:
        raise ValueError(argv)
    resp = subprocess.run(["bash",str(QUERY),*argv], capture_output=True, text=True, env=ENV)
    data = json.loads(resp.stdout)
    if resp.returncode or data.get("error"):
        raise ValueError((argv,resp.returncode,data.get("error"),resp.stderr[:180]))
    return data

def record(argv, data):
    argv=tuple(argv)
    label=shlex.join(argv)
    found=set()
    for name in ("cells","results","atoms","pages","techniques","key_constraints"):
        for item in (data[name] if isinstance(data.get(name),list) else []):
            if isinstance(item,dict):
                key=item.get("id") or item.get("atom")
                if key: found.add(key)
    for key in data.get("atoms_cited",[]):
        if isinstance(key,str): found.add(key)
    if data.get("id"): found.add(data["id"])
    for key in found: SEEN[key].add(label)
    for name in ("read_with","counter_evidence","overturns"):
        sub=data.get(name, {})
        if isinstance(sub,dict): sub=sub.get("atoms",[])
        if isinstance(sub,list):
            for item in sub:
                key=item.get("id",item.get("atom")) if isinstance(item,dict) else item
                if isinstance(key,str) and ID_RE.match(key):
                    SEEN[key].add(label + " ["+name+"]")
    flags={k:data[k] for k in HARD if k in data}
    n_excerpt=sum(1 for node in ("cells","results","atoms","pages","techniques") for row in (data[node] if isinstance(data.get(node),list) else []) if row.get("claim_excerpt"))
    expected=data.get("total_matches",data.get("count",data.get("total","")))
    lists={node:len(data[node]) for node in ("cells","results","atoms","pages","techniques","source_files","plan","key_constraints") if isinstance(data.get(node),list)}
    LOG[label]=(label,data.get("found",""),expected,data.get("showing",""),len(found),n_excerpt,compact(lists),compact(flags),",".join(data.keys()))

def batch(queries):
    seq=list(dict.fromkeys(tuple(x) for x in queries))
    with ThreadPoolExecutor(max_workers=6) as pool:
        for args,data in zip(seq,pool.map(query,seq)):
            record(args,data)
            yield args,data

def one(*argv):
    return next(batch([argv]))[1]

def read_page(key):
    # The documented get verb can spill an oversized page into its own result transport.
    target=SPILL / (re.sub(r"[^a-zA-Z0-9_.-]", "_",key)+".txt")
    existed=target.exists()
    data=one("get",key)
    if "claim" in data: return data,data["claim"]
    output=Path(data["claim_file"])
    if output != target: raise ValueError(("unexpected public transport",key,output,target))
    try:
        content=output.read_text()
        assert len(content)==data["claim_chars"]
        return data,content
    finally:
        if not existed: output.unlink()

def cell_family(key):
    return key[2:].split("/")[0]

def kind(key):
    return key.split(":")[0]

def cell_record(data):
    for fld in [data.get("source_text",{}).get("text",""),data.get("claim",""),data.get("claim","").partition(" || ")[2]]:
        try:
            row=json.loads(fld)
            if isinstance(row,dict): return row
        except (TypeError,ValueError):
            pass
    return {}

def unpack(key,data):
    row=cell_record(data)
    fields=sorted(row)
    cond=[f for f in fields if not re.match(r"m(?:\d+[a-z]?)?_",f) and f not in ("provenance","confidence","family")]
    metrics=[f for f in fields if re.match(r"m(?:\d+[a-z]?)?_",f)]
    null=[f for f in fields if row[f] is None]
    nonnull=[f for f in metrics if row[f] is not None]
    prov=row.get("provenance")
    provkeys=sorted(prov) if isinstance(prov,dict) else []
    META[key]=(key,cell_family(key),data.get("citation",""),data.get("confidence",""),data.get("unit",""),
            ",".join(cond),",".join(metrics),",".join(nonnull),",".join(null),",".join(provkeys),
            "source_text" if "source_text" in data else "claim",",".join(data),
            compact({k:data[k] for k in HARD if k in data}))
    return row

def get_cells(keys):
    queries=[("get",k) for k in sorted(set(keys)-META.keys())]
    for (_,key),data in batch(queries):
        assert data.get("id")==key and data.get("kind")=="cell" and "claim_file" not in data, key
        yield key,unpack(key,data)

def main():
    topics=one("topic")["topics"]
    anchor=one("verify","--group","anchors")
    assert anchor["ok"] and anchor["n_pass"]==3
    for i in anchor["checks"]:
        COUNTS.append(("verify",i["name"],"",compact(i.get("stats",{}))))
    for name,obj in topics.items():
        COUNTS.append(("topic",name,obj["total"],compact(obj["by_kind"])))
    rules=one("topic","memory")
    for _,d in batch([("topic",t,"--atoms-only","--limit",str(topics[t]["total"])) for t in ("memory","sync","compute","formats","thermal")]): pass
    pageids=set()
    for _,d in batch([("page","memory"),("page","data/memory"),("page","memory","--outline")]):
        pageids.update(x["id"] for x in d.get("pages",[]))
    assert len(pageids)==14
    catalog=set()
    for key in sorted(k for k in pageids if k.startswith("p:data/memory/")):
        d,content=read_page(key)
        catalog.update(re.findall(r"\b([a-z0-9_]+)\.jsonl",content))
        headings=[]
        for i,line in enumerate(content.splitlines(),1):
            if re.match(r"^#{1,6}\s+",line):
                headings.append(i)
                TABLES.append((key,d["citation"],i,"section",i,"R5"))
            elif line.strip().startswith("|") and not re.fullmatch(r"[\s|:\-]+",line):
                TABLES.append((key,d["citation"],i,"table-line",headings[-1] if headings else "","R5"))
        section=0
        in_code=False
        for i,line in enumerate(content.splitlines(),1):
            stripped=line.strip()
            if not stripped: continue
            if stripped.startswith("```"):
                in_code=not in_code
                role="code-delimiter"
            elif in_code: role="code-line"
            elif re.match(r"^#{1,6}\s+",stripped):
                role="section"
                section=i
            elif stripped.startswith("|"):
                role="table-divider" if re.fullmatch(r"[\s|:\-]+",stripped) else "table-line"
            elif re.fullmatch(r"-{3,}",stripped): role="divider"
            else: role="paragraph/list-line"
            PAGE_LINES.append((key,d["citation"],i,section,role))
        # Tables and other paragraphs may have named section and line references in R5.
        COUNTS.append(("page-lines",key,len(content.splitlines()),compact({"sections":len(headings),"claim_chars":d["claim_chars"]})))
    for args,d in batch([("page",x) for x in (".jsonl","gpu_log.jsonl","ext.jsonl","sched_","grid_sched","thermal",".csv","memory_bandwidth.csv")]):
        for p in d.get("source_files",[]):
            if p.startswith("sources/memory/results/") and p.endswith(".jsonl"): catalog.add(Path(p).stem)
            REFS.append(("source-coordinate",args[1],p,"page "+args[1]))
    schema=one("search","schema","--kind","schema","--limit","20")
    for k in [x["id"] for x in schema["results"]]:
        d=one("get",k)
        catalog.add(Path(d["citation"].rsplit("@",1)[-1].rsplit(":",1)[0]).stem)
        REFS.append(("schema",k,d["citation"],",".join(d.keys())))
    family_counts={}
    for args,d in batch([("cells",s) for s in sorted(catalog)]+[("cells","c:"+s+"/") for s in sorted(catalog)]):
        if args[1].startswith("c:"):
            f=args[1][2:-1]
            assert all(x["id"].startswith("c:"+f+"/") for x in d["cells"])
            family_counts[f]=(d["count"],d["showing"])
    assert len(family_counts)==32 and sum(x[0] for x in family_counts.values())==2206, family_counts

    for task in one("recipe","--list")["recipes"]:
        d=one("recipe",task,"--check")
        assert d["check"]["ok"]
        COUNTS.append(("recipe",task,d["check"]["steps"],compact(d["check"])))
        for i,step in enumerate(d["plan"],1):
            # Copy the public query coordinate only. Ignore the explanatory material.
            command=step.split("  |  ",1)[0]
            for part in command.split(" ; "):
                ROWS.append((task,i,part,"R5 分配与 A 共用键"))
                if part.startswith("get "): REFS.append(("recipe-get",task,part[4:],str(i)))
    tech=one("technique")
    for entry in tech["techniques"]: REFS.append(("technique",entry["id"],"get "+entry["id"],"可按 ID 回查"))
    levels=one("derive","--list")["memory_levels"]
    for args,d in batch([("derive","peak_bandwidth","--level",level) for level in levels]+[("derive","ridge_point","--precision","bf16","--level",level) for level in levels]):
        section=d.get("per_level",{}).get(args[-1],d)
        REFS.append(("derived",shlex.join(args),",".join(d.get("atoms_cited",[])),
                     compact({"unit":d.get("unit"),"section_fields":list(section),"input_keys":list(section.get("inputs",{}))})))

    memory_questions={
     "quantity":["capacity","memory_system","rates.bandwidth","HBM","L2","L1","SMEM","TMEM","NVLink","constant cache","TLB page walk","icache","working set","pointer chase","bank conflict","coalescing","copy engine","TMA","compression","atomic","cache policy","gather","multicast","SMEM descriptor","stride","memory bandwidth","clock64"],
     "component":["HBM controller","L2 cache","LDST unit","SMEM","TMEM","TMA engine","NVLink","constant cache","TLB","icache","copy engine","decompression engine","L2 residency controller","DSMEM network","register file","xbar"],
    }
    for key,terms in memory_questions.items():
        for _,d in batch([("search",term,"--kind",key,"--topic","memory","--limit","20") for term in terms]): pass

    # Each semantic query asks about a distinct instruction, residency level, or probe
    # actually named in a family row. No opaque key prefixes or synthetic IDs.
    gathered=set()
    semantic_fields=("D1_pair","D2_instr","D5_pattern","D7_hint","D8_resid",
                     "U1_unit","U2_instr","U6_dep_shape","U8_predication","probe","victim_kind",
                     "op","load","kind","G1_scope","G3_imbalance","G4_form","A1_tested_instr",
                     "A2_resource_held","A2_resource_probed","A3_prober","event","cfg","gate","impl")
    while True:
        terms=set()
        for key,row in get_cells(k for k in SEEN if k.startswith("c:")):
            family=cell_family(key)
            for field in semantic_fields:
                value=row.get(field)
                if isinstance(value,str) and 1 < len(value) <= 125:
                    terms.add((family,value))
        terms-=gathered
        if not terms: break
        gathered.update(terms)
        for _,d in batch([("search",family+" "+term,"--kind","cell","--limit","20") for family,term in sorted(terms)]): pass
    searches=gathered
    for name,(total,show) in sorted(family_counts.items()):
        ids=[k for k in META if cell_family(k)==name]
        assert len(ids)<=total
        COUNTS.append(("cells",name,total,compact({"family_showing":show,"unique_public_ids":len(ids),"remaining":total-len(ids)})))

    write("counts",("population","group","count","detail"),COUNTS)
    write("queries",("query","found","reported_count_or_total","showing","row_ids","excerpt_rows","list_lengths","cap_flags","response_fields"),[LOG[k] for k in sorted(LOG)])
    write("keys",("id","family_or_type","obtained_via","r5"),[(k,cell_family(k) if k.startswith("c:") else kind(k)," | ".join(sorted(vals)), "get 已核字段及定位" if k in META else "R5 回查或与 A 同 ID 对齐") for k,vals in sorted(SEEN.items())])
    write("cell_fields",("id","family","citation","confidence","outer_unit","condition_or_log_fields","metric_fields","nonnull_metric_fields","null_fields","provenance_fields","parse_via","get_fields","cap_flags"),[META[k] for k in sorted(META)])
    write("refs",("type","key","locator_or_atoms","fields_or_replay"),REFS)
    write("page_coverage",("page_id","citation","claim_line","section_line","role"),PAGE_LINES)
    write("tables",("page_id","citation","claim_line","kind","section_line","next"),TABLES)
    write("recipes",("recipe","step","public_command","handoff"),ROWS)
    for name in ("AGENTS.md","README.md","b300kb/AGENTS.md","b300kb/README.md"):
        print(name,hashlib.sha256((ATH/name).read_bytes()).hexdigest())
    print("families",len(family_counts),"cell keys",len(META),"of",sum(v[0] for v in family_counts.values()),"semantic queries",len(searches),"query count",len(LOG),"recipe coordinates",len(ROWS),"table/header coordinates",len(TABLES))


if __name__ == "__main__":
    main()
