"""R02 data contract proof. Print one local table to stdout, default verifies all tables.

    python -B opt02_a_tables.py
    python -B opt02_a_tables.py --entry E20102 > [the E20102 document's sibling .tsv]
"""
import argparse
import json
import re
import sys
from collections import Counter
from decimal import Decimal
from opt02_a_build import ANCHOR, PREFIX, read_sources, table_bytes

RANGE = re.compile(r"A=(smem|tmem)，M=(\d+)，K=(\d+)，(normal|sp|ws|ws_sp)，\(major, max_shift\) ∈ ((?:\(\d+,\d+\)(?:, )?)+)")
STATES = {
    "发布模型值，来源登记到字段": "published-model-field-level",
    "registry states retained beat 80; actual published point differs; unresolved": "published-value-differs-from-registered-beat-80",
    "unmeasured completion / structural fallback": "unmeasured-structural-fallback",
}
COLUMNS = ["kind","cta_group","a_source","m","k","operation","major_max_shift_pairs","n","cycles","field_status"]


def model(sources, metric):
    records=[]
    curves=0
    seen=set()
    for p,lines in sources.items():
        match=re.fullmatch(re.escape(PREFIX)+r"model-tensor-"+metric+r"-(.+)-cg([12])\.md",p)
        if not match:continue
        kind,cg=match.groups()
        status=""
        for line in lines:
            label=line.split(" · ")[0]
            if label in STATES:
                status=STATES[label]
            if not line.startswith('| <a id="n-'): continue
            curves+=1
            fields=ANCHOR.sub("",line).strip(" |").split(" | ")
            a,m,k,op,guard=RANGE.fullmatch(fields[0]).groups()
            assert status, (p,line)
            pairs=guard.replace("), (","),(")
            for item in fields[1].split("，"):
                n,cyc=item.split("→")
                key=(kind,cg,a,m,k,op,pairs,n)
                assert key not in seen,(p,key)
                seen.add(key)
                assert int(n)>0 and Decimal(cyc)>=0
                if status=="unmeasured-structural-fallback":assert Decimal(cyc)==0
                records.append((*key,cyc,status))
    return COLUMNS,records,curves


def sgemm(sources):
    records=[]
    shapes=[]
    path="microbench/nvidia/L20/sgemm-windows.md"
    for line in sources[path]:
        if line.startswith("| 实现（ms）"):
            shapes=re.findall(r"M=(\d+), N=(\d+), K=(\d+)",line)
            assert shapes
        if not line.startswith("| out_"):continue
        cells=ANCHOR.sub("",line).strip(" |").split(" | ")
        assert len(cells)-1==len(shapes)
        impl=cells[0]
        math="TF32" if impl.startswith("out_tf32") else "FP32"
        if impl=="out_f32_th":
            math="FP32-output-framework-setting-unspecified"
        for (m,n,k),v in zip(shapes,cells[1:]):
            ms,rate,swizzle=v.split(" / ")
            assert float(ms)>0 and float(rate)>0
            assert swizzle=="NOOP" or swizzle.isdigit()
            records.append([m,n,k,math,impl,ms,rate,swizzle])
    assert len({tuple(r[:5]) for r in records})==len(records)
    return ["m","n","k","reported_math_path","implementation","mean_ms","reported_tflops","swizzle"],records,len({tuple(r[:3]) for r in records})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entry",choices=["E20101","E20102","E21302"])
    args=parser.parse_args()
    src=read_sources(None)
    all_tables={"E20101":model(src,"pipe"),"E20102":model(src,"completion"),"E21302":sgemm(src)}
    for label,(_,data,_) in all_tables.items(): assert data
    if args.entry:
        cols,data,_=all_tables[args.entry]
        sys.stdout.buffer.write(table_bytes(cols,data))
        return
    summary={}
    for key,(_,data,groups) in all_tables.items():
        summary[key]={"rows":len(data),("curve_groups" if key!="E21302" else "shapes"):groups}
        if key!="E21302": summary[key]['states']=dict(Counter(r[-1] for r in data))
    print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
