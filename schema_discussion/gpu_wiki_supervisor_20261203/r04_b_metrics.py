"""Recheck per-family numeric metric coverage. Store counts, return fields, and citation keys."""
import csv
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess

ROOT = Path(__file__).resolve().parent
Q = Path.home() / "athanor/b300kb/tools/query.sh"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")

def table(name):
    with (ROOT/("r04_b_"+name+".tsv")).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))

def emit(name, header, rows):
    with (ROOT/("r04_b_"+name+".tsv")).open("w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)

def ask(args):
    result=subprocess.run(["bash",str(Q),*args],capture_output=True,text=True,env=ENV,check=True)
    return json.loads(result.stdout)

keys=table("keys")
cells=table("cell_fields")
pairs={(r["family"],m) for r in cells for m in r["metric_fields"].split(",") if m}
# Those fields carry strings or nested SASS records in the transfer schema.
pairs={p for p in pairs if p[1] not in {"m7_regime","m8_sass"}}
argslist=[("cells","c:"+f+"/","--metric",m,"--agg","max") for f,m in sorted(pairs)]
counts=[]
with ThreadPoolExecutor(max_workers=6) as pool:
    for args,d in zip(argslist,pool.map(ask,argslist)):
        counts.append((args[1][2:-1],args[3],shlex.join(args),d.get("n_cells",""),d.get("total_matched",d.get("count","")),
                       "numeric_aggregate" if "n_cells" in d else "list_fallback_no_numeric_aggregate",
                       ",".join(d),d.get("showing","")))
emit("aggregates",["family","metric","query","numeric_cells","family_matched","response","response_fields","fallback_showing"],counts)

# Check the precise visible quantities, topology rows, and technique ids. Named public
# recipe paths are included even when the search views did not return their atom ids.
keyset={r["id"] for r in keys if r["id"].startswith(("q:","n:","t:"))}
for ref in table("refs"):
    if ref["type"]=="recipe-get" and not ref["locator_or_atoms"].startswith(("f:","p:")):
        keyset.add(ref["locator_or_atoms"])
groups=set()
leafkeys={r["id"] for r in keys if r["id"].startswith("q:") and "--topic memory" in r["obtained_via"]}
compjobs=[("search",term,"--kind","component","--topic","memory","--limit","40") for term in ("PCIe","host link","crossbar","contains","controls","partition","bank","B300","memory topology")]
comp_rows=[]
with ThreadPoolExecutor(max_workers=6) as pool:
    for a,d in zip(compjobs,pool.map(ask,compjobs)):
        for rec in d["results"]:
            if rec["kind"]=="component" and "linked_as" not in rec: keyset.add(rec["id"])
            comp_rows.append((a[1],rec["id"],rec["kind"],d.get("total_matches"),d.get("count")))
emit("component_queries",["question","id","kind","total_matches","count"],comp_rows)
from urllib.parse import unquote
for key in leafkeys:
    path=unquote(key.split("/",1)[-1])
    if "." in path:
        groups.add(path.rsplit(".",1)[0])
# Only named semantic branches that appeared in genuine topic-filtered quantity hits.
catrows=[]
topic_terms={r["family"] for r in cells}
topic_terms.update(("bandwidth","capacity","transaction","port","pipeline","latency","throughput","crossbar","carveout",
                    "line size","sector","eviction","uniform","broadcast","transpose","padding","multicast","peer",
                    "PCIe","H2D","D2H","D2D","load","store","atomic","prefetch","read","write","align","engine",
                    "bank","tiles","swizzle","bytes","persistence","reservation","descriptor","lifetime","queue"))
for row in comp_rows:
    for endpoint in row[1].removeprefix("n:").split("~"):
        if "." in endpoint: topic_terms.add(endpoint.split("#",1)[0])
groups.update(topic_terms)
for _ in range(10):
    if not groups: break
    argslist=[("search",branch,"--kind","quantity","--topic","memory","--limit","40") for branch in sorted(groups)]
    more=set()
    with ThreadPoolExecutor(max_workers=6) as pool:
        for args,d in zip(argslist,pool.map(ask,argslist)):
            hits=d.get("results",[])
            for hit in hits:
                key=hit["id"]
                catrows.append((args[1],key,hit.get("kind"),"linked" if hit.get("linked_as") else "match",
                                d.get("total_matches"),d.get("count"),d.get("omitted_for_cap","")))
                if not key.startswith("q:") or "linked_as" in hit: continue
                keyset.add(key)
                if key not in leafkeys:
                    leafkeys.add(key)
                    path=unquote(key.split("/",1)[-1])
                    if "." in path: more.add(path.rsplit(".",1)[0])
    visited=locals().get("visited",set())|groups
    groups=more-visited
emit("quantity_branches",["named_branch","returned_id","kind","relation","response_total","response_count","omitted_for_cap"],catrows)
keyset.update(("issue_cost.tmem_st.default.issue_occupancy_cyc","issue_cost.tma_load.default.fixed_overhead_cyc","issue_cost.tma_load.default.issue_occupancy_cyc"))
queries=[("get",k) for k in sorted(keyset)]
out=[]
with ThreadPoolExecutor(max_workers=6) as pool:
    for a,d in zip(queries,pool.map(ask,queries)):
        if "claim_file" in d:
            raise ValueError(("Unexpected large record transport",a,d["claim_file"]))
        measured=d.get("also_measured",[])
        counter=d.get("counter_evidence",[])
        out.append((a[1],d.get("id"),d.get("kind"),d.get("found"),d.get("confidence"),d.get("unit"),d.get("citation"),
                    type(d.get("value")).__name__ if "value" in d else "",len(measured.get("superseded",[])) if isinstance(measured,dict) else len(measured),
                    "yes" if counter else "",",".join(d)))
emit("support",["requested_key","resolved_id","kind","found","confidence","outer_unit","citation","value_type","also_measured_n","counter_evidence","get_fields"],out)
print("aggregate requests",len(counts),"numeric",sum(r[5]=="numeric_aggregate" for r in counts),
      "support lookups",len(out),"resolved ids",len({r[1] for r in out if r[3]}))


# Link the independently checked topic filters to the counts from the exact family.
topic_members = {r["family"]:r["topic"] for r in table("family_topics") if r["id_returned"] == "True"}
coverage = []
per_topic = {}
for r in table("counts"):
    if r["population"] != "cells":
        continue
    fam=r["group"]
    topic=topic_members[fam]
    info=json.loads(r["detail"])
    total=int(r["count"])
    visible=info["unique_public_ids"]
    per_topic.setdefault(topic,[0,0])
    per_topic[topic][0] += total
    per_topic[topic][1] += visible
    coverage.append((topic,fam,total,info["family_showing"],visible,total-visible,
                     "逐键 get 后交 R5" if visible==total else "实见键逐项交 R5，差额仅有族总量定位",
                     "cells c:"+fam+"/", "r04_b_cell_fields.tsv"))
native = {r["group"]:json.loads(r["detail"]).get("cell",0) for r in table("counts") if r["population"] == "topic"}
assert all(native[t]==vals[0] for t,vals in per_topic.items()) and len(coverage)==32
emit("families",["topic","family","total_cells","normal_slice_shown","unique_ids","unlocated_ids","status","replay","record_sheet"],
     sorted(coverage))
print("topic coverage",per_topic)
