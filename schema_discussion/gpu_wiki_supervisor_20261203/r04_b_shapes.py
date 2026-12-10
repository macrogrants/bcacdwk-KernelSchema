"""Follow distinct declared transfer settings for the memory families with unresolved keys."""
import csv
import json
import re
from pathlib import Path

import r04_b_inventory as inv

def read(name):
    with (inv.BASE/("r04_b_"+name+".tsv")).open() as h:
        r=csv.DictReader(h,delimiter="\t")
        return r.fieldnames,list(r)

headers, old=read("cell_fields")
key_header, known=read("keys")
query_header, requests=read("queries")
count_header, counts=read("counts")
for x in known: inv.SEEN[x["id"]].update(x["obtained_via"].split(" | "))
for x in old: inv.META[x["id"]]=tuple(x[k] for k in headers)
for x in requests: inv.LOG[x["query"]]=tuple(x[k] for k in query_header)
fields={"copy_engine":{"bytes","nstreams"},"tma_bulk":{"tile_bytes","tileBytes","rank","STAGES","stages","single_issuer"},
        "decompression_engine":{"outBytesPerBlk","batch"}}
keys=[x["id"] for x in old if x["family"] in fields]
attempted=set()
# The public memory summary names FP8/FP16/FP32 at fixed 128x64 in its format
# sweep. The nominal family slice did not expose each of these format conditions.
_,overview=inv.read_page("p:data/memory/memory.md")
format_line=next(line for line in overview.splitlines() if "固定 128×64 elem-tile" in line)
for _,d in inv.batch([("search","tma_bulk "+fmt,"--kind","cell","--topic","memory","--limit","30")
                       for fmt in sorted(set(re.findall(r"fp[0-9]+",format_line)))]):pass
keys.extend(k for k in inv.SEEN if k.startswith("c:") and inv.cell_family(k) in fields and k not in inv.META)
# A query uses actual input settings only. No answers, opaque IDs, or guessed values are search terms.
while keys:
    todo=set()
    for (_,key),d in inv.batch([("get",k) for k in keys]):
        row=inv.unpack(key,d)
        fam=inv.cell_family(key)
        cfg=[fam]
        direction=row.get("D10_dir")
        if direction: cfg.append(str(direction))
        for axis in ("D4_shape","D9_conc"):
            for name,value in sorted((row.get(axis) or {}).items()):
                if name in fields[fam] and value is not None:cfg.extend((name,str(value)))
        if len(cfg)>1:
            todo.add(" ".join(cfg))
            fmt=row.get("D3_fmt")
            if isinstance(fmt,str) and fmt:
                todo.add(fam+" "+fmt)
                todo.add(" ".join([fam,fmt,*cfg[1:]]))
    todo-=attempted
    if not todo:break
    attempted.update(todo)
    for _,d in inv.batch([("search",term,"--kind","cell","--topic","memory","--limit","30") for term in sorted(todo)]):pass
    keys=sorted(k for k in inv.SEEN if k.startswith("c:") and inv.cell_family(k) in fields and k not in inv.META)
for k,row in inv.get_cells(k for k in inv.SEEN if k.startswith("c:")): pass
for rec in counts:
    if rec["population"] != "cells": continue
    f=rec["group"]
    n=sum(inv.cell_family(k)==f for k in inv.META)
    detail=json.loads(rec["detail"]);detail.update(unique_public_ids=n,remaining=int(rec["count"])-n)
    rec["detail"]=inv.compact(detail)
inv.write("counts",count_header,((r[k] for k in count_header) for r in counts))
inv.write("cell_fields",headers,(inv.META[k] for k in sorted(inv.META)))
inv.write("queries",query_header,(inv.LOG[k] for k in sorted(inv.LOG)))
inv.write("keys",key_header,[(k,inv.cell_family(k) if k.startswith("c:") else inv.kind(k)," | ".join(sorted(vals)),
                             "get 已核字段及定位" if k in inv.META else "R5 回查或与 A 同 ID 对齐") for k,vals in sorted(inv.SEEN.items())])
inv.write("shape_queries",["real_setting_search"],((s,)for s in sorted(attempted)))
print("real transfer configurations",len(attempted),"updated unique cell keys",len(inv.META))
