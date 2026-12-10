"""Index the cross-topic sweep report and use the explicitly named operation/shape questions."""
import csv
import json
import re
import r04_b_inventory as inv

def read(name):
    with (inv.BASE/("r04_b_"+name+".tsv")).open() as f:
        r=csv.DictReader(f,delimiter="\t")
        return r.fieldnames,list(r)

headers, old=read("cell_fields"); key_header, known=read("keys")
query_header, requests=read("queries"); count_header, counts=read("counts")
for r in known: inv.SEEN[r["id"]].update(r["obtained_via"].split(" | "))
for r in old: inv.META[r["id"]]=tuple(r[c] for c in headers)
for r in requests: inv.LOG[r["query"]]=tuple(r[c] for c in query_header)
key="p:data/gap_spec_v2.md"
d,full=inv.read_page(key)
lines=full.splitlines(); points=[]; section=0
for i,line in enumerate(lines,1):
    v=line.strip()
    if not v:continue
    role="text"
    if v.startswith("#"):
        section=i; role="section"
    elif v.startswith("|"):
        role="table-line"
    points.append((key,d["citation"],i,section,role))
inv.write("sweep_page",("page_id","citation","claim_line","section_line","role"),points)
line=lambda axis: next(x for x in lines if x.startswith("| "+axis+" |"))
u2=line("U2")
ops=set(re.findall(r"\b[A-Z][A-Z0-9]+\b",u2))
sfu=re.search(r"MUFU\.\{([^}]+)\}",u2)
if sfu:ops.update("MUFU."+v for v in sfu[1].split(","))
cases={("compute_units_ext",op) for op in ops}
for axis,token in (("U4","U4_ilp_accumulators"),("U5","warps_per_sm")):
    for n in re.findall(r"\b\d+\b",line(axis).split("|")[3]):
        cases.add(("compute_units_ext",token+" "+n))
for n in re.findall(r"\b\d+\b",line("G2").split("|")[3]):
    cases.add(("grid_sched","G2_ncta "+n));cases.add(("grid_sched_raw","nCTA "+n))
for f,term in (("sched_issue","issuer warp"),("sched_issue","scheduler overlap"),("async_occupancy_gpu_log","clean pre post")):
    cases.add((f,term))
for _,data in inv.batch([("search",f+" "+term,"--kind","cell","--topic",("compute" if f=="compute_units_ext" else "sync"),"--limit","30")for f,term in sorted(cases)]):pass
for k,row in inv.get_cells(k for k in inv.SEEN if k.startswith("c:")):pass
for r in counts:
    if r["population"]=="cells":
        n=sum(inv.cell_family(k)==r["group"] for k in inv.META)
        info=json.loads(r["detail"]);info.update(unique_public_ids=n,remaining=int(r["count"])-n);r["detail"]=inv.compact(info)
inv.write("counts",count_header,((r[k] for k in count_header) for r in counts))
inv.write("queries",query_header,(inv.LOG[k] for k in sorted(inv.LOG)))
inv.write("cell_fields",headers,(inv.META[k] for k in sorted(inv.META)))
inv.write("keys",key_header,[(k,inv.cell_family(k) if k.startswith("c:") else inv.kind(k)," | ".join(sorted(v)),
                             "get 已核字段及定位" if k in inv.META else "R5 回查或与 A 同 ID 对齐")for k,v in sorted(inv.SEEN.items())])
print("sweep report nonblank lines",len(points),"queries",len(cases),"unique cells",len(inv.META))
