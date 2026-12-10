"""Check the raw-span display boundary and supplemental status of each relevant get response."""
import csv
import json
import re
import r04_b_inventory as inv

with (inv.BASE/"r04_b_cell_fields.tsv").open() as f:
    cells=list(csv.DictReader(f,delimiter="\t"))
recheck=[r["id"] for r in cells if "source_text" in r["get_fields"] or not r["condition_or_log_fields"]]
out=[]
for (_,key),data in inv.batch([("get",k)for k in recheck]):
    span=data.get("source_text",{})
    claim=data["claim"]
    present=inv.cell_record(data)
    label="json" if present else "compact-claim"
    keys=sorted(present) if present else sorted(set(re.findall(r"\b([A-Za-z][\w]*)=",claim.split(" || ",1)[0])))
    if not present and " || " in claim:
        suffix=claim.partition(" || ")[2]
        try:
            row,n=json.JSONDecoder().raw_decode(suffix)
            if isinstance(row,dict) and re.fullmatch(r"\s*\[_seq=\d+\]\s*",suffix[n:]):
                label="json-plus-sequence"; keys=sorted(row)
        except ValueError: pass
    out.append((key,data.get("citation"),len(claim),data.get("claim_chars"),span.get("chars",""),
                len(span["text"]) if "text" in span else "",span.get("excerpt",False),
                ",".join(span.keys()),label,",".join(keys)))
inv.write("excerpt_audit",("id","citation","claim_len","declared_claim_chars","source_span_chars","shown_span_chars","source_text_excerpt","span_fields","usable_payload","payload_fields"),
          out)
print("checked",len(out),"source span excerpts",sum(r[6] for r in out),"payload forms",sorted({r[8]for r in out}))
